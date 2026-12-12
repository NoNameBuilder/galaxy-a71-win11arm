# HANGRC2-AUDIT — HANGSYNTH64 re-validation post SHAFIX61 (static only, no edits)

Lane HANGRC2. Static only, no edits to target audit/harness, no emulation/QEMU, no builds.
Python harness runs only (`nice -n 10`, ≤60s). Scratch only `tmp/phase-hangrc2/` (removed, verified absent).
Logs: `logs/phase-hangrc2-*.log`. HEAD at diag: `be06d14c86055b5476bb9d2747a003d036633f9b`
(`logs/phase-hangrc2-diag.log`).

Verdict: HANGSYNTH64-CURRENT

## Prior race (SHAFIX61)

- HEALTH92 at its turn: `scripts/test-hangsynth64.py` rc1,
  `FAIL  live: DEVSESS11 folded tokens live (D64-01)` + `RESULT FAIL: 1`
  (`HEALTH92-AUDIT.md:76,86,92`, `logs/phase-health92-test-hangsynth64.log`).
- SHAFIX61-AUDIT.md: harness-tail race, both sides untouched, rc0 now.
  `DEVSESS11-AUDIT.md` mtime `2026-12-12T04:38:43`, `18475 B`, and
  `acpi/HANGSYNTH64-AUDIT.md` mtime `04:42:04`, `40369 B` — both complete
  before HEALTH92 turn. HEALTH92 prerun `04:42:52` script `15919 B`;
  turn log mtime `04:42:53` script `15917 B`, FAIL rc1.
  `scripts/test-hangsynth64.py` final mtime `04:43:04` (11 s after turn),
  size `15827 B`; its own logs then PASS (`04:43:07`, then postclean
  `04:43:11`, `postclean_rc=0`).
- SHAFIX61 preserved unchanged: `scripts/test-hangsynth64.py` sha256
  `7ca40d23535c3de98195604bddb658de4945011e0a4988a2b5811399d7f1170b` and
  `acpi/HANGSYNTH64-AUDIT.md` sha256
  `066747849627d2a094cd408cf6bf6bfe0020e0c00448aab81c4da598a9032984`
  (both still live now, `logs/phase-hangrc2-diag.log`).

## Repro now (verbatim)

| harness | rc | result | log |
|---|---|---|---|
| `scripts/test-hangsynth64.py` | 0 | `RESULT PASS` (incl. `ok    live: DEVSESS11 folded tokens live (D64-01)`) | `logs/phase-hangrc2-hangsynth64.log` |

Old rc at HEALTH92 turn: 1. Old rc now (unchanged harness): 0.

## Checks

- D64-01 live: `acpi/HANGSYNTH64-AUDIT.md` `D64-01` byte 1500 line 24
  (count 25), verdict token
  `DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED`
  byte 8548 line 114 (count 1) (`logs/phase-hangrc2-diag.log`; sha
  unchanged since SHAFIX61).
- Chain `PASS-L5` current: `acpi/HANGSYNTH64-AUDIT.md:50`
  `READINESS-CHAIN: PASS-L5` (token count 8, first line 9).
- Sibling `acpi/HANGSYNTH65-AUDIT.md` PRESENT at snapshot (`39701 B`,
  454 lines, `scripts/test-hangsynth65.py` PRESENT `16199 B`,
  `logs/phase-hangsynth65-*` count 5, `tmp/phase-hangsynth65` ABSENT =
  lane cleaned, snapshot-or-absent): `:53` `READINESS-CHAIN: PASS-L5`,
  `:8` base `acpi/HANGSYNTH64-AUDIT.md` PRESENT (`40369 B, 441 lines`),
  `:117` D64-01 carried row with the same
  `DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED`
  token. No chain flip vs v64.

STALE: none. No token stale, no chain stale.

## Harness

- `scripts/test-hangrc2.py` (stdlib): tokens `HANGSYNTH64-CURRENT`,
  `D64-01`,
  `DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED`,
  `PASS-L5`, `READINESS-CHAIN: PASS-L5`,
  `066747849627d2a094cd408cf6bf6bfe0020e0c00448aab81c4da598a9032984`,
  `7ca40d23535c3de98195604bddb658de4945011e0a4988a2b5811399d7f1170b`,
  `RESULT PASS`; live checks D64-01 verdict at
  `acpi/HANGSYNTH64-AUDIT.md:114`, chain at `:50`, both sha256 above,
  and HANGSYNTH65 snapshot-or-absent PASS-L5 match if present.
  Optional path arg validates that file instead.
- Seed flip: tmp copy in `tmp/phase-hangrc2/seed-HANGRC2-AUDIT.md`,
  `PASS-L5` → `PASS-L9`, must FAIL rc1 (`logs/phase-hangrc2-seed.log`).
- Post-cleanup rerun PASS rc0 (`logs/phase-hangrc2-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-hangrc2/` removed, verified absent
(`logs/phase-hangrc2-cleanup.log` `SCRATCH_ABSENT_OK`).
Deliverables only: `HANGRC2-AUDIT.md`, `scripts/test-hangrc2.py`,
`logs/phase-hangrc2-*.log`.
