#!/usr/bin/env python3
"""
[INPUT]: depends on unittest, tempfile, struct, pathlib, and scripts/* modules
[OUTPUT]: automated test suite for Mach-O parsing, slide normalization, AppleDB edges, and bundle rendering
[POS]: verification suite for sptm-dart-diffs
[PROTOCOL]: Update this header on change, then check GEMINI.md
"""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

from appledb import build_comparison_edges, comparison_slug, parse_appledb_payload  # noqa: E402
from macho_utils import (  # noqa: E402
    diff_functions,
    filter_semantic_strings,
    is_build_timestamp,
    recover_functions,
)
from render_index import render_root_readme, write_diff_bundle  # noqa: E402
from sptm_analyzer import classify_sptm_string  # noqa: E402


class TestDiffPipeline(unittest.TestCase):
    def test_timestamp_filtering_and_classification(self) -> None:
        self.assertTrue(is_build_timestamp("Sep 18 2026"))
        self.assertTrue(is_build_timestamp("22:02:59"))
        self.assertFalse(is_build_timestamp("VIOLATION_T8110_DART_SID_RACE"))

        clean, ignored = filter_semantic_strings([
            "Sep 18 2026",
            "22:02:59",
            "VIOLATION_A",
            "VIOLATION_A",
            "/Library/Caches/com.apple.xbs/3454016F-F0CD-411F-B531-A062C46CCEDE/TemporaryDirectory.QXBPZ8/Sources/SPTM/sptm/iommu/dart/t8110dart.c",
        ])
        self.assertEqual(clean, ["Sources/SPTM/sptm/iommu/dart/t8110dart.c", "VIOLATION_A"])
        self.assertEqual(ignored, 2)

        self.assertEqual(classify_sptm_string("VIOLATION_T8110_DART_RACE"), "Violations")
        self.assertEqual(classify_sptm_string("t8110dart_retype_in"), "DART / IOMMU / UAT / SART")

    def test_slide_normalized_function_diff_ignores_relocation_and_catches_logic_edit(self) -> None:
        old_cstr = {0xFFFF000000010100: "VIOLATION_T8110_DART_SID_RACE"}
        new_cstr = {0xFFFF000000020240: "VIOLATION_T8110_DART_SID_RACE"}

        # Identical logic moved across base addresses & string offsets
        old_instrs = [
            (0xFFFF000000100000, "bti c"),
            (0xFFFF000000100004, "adrp x0, 0xffff000000010000"),
            (0xFFFF000000100008, "add x0, x0, #0x100"),
            (0xFFFF00000010000C, "adrp x8, 0xffff000000080000"),
            (0xFFFF000000100010, "ldr x8, [x8, #0x8b8]"),
            (0xFFFF000000100014, "tbz w9, #0x0, 0xffff00000010001c"),
            (0xFFFF000000100018, "b.hs 0xffff000000100020"),
            (0xFFFF00000010001C, "bl 0xffff000000100040"),
            (0xFFFF000000100020, "ret"),
            (0xFFFF000000100040, "pacibsp"),
            (0xFFFF000000100044, "mov w0, #0x1"),
            (0xFFFF000000100048, "ret"),
        ]
        new_instrs_same = [
            (0xFFFF000000200000, "bti c"),
            (0xFFFF000000200004, "adrp x0, 0xffff000000020000"),
            (0xFFFF000000200008, "add x0, x0, #0x240"),
            (0xFFFF00000020000C, "adrp x8, 0xffff000000090000"),
            (0xFFFF000000200010, "ldr x8, [x8, #0xed8]"),
            (0xFFFF000000200014, "tbz w9, #0x0, 0xffff00000020001c"),
            (0xFFFF000000200018, "b.hs 0xffff000000200020"),
            (0xFFFF00000020001C, "bl 0xffff000000200080"),
            (0xFFFF000000200020, "ret"),
            (0xFFFF000000200080, "pacibsp"),
            (0xFFFF000000200084, "mov w0, #0x1"),
            (0xFFFF000000200088, "ret"),
        ]
        old_fns = recover_functions(old_instrs, 0xFFFF000000100000, 0xFFFF000000101000, old_cstr)
        new_fns_same = recover_functions(new_instrs_same, 0xFFFF000000200000, 0xFFFF000000201000, new_cstr)
        self.assertEqual(len(old_fns), 2)
        self.assertEqual(old_fns[0].string_refs, ("VIOLATION_T8110_DART_SID_RACE",))

        res_same = diff_functions(old_fns, new_fns_same)
        self.assertEqual(res_same.identical, 2)
        self.assertEqual(len(res_same.changed), 0)

        # Real constant change in helper function (#0x1 -> #0x2)
        new_instrs_changed = list(new_instrs_same)
        new_instrs_changed[10] = (0xFFFF000000200084, "mov w0, #0x2")
        new_fns_chg = recover_functions(new_instrs_changed, 0xFFFF000000200000, 0xFFFF000000201000, new_cstr)
        res_chg = diff_functions(old_fns, new_fns_chg)
        self.assertEqual(len(res_chg.changed), 1)
        self.assertEqual(res_chg.changed[0].old_va, 0xFFFF000000100040)

    def test_appledb_edges_and_slug(self) -> None:
        self.assertEqual(comparison_slug("27.0", "24A437", "27.0.1", "24A446"), "27_0_24A437_vs_27_0_1_24A446")
        payload = {
            "releases": [
                {
                    "os": "iOS", "version": "27.0", "build": "24A437", "release_date": "2026-09-14",
                    "channel": "release",
                    "artifacts": [{"source_type": "ipsw", "delivery": "full", "active_url": "https://ex/a.ipsw", "sha256": "11"}],
                },
                {
                    "os": "iOS", "version": "27.0.1", "build": "24A446", "release_date": "2026-09-28",
                    "channel": "release",
                    "artifacts": [{"source_type": "ipsw", "delivery": "full", "active_url": "https://ex/b.ipsw", "sha256": "22"}],
                },
                {
                    "os": "iOS", "version": "27.2 beta", "build": "24B5084k", "release_date": "2026-10-05",
                    "channel": "beta",
                    "artifacts": [{"source_type": "ipsw", "delivery": "full", "active_url": "https://ex/c.ipsw", "sha256": "33"}],
                },
            ]
        }
        rels = parse_appledb_payload(payload, major_version=27, channels=["release", "beta", "rc"])
        edges = build_comparison_edges("iPhone17,5", rels, anchor_build="24A437")
        self.assertEqual([e.slug for e in edges], [
            "27_0_24A437_vs_27_0_1_24A446",
            "27_0_1_24A446_vs_27_2_24B5084k",
        ])

    def test_write_bundle_and_render_index(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "track.json").write_text(json.dumps({"tracks": []}), encoding="utf-8")
            write_diff_bundle(
                repo_root=root,
                device="iPhone17,5",
                slug="27_0_24A437_vs_27_0_1_24A446",
                platform="iOS",
                major_version=27,
                from_meta={"version": "27.0", "build": "24A437", "release_date": "2026-09-14", "input": "a.ipsw"},
                to_meta={"version": "27.0.1", "build": "24A446", "release_date": "2026-09-28", "input": "b.ipsw"},
                sptm_sum={"status": "unchanged"},
                sptm_md="# SPTM\n",
                dart_sum={"status": "unchanged", "kexts": {}},
                dart_md="# DART\n",
            )
            readme = render_root_readme(root)
            text = readme.read_text(encoding="utf-8")
            self.assertIn("27.0 (24A437) → 27.0.1 (24A446)", text)
            self.assertTrue((root / "manifests/iPhone17,5/27_0_24A437_vs_27_0_1_24A446.json").exists())


if __name__ == "__main__":
    unittest.main()
