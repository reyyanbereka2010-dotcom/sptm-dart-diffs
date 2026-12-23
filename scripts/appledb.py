#!/usr/bin/env python3
"""
[INPUT]: depends on json, re, subprocess from Python stdlib; invokes `ipsw download appledb --json`
[OUTPUT]: exports ReleaseInfo, EdgeSpec, query_appledb_releases(), build_comparison_edges(), comparison_slug()
[POS]: firmware release discovery and comparison edge planner matching ipsw-diffs conventions
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass
from typing import Dict, List, Optional, Sequence, Set, Tuple

VERSION_BASE_RE = re.compile(r"^(\d+(?:\.\d+)*)")
BUILD_SORT_RE = re.compile(r"^(\d+)([A-Z]+)(\d+)([a-z]?)$")


@dataclass(frozen=True)
class ReleaseInfo:
    os_name: str
    version: str
    build: str
    release_date: str
    channel: str
    active_url: str
    sha256: Optional[str]
    ipsw_filename: str

    @property
    def base_version(self) -> str:
        m = VERSION_BASE_RE.match(self.version.strip())
        return m.group(1) if m else self.version.strip()

    @property
    def train(self) -> Tuple[int, ...]:
        parts = [int(p) for p in self.base_version.split(".")[:2]]
        while len(parts) < 2:
            parts.append(0)
        return tuple(parts)

    @property
    def label(self) -> str:
        return f"{self.version} ({self.build})"


@dataclass(frozen=True)
class EdgeSpec:
    device: str
    from_rel: ReleaseInfo
    to_rel: ReleaseInfo

    @property
    def slug(self) -> str:
        return comparison_slug(self.from_rel.base_version, self.from_rel.build,
                               self.to_rel.base_version, self.to_rel.build)


def _ver_token(v: str) -> str:
    m = VERSION_BASE_RE.match(v.strip())
    base = m.group(1) if m else re.sub(r"[^A-Za-z0-9.]+", "_", v.strip())
    return base.replace(".", "_")


def comparison_slug(old_ver: str, old_build: str, new_ver: str, new_build: str) -> str:
    """Return ipsw-diffs style slug, e.g. 27_0_24A437_vs_27_0_1_24A446."""
    return f"{_ver_token(old_ver)}_{old_build}_vs_{_ver_token(new_ver)}_{new_build}"


def _build_sort_key(rel: ReleaseInfo) -> Tuple[str, Tuple[int, str, int, str]]:
    m = BUILD_SORT_RE.match(rel.build)
    if m:
        bkey = (int(m.group(1)), m.group(2), int(m.group(3)), m.group(4) or "~")
    else:
        bkey = (0, rel.build, 0, "~")
    return (rel.release_date or "0000-00-00", bkey)


def parse_appledb_payload(payload: Dict[str, object], major_version: int, channels: Sequence[str]) -> List[ReleaseInfo]:
    """Filter AppleDB JSON envelope to downloadable full IPSW releases for `major_version`."""
    allowed_channels = {c.lower() for c in channels}
    out: List[ReleaseInfo] = []
    seen_builds: Set[str] = set()

    for r in payload.get("releases", []):  # type: ignore[union-attr]
        if not isinstance(r, dict):
            continue
        ver = str(r.get("version") or "").strip()
        build = str(r.get("build") or "").strip()
        channel = str(r.get("channel") or "release").lower()
        if not ver or not build or build in seen_builds:
            continue
        if allowed_channels and channel not in allowed_channels:
            continue
        m = VERSION_BASE_RE.match(ver)
        if not m or int(m.group(1).split(".")[0]) != major_version:
            continue

        ipsw_art = None
        for art in r.get("artifacts", []) or []:
            if (
                isinstance(art, dict)
                and art.get("source_type") == "ipsw"
                and art.get("delivery") == "full"
                and art.get("active_url")
            ):
                ipsw_art = art
                break
        if ipsw_art is None:
            continue

        url = str(ipsw_art["active_url"])
        fname = url.rsplit("/", 1)[-1]
        seen_builds.add(build)
        out.append(
            ReleaseInfo(
                os_name=str(r.get("os") or "iOS"),
                version=ver,
                build=build,
                release_date=str(r.get("release_date") or ""),
                channel=channel,
                active_url=url,
                sha256=ipsw_art.get("sha256"),
                ipsw_filename=fname,
            )
        )

    out.sort(key=_build_sort_key)
    return out


def query_appledb_releases(
    os_name: str,
    device: str,
    major_version: int,
    channels: Sequence[str] = ("release", "beta", "rc"),
) -> List[ReleaseInfo]:
    """Run `ipsw download appledb --json` and return sorted ReleaseInfo list."""
    cmd = [
        "ipsw", "download", "appledb",
        "--os", os_name,
        "--device", device,
        "--json",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"ipsw download appledb failed: {proc.stderr.strip()[:300]}")
    # ipsw may print spinner/status lines to stderr or stdout before JSON
    stdout = proc.stdout
    idx = stdout.find("{")
    if idx < 0:
        raise RuntimeError(f"No JSON found in ipsw appledb output: {stdout[:200]}")
    payload = json.loads(stdout[idx:])
    return parse_appledb_payload(payload, major_version=major_version, channels=channels)


def build_comparison_edges(
    device: str,
    releases: Sequence[ReleaseInfo],
    anchor_build: Optional[str] = None,
    existing_slugs: Optional[Set[str]] = None,
) -> List[EdgeSpec]:
    """Build train-aware sequential comparison edges matching ipsw-diffs style.

    Within each minor train (e.g. 27.3), consecutive builds link sequentially.
    The first build of a new train links from the latest preceding GA/RC release
    (or latest preceding build if no GA exists yet).
    """
    existing = existing_slugs or set()
    ordered = sorted(releases, key=_build_sort_key)
    if anchor_build:
        idx = next((i for i, r in enumerate(ordered) if r.build == anchor_build), None)
        if idx is not None:
            ordered = ordered[idx:]

    if len(ordered) < 2:
        return []

    last_in_train: Dict[Tuple[int, ...], ReleaseInfo] = {}
    last_ga_by_train: Dict[Tuple[int, ...], ReleaseInfo] = {}
    latest_ga: Optional[ReleaseInfo] = None
    latest_any: Optional[ReleaseInfo] = None
    edges: List[EdgeSpec] = []

    for rel in ordered:
        tr = rel.train
        prev: Optional[ReleaseInfo] = None
        if tr in last_in_train:
            prev = last_in_train[tr]
        elif latest_ga is not None:
            prev = latest_ga
        elif latest_any is not None:
            prev = latest_any

        if prev is not None and prev.build != rel.build:
            edge = EdgeSpec(device=device, from_rel=prev, to_rel=rel)
            if edge.slug not in existing:
                edges.append(edge)

        # Also add direct GA-to-GA edge across trains when a release ships
        if rel.channel == "release":
            prev_ga = last_ga_by_train.get(tr) or latest_ga
            if prev_ga is not None and prev_ga.build != rel.build and prev_ga != prev:
                ga_edge = EdgeSpec(device=device, from_rel=prev_ga, to_rel=rel)
                if ga_edge.slug not in existing:
                    edges.append(ga_edge)
            last_ga_by_train[tr] = rel
            latest_ga = rel

        last_in_train[tr] = rel
        latest_any = rel

    return edges
