#!/usr/bin/env python3
"""
[INPUT]: depends on macho_utils and report_utils; reads two decompressed SPTM Mach-O binaries
[OUTPUT]: exports analyze_sptm_diff() returning structured JSON summary + SPTM.md Markdown report
[POS]: high-level SPTM analyzer (violations, DART/IOMMU boundary strings, segments, BTI/BL function diff)
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import os
from typing import Dict, List, Optional, Tuple

from macho_utils import (
    FunctionDiffResult,
    MachOInfo,
    diff_functions,
    disassemble_section,
    extract_cstrings,
    parse_macho,
    recover_functions,
)
from report_utils import (
    compute_section_deltas,
    diff_categorized_strings,
    function_diff_to_json,
    render_function_diff_md,
    render_section_table,
    render_string_diff_md,
)

SPTM_CATEGORIES = [
    "Violations",
    "DART / IOMMU / UAT / SART",
    "Panics & Exceptions",
    "Dispatch / Retype / Locking",
    "Other",
]


def classify_sptm_string(s: str) -> str:
    """Categorize an SPTM cstring by security/subsystem role."""
    up = s.upper()
    if "VIOLATION_" in up or up.startswith("VIOLATION"):
        return "Violations"
    if any(k in up for k in ("DART", "IOMMU", "SART", "UAT", "GMMU", "TLBI", "DMA")):
        return "DART / IOMMU / UAT / SART"
    if any(k in up for k in ("PANIC", "ABORT", "EXCEPTION", "FATAL", "ASSERT", "TRAP")):
        return "Panics & Exceptions"
    if any(k in up for k in ("RETYPE", "DISPATCH", "LOCK", "DEKKER", "TXM", "SPTM_", "TIGHTBEAM", "DOMAIN", "TABLE", "FTE", "PAP")):
        return "Dispatch / Retype / Locking"
    return "Other"


def _read_binname(buf: bytes, info: MachOInfo) -> str:
    sec = info.find_section("__TEXT", "__binname")
    if sec is None or sec.size == 0 or sec.is_zerofill:
        return "unknown"
    raw = buf[sec.fileoff: sec.fileoff + sec.size].split(b"\x00", 1)[0]
    return raw.decode("utf-8", "replace") or "unknown"


def _diff_exec_section(
    old_buf: bytes,
    new_buf: bytes,
    old_info: MachOInfo,
    new_info: MachOInfo,
    old_cstrings: Dict[int, str],
    new_cstrings: Dict[int, str],
    segname: str,
    sectname: str,
) -> Optional[FunctionDiffResult]:
    osec = old_info.find_section(segname, sectname)
    nsec = new_info.find_section(segname, sectname)
    if osec is None or nsec is None:
        return None
    old_instrs = disassemble_section(old_buf, osec)
    new_instrs = disassemble_section(new_buf, nsec)
    old_fns = recover_functions(old_instrs, osec.addr, osec.addr + osec.size, old_cstrings)
    new_fns = recover_functions(new_instrs, nsec.addr, nsec.addr + nsec.size, new_cstrings)
    return diff_functions(old_fns, new_fns)


def analyze_sptm_diff(
    old_path: Optional[str],
    new_path: Optional[str],
    old_label: str,
    new_label: str,
) -> Tuple[Dict[str, object], str]:
    """Compare two SPTM Mach-O files and return (summary_dict, markdown_text)."""
    if not old_path or not new_path or not os.path.exists(old_path) or not os.path.exists(new_path):
        summary = {
            "status": "unavailable",
            "reason": "SPTM binary missing for one or both builds",
            "old_path": old_path,
            "new_path": new_path,
        }
        md = (
            f"# SPTM Diff: {old_label} → {new_label}\n\n"
            "> ⚠️ SPTM binary was not available for one or both builds.\n"
        )
        return summary, md

    old_buf = open(old_path, "rb").read()
    new_buf = open(new_path, "rb").read()
    old_info = parse_macho(old_buf)
    new_info = parse_macho(new_buf)

    old_binname = _read_binname(old_buf, old_info)
    new_binname = _read_binname(new_buf, new_info)
    old_cstrings = extract_cstrings(old_buf, old_info.find_section("__TEXT", "__cstring"))
    new_cstrings = extract_cstrings(new_buf, new_info.find_section("__TEXT", "__cstring"))

    sec_deltas = compute_section_deltas(old_info, new_info)
    str_diff = diff_categorized_strings(old_cstrings.values(), new_cstrings.values(), classify_sptm_string)

    text_diff = _diff_exec_section(
        old_buf, new_buf, old_info, new_info, old_cstrings, new_cstrings, "__TEXT_EXEC", "__text"
    )
    exc_diff = _diff_exec_section(
        old_buf, new_buf, old_info, new_info, old_cstrings, new_cstrings, "__TEXT_EXEC", "__exc"
    )

    text_changed = (
        len(text_diff.changed) + len(text_diff.added) + len(text_diff.removed)
        if text_diff else 0
    )
    exc_changed = (
        len(exc_diff.changed) + len(exc_diff.added) + len(exc_diff.removed)
        if exc_diff else 0
    )
    has_changes = bool(
        text_changed
        or exc_changed
        or str_diff["added_count"]
        or str_diff["removed_count"]
        or any(r["delta"] != 0 for r in sec_deltas)
    )

    summary: Dict[str, object] = {
        "status": "changed" if has_changes else "unchanged",
        "old": {"binname": old_binname, "uuid": old_info.uuid, "size_bytes": len(old_buf)},
        "new": {"binname": new_binname, "uuid": new_info.uuid, "size_bytes": len(new_buf)},
        "sections": sec_deltas,
        "strings": str_diff,
        "text_functions": function_diff_to_json(text_diff) if text_diff else None,
        "exc_functions": function_diff_to_json(exc_diff) if exc_diff else None,
    }

    lines: List[str] = [
        f"# SPTM High-Level Diff: {old_label} → {new_label}",
        "",
        "| Property | Old | New |",
        "| :--- | :--- | :--- |",
        f"| **Binary Name** | `{old_binname}` | `{new_binname}` |",
        f"| **UUID** | `{old_info.uuid or '—'}` | `{new_info.uuid or '—'}` |",
        f"| **File Size** | `{len(old_buf):,}` B | `{len(new_buf):,}` B |",
        f"| **Semantic Strings** | `{str_diff['old_count']}` | `{str_diff['new_count']}` (+{str_diff['added_count']} / -{str_diff['removed_count']}) |",
        "",
        "## Segment & Section Deltas",
        "",
        *render_section_table(sec_deltas, only_changed=False),
        "",
        "## Categorized String & Security-Boundary Deltas",
        "",
        *render_string_diff_md(str_diff, SPTM_CATEGORIES),
    ]

    if text_diff is not None:
        lines.extend(render_function_diff_md("__TEXT_EXEC.__text Function Diff", text_diff))
    if exc_diff is not None and (exc_diff.changed or exc_diff.added or exc_diff.removed):
        lines.extend(render_function_diff_md("__TEXT_EXEC.__exc Exception Vector Diff", exc_diff))

    return summary, "\n".join(lines).rstrip() + "\n"
