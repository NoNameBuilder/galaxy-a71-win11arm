# Phase-merge5 report — round 5 onto `acpi/merged4/a71-merged4.dsl`

Host-only, no device. Candidate: `acpi/merged5/a71-merged5.dsl`
(3308 lines, 143804 bytes, sha256
`7aca8f76d80cb08890f60eb1edaf2b4041c58982dfbd397250dcbd180ca1044a`).
Harness: `scripts/test-merged5.py` (stdlib verify-mode, **61 PASS / 0 FAIL**,
`logs/phase-merge5-harness.log`, mode **CI-LANDED-STRICT**, below).
Build was Python in `tmp/phase-merge5/` (removed at end of lane); logs:
`logs/phase-merge5-*.log`. No source DSL, fragment, patch or checker was
edited by this lane; every resolution lives only in the merged5 copy.
Recipe: merged4 copy → header swap → charger CH comment transplant
(present at final build snapshot) → fragments inserted before the
`\_SB` close in this order: extra-camp (CK), extra-vfe (BW),
extra-dbus (BZ) — camp first so its device exists before the
`_DEP` restores that reference it (ACPI order is not load-bearing;
logged). Touch CG patch absent at every snapshot → **PENDING**.

## Snapshot (start / build / final recheck)

Parallel lanes landed files mid-run; three snapshots were taken
(`logs/phase-merge5-inventory.log` start, `logs/phase-merge5-build.log`
build moments, `logs/phase-merge5-final-inventory.log` final). The
final merged5 was built from the **build** column values below.

| File | Lane start | Build (final) | Final recheck |
|---|---|---|---|
| `acpi/merged4/a71-merged4.dsl` (base, 2805 lines, sha `e044df83…`) | present | present | present |
| `acpi/extra-vfe.dsl` (BW, sha `23ad4bcf…`, 4712 B) | present | present | present, same sha |
| `acpi/extra-dbus.dsl` (BZ, sha `a49af911…`, 5003 B) | present | present | present, same sha |
| `acpi/extra-camp.dsl` (CK) | **MISSING** | **PRESENT** sha `4143da35…`, 8284 B (see drift note) | present, same sha |
| `patches/charger-complete.patch` (CH, sha `d37800bc…`, 998 B) | **MISSING** | **PRESENT** (landed before final build) | present, same sha |
| `patches/touch-complete.patch` (CG) | **MISSING** | **MISSING** → PENDING | MISSING |
| `scripts/check-acpi.py` | v7 sha `ac4d5fe1…` at first probe | v8 sha `2c2c46a1…` (57552 B) | same sha, no drift during harness |

Drift notes (honest timeline, all in `logs/phase-merge5-build.log`
across rebuilds):

- **Checker (CI lane):** sha moved `ac4d5fe1…` (v7) → `16b853c6…` →
  `af3573fa…` → **`2c2c46a1…`** (v8 split-aware, marker
  `split-aware` in docstring) during this lane. First merged4 probe
  under v7 reproduced merge4's 2 `irq-complete` IPA/GSI FAILs; under
  v8 merged4 is exit 0 (64/0/38). The harness snapshots the checker
  sha at harness start **and** end (no drift during the harness run)
  and decides mode from it: `sha == v7` → CI-PENDING (IPA/GSI lines
  expected-pending); `sha != v7` → CI-LANDED-STRICT. At harness time
  sha was `2c2c46a1…` → **strict mode**, and merged5 passed strict
  (exit 0). Had CI not landed, the harness would have marked only
  the exact IPA/GSI `irq-complete` FAIL lines expected-pending and
  failed honestly on any other FAIL.
- **CAMP (CK lane):** absent at lane start; present at the first
  build snapshot as sha `60e5eca6…` (8537 B, 234 lines, PERF with
  3 COMPONENT elements under `Package (0x01)` → iasl 6062 in the
  merged copy). CK then revised the fragment itself to sha
  `4143da35…` (8284 B, 223 lines, 1-COMPONENT PERF, EBUF
  `Package (0x01)` correct) **before the final build**. Final
  merged5 is built from `4143da35…` and needs no package-length
  fix. (An interim build-script attempt at that fix targeted the
  PCFG package instead of PERF; caught on recheck, reverted by the
  rebuild — final copy contains no such edit, harness asserts
  PCFG verbatim `Package (0x01)` and no manual-fix marker.)
- **Charger (CH lane):** absent at lane start; present (998 B,
  sha `d37800bc…`) at the final build snapshot → transplanted
  (below). **Touch (CG):** absent at start, build and final →
  **PENDING**; the build script aborts rather than silently
  skipping if the touch patch appears at build time without a
  staged transplant recipe.

## Included / omitted

