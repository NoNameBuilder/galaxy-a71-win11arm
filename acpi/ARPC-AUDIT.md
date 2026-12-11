# A71 ARPC dedup + SEN2 _DEP restore audit (phase-arpc, lane CC)

Host-only. No device. Sources read-only: `acpi/AUDS-AUDIT.md` (BV),
`acpi/extra-auds.dsl` (BV, unedited), `acpi/extra-adspcdsp.dsl` (BS,
unedited), `acpi/merged3/a71-merged3.dsl` (snapshot base). New
fragment `acpi/extra-auds-clean.dsl`; harness
`scripts/test-arpc-dedup.py` (stdlib). Logs `logs/phase-arpc-*.log`
(repro, harness, seed-a, seed-b, iasl). Scratch `tmp/phase-arpc/`
removed at end of lane.

## Reproduction (Task 1)

Order BS -> BV on temp merged3 (`logs/phase-arpc-repro.log`):

| Build | iasl result |
|---|---|
| merged3 + BS + BV-original | FAIL rc=255, `1 Errors, 0 Warnings, 75 Remarks`; `Error 6074 - Name already exists in scope (\_SB.ARPC)` (second declaration BV line; original BS line) |
| merged3 + BV-original alone | PASS rc=0, `0 Errors, 0 Warnings, 71 Remarks`; clean (SEN2 trimmed _DEP is a note in BV fragment header, not a compile diagnostic) |
| merged3 + BS + clean (candidate) | PASS rc=0, `0 Errors, 0 Warnings, 75 Remarks` |

Duplicate reproduced exactly as AUDS-AUDIT.md predicted (6074).

## ARPC compare table (BS vs BV)

| Element | BS `extra-adspcdsp.dsl:43-48` | BV `extra-auds.dsl:43-47` | Equal? |
|---|---|---|---|
| Device | `Device (ARPC)` | `Device (ARPC)` | yes |
| _HID | `QCOM1460` | `QCOM1460` | identical |
| _DEP | `Package (0x03) { \_SB.MMU0, \_SB.GLNK, \_SB.SCM0 }` | same verbatim | identical |
| _CRS | none | none | identical (none) |
| _STA | none | none | identical (none) |
| _SUB | `Alias (\_SB.PSUB, _SUB)` present | absent (BV _SUB decision, AUDS-AUDIT.md) | BS only |
| _CID/_UID | none | none | identical (none) |

Harness asserts every row above by parse (log `logs/phase-arpc-harness.log`:
BS ARPC and BV ARPC dumps). File hashes at lane time: merged3
`07418191…`, BS `bfb2d580…`, BV `7c7aa11d…` (full in repro log).

## Dedup decision

**Keep BS ARPC canonical; remove BV ARPC.** Evidence:

- BS is a strict superset: identical _HID/_DEP, no _CRS/_STA in
  either, plus the sister `Alias (\_SB.PSUB, _SUB)` BS already
  carries. BV has no extra traced element BS lacks (no element at
  all beyond the shared pair), so the STOP condition (keep BV,
  remove BS) does not trigger.
- BS ARPC is also load-bearing closure: ADSP/CDSP _DEP name
  `\_SB.ARPC` in the same fragment, so it must exist before ADSP.
- _SUB consequence is inert for binding: Moorea qcadsprpc7150.inf
  binds plain `ACPI\QCOM1460` with no `&SUBSYS_` line
  (AUDS-AUDIT.md ARPC row), so PnP never consults _SUB; keeping the
  BS Alias only reproduces the sister default (PSUB=SEC07150 in
  merged3) and matches how PILC/AMSS carry _SUB in merged3. It does
  not create a SEC07150-gated path that the INF lacks.
- `acpi/extra-auds-clean.dsl` therefore deletes the BV ARPC block
  (10 lines incl. comment) and changes nothing else about ARPC.
  AUDS/QSM blocks verbatim from BV; SEN2 restored below.

## SEN2 _DEP: trimmed vs full

| Form | _DEP | Compiles against |
|---|---|---|
| Sister (surya SEN2, AUDS-AUDIT.md) | `Package (0x03) { \_SB.IPC0, \_SB.ADSP, \_SB.ARPC }` | merged3+BS (ADSP+ARPC present) |
| BV trimmed (`extra-auds.dsl:94`) | `Package (0x02) { \_SB.IPC0, \_SB.ARPC }` | merged3+BV alone (ADSP absent -> full form iasl Error 6084 `Object does not exist (\_SB.ADSP)`, AUDS-AUDIT.md) |
| Clean (`extra-auds-clean.dsl`, SEN2) | full sister `Package (0x03) { \_SB.IPC0, \_SB.ADSP, \_SB.ARPC }` | merged3+BS+clean: PASS (above); seed-B proves it fails without ADSP (6084, below) |

