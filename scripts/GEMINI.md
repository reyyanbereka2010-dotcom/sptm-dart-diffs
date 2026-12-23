# scripts/
> L2 | Parent: /GEMINI.md

Member list
macho_utils.py: Shared 64-bit Mach-O parser, fileset walker, disassembler runner, slide normalizer, and ADRP/ADD string-xref resolver
report_utils.py: Shared section-delta table, categorized string diff, and function-diff Markdown/JSON builders
sptm_analyzer.py: High-level SPTM Mach-O diff analyzer (segments, binname, categorized cstrings/violations, BTI/PAC/BL function diff)
dart_analyzer.py: High-level DART kernelcache diff analyzer (LC_FILESET_ENTRY *DART* kexts, strings, sections, normalized function diff)
appledb.py: AppleDB firmware release discovery and chronological/channel edge builder via `ipsw download appledb --json`
render_index.py: Deterministic root README.md and provenance manifest builder
sptm_dart_diff.py: Unified CLI entrypoint supporting `diff-bins`, `diff-ipsw`, `diff-urls`, `discover`, and `render`

[PROTOCOL]: Update this header on change, then check GEMINI.md