| Item | In merged5? |
|---|---|
| `extra-camp.dsl` (sha `4143da35…` at build) | yes, verbatim (CAMP `QCOM1435`, `_UID 0x1B`, `_STA 0x0F`, `_DEP {PEP0,PMIC}`) — inserted **before** vfe/dbus |
| `extra-vfe.dsl` (BW) | yes, verbatim (JPGE `QCOM1436` only; VFE0 deliberately absent per BW) + `_DEP` restore below |
| `extra-dbus.dsl` (BZ) | yes, verbatim (DBUS `QCOM14CF`, DPLB `QCOM1477`, MPTM `QCOM14AF`, QCDB `QCOM1461`, QDCI `QCOM1413`, QDIG `QCOM1414`, MPCS `QCOM14A4`) + MPCS `_DEP` restore below |
| `patches/charger-complete.patch` (CH) | yes, **manual comment-only transplant** in merged5 copy only (below); patch adds no device |
| `patches/touch-complete.patch` (CG) | **PENDING** — absent at start, build and final snapshots |

## Manual transplants / edits in merged5 copy only

All logged in `logs/phase-merge5-build.log` (`manual=[...]`):

1. **JPGE `_DEP` restore** (camp present): fragment-trimmed
   `Package (0x01) { \_SB.MMU0 }` → `Package (0x02) { \_SB.CAMP, \_SB.MMU0 }`
   with `// MERGED5 manual restore (camp present)` marker. CAMP
   (_STA 0x0F present-form) + MMU0 both resolve in merged5.
2. **MPCS `_DEP` restore** (camp present): inserted
   `Name (_DEP, Package (0x01) { \_SB.CAMP })` as first entry of
   the MPCS device (fragment emitted no `_DEP`), same marker.
3. **Charger CH transplant**: patch vs perfect3 is one hunk adding
   10 `//` comment lines, 0 code lines (asserted by the build);
   transplanted verbatim before the DWC3/URS0 comment in the
   merged5 copy (anchor unique; context `Name (_UID, Zero)` + `}`
   intact), preceded by a `MERGED5 manual transplant:
   patches/charger-complete.patch` marker line. No device block
   exists in the patch to transplant — deliberately absent
   charger/fuel-gauge populations stay absent (harness asserts no
   BAT1 device).
4. **Header**: merged4 header block replaced with a merged5 header
   (base merged4 sha, fragment order, _DEP restore notes, charger
   transplant note, touch pending line). Original perfect3 header
   text follows unchanged.

No other hand edits. No fragment, patch or checker file was edited.

## Collisions

