#!/usr/bin/env python3
"""
[INPUT]: depends on struct, re, subprocess, shutil, difflib from Python stdlib; requires llvm-objdump or objdump CLI
[OUTPUT]: exports MachO/fileset parsers, cstring extractor, ARM64e disassembler, BTI/BL function recovery, ADRP/ADD string-xref resolver, and slide-normalized function differ
[POS]: shared binary analysis substrate for sptm_analyzer.py and dart_analyzer.py
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import difflib
import os
import re
import shutil
import struct
import subprocess
import tempfile
from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

MH_MAGIC_64 = 0xFEEDFACF
LC_SYMTAB = 0x2
LC_SEGMENT_64 = 0x19
LC_UUID = 0x1B
LC_FUNCTION_STARTS = 0x26
LC_SOURCE_VERSION = 0x2A
LC_BUILD_VERSION = 0x32
LC_FILESET_ENTRY = 0x80000035

SECTION_TYPE_MASK = 0x000000FF
ZEROFILL_TYPES = {0x1, 0xC, 0x12}

ADDR_LINE_RE = re.compile(r"^\s*([0-9a-fA-F]{8,16}):\s+(.*)$")
HEXWORD_RE = re.compile(r"^[0-9a-fA-F]{8}$")
COMMENT_RE = re.compile(r"\s[#;]\s")
SYM_TAIL_RE = re.compile(r"\s+<[^>]+>\s*$")
IMM_RE = re.compile(r"#?-?0x[0-9a-fA-F]+|#-?\d+")
BRANCH_TAIL_RE = re.compile(r"(?<=[,\s])0x[0-9a-fA-F]+$")
BL_RE = re.compile(r"^(?:bl|b)\s+(0x[0-9a-fA-F]+)")
ADRP_RE = re.compile(r"^adrp\s+(x\d+),\s+(0x[0-9a-fA-F]+)")
ADD_IMM_RE = re.compile(r"^add\s+(x\d+),\s+(x\d+),\s+#(0x[0-9a-fA-F]+|\d+)")
PAGE_MEM_RE = re.compile(r"^(ldr(?:[bh]|sb|sh|sw)?|str[bh]?)\s+([xwqdshb]\d+),\s+\[(x\d+)(?:,\s+#(0x[0-9a-fA-F]+|\d+))?\]$")
ADR_RE = re.compile(r"^adr\s+(x\d+),\s+(0x[0-9a-fA-F]+)")

# Compiler __DATE__ / __TIME__ build timestamps and ephemeral XBS temp dir prefixes
DATE_RE = re.compile(
    r"^(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)\s+\d{1,2}\s+\d{4}$"
)
TIME_RE = re.compile(r"^\d{2}:\d{2}:\d{2}$")
XBS_PREFIX_RE = re.compile(
    r"^/Library/Caches/com\.apple\.xbs/[0-9A-Fa-f-]+/TemporaryDirectory\.[^/]+/"
)


@dataclass(frozen=True)
class SectionInfo:
    segname: str
    sectname: str
    addr: int
    size: int
    fileoff: int
    flags: int

    @property
    def is_zerofill(self) -> bool:
        return (self.flags & SECTION_TYPE_MASK) in ZEROFILL_TYPES


@dataclass(frozen=True)
class SegmentInfo:
    segname: str
    vmaddr: int
    vmsize: int
    fileoff: int
    filesize: int
    sections: Tuple[SectionInfo, ...]


@dataclass
class MachOInfo:
    base_off: int
    segments: List[SegmentInfo] = field(default_factory=list)
    uuid: Optional[str] = None
    has_function_starts: bool = False
    nsyms: int = 0

    def find_section(self, segname: str, sectname: str) -> Optional[SectionInfo]:
        for seg in self.segments:
            if seg.segname == segname:
                for sec in seg.sections:
                    if sec.sectname == sectname:
                        return sec
        return None

    def find_segment(self, segname: str) -> Optional[SegmentInfo]:
        for seg in self.segments:
            if seg.segname == segname:
                return seg
        return None


def _u32(buf: bytes, off: int) -> int:
    return struct.unpack_from("<I", buf, off)[0]


def _u64(buf: bytes, off: int) -> int:
    return struct.unpack_from("<Q", buf, off)[0]


def parse_macho(buf: bytes, base_off: int = 0) -> MachOInfo:
    """Parse 64-bit little-endian Mach-O load commands starting at `base_off`."""
    if _u32(buf, base_off) != MH_MAGIC_64:
        raise ValueError(f"Not a 64-bit LE Mach-O at offset {base_off:#x}")
    ncmds = _u32(buf, base_off + 16)
    off = base_off + 32
    info = MachOInfo(base_off=base_off)

    for _ in range(ncmds):
        cmd, cmdsize = _u32(buf, off), _u32(buf, off + 4)
        if cmd == LC_SEGMENT_64:
            segname = buf[off + 8: off + 24].split(b"\x00", 1)[0].decode("utf-8", "replace")
            vmaddr, vmsize, fileoff, filesize = struct.unpack_from("<QQQQ", buf, off + 24)
            nsects = _u32(buf, off + 64)
            sects: List[SectionInfo] = []
            soff = off + 72
            for _ in range(nsects):
                sn = buf[soff: soff + 16].split(b"\x00", 1)[0].decode("utf-8", "replace")
                sgn = buf[soff + 16: soff + 32].split(b"\x00", 1)[0].decode("utf-8", "replace")
                saddr, ssz = struct.unpack_from("<QQ", buf, soff + 32)
                sfo = _u32(buf, soff + 48)
                sflags = _u32(buf, soff + 64)
                sects.append(SectionInfo(sgn, sn, saddr, ssz, sfo, sflags))
                soff += 80
            info.segments.append(SegmentInfo(segname, vmaddr, vmsize, fileoff, filesize, tuple(sects)))
        elif cmd == LC_UUID:
            raw = buf[off + 8: off + 24]
            hx = raw.hex().upper()
            info.uuid = f"{hx[:8]}-{hx[8:12]}-{hx[12:16]}-{hx[16:20]}-{hx[20:]}"
        elif cmd == LC_FUNCTION_STARTS:
            info.has_function_starts = True
        elif cmd == LC_SYMTAB:
            info.nsyms = _u32(buf, off + 12)
        off += cmdsize
    return info


def parse_fileset_entries(buf: bytes) -> List[Tuple[int, int, str]]:
    """Return [(fileoff, vmaddr, entry_name), ...] from LC_FILESET_ENTRY."""
    if _u32(buf, 0) != MH_MAGIC_64:
        raise ValueError("Not a 64-bit LE Mach-O kernelcache")
    ncmds = _u32(buf, 16)
    off = 32
    entries: List[Tuple[int, int, str]] = []
    for _ in range(ncmds):
        cmd, size = _u32(buf, off), _u32(buf, off + 4)
        if cmd == LC_FILESET_ENTRY:
            vmaddr, fileoff, str_off = struct.unpack_from("<QQQ", buf, off + 8)
            name = buf[off + str_off: off + size].split(b"\x00", 1)[0].decode("utf-8", "replace")
            entries.append((fileoff, vmaddr, name))
        off += size
    return entries


def extract_cstrings(buf: bytes, sec: Optional[SectionInfo]) -> Dict[int, str]:
    """Return {va: text} map for all NUL-terminated non-empty strings in `sec`."""
    if sec is None or sec.size == 0 or sec.is_zerofill:
        return {}
    blob = buf[sec.fileoff: sec.fileoff + sec.size]
    out: Dict[int, str] = {}
    pos = 0
    n = len(blob)
    while pos < n:
        end = blob.find(b"\x00", pos)
        if end < 0:
            break
        if end > pos:
            raw = blob[pos:end]
            out[sec.addr + pos] = raw.decode("utf-8", "replace")
        pos = end + 1
    return out


def is_build_timestamp(s: str) -> bool:
    """True when string is solely a compiler __DATE__ or __TIME__ literal."""
    t = s.strip()
    return bool(DATE_RE.match(t) or TIME_RE.match(t))


def normalize_source_string(s: str) -> str:
    """Strip ephemeral Apple XBS worker UUID/TemporaryDirectory prefixes."""
    return XBS_PREFIX_RE.sub("", s)


def filter_semantic_strings(strings: Iterable[str]) -> Tuple[List[str], int]:
    """Filter build timestamps, normalize XBS temp paths, and return (sorted, ignored)."""
    kept = set()
    ignored = 0
    for s in strings:
        if is_build_timestamp(s):
            ignored += 1
        elif s.strip():
            kept.add(normalize_source_string(s))
    return sorted(kept), ignored


def find_disassembler() -> str:
    """Locate llvm-objdump or objdump in PATH."""
    for candidate in ("llvm-objdump", "objdump"):
        found = shutil.which(candidate)
        if found:
            return found
    raise RuntimeError("Neither llvm-objdump nor objdump found in PATH")


def _wrap_section_macho(code: bytes, vmaddr: int) -> bytes:
    """Wrap raw arm64e section bytes in a minimal 184-byte 64-bit Mach-O container."""
    hdr_sz = 184
    vmsize = (len(code) + 0x3FFF) & ~0x3FFF
    mach_hdr = struct.pack("<IIIIIIII", MH_MAGIC_64, 0x0100000C, 2, 2, 1, 72 + 80, 0, 0)
    seg = struct.pack(
        "<II16sQQQQIIII",
        LC_SEGMENT_64, 72 + 80, b"__TEXT_EXEC", vmaddr, vmsize, hdr_sz, len(code), 5, 5, 1, 0,
    )
    sect = struct.pack(
        "<16s16sQQIIIIIIII",
        b"__text", b"__TEXT_EXEC", vmaddr, len(code), hdr_sz, 2, 0, 0, 0x80000400, 0, 0, 0,
    )
    return mach_hdr + seg + sect + code


def disassemble_section(buf: bytes, sec: Optional[SectionInfo], tool: Optional[str] = None) -> List[Tuple[int, str]]:
    """Disassemble a Mach-O executable section (including fileset kexts) as [(va, raw_instr), ...]."""
    if sec is None or sec.size == 0 or sec.is_zerofill:
        return []
    code = buf[sec.fileoff: sec.fileoff + sec.size]
    disasm = tool or find_disassembler()
    wrapped = _wrap_section_macho(code, sec.addr)

    with tempfile.NamedTemporaryFile(suffix=".macho", delete=False) as tf:
        tf.write(wrapped)
        tmp_path = tf.name

    try:
        proc = subprocess.run([disasm, "-d", tmp_path], capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError(f"{disasm} failed ({proc.returncode}): {proc.stderr.strip()[:300]}")
    finally:
        try:
            os.unlink(tmp_path)
        except OSError:
            pass

    instrs: List[Tuple[int, str]] = []
    lo, hi = sec.addr, sec.addr + sec.size
    for line in proc.stdout.splitlines():
        m = ADDR_LINE_RE.match(line)
        if not m:
            continue
        va = int(m.group(1), 16)
        if not (lo <= va < hi):
            continue
        tokens = m.group(2).split()
        if not tokens:
            continue
        raw = " ".join(tokens[1:]) if HEXWORD_RE.match(tokens[0]) and len(tokens) > 1 else " ".join(tokens)
        cm = COMMENT_RE.search(raw)
        if cm:
            raw = raw[: cm.start()].rstrip()
        raw = SYM_TAIL_RE.sub("", raw).strip()
        raw = re.sub(r"\s+", " ", raw)
        instrs.append((va, raw))
    return instrs


@dataclass
class FunctionRecord:
    start_va: int
    instrs: List[Tuple[int, str]]
    string_refs: Tuple[str, ...] = ()
    norm_lines: Tuple[str, ...] = ()
    sig_lines: Tuple[str, ...] = ()

    @property
    def end_va(self) -> int:
        return self.instrs[-1][0] + 4 if self.instrs else self.start_va

    @property
    def count(self) -> int:
        return len(self.instrs)


def _parse_imm(s: str) -> int:
    return int(s, 16) if s.startswith("0x") or s.startswith("-0x") else int(s, 10)


def _resolve_fn_refs_and_norms(
    fn_instrs: List[Tuple[int, str]],
    cstring_map: Dict[int, str],
    base_va: int,
) -> Tuple[Tuple[str, ...], Tuple[str, ...], Tuple[str, ...]]:
    """Resolve ADRP+ADD/ADR cstring references and compute normalized/signature lines."""
    pages: Dict[str, int] = {}
    refs: List[str] = []
    seen_refs = set()
    norms: List[str] = []
    sigs: List[str] = []

    for va, raw in fn_instrs:
        norm = raw
        sig = IMM_RE.sub("#IMM", raw)

        m_adrp = ADRP_RE.match(raw)
        if m_adrp:
            reg, target_s = m_adrp.group(1), m_adrp.group(2)
            pages[reg] = int(target_s, 16)
            norm = f"adrp {reg}, #PAGE"
            sig = f"adrp {reg}, #IMM"
        else:
            m_adr = ADR_RE.match(raw)
            if m_adr:
                reg, target_s = m_adr.group(1), m_adr.group(2)
                target = int(target_s, 16)
                if target in cstring_map:
                    s = cstring_map[target]
                    if s not in seen_refs:
                        seen_refs.add(s)
                        refs.append(s)
                    norm = f"adr {reg}, <STR:{s!r}>"
            else:
                m_add = ADD_IMM_RE.match(raw)
                m_mem = PAGE_MEM_RE.match(raw)
                if m_add:
                    dst, src, imm_s = m_add.group(1), m_add.group(2), m_add.group(3)
                    if src in pages:
                        target = pages[src] + _parse_imm(imm_s)
                        if target in cstring_map:
                            s = cstring_map[target]
                            if s not in seen_refs:
                                seen_refs.add(s)
                                refs.append(s)
                            norm = f"add {dst}, {src}, <STR:{s!r}>"
                        else:
                            norm = f"add {dst}, {src}, #PAGE_OFF"
                    if dst in pages:
                        pages.pop(dst, None)
                elif m_mem and m_mem.group(3) in pages:
                    op, dst, base = m_mem.group(1), m_mem.group(2), m_mem.group(3)
                    norm = f"{op} {dst}, [{base}, #PAGE_OFF]"
                    if dst.startswith("x") and dst in pages:
                        pages.pop(dst, None)
                else:
                    # Invalidate tracked page if overwritten by another instruction
                    parts = raw.split(None, 1)
                    if len(parts) == 2:
                        first_op = parts[1].split(",", 1)[0].strip()
                        if first_op in pages and not raw.startswith(("str", "stp", "cbz", "cbnz", "tbz", "tbnz", "cmp")):
                            pages.pop(first_op, None)

        # Normalize direct branch/call targets relative to function or section
        if norm == raw:
            m_bl = BL_RE.match(raw)
            if m_bl:
                tgt = int(m_bl.group(1), 16)
                op = raw.split()[0]
                if op == "b":
                    if fn_instrs[0][0] <= tgt <= fn_instrs[-1][0]:
                        norm = f"b #LOCAL({tgt - va:+d})"
                    else:
                        norm = "b #EXT"
                else:
                    norm = "bl #CALL"
            elif raw.startswith("b."):
                parts = raw.split()
                if len(parts) == 2 and parts[1].startswith("0x"):
                    tgt = int(parts[1], 16)
                    norm = f"{parts[0]} #LOCAL({tgt - va:+d})"
            elif raw.startswith(("cbz ", "cbnz ", "tbz ", "tbnz ")):
                norm = BRANCH_TAIL_RE.sub(
                    lambda m: f"#LOCAL({int(m.group(0), 16) - va:+d})",
                    raw,
                )

        norms.append(norm)
        sigs.append(sig)

    return tuple(refs), tuple(norms), tuple(sigs)


def recover_functions(
    instrs: List[Tuple[int, str]],
    lo: int,
    hi: int,
    cstring_map: Dict[int, str],
) -> List[FunctionRecord]:
    """Split stripped ARM64e instruction stream into functions using BTI/PAC + BL targets."""
    if not instrs:
        return []

    bl_targets = set()
    for _va, raw in instrs:
        if raw.startswith("bl "):
            m = BL_RE.match(raw)
            if m:
                tgt = int(m.group(1), 16)
                if lo <= tgt < hi:
                    bl_targets.add(tgt)

    chunks: List[List[Tuple[int, str]]] = []
    cur: List[Tuple[int, str]] = []
    for va, raw in instrs:
        is_entry = (
            raw.startswith(("bti c", "bti jc", "pacibsp", "paciasp"))
            or va in bl_targets
        )
        if is_entry and cur:
            # Avoid splitting consecutive pacibsp right after bti c
            prev_raw = cur[-1][1]
            if not (len(cur) == 1 and prev_raw.startswith(("bti c", "bti jc")) and raw.startswith(("pacibsp", "paciasp"))):
                chunks.append(cur)
                cur = []
        cur.append((va, raw))
    if cur:
        chunks.append(cur)

    records: List[FunctionRecord] = []
    for fn_instrs in chunks:
        refs, norms, sigs = _resolve_fn_refs_and_norms(fn_instrs, cstring_map, lo)
        records.append(
            FunctionRecord(
                start_va=fn_instrs[0][0],
                instrs=fn_instrs,
                string_refs=refs,
                norm_lines=norms,
                sig_lines=sigs,
            )
        )
    return records


@dataclass
class ChangedFunction:
    old_va: int
    new_va: int
    old_count: int
    new_count: int
    old_refs: Tuple[str, ...]
    new_refs: Tuple[str, ...]
    diff_hunk: List[str]
    changed_instrs: int


@dataclass
class FunctionDiffResult:
    old_count: int
    new_count: int
    identical: int
    changed: List[ChangedFunction]
    added: List[FunctionRecord]
    removed: List[FunctionRecord]
    unpaired_blocks: int = 0


def _build_hunk(old_fn: FunctionRecord, new_fn: FunctionRecord, max_lines: int = 40) -> Tuple[List[str], int]:
    sm = difflib.SequenceMatcher(None, old_fn.norm_lines, new_fn.norm_lines, autojunk=False)
    ops = [op for op in sm.get_opcodes() if op[0] != "equal"]
    if not ops:
        return [], 0
    lines: List[str] = []
    changed_cnt = 0
    for _tag, i1, i2, j1, j2 in ops:
        changed_cnt += max(i2 - i1, j2 - j1)
        for k in range(max(0, i1 - 1), i1):
            va, raw = old_fn.instrs[k]
            lines.append(f"  {va:#016x}: {raw}")
        for k in range(i1, i2):
            va, raw = old_fn.instrs[k]
            lines.append(f"- {va:#016x}: {raw}")
        for k in range(j1, j2):
            va, raw = new_fn.instrs[k]
            lines.append(f"+ {va:#016x}: {raw}")
        if len(lines) >= max_lines:
            lines.append(f"  ... ({changed_cnt} changed ops total, truncated)")
            break
    return lines, changed_cnt


def diff_functions(old_fns: Sequence[FunctionRecord], new_fns: Sequence[FunctionRecord]) -> FunctionDiffResult:
    """Align and diff recovered functions using slide-blinded signatures + semantic norms."""
    old_sigs = [fn.sig_lines for fn in old_fns]
    new_sigs = [fn.sig_lines for fn in new_fns]
    sm = difflib.SequenceMatcher(None, old_sigs, new_sigs, autojunk=False)

    identical = 0
    changed: List[ChangedFunction] = []
    added: List[FunctionRecord] = []
    removed: List[FunctionRecord] = []
    unpaired = 0

    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            for k in range(i2 - i1):
                ofn = old_fns[i1 + k]
                nfn = new_fns[j1 + k]
                if ofn.norm_lines == nfn.norm_lines:
                    identical += 1
                else:
                    hunk, cnt = _build_hunk(ofn, nfn)
                    if hunk:
                        changed.append(
                            ChangedFunction(
                                ofn.start_va, nfn.start_va,
                                ofn.count, nfn.count,
                                ofn.string_refs, nfn.string_refs,
                                hunk, cnt,
                            )
                        )
                    else:
                        identical += 1
        elif tag == "replace":
            pair_n = min(i2 - i1, j2 - j1)
            for k in range(pair_n):
                ofn = old_fns[i1 + k]
                nfn = new_fns[j1 + k]
                if ofn.norm_lines == nfn.norm_lines:
                    identical += 1
                else:
                    hunk, cnt = _build_hunk(ofn, nfn)
                    if hunk:
                        changed.append(
                            ChangedFunction(
                                ofn.start_va, nfn.start_va,
                                ofn.count, nfn.count,
                                ofn.string_refs, nfn.string_refs,
                                hunk, cnt,
                            )
                        )
                    else:
                        identical += 1
            if i2 - i1 > pair_n:
                removed.extend(old_fns[i1 + pair_n: i2])
                unpaired += 1
            elif j2 - j1 > pair_n:
                added.extend(new_fns[j1 + pair_n: j2])
                unpaired += 1
        elif tag == "insert":
            added.extend(new_fns[j1:j2])
        elif tag == "delete":
            removed.extend(old_fns[i1:i2])

    return FunctionDiffResult(
        old_count=len(old_fns),
        new_count=len(new_fns),
        identical=identical,
        changed=changed,
        added=added,
        removed=removed,
        unpaired_blocks=unpaired,
    )