Full form compiles with BS present — proven, not assumed: temp
merged3+BS+clean iasl 0/0 and harness parses SEN2 _DEP targets all
present in temp merged set. `\_SB.ARPC` resolves via the BS copy
since clean carries no ARPC of its own.

### Residual _DEP semantics (stub devices)

- ARPC/AUDS/SEN2 are header/stub devices: no _CRS, no _STA (QSM
  excepted, _STA 0x0F copied). A device with no _STA is assumed
  present by OSPM, so their _DEP lists are enumeration-ordering
  constraints only — no MMIO/IRQ claim is gated by them.
- SEN2 _DEP full form means OSPM must enumerate IPC0, ADSP and
  ARPC before SEN2. That is the correct runtime order: SEN2's
  driver (qcSensors7150 + libadsprpc.dll) talks FastRPC to ADSP,
  so starting SEN2 before ADSP exists invites a deferral/failure
  path that the trimmed form silently allowed. The trim was only a
  compile-time accommodation for merged3-without-BS; at merged4 it
  would lose real ordering for no benefit.
- If BS were rejected at merge time, clean must NOT be used as-is:
  full SEN2 _DEP fails 6084 without ADSP. Fallback is BV-original
  (own ARPC + trimmed SEN2), exactly as AUDS-AUDIT.md step 6 stated.

## merged4 fragment order (final, supersedes AUDS-AUDIT.md step 2-5)

1. Base `acpi/merged3/a71-merged3.dsl`.
2. BS `acpi/extra-adspcdsp.dsl` — ADSP+CDSP+canonical ARPC
   (_SUB Alias). Must precede clean: SEN2 full _DEP names it.
3. Clean `acpi/extra-auds-clean.dsl` — AUDS, QSM, SEN2(full _DEP).
   Replaces `acpi/extra-auds.dsl` at merged4 (BV original kept
   standalone-only: own ARPC + trimmed SEN2; never both).
4. BU lane (IPA/GSI) independent; no interaction with these names.

Dedup and SEN2-restore are now baked into the fragment (steps
formerly manual at merge time). Merged4 recipe: BS, then
auds-clean; do not also append BV-original.

## Harness (`scripts/test-arpc-dedup.py`)

Stdlib. Default: temp merged3+BS+clean — iasl 0 errors/0 warnings,
duplicate paths 0, ARPC/ADSP/CDSP/SEN2/AUDS/QSM each exactly once
at `\_SB.`, SEN2 _DEP == full sister with all targets in temp
merged set, ARPC compare asserts above, validator subprocess on
temp merged DSL (checker `scripts/check-acpi.py` sha256
`ac4d5fe1…43d6b` recorded in log; exit 0, `SUMMARY pass=53 fail=0
warn=25`, no FAIL lines). Result PASS (`logs/phase-arpc-harness.log`,
iasl detail `logs/phase-arpc-iasl.log`).

- Seed A (`--seed-a`, `logs/phase-arpc-seed-a.log`): temp
  merged3+BS+BV-original -> FAIL exit 1: duplicate detector
  `\_SB.ARPC` x2, ARPC-once FAIL, iasl 6074 FAIL. Proves dedup needed.
- Seed B (`--seed-b`, `logs/phase-arpc-seed-b.log`): ADSP block
  removed from temp BS -> FAIL exit 1: ADSP-once FAIL, SEN2 _DEP
  missing `['\_SB.ADSP']`, iasl 6084. Proves restore is gated on BS.
- Default mode also self-checks both detectors in temp builds
  (seed-A x2 seen, seed-B missing ADSP seen) without failing.

## Files

- `acpi/extra-auds-clean.dsl` — BV minus ARPC, SEN2 full _DEP
- `acpi/ARPC-AUDIT.md` — this file
- `scripts/test-arpc-dedup.py` — harness (+ `--seed-a`/`--seed-b`)
- `logs/phase-arpc-repro.log`, `logs/phase-arpc-harness.log`,
  `logs/phase-arpc-seed-a.log`, `logs/phase-arpc-seed-b.log`,
  `logs/phase-arpc-iasl.log`
