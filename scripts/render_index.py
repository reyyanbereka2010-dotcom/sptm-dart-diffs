#!/usr/bin/env python3
"""
[INPUT]: depends on json, os, subprocess, pathlib from Python stdlib
[OUTPUT]: exports write_diff_bundle() and render_root_readme()
[POS]: manages diffs/, manifests/, and the root README.md index matching ipsw-diffs layout
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import json
import os
import subprocess
from pathlib import Path
from typing import Dict, List, Optional


def _git_tree_hash(repo_root: Path, rel_path: str) -> Optional[str]:
    """Return Git tree object hash for `rel_path` if staged/committed, else None."""
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_root), "rev-parse", f"HEAD:{rel_path}"],
            capture_output=True, text=True,
        )
        if proc.returncode == 0:
            return proc.stdout.strip()
    except OSError:
        pass
    return None


def _fmt_sptm_badge(sptm: Dict[str, object]) -> str:
    st = sptm.get("status")
    if st == "unavailable":
        return "n/a"
    if st == "unchanged":
        return "unchanged"
    tf = sptm.get("text_functions") or {}
    ef = sptm.get("exc_functions") or {}
    sdiff = sptm.get("strings") or {}
    fn_delta = (
        tf.get("changed_count", 0) + tf.get("added_count", 0) + tf.get("removed_count", 0)
        + ef.get("changed_count", 0) + ef.get("added_count", 0) + ef.get("removed_count", 0)
    )
    str_delta = f"+{sdiff.get('added_count', 0)}/-{sdiff.get('removed_count', 0)}"
    return f"{fn_delta} fnΔ, {str_delta} str"


def _fmt_dart_badge(dart: Dict[str, object]) -> str:
    st = dart.get("status")
    if st == "unavailable":
        return "n/a"
    if st == "unchanged":
        return "unchanged"
    kexts = dart.get("kexts") or {}
    changed_kexts = sum(1 for v in kexts.values() if isinstance(v, dict) and v.get("status") == "changed")
    fn_delta = 0
    for v in kexts.values():
        if isinstance(v, dict) and isinstance(v.get("functions"), dict):
            fn = v["functions"]
            fn_delta += fn.get("changed_count", 0) + fn.get("added_count", 0) + fn.get("removed_count", 0)
    return f"{changed_kexts} kextΔ, {fn_delta} fnΔ"


def _build_highlights(sptm_sum: Dict[str, object], dart_sum: Dict[str, object]) -> List[str]:
    bullets: List[str] = []

    if sptm_sum.get("status") == "changed":
        by_cat = (sptm_sum.get("strings") or {}).get("by_category") or {}
        for cat in ("Violations", "DART / IOMMU / UAT / SART", "Panics & Exceptions"):
            entry = by_cat.get(cat)
            if not entry:
                continue
            added = entry.get("added") or []
            removed = entry.get("removed") or []
            if added:
                bullets.append(f"**SPTM {cat} added ({len(added)}):** " + ", ".join(f"`{s[:70]}`" for s in added[:5]))
            if removed:
                bullets.append(f"**SPTM {cat} removed ({len(removed)}):** " + ", ".join(f"`{s[:70]}`" for s in removed[:5]))
        tf = sptm_sum.get("text_functions") or {}
        if tf.get("changed_count") or tf.get("added_count") or tf.get("removed_count"):
            bullets.append(
                f"**SPTM `__text`:** {tf.get('changed_count', 0)} changed, "
                f"{tf.get('added_count', 0)} added, {tf.get('removed_count', 0)} removed functions."
            )
    elif sptm_sum.get("status") == "unchanged":
        bullets.append("**SPTM:** No functional or semantic string changes.")

    if dart_sum.get("status") == "changed":
        for nm, ks in sorted((dart_sum.get("kexts") or {}).items()):
            if not isinstance(ks, dict) or ks.get("status") != "changed":
                continue
            fn = ks.get("functions") or {}
            st = ks.get("strings") or {}
            bullets.append(
                f"**DART `{nm}`:** {fn.get('changed_count', 0)} changed / "
                f"+{fn.get('added_count', 0)} / -{fn.get('removed_count', 0)} functions; "
                f"+{st.get('added_count', 0)} / -{st.get('removed_count', 0)} semantic strings."
            )
    elif dart_sum.get("status") == "unchanged":
        bullets.append("**DART:** All discovered `*DART*` kexts are unchanged.")

    return bullets


def render_comparison_readme(
    device: str,
    from_meta: Dict[str, object],
    to_meta: Dict[str, object],
    sptm_sum: Dict[str, object],
    dart_sum: Dict[str, object],
) -> str:
    """Build the high-level executive README.md inside diffs/<device>/<slug>/."""
    old_label = f"{from_meta['version']} ({from_meta['build']})"
    new_label = f"{to_meta['version']} ({to_meta['build']})"
    highlights = _build_highlights(sptm_sum, dart_sum)

    lines: List[str] = [
        f"# {device}: {old_label} → {new_label}",
        "",
        "## Inputs",
        "",
        f"- **From:** `{from_meta.get('input', old_label)}` (`{from_meta.get('release_date') or 'local'}`)",
        f"- **To:** `{to_meta.get('input', new_label)}` (`{to_meta.get('release_date') or 'local'}`)",
        "",
        "## High-Level Summary",
        "",
        "| Component | Status | Summary | Report |",
        "| :--- | :--- | :--- | :--- |",
        f"| **SPTM** | `{sptm_sum.get('status', 'unknown')}` | {_fmt_sptm_badge(sptm_sum)} | [SPTM.md](SPTM.md) |",
        f"| **DART** | `{dart_sum.get('status', 'unknown')}` | {_fmt_dart_badge(dart_sum)} | [DART.md](DART.md) |",
        "",
        "## Key Highlights",
        "",
        *(f"- {b}" for b in highlights),
        "",
        "## Artifacts",
        "",
        "- [SPTM High-Level Diff](SPTM.md)",
        "- [DART High-Level Diff](DART.md)",
        "- [Machine-Readable Summary](summary.json)",
        "",
    ]
    return "\n".join(lines)


def write_diff_bundle(
    repo_root: Path,
    device: str,
    slug: str,
    platform: str,
    major_version: int,
    from_meta: Dict[str, object],
    to_meta: Dict[str, object],
    sptm_sum: Dict[str, object],
    sptm_md: str,
    dart_sum: Dict[str, object],
    dart_md: str,
) -> Path:
    """Write diffs/<device>/<slug>/* and manifests/<device>/<slug>.json."""
    diff_rel = f"diffs/{device}/{slug}"
    diff_dir = repo_root / diff_rel
    manifest_dir = repo_root / "manifests" / device
    diff_dir.mkdir(parents=True, exist_ok=True)
    manifest_dir.mkdir(parents=True, exist_ok=True)

    readme_md = render_comparison_readme(device, from_meta, to_meta, sptm_sum, dart_sum)
    summary_doc = {
        "schema_version": 1,
        "device": device,
        "from": from_meta,
        "to": to_meta,
        "sptm": sptm_sum,
        "dart": dart_sum,
    }

    (diff_dir / "README.md").write_text(readme_md, encoding="utf-8")
    (diff_dir / "SPTM.md").write_text(sptm_md, encoding="utf-8")
    (diff_dir / "DART.md").write_text(dart_md, encoding="utf-8")
    (diff_dir / "summary.json").write_text(json.dumps(summary_doc, indent=2) + "\n", encoding="utf-8")

    files = ["README.md", "SPTM.md", "DART.md", "summary.json"]
    logical_bytes = sum((diff_dir / f).stat().st_size for f in files)

    manifest = {
        "schema_version": 1,
        "id": f"{platform.lower()}-{device}-{to_meta['version']}-{from_meta['build']}-{to_meta['build']}".replace(" ", "_"),
        "platform": platform,
        "device": device,
        "major_version": major_version,
        "from": from_meta,
        "to": to_meta,
        "summary": {
            "sptm_status": sptm_sum.get("status"),
            "sptm_badge": _fmt_sptm_badge(sptm_sum),
            "dart_status": dart_sum.get("status"),
            "dart_badge": _fmt_dart_badge(dart_sum),
        },
        "payload": {
            "entrypoint": f"{diff_rel}/README.md",
            "sptm_report": f"{diff_rel}/SPTM.md",
            "dart_report": f"{diff_rel}/DART.md",
            "summary_json": f"{diff_rel}/summary.json",
            "git_tree": _git_tree_hash(repo_root, diff_rel),
            "logical_bytes": logical_bytes,
            "path": diff_rel,
            "tracked_file_count": len(files),
        },
    }
    manifest_path = manifest_dir / f"{slug}.json"
    manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return diff_dir


def render_root_readme(repo_root: Path) -> Path:
    """Render root README.md from manifests/**/*.json matching ipsw-diffs layout."""
    manifests_root = repo_root / "manifests"
    rows: List[Dict[str, object]] = []
    if manifests_root.exists():
        for mf in sorted(manifests_root.rglob("*.json")):
            try:
                rows.append(json.loads(mf.read_text(encoding="utf-8")))
            except (OSError, json.JSONDecodeError):
                continue

    rows.sort(
        key=lambda r: (
            str(r.get("device", "")),
            str((r.get("to") or {}).get("release_date") or ""),
            str((r.get("to") or {}).get("build") or ""),
            str((r.get("from") or {}).get("build") or ""),
        )
    )

    track_cfg = {}
    track_path = repo_root / "track.json"
    if track_path.exists():
        track_cfg = json.loads(track_path.read_text(encoding="utf-8"))

    lines: List[str] = [
        "# sptm-dart-diffs",
        "",
        "Automated high-level firmware diff archive for Apple **SPTM** (Secure Page Table Monitor) and **DART** (IOMMU / `AppleT8110DART` + `IODARTFamily` + `AudioSharedDARTMapperProxy`), modeled after [`ipsw-diffs`](https://github.com/ipsw-diffs).",
        "",
        "<!-- Generated by `scripts/render_index.py`; do not edit manually. -->",
        "",
        "## Available diffs",
        "",
    ]

    if not rows:
        lines.extend([
            "_No diffs generated yet. Run `python3 scripts/sptm_dart_diff.py discover` or `diff-bins` to populate._",
            "",
        ])
    else:
        lines.extend([
            "| Device | Comparison | SPTM | DART | Manifest |",
            "| :--- | :--- | :--- | :--- | :--- |",
        ])
        for r in rows:
            dev = r["device"]
            fr = r["from"]
            to = r["to"]
            pay = r["payload"]
            summ = r.get("summary") or {}
            comp = f"{fr['version']} ({fr['build']}) → {to['version']} ({to['build']})"
            slug = os.path.basename(pay["path"])
            m_rel = f"manifests/{dev}/{slug}.json"
            lines.append(
                f"| `{dev}` | [{comp}]({pay['entrypoint']}) "
                f"| [{summ.get('sptm_badge', 'view')}]({pay['sptm_report']}) "
                f"| [{summ.get('dart_badge', 'view')}]({pay['dart_report']}) "
                f"| [provenance]({m_rel}) |"
            )
        lines.append("")

    tracks = track_cfg.get("tracks") or []
    if tracks:
        lines.extend([
            "## Tracked Devices",
            "",
            "| Device | SoC | Label | Anchor | Enabled |",
            "| :--- | :--- | :--- | :--- | :---: |",
        ])
        for t in tracks:
            anc = t.get("anchor") or {}
            lines.append(
                f"| `{t.get('device')}` | `{t.get('soc', '—')}` | {t.get('label', '—')} "
                f"| `{anc.get('version', '')} ({anc.get('build', '')})` | {'✅' if t.get('enabled') else '⏸️'} |"
            )
        lines.append("")

    lines.extend([
        "## Layout and Usage",
        "",
        "- `diffs/<device>/<comparison>/` — Browsable `README.md`, `SPTM.md`, `DART.md`, and `summary.json`",
        "- `manifests/<device>/<comparison>.json` — Machine-readable source provenance & payload metadata",
        "- `track.json` — Tracked devices, OS major version, and AppleDB channels",
        "",
        "```bash",
        "# Discover & diff new AppleDB builds automatically (remote partial-zip via ipsw)",
        "python3 scripts/sptm_dart_diff.py discover",
        "",
        "# Diff two local IPSWs",
        "python3 scripts/sptm_dart_diff.py diff-ipsw --device iPhone17,5 old.ipsw new.ipsw \\",
        "  --old-ver 27.0.1 --old-build 24A446 --new-ver 27.2.1 --new-build 24B156",
        "",
        "# Diff already-extracted SPTM + kernelcache files offline",
        "python3 scripts/sptm_dart_diff.py diff-bins --device iPhone17,5 \\",
        "  --old-sptm sptm_old.bin --new-sptm sptm_new.bin \\",
        "  --old-kc kc_old.decompressed --new-kc kc_new.decompressed \\",
        "  --old-ver 27.0.1 --old-build 24A446 --new-ver 27.2.1 --new-build 24B156",
        "```",
        "",
    ])

    readme_path = repo_root / "README.md"
    readme_path.write_text("\n".join(lines), encoding="utf-8")
    return readme_path


def main() -> int:
    root = Path(__file__).resolve().parent.parent
    out = render_root_readme(root)
    print(f"[+] rendered {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
