#!/usr/bin/env python3
"""
[INPUT]: depends on appledb, sptm_analyzer, dart_analyzer, render_index, and `ipsw` CLI
[OUTPUT]: unified CLI for diff-bins, diff-ipsw, diff-urls, discover, and render
[POS]: primary orchestration entrypoint invoked locally and by GitHub Actions
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from appledb import build_comparison_edges, comparison_slug, query_appledb_releases  # noqa: E402
from dart_analyzer import analyze_dart_diff  # noqa: E402
from render_index import render_root_readme, write_diff_bundle  # noqa: E402
from sptm_analyzer import analyze_sptm_diff  # noqa: E402

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_track_config(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"))


def _locate_extracted_artifacts(root: Path) -> Tuple[Optional[str], Optional[str]]:
    """Find extracted SPTM Mach-O and decompressed kernelcache under `root`."""
    sptm_path: Optional[str] = None
    kc_path: Optional[str] = None
    for p in sorted(root.rglob("*")):
        if not p.is_file():
            continue
        nm = p.name.lower()
        if nm.startswith("sptm.") and not nm.endswith(".im4p"):
            sptm_path = str(p)
        elif nm.startswith("kernelcache.") and not nm.endswith(".im4p"):
            kc_path = str(p)
    return sptm_path, kc_path


def _extract_ipsw(source: str, device: str, out_dir: Path, remote: bool) -> Tuple[Optional[str], Optional[str]]:
    """Extract only SPTM and decompressed kernelcache from a local or remote IPSW."""
    remote_flag = ["--remote"] if remote else []
    calls = [
        ["ipsw", "extract", "--kernel", "--device", device, "-o", str(out_dir), *remote_flag, source],
        ["ipsw", "extract", "--sptm", "-o", str(out_dir), *remote_flag, source],
    ]
    for cmd in calls:
        proc = subprocess.run(cmd, capture_output=True, text=True)
        if proc.returncode != 0:
            raise RuntimeError(
                f"ipsw extract failed for {source}: {proc.stderr.strip()[:400] or proc.stdout.strip()[:400]}"
            )
    return _locate_extracted_artifacts(out_dir)


def _run_pair_diff(
    repo_root: Path,
    device: str,
    platform: str,
    major_version: int,
    dart_patterns: List[str],
    from_meta: Dict[str, object],
    to_meta: Dict[str, object],
    old_sptm: Optional[str],
    new_sptm: Optional[str],
    old_kc: Optional[str],
    new_kc: Optional[str],
) -> Path:
    old_label = f"{from_meta['version']} ({from_meta['build']})"
    new_label = f"{to_meta['version']} ({to_meta['build']})"
    slug = comparison_slug(
        str(from_meta["version"]),
        str(from_meta["build"]),
        str(to_meta["version"]),
        str(to_meta["build"]),
    )

    sptm_sum, sptm_md = analyze_sptm_diff(old_sptm, new_sptm, old_label, new_label)
    dart_sum, dart_md = analyze_dart_diff(old_kc, new_kc, old_label, new_label, patterns=dart_patterns)

    diff_dir = write_diff_bundle(
        repo_root=repo_root,
        device=device,
        slug=slug,
        platform=platform,
        major_version=major_version,
        from_meta=from_meta,
        to_meta=to_meta,
        sptm_sum=sptm_sum,
        sptm_md=sptm_md,
        dart_sum=dart_sum,
        dart_md=dart_md,
    )
    render_root_readme(repo_root)
    return diff_dir


def _existing_slugs_for_device(repo_root: Path, device: str) -> Set[str]:
    mdir = repo_root / "manifests" / device
    if not mdir.exists():
        return set()
    return {p.stem for p in mdir.glob("*.json")}


def cmd_diff_bins(args: argparse.Namespace) -> int:
    cfg = _load_track_config(Path(args.config))
    from_meta = {"version": args.old_ver, "build": args.old_build, "input": os.path.basename(args.old_sptm or args.old_kc or "")}
    to_meta = {"version": args.new_ver, "build": args.new_build, "input": os.path.basename(args.new_sptm or args.new_kc or "")}
    out = _run_pair_diff(
        REPO_ROOT, args.device, str(cfg.get("platform", "iOS")),
        int(cfg.get("major_version", 27)), list(cfg.get("dart_kext_patterns", ["DART"])),
        from_meta, to_meta, args.old_sptm, args.new_sptm, args.old_kc, args.new_kc,
    )
    print(f"[+] wrote diff bundle: {out}")
    return 0


def cmd_diff_sources(args: argparse.Namespace, remote: bool) -> int:
    cfg = _load_track_config(Path(args.config))
    with tempfile.TemporaryDirectory(prefix="sptm_dart_") as tmp:
        tmp_path = Path(tmp)
        old_sptm, old_kc = _extract_ipsw(args.old_source, args.device, tmp_path / "old", remote=remote)
        new_sptm, new_kc = _extract_ipsw(args.new_source, args.device, tmp_path / "new", remote=remote)
        from_meta = {"version": args.old_ver, "build": args.old_build, "input": args.old_source.rsplit("/", 1)[-1]}
        to_meta = {"version": args.new_ver, "build": args.new_build, "input": args.new_source.rsplit("/", 1)[-1]}
        out = _run_pair_diff(
            REPO_ROOT, args.device, str(cfg.get("platform", "iOS")),
            int(cfg.get("major_version", 27)), list(cfg.get("dart_kext_patterns", ["DART"])),
            from_meta, to_meta, old_sptm, new_sptm, old_kc, new_kc,
        )
    print(f"[+] wrote diff bundle: {out}")
    return 0


def cmd_discover(args: argparse.Namespace) -> int:
    cfg = _load_track_config(Path(args.config))
    platform = str(cfg.get("platform", "iOS"))
    major_version = int(cfg.get("major_version", 27))
    channels = list(cfg.get("channels", ["release", "beta", "rc"]))
    dart_patterns = list(cfg.get("dart_kext_patterns", ["DART"]))
    tracks = [t for t in cfg.get("tracks", []) if t.get("enabled", True)]
    if args.device:
        tracks = [t for t in tracks if t.get("device") == args.device]
        if not tracks:
            tracks = [{"device": args.device, "anchor": {}}]

    # Cache extracted build directories across shared edges within one run
    cache_root = Path(tempfile.mkdtemp(prefix="sptm_dart_discover_"))
    extracted_cache: Dict[Tuple[str, str], Tuple[Optional[str], Optional[str]]] = {}
    generated = 0

    try:
        for tr in tracks:
            device = str(tr["device"])
            anchor_build = (tr.get("anchor") or {}).get("build")
            releases = query_appledb_releases(platform, device, major_version, channels=channels)
            existing = _existing_slugs_for_device(REPO_ROOT, device)
            edges = build_comparison_edges(device, releases, anchor_build=anchor_build, existing_slugs=existing)
            print(f"[*] {device}: {len(releases)} releases, {len(edges)} pending edge(s)")

            if args.dry_run:
                for e in edges[: args.limit]:
                    print(f"  pending: {e.slug} ({e.from_rel.label} -> {e.to_rel.label})")
                continue

            for edge in edges:
                if generated >= args.limit:
                    break
                print(f"[*] processing {device} {edge.slug} ...")
                for rel in (edge.from_rel, edge.to_rel):
                    key = (device, rel.build)
                    if key not in extracted_cache:
                        bdir = cache_root / f"{device}_{rel.build}"
                        extracted_cache[key] = _extract_ipsw(rel.active_url, device, bdir, remote=True)
                old_sptm, old_kc = extracted_cache[(device, edge.from_rel.build)]
                new_sptm, new_kc = extracted_cache[(device, edge.to_rel.build)]

                from_meta = {
                    "version": edge.from_rel.version,
                    "build": edge.from_rel.build,
                    "channel": edge.from_rel.channel,
                    "release_date": edge.from_rel.release_date,
                    "input": edge.from_rel.ipsw_filename,
                    "sha256": edge.from_rel.sha256,
                }
                to_meta = {
                    "version": edge.to_rel.version,
                    "build": edge.to_rel.build,
                    "channel": edge.to_rel.channel,
                    "release_date": edge.to_rel.release_date,
                    "input": edge.to_rel.ipsw_filename,
                    "sha256": edge.to_rel.sha256,
                }
                out = _run_pair_diff(
                    REPO_ROOT, device, platform, major_version, dart_patterns,
                    from_meta, to_meta, old_sptm, new_sptm, old_kc, new_kc,
                )
                print(f"[+] generated {out}")
                generated += 1
    finally:
        shutil.rmtree(cache_root, ignore_errors=True)

    render_root_readme(REPO_ROOT)
    print(f"[*] complete: generated {generated} diff bundle(s)")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(description="High-level SPTM & DART firmware differ")
    ap.add_argument("--config", default=str(REPO_ROOT / "track.json"), help="Path to track.json")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_bins = sub.add_parser("diff-bins", help="Diff local extracted SPTM and kernelcache binaries")
    p_bins.add_argument("--device", required=True)
    p_bins.add_argument("--old-sptm")
    p_bins.add_argument("--new-sptm")
    p_bins.add_argument("--old-kc")
    p_bins.add_argument("--new-kc")
    p_bins.add_argument("--old-ver", required=True)
    p_bins.add_argument("--old-build", required=True)
    p_bins.add_argument("--new-ver", required=True)
    p_bins.add_argument("--new-build", required=True)

    for name in ("diff-ipsw", "diff-urls"):
        p_src = sub.add_parser(name, help=f"Extract & diff two {'local IPSWs' if name == 'diff-ipsw' else 'remote IPSW URLs'}")
        p_src.add_argument("old_source")
        p_src.add_argument("new_source")
        p_src.add_argument("--device", required=True)
        p_src.add_argument("--old-ver", required=True)
        p_src.add_argument("--old-build", required=True)
        p_src.add_argument("--new-ver", required=True)
        p_src.add_argument("--new-build", required=True)

    p_disc = sub.add_parser("discover", help="Discover new AppleDB builds and generate missing diffs")
    p_disc.add_argument("--device", help="Filter to a single device identifier")
    p_disc.add_argument("--limit", type=int, default=3, help="Max new diff bundles per run (default 3)")
    p_disc.add_argument("--dry-run", action="store_true", help="List pending comparisons without downloading")

    sub.add_parser("render", help="Regenerate root README.md from manifests/")
    return ap


def main() -> int:
    ap = build_parser()
    args = ap.parse_args()
    if args.cmd == "diff-bins":
        return cmd_diff_bins(args)
    if args.cmd == "diff-ipsw":
        return cmd_diff_sources(args, remote=False)
    if args.cmd == "diff-urls":
        return cmd_diff_sources(args, remote=True)
    if args.cmd == "discover":
        return cmd_discover(args)
    if args.cmd == "render":
        out = render_root_readme(REPO_ROOT)
        print(f"[+] rendered {out}")
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
