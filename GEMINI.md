# sptm-dart-diffs - Automated high-level firmware diff archive for Apple SPTM and DART
Python 3 + ipsw CLI + objdump/llvm-objdump + GitHub Actions

<directory>
scripts/ - Core Mach-O parsing, SPTM/DART analyzers, AppleDB discovery, CLI orchestrator, and Markdown/JSON renderers
tests/ - Unit and integration tests for Mach-O analysis, slide normalization, discovery, and diff rendering
diffs/ - Generated per-device comparison folders containing README.md, SPTM.md, DART.md, and summary.json
manifests/ - Machine-readable provenance manifests matching ipsw-diffs conventions
.github/ - Scheduled and dispatchable GitHub Actions discovery and diffing workflows
</directory>

<config>
track.json - Target OS, major version, channels, DART kext filters, and tracked device anchors
.gitignore - Excludes extracted firmware binaries, IPSWs, kernelcaches, and local caches
</config>

[PROTOCOL]: Update this header on change, then check GEMINI.md
