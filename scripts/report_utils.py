#!/usr/bin/env python3
"""
[INPUT]: depends on macho_utils types (MachOInfo, FunctionDiffResult, FunctionRecord, ChangedFunction)
[OUTPUT]: exports shared segment-diff builders, categorized string diff helpers, and Markdown formatters
[POS]: shared presentation/summarization layer for sptm_analyzer.py and dart_analyzer.py
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

from typing import Callable, Dict, Iterable, List, Sequence, Tuple

from macho_utils import (
    ChangedFunction,
    FunctionDiffResult,
    FunctionRecord,
    MachOInfo,
    filter_semantic_strings,
)


def section_size_map(info: MachOInfo) -> Dict[str, int]:
    """Return {seg.sec: size} for all sections in `info`."""
    out: Dict[str, int] = {}
    for seg in info.segments:
        for sec in seg.sections:
            out[f"{seg.segname}.{sec.sectname}"] = sec.size
    return out


def compute_section_deltas(old_info: MachOInfo, new_info: MachOInfo) -> List[Dict[str, object]]:
    """Compare section sizes across two Mach-O images."""
    old_map = section_size_map(old_info)
    new_map = section_size_map(new_info)
    keys = list(dict.fromkeys(list(old_map.keys()) + list(new_map.keys())))
    rows: List[Dict[str, object]] = []
    for k in keys:
        o = old_map.get(k, 0)
        n = new_map.get(k, 0)
        rows.append({"section": k, "old_size": o, "new_size": n, "delta": n - o})
    return rows


def render_section_table(deltas: Sequence[Dict[str, object]], only_changed: bool = False) -> List[str]:
    """Render Markdown table of section sizes and deltas."""
    rows = [r for r in deltas if not only_changed or r["delta"] != 0]
    if not rows:
        return ["_No section size changes._"]
    lines = [
        "| Section | Old Size | New Size | Delta |",
        "| :--- | ---: | ---: | ---: |",
    ]
    for r in rows:
        d = int(r["delta"])
        sign = "+" if d > 0 else ""
        lines.append(
            f"| `{r['section']}` | `{int(r['old_size']):#x}` ({r['old_size']}) "
            f"| `{int(r['new_size']):#x}` ({r['new_size']}) | `{sign}{d}` |"
        )
    return lines


def diff_categorized_strings(
    old_strs: Iterable[str],
    new_strs: Iterable[str],
    classifier: Callable[[str], str],
) -> Dict[str, object]:
    """Diff semantic strings and group additions/removals by category."""
    old_clean, old_ign = filter_semantic_strings(old_strs)
    new_clean, new_ign = filter_semantic_strings(new_strs)
    old_set = set(old_clean)
    new_set = set(new_clean)
    added = sorted(new_set - old_set)
    removed = sorted(old_set - new_set)

    by_cat: Dict[str, Dict[str, List[str]]] = {}
    for s in added:
        cat = classifier(s)
        by_cat.setdefault(cat, {"added": [], "removed": []})["added"].append(s)
    for s in removed:
        cat = classifier(s)
        by_cat.setdefault(cat, {"added": [], "removed": []})["removed"].append(s)

    return {
        "old_count": len(old_clean),
        "new_count": len(new_clean),
        "added_count": len(added),
        "removed_count": len(removed),
        "ignored_timestamps": {"old": old_ign, "new": new_ign},
        "added": added,
        "removed": removed,
        "by_category": by_cat,
    }


def render_string_diff_md(str_diff: Dict[str, object], category_order: Sequence[str], max_per_cat: int = 80) -> List[str]:
    """Render categorized string additions and removals in Markdown."""
    by_cat: Dict[str, Dict[str, List[str]]] = str_diff["by_category"]  # type: ignore[assignment]
    if not by_cat:
        return ["_No semantic string changes._"]

    ordered = [c for c in category_order if c in by_cat]
    for c in sorted(by_cat):
        if c not in ordered:
            ordered.append(c)

    lines: List[str] = []
    for cat in ordered:
        added = by_cat[cat]["added"]
        removed = by_cat[cat]["removed"]
        lines.append(f"#### {cat} (+{len(added)} / -{len(removed)})")
        lines.append("")
        lines.append("```diff")
        for s in added[:max_per_cat]:
            lines.append(f"+ {s}")
        if len(added) > max_per_cat:
            lines.append(f"+ ... ({len(added) - max_per_cat} more added)")
        for s in removed[:max_per_cat]:
            lines.append(f"- {s}")
        if len(removed) > max_per_cat:
            lines.append(f"- ... ({len(removed) - max_per_cat} more removed)")
        lines.append("```")
        lines.append("")
    return lines


def _fmt_refs(refs: Tuple[str, ...], limit: int = 4) -> str:
    if not refs:
        return "—"
    shown = []
    for r in refs[:limit]:
        clean = r.replace("\n", "\\n").replace("\r", "\\r").replace("|", "\\|")
        shown.append(f"`{clean[:64]}{'…' if len(clean) > 64 else ''}`")
    if len(refs) > limit:
        shown.append(f"+{len(refs) - limit} more")
    return ", ".join(shown)


def render_function_diff_md(
    title: str,
    fdiff: FunctionDiffResult,
    max_hunks: int = 40,
) -> List[str]:
    """Render high-level function diff summary and collapsible disassembly hunks."""
    lines: List[str] = [
        f"### {title}",
        "",
        f"- **Functions**: `{fdiff.old_count}` → `{fdiff.new_count}` "
        f"(`identical={fdiff.identical}`, `changed={len(fdiff.changed)}`, "
        f"`added={len(fdiff.added)}`, `removed={len(fdiff.removed)}`)",
        "",
    ]
    if not fdiff.changed and not fdiff.added and not fdiff.removed:
        lines.append("_No functional code changes detected after slide normalization._")
        lines.append("")
        return lines

    if fdiff.changed:
        lines.extend([
            "#### Changed Functions",
            "",
            "| Old VA | New VA | Instrs (Old → New) | Changed Ops | Referenced Strings |",
            "| :--- | :--- | :---: | ---: | :--- |",
        ])
        ranked = sorted(fdiff.changed, key=lambda c: (-c.changed_instrs, c.old_va))
        for c in ranked[:60]:
            merged_refs = tuple(dict.fromkeys(c.new_refs + c.old_refs))
            lines.append(
                f"| `{c.old_va:#x}` | `{c.new_va:#x}` | `{c.old_count} → {c.new_count}` "
                f"| `{c.changed_instrs}` | {_fmt_refs(merged_refs)} |"
            )
        if len(ranked) > 60:
            lines.append(f"| … | … | … | … | _{len(ranked) - 60} additional changed functions omitted_ |")
        lines.append("")

        lines.append("<details>")
        lines.append(f"<summary><i>View normalized instruction diffs (top {min(len(ranked), max_hunks)} of {len(ranked)})</i></summary>")
        lines.append("")
        for c in ranked[:max_hunks]:
            merged_refs = tuple(dict.fromkeys(c.new_refs + c.old_refs))
            ref_note = f" — refs: {', '.join(repr(r[:60]) for r in merged_refs[:3])}" if merged_refs else ""
            lines.append(f"##### `{c.old_va:#x}` → `{c.new_va:#x}` ({c.old_count} → {c.new_count} instrs{ref_note})")
            lines.append("```diff")
            lines.extend(c.diff_hunk)
            lines.append("```")
        lines.append("</details>")
        lines.append("")

    if fdiff.added:
        lines.append(f"#### Added Functions ({len(fdiff.added)})")
        lines.append("")
        lines.append("| New VA | Instrs | Referenced Strings |")
        lines.append("| :--- | ---: | :--- |")
        for fn in fdiff.added[:40]:
            lines.append(f"| `{fn.start_va:#x}` | `{fn.count}` | {_fmt_refs(fn.string_refs)} |")
        if len(fdiff.added) > 40:
            lines.append(f"| … | … | _{len(fdiff.added) - 40} more added functions_ |")
        lines.append("")

    if fdiff.removed:
        lines.append(f"#### Removed Functions ({len(fdiff.removed)})")
        lines.append("")
        lines.append("| Old VA | Instrs | Referenced Strings |")
        lines.append("| :--- | ---: | :--- |")
        for fn in fdiff.removed[:40]:
            lines.append(f"| `{fn.start_va:#x}` | `{fn.count}` | {_fmt_refs(fn.string_refs)} |")
        if len(fdiff.removed) > 40:
            lines.append(f"| … | … | _{len(fdiff.removed) - 40} more removed functions_ |")
        lines.append("")

    return lines


def function_diff_to_json(fdiff: FunctionDiffResult) -> Dict[str, object]:
    """Serialize FunctionDiffResult into compact machine-readable summary."""
    return {
        "old_count": fdiff.old_count,
        "new_count": fdiff.new_count,
        "identical": fdiff.identical,
        "changed_count": len(fdiff.changed),
        "added_count": len(fdiff.added),
        "removed_count": len(fdiff.removed),
        "unpaired_blocks": fdiff.unpaired_blocks,
        "changed": [
            {
                "old_va": hex(c.old_va),
                "new_va": hex(c.new_va),
                "old_instrs": c.old_count,
                "new_instrs": c.new_count,
                "changed_ops": c.changed_instrs,
                "old_refs": list(c.old_refs),
                "new_refs": list(c.new_refs),
            }
            for c in sorted(fdiff.changed, key=lambda x: (-x.changed_instrs, x.old_va))
        ],
        "added": [
            {"va": hex(fn.start_va), "instrs": fn.count, "refs": list(fn.string_refs)}
            for fn in fdiff.added
        ],
        "removed": [
            {"va": hex(fn.start_va), "instrs": fn.count, "refs": list(fn.string_refs)}
            for fn in fdiff.removed
        ],
    }