| Collision | Resolution in merged5 copy |
|---|---|
| 9 new devices (CAMP/JPGE/DBUS/DPLB/MPTM/QCDB/QDCI/QDIG/MPCS) vs merged4 | **None**: build asserts every fragment `Device` name absent from merged4 before insert (all 9 count 0). Final scan: 608 objects, 0 duplicates (`logs/phase-merge5-harness.log`, seed duplicate detected). |
| MPCS defined by both dbus (BZ) and camp (CK) fragments? | **No**: CK fragment defines CAMP only (no MPCS device at either build sha), so no dedupe was needed; BZ MPCS is the sole copy. |
| SSVC `_DEP {IPC0,QDIG}` (sister) vs merged5 | **Verified**: no SSVC Device exists in merged4/merged5 (count 0 — SSVC remains its own lane's decision), so there is no dangling `_DEP` in merged5. QDIG (new, `_DEP {GLNK}`) + IPC0 (inherited, once) mean the sister SSVC dep is forward-satisfiable the moment the SSVC lane adds the device. Harness asserts this conditionally both ways. |
| `_DEP` targets of new fragments vs merged5 | All resolve: JPGE→CAMP(new)+MMU0, MPCS→CAMP(new), CAMP→PEP0+PMIC, MPTM→AMSS, QDCI/QDIG→GLNK (all inherited devices verified present in merged4). |
| CAMP PERF `Package (0x01)` vs 3 elements (first-build fragment `60e5eca6…`) | **Resolved by CK's own fragment revision** (`4143da35…`, 1 COMPONENT) before the final build; no merged5-copy package edit in the final candidate (see drift note). |
| Charger patch context vs merged4 | Anchor (`// DWC3 USB controller (URS0)…`) unique in merged4 copy; comment transplant applied there. Patch has no hunks touching device code. |
| Touch CG patch | Absent at build → nothing to collide; PENDING. |

Delta vs merged4 (`logs/phase-merge5-diff-merged4.log`): 3 hunks
(header, charger comment before DWC3, fragment tail block);
2805 → 3308 lines. Nothing else changed.

## iasl result

`logs/phase-merge5-iasl.log`: **0 Errors, 0 Warnings, 95 Remarks**
(merged4 0/0/85; +10 are the new `_CRS` named-object remarks).
Harness: PASS — iasl 0/0, AML produced, 0 duplicate paths among
608 objects (seed detected), every snapshot device present once
with HID/window/_DEP checks, inherited PSUB/BTNS-pins/SDC2-`_CID`/
`_LPI`×8 spot checks pass.

## Validator before/after (`scripts/check-acpi.py` v8 sha256 `2c2c46a1…`, default mode, run as-is)

| Run | Exit | pass | fail | warn |
|---|---|---|---|---|
| merged4 (base) | 0 | 64 | 0 | 38 |
| **merged5** | **0** | **66** | **0** | **58** |

Exact merged5 FAIL lines: **none** (`logs/phase-merge5-validator-merged5.log`).
The merge4-era IPA/GSI `irq-complete` FAILs are gone under v8's
split-aware mapping (CI lane adjudication landed mid-run, see
snapshot note); merged4 now exits 0 as the baseline. New merged5
warnings are address/irq SKIP-`WARN`s for CAMP/JPGE/MPCS windows
and IRQs that match no mainline DT node (stock-camera-DT traced
per lane audits) — WARNs, not FAILs, and not introduced silently:
they appear in the validator log for the FD owner.

Harness mode (decided at harness time from checker sha, printed in
the harness log): **CI-LANDED-STRICT** — strict exit0/fail=0
checks on merged5 (and exit0 baseline on merged4), all PASS. The
CI-PENDING expected-pending path (exact IPA/GSI lines only) was
not taken because the sha at harness start (`2c2c46a1…`) differs
from v7 (`ac4d…`); no drift was detected between harness start
and validator end.

## Pending / blockers

Pending inputs:

1. **`patches/touch-complete.patch` (CG)** — absent at start,
   build and final snapshots. Same transplant path when it lands
   (vs perfect3 → manual transplant of device-block changes into
   the current merged copy, logged; then re-run iasl + validator).

Blockers owned elsewhere (none is a merged5 DSL defect):

1. **FD rebuild** (FD lane): FD files untouched by this lane;
   merged5 is the FD8 candidate input (below), not yet in any FD.
2. Standing merged4 blockers unchanged: `_TMP` bodies still stub
   `Zero`, PEP stub bodies, UCS0 pin104 stub, PEP0 IRQ 613
   dropped, AMSS `_DEP` still `{PEP0}` only, iasl remarks gate
   (95 remarks block a 0-remark `--strict` pass), SVMJ sister
   contradiction, SDC2 `_CID PNP0D40` device test, IPA/GSI
   windows unproven until device test.
3. Round-5 device caveats (lane audits): CAMP/JPGE/MPCS give an
   ACPI gap closure only — no camera capture without
   CAMS/CAMF/AVS0/VFE0 (VFE0 still deliberately absent, BW+CK);
   CAMP/JPGE/MPCS DT windows/IRQs are stock-DT traced, hence the
   validator SKIP-WARNs above; dbus modem/diag devices are
   header/`_DEP`-only firmware services (enumeration ≠ live
   modem services on device); charger populations deliberately
   unpicked (CH comment transplant records why); SSVC still
   absent (its lane owns it; QDIG+IPC0 now satisfy its dep).

## FD8-ready statement

`acpi/merged5/a71-merged5.dsl` is **FD8-ready as a candidate
input**: iasl 0 errors / 0 warnings, 0 duplicate namespace paths
(608 objects), merged4 additions-only preserved (PSUB, BTNS
3-pin transplant, SDC2 `_CID`, `_LPI`×8 spot-checked), all
build-snapshot fragments merged in order camp → vfe → dbus
(9 new devices, each once), JPGE `_DEP {CAMP,MMU0}` and MPCS
`_DEP {CAMP}` restored in the merged5 copy only, charger CH
comment-only transplant in (no device added, per patch), touch
CG pending (absent at every snapshot), checker v8 sha
`2c2c46a1…` stable across the harness run with merged4 and
merged5 both exit 0. It is **not yet in any FD** (FD lane owns
the rebuild). Folding touch in later is a recipe re-run, not a
merged5 defect fix.

## Files produced by this lane

- `acpi/merged5/a71-merged5.dsl` — merged5 candidate
- `scripts/test-merged5.py` — verify-mode harness (61 PASS / 0 FAIL, CI-LANDED-STRICT)
- `MERGE5-REPORT.md` — this file
- `logs/phase-merge5-inventory.log`, `logs/phase-merge5-build.log`,
  `logs/phase-merge5-final-inventory.log`, `logs/phase-merge5-iasl.log`,
  `logs/phase-merge5-harness.log`,
  `logs/phase-merge5-validator-merged4.log`,
  `logs/phase-merge5-validator-merged5.log`,
  `logs/phase-merge5-diff-merged4.log`

Scratch `tmp/phase-merge5/` removed at end of lane.
