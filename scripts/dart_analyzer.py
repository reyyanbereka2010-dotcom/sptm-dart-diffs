#!/usr/bin/env python3
"""
[INPUT]: depends on macho_utils and report_utils; reads two decompressed kernelcache Mach-O filesets
[OUTPUT]: exports analyze_dart_diff() returning structured JSON summary + DART.md Markdown report
[POS]: high-level DART kernelcache analyzer across AppleT8110DART, IODARTFamily, and all *DART* fileset kexts
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import os
from typing import Dict, List, Optional, Sequence, Tuple

from macho_utils import (
    MachOInfo,
    diff_functions,
    disassemble_section,
    extract_cstrings,
    parse_fileset_entries,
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

DART_CATEGORIES = [
    "Assertions & Requirements",
    "DART / IOMMU / SPTM / Mapping",
    "Errors & Panics",
    "Properties & Selectors",
    "Other",
]


def classify_dart_string(s: str) -> str:
    """Categorize a DART kext cstring by role."""
    low = s.lower()
    if "require failed" in low or "nullptr" in low or ".cpp" in low or "assert" in low:
        return "Assertions & Requirements"
    if any(k in low for k in ("dart", "sptm", "iommu", "mapper", "sid", "ttbr", "tlb", "map", "unmap", "retype")):
        return "DART / IOMMU / SPTM / Mapping"
    if any(k in low for k in ("panic", "error", "fail", "invalid", "mismatch", "exceeded", "incompatible", "violation")):
        return "Errors & Panics"
    if "-" in s and " " not in s and len(s) < 64:
        return "Properties & Selectors"
    return "Other"


def _find_dart_kexts(
    buf: bytes,
    patterns: Sequence[str],
) -> Dict[str, Tuple[int, int]]:
    """Return {kext_bundle_id: (fileoff, vmaddr)} matching any pattern."""
    pats = [p.lower() for p in patterns]
    out: Dict[str, Tuple[int, int]] = {}
    for fo, vm, name in parse_fileset_entries(buf):
        nl = name.lower()
        if any(p in nl for p in pats):
            out[name] = (fo, vm)
    return out


def _analyze_kext_pair(
    name: str,
    old_buf: bytes,
    new_buf: bytes,
    old_entry: Tuple[int, int],
    new_entry: Tuple[int, int],
) -> Tuple[Dict[str, object], List[str]]:
    old_fo, old_vm = old_entry
    new_fo, new_vm = new_entry
    old_info: MachOInfo = parse_macho(old_buf, base_off=old_fo)
    new_info: MachOInfo = parse_macho(new_buf, base_off=new_fo)

    old_cstrings = extract_cstrings(old_buf, old_info.find_section("__TEXT", "__cstring"))
    new_cstrings = extract_cstrings(new_buf, new_info.find_section("__TEXT", "__cstring"))

    sec_deltas = compute_section_deltas(old_info, new_info)
    str_diff = diff_categorized_strings(old_cstrings.values(), new_cstrings.values(), classify_dart_string)

    osec = old_info.find_section("__TEXT_EXEC", "__text") or old_info.find_section("__TEXT", "__text")
    nsec = new_info.find_section("__TEXT_EXEC", "__text") or new_info.find_section("__TEXT", "__text")

    fdiff = None
    if osec is not None and nsec is not None:
        old_instrs = disassemble_section(old_buf, osec)
        new_instrs = disassemble_section(new_buf, nsec)
        old_fns = recover_functions(old_instrs, osec.addr, osec.addr + osec.size, old_cstrings)
        new_fns = recover_functions(new_instrs, nsec.addr, nsec.addr + nsec.size, new_cstrings)
        fdiff = diff_functions(old_fns, new_fns)

    fn_deltas = (
        len(fdiff.changed) + len(fdiff.added) + len(fdiff.removed)
        if fdiff else 0
    )
    has_changes = bool(
        fn_deltas
        or str_diff["added_count"]
        or str_diff["removed_count"]
        or any(r["delta"] != 0 for r in sec_deltas)
    )

    k_summary: Dict[str, object] = {
        "kext": name,
        "status": "changed" if has_changes else "unchanged",
        "old_vmaddr": hex(old_vm),
        "new_vmaddr": hex(new_vm),
        "sections": sec_deltas,
        "strings": str_diff,
        "functions": function_diff_to_json(fdiff) if fdiff else None,
    }

    badge = "🔄 CHANGED" if has_changes else "✅ UNCHANGED"
    md: List[str] = [
        f"## `{name}` — {badge}",
        "",
        f"- **Fileset VM**: `{old_vm:#x}` → `{new_vm:#x}`",
        f"- **Semantic Strings**: `{str_diff['old_count']}` → `{str_diff['new_count']}` "
        f"(+{str_diff['added_count']} / -{str_diff['removed_count']})",
        "",
    ]

    if has_changes:
        md.extend([
            "### Section Deltas",
            "",
            *render_section_table(sec_deltas, only_changed=False),
            "",
            "### String Deltas",
            "",
            *render_string_diff_md(str_diff, DART_CATEGORIES),
        ])
        if fdiff is not None:
            md.extend(render_function_diff_md("Function Diff", fdiff))
    else:
        md.append("_Identical across strings, sections, and slide-normalized functions._")
        md.append("")

    return k_summary, md


def analyze_dart_diff(
    old_kc_path: Optional[str],
    new_kc_path: Optional[str],
    old_label: str,
    new_label: str,
    patterns: Sequence[str] = ("DART",),
) -> Tuple[Dict[str, object], str]:
    """Compare all *DART* kexts between two decompressed kernelcaches."""
    if not old_kc_path or not new_kc_path or not os.path.exists(old_kc_path) or not os.path.exists(new_kc_path):
        summary = {
            "status": "unavailable",
            "reason": "Kernelcache missing for one or both builds",
            "old_path": old_kc_path,
            "new_path": new_kc_path,
            "kexts": {},
        }
        md = (
            f"# DART High-Level Diff: {old_label} → {new_label}\n\n"
            "> ⚠️ Decompressed kernelcache was not available for one or both builds.\n"
        )
        return summary, md

    old_buf = open(old_kc_path, "rb").read()
    new_buf = open(new_kc_path, "rb").read()

    old_kexts = _find_dart_kexts(old_buf, patterns)
    new_kexts = _find_dart_kexts(new_buf, patterns)

    all_names = sorted(set(old_kexts) | set(new_kexts))
    added_kexts = sorted(set(new_kexts) - set(old_kexts))
    removed_kexts = sorted(set(old_kexts) - set(new_kexts))
    common_kexts = sorted(set(old_kexts) & set(new_kexts))

    kext_summaries: Dict[str, object] = {}
    kext_sections_md: List[str] = []

    for nm in common_kexts:
        ksum, kmd = _analyze_kext_pair(
            nm, old_buf, new_buf, old_kexts[nm], new_kexts[nm]
        )
        kext_summaries[nm] = ksum
        kext_sections_md.extend(kmd)

    any_changed = bool(
        added_kexts
        or removed_kexts
        or any(v.get("status") == "changed" for v in kext_summaries.values())
    )

    summary: Dict[str, object] = {
        "status": "changed" if any_changed else "unchanged",
        "discovered_kexts": all_names,
        "added_kexts": added_kexts,
        "removed_kexts": removed_kexts,
        "kexts": kext_summaries,
    }

    lines: List[str] = [
        f"# DART High-Level Diff: {old_label} → {new_label}",
        "",
        "## Kext Overview",
        "",
        "| Kext | Status | Functions (Old → New) | Changed / Added / Removed | Strings (+/-) |",
        "| :--- | :--- | :---: | :---: | :---: |",
    ]
    for nm in common_kexts:
        ks = kext_summaries[nm]
        fn = ks["functions"] or {}
        st = ks["strings"]
        fn_str = f"`{fn.get('old_count', 0)} → {fn.get('new_count', 0)}`"
        delta_str = f"`{fn.get('changed_count', 0)} / +{fn.get('added_count', 0)} / -{fn.get('removed_count', 0)}`"
        str_str = f"`+{st['added_count']} / -{st['removed_count']}`"
        lines.append(f"| `{nm}` | `{ks['status']}` | {fn_str} | {delta_str} | {str_str} |")
    for nm in added_kexts:
        lines.append(f"| `{nm}` | `added` | — | — | — |")
    for nm in removed_kexts:
        lines.append(f"| `{nm}` | `removed` | — | — | — |")
    lines.append("")
    lines.extend(kext_sections_md)

    return summary, "\n".join(lines).rstrip() + "\n"
