# Phase-merge3 report — round 3 onto `acpi/perfect3/a71-perfect3.dsl`

Host-only, no device. Candidate: `acpi/merged3/a71-merged3.dsl`
(2240 lines, sha256 `0741819104512e9daf6be7a64b0452376f1c23017869ec2fff5a233b82072be9`).
Harness: `scripts/test-merged3.py` (stdlib verify-mode, 54 PASS / 0 FAIL,
`logs/phase-merge3-harness.log`). Build was Python in
`tmp/phase-merge3/` (removed at end of lane); logs:
`logs/phase-merge3-*.log`. No source DSL, fragment, patch, checker or
FD file was edited; every resolution lives only in the merged3 copy.
Recipe: patches on temp perfect3 copy first (GPIO, then BTNS), temp-copy
fragment patches (pep0-thtz, amss-pilc, subsys if present), pep0 trim
re-derived vs perfect3, then all fragments inserted before the `\_SB`
close in this order: wlan-bt, amss-deps, usb-sdc-fix, storage, power,
pep0-trimmed, thermal, abd, display, tmp, gpu-clean.

## Snapshot (start + mid-run recheck, `logs/phase-merge3-inventory.log`, `logs/phase-merge3-midcheck.log`)

Final build snapshot: everything in the round-3 set was PRESENT except
`patches/pep0-lpi-fix.patch` (MISSING at snapshot, midcheck, build and
final recheck → PENDING, below).

- Base `acpi/perfect3/a71-perfect3.dsl` (1069 lines, sha256 `9ce93a37…`),
  merged v2 `acpi/merged2/a71-merged2.dsl` (2193 lines).
- Fragments: `extra-wlan-bt`, `extra-amss-deps`, `extra-usb-sdc-fix`,
  `extra-storage` (new: POSITIVE SDC2 `_CID PNP0D40` Scope fragment),
  `extra-power` (comment-only), `extra-pep0`, `extra-thermal`,
  `extra-abd`, `extra-display` (comment-only), `extra-tmp`
  (comment-only), `extra-gpu-clean` (comment-only), `extra-gpu`
  (omitted, below).
- Patches: `a71-dsl-gpio-completion`, `a71-dsl-btns-complete`,
  `pep0-thtz-table`, `amss-pilc-subsys`, `subsys-complete` (see timeline
  note), plus `smmu-hrv-complete` / `gpu0-dod-complete` /
  `a71-dsl-cls-fix` / `a71-dsl-gpu0-crs` (in perfect3, not re-applied;
  `logs/phase-merge3-inbase.log`).
- `scripts/check-acpi.py` sha256 at snapshot, at validator time and at
  end: **`ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b`**
  (v7, identical throughout — no concurrent-edit drift). All validator
  numbers below are that version, run as-is (default mode).

Timeline note (BL lane): `patches/subsys-complete.patch` was ABSENT at
the first assembly snapshot/midcheck and landed mid-run; the harness
first run flagged `present=True`, so the build was re-run including it
(applies, comment-only — verdict table below). Final-build
snapshot/midcheck logs both record it PRESENT
(sha256 `116a362d…`). `patches/pep0-lpi-fix.patch` (BI lane) never
landed during this lane: absent at every recheck.

## Included / omitted

| Item | In merged3? |
|---|---|
| `extra-wlan-bt.dsl` | yes, verbatim (UAR4, BTH0, AMSS>QWLN, COEX) |
| `extra-amss-deps.dsl` | yes, verbatim + `amss-pilc-subsys` patch on temp copy (PILC `_SUB` alias) |
| `extra-usb-sdc-fix.dsl` | yes, verbatim (`Scope (\_SB.SDC2)` `_PRS`/`_SRS`) |
| `extra-storage.dsl` | yes, verbatim (new in round 3: `Scope (\_SB.SDC2)` `Name (_CID, "PNP0D40")`) |
| `extra-power.dsl` | yes, verbatim (comment-only, zero-scope by design) |
| `extra-pep0.dsl` | yes, trimmed vs perfect3 (below) + `pep0-thtz-table` patch on temp copy |
| `extra-thermal.dsl` | yes, verbatim (TZ1/3/5/9/15/18/40) |
| `extra-abd.dsl` | yes, verbatim (`PEP0.FLD0` Field over `ABD.ROP1`) |
| `extra-display.dsl` | yes, verbatim (comment-only zero-scope negative; harmless include) |
| `extra-tmp.dsl` | yes, verbatim (comment-only zero-scope negative) |
| `extra-gpu-clean.dsl` | yes, verbatim (comment-only, delta 0 vs perfect3) |
| `extra-gpu.dsl` | **omitted** (both blocks already in perfect3; GPU-CLEAN-AUDIT) |

## Collisions — v3 vs v2 (`MERGE2-REPORT.md` rows)

13 duplicate elements dropped in the merged3 copy, all in the pep0 trim,
re-derived against perfect3 (each dropped path verified present in
perfect3, `logs/phase-merge3-pep0trim.log`). No other collisions; no
manual patch hand-fixes.

| v2 row | Collision | v3 resolution |
|---|---|---|
| #1 | GPU fragment `MMU1` vs base | **N/A in v3**: perfect3 already carries MMU1 once; `extra-gpu.dsl` omitted, `extra-gpu-clean.dsl` (comment-only) included instead |
| #2 | GPU `_CLS` len-4 vs len-3 | **N/A in v3**: perfect3 has inline len-3 once (cls-fix in base); no trailing `Scope (\_SB.GPU0)` in merged3 |
| #3 | PEP0 `_SUB` | dropped fragment element (same as v2) |
| #4 | PEP0 `_CRS` (+ IRQ 613) | dropped (same as v2; 613 still has no SM7150 evidence) |
| #5 | PEP0 `GEPT` | dropped (same) |
| #6 | PEP0 `ROST` | dropped (same) |
| #7 | SPMI `_CRS`/`CONF` | dropped both (same) |
| #8 | PMIC `PMCF` | dropped (same) |
| #9 | PM01 `_CRS`/`_DSM` | dropped both (same) |
| #10 | PMAP `_STA`/`GEPT`/`_CRS` | dropped all three (same) |
| #11 | `Device (AGR0)` | dropped fragment device (same; base AGR0 kept, `NPUR` targets it) |
| #12–13 | PEP0 `_DEP`, `NPUR…THTZ`, CPU `_LPI`×8 | kept (same), incl. `S2ZN` + real `THTZ` dispatch from thtz-table patch; `_LPI`×8 verbatim (BI `pep0-lpi-fix` PENDING, below) |
| #15 | USB-SDC `_PRS`/`_SRS` | kept verbatim (same) |
| new | Storage `SDC2._CID PNP0D40` vs perfect3 | no collision: perfect3 SDC2 has no `_CID` at all; fragment adds exactly one (harness: `_SB.SDC2._CID` present, `PNP0D40` once) |
| new | Subsys comment block vs base | no collision: comment-only hunk, zero objects added |

Delta vs merged2 (`logs/phase-merge3-diff-merged2.log`): candidate
header, MMU0/MMU1 `_HRV` (inherited from perfect3: `Alias (\_SB.SVMJ,
_HRV)` → `Name (_HRV, 0x0001)` ×2), the storage fragment block, the
subsys comment block, and segment-marker renames. Nothing else.

## Patch verdicts (`logs/phase-merge3-{patches,fragpatches,inbase}.log`)

| Patch | Verdict |
|---|---|
| `a71-dsl-gpio-completion.patch` (vs old `a71.dsl`, UFS0) | **applied** to temp perfect3 copy: both hunks rc=0, offset +223 lines only, no fuzz/hand-fix (`patch` `.orig` backup from the offset removed in scratch) |
| `a71-dsl-btns-complete.patch` (vs perfect v1, BTNS) | **applied** to the GPIO-patched temp copy: both hunks rc=0, offset +31 lines, no hand-fix. Effect: BTNS `PullDown`→`PullUp` + vol-down/power comment. Semantics still unverified (BTNS-AUDIT) |
| `pep0-thtz-table.patch` (vs `extra-pep0.dsl`) | **applied** to temp copy of the fragment (exact, rc=0) before trimming; the patched `S2ZN`/`THTZ` block survives the trim (kept `NPUR…THTZ` segment) and its `\_SB.TZ*` references resolve against the included thermal fragment |
| `amss-pilc-subsys.patch` (vs `extra-amss-deps.dsl`) | **applied** to temp copy (exact, rc=0): PILC gains `Alias (\_SB.PSUB, _SUB)` |
| `subsys-complete.patch` (BL lane; vs `acpi/perfect2/a71-perfect2.dsl`) | **applied** to temp base copy (mirror path `acpi/perfect2/a71-perfect2.dsl`, both hunks — one comment hunk — rc=0, no offset). NEGATIVE verdict patch by its own header: zero GAP devices, comment block only; propagated into merged3 as that comment block. Absent at first assembly, landed mid-run, included on rebuild per exists+applies rule |
| `pep0-lpi-fix.patch` (BI lane) | **PENDING — absent** at snapshot, midcheck, build and final recheck; not included. CPU `_LPI`×8 therefore remain the sister-pattern fragment bodies (standing FFixedHW risk, below) |
| `a71-dsl-usb-sdc-fix.patch` (vs old `a71.dsl`, SDC2 `_DIS` drop) | **N/A — not applied**, proof: perfect3 `Device (SDC2)` contains no `Method (_DIS` and carries the comment `_DIS/_SRS/_PRS dropped: optional methods`; dry-run on temp patched base: rc=1, hunk 1 FAILED at 228 (the `_DIS` line it deletes is already gone), hunk 2 (comment-only USB0 IRQ trace) succeeds at offset +230. Same verdict as v1/v2 |
| `a71-dsl-cls-fix` / `a71-dsl-gpu0-crs` / `smmu-hrv-complete` | **in perfect3 base, NOT re-applied** (verified in-base: `_CLS` len-3 once, GPU0 `_CRS` MDSS+IRQ, MMU0/MMU1 `_HRV 0x0001` with zero `Alias (\_SB.SVMJ, _HRV)` anywhere; `logs/phase-merge3-inbase.log`, harness asserts) |
| `gpu0-dod-complete.patch` | **N-A comment-only no-op, not applied** (all 13 changed lines are `//` comments; `_DOD` stub unchanged, PERFECT3-AUDIT §1) |

## iasl result

`logs/phase-merge3-iasl.log`: **0 Errors, 0 Warnings, 69 Remarks**
(perfect3 base 0/0/58; merged2 0/0/69 — remark count unchanged by the
storage/subsys additions). Harness: PASS — iasl 0/0, 0 duplicate paths
among 454 objects (ThermalZone-aware scan; injected-duplicate seed
detected), all fragment paths present incl. SDC2 `_CID`, `SEC07150`
once, GPIO/BTNS/THTZ/PILC patch effects present, SDC2 `_DIS`-free,
MMU0/MMU1 `_HRV 0x0001`.

## Validator before/after (`scripts/check-acpi.py` v7 sha256 `ac4d5fe1…`, default mode, run as-is)

| Run | Exit | pass | fail | warn |
|---|---|---|---|---|
| perfect3 (base) | 0 | 43 | 0 | 16 |
| merged2 | 0 | 51 | 0 | 21 |
| **merged3** | **0** | **51** | **0** | **21** |

Merged2 and merged3 summaries are identical under checker v7: the
merge2-era ThermalZone-blind duplicate false-FAIL class (54 FAILs under
the old checker) is gone in v7 for both files. No FAIL lines on
merged3 (harness asserts exit 0 + fail=0 and would print exact lines).

## Pending / blockers

Pending input: **`patches/pep0-lpi-fix.patch` (BI lane) absent** —
every other round-3 fragment and patch was present at (final-build)
snapshot and is included or adjudicated above.

Outstanding, owned elsewhere (none is a merged3 DSL defect):

1. **BI LPI fix** (BI lane): when it lands, re-merge is the same
   recipe with the patch applied to the temp pep0 copy before trim,
   and the trim re-derived if it changes PEP0/CPU content. Until then
   CPU `_LPI`×8 stay sister-pattern (FFixedHW PSCI encodings
   `0x40000003/4` unproven on SM7150).
2. **FD rebuild** (FD lane): FD files untouched by this lane; merged3
   is the FD6 candidate input (below), not yet in any FD.
3. `_TMP` bodies still stub `Zero` (extra-tmp negative): OSPM sees
   0 K, no thermal protection can fire from temperature — unchanged
   safety caveat; `THTZ` dispatches trips for the 7 zones but reads
   no sensor. SDC2 `_CID PNP0D40` likewise needs a device test
   (generic inbox driver tolerating MSM SDCC behavior unproven;
   STORAGE-AUDIT.md).
4. Standing v2 blockers unchanged: PEP stub bodies
   (`INTR`/`STND`/`DPRF`/`DMRF`/`MPRF`/`MMRF` return 0), no
   BAT1/charger, UCS0 pin104 stub, BTNS single-entry `_DSD` semantics
   unverified, PEP0 IRQ 613 dropped, AMSS `_DEP` still `{PEP0}` only
   (expansion is an owner decision), iasl remarks gate (69 remarks
   block a 0-remark `--strict` pass), SVMJ sister contradiction
   (PERFECT3-AUDIT §6: `_HRV=0x0001` follows the INF, not the sisters;
   on-device Device Manager confirmation still required).

## FD6-ready statement

`acpi/merged3/a71-merged3.dsl` is **FD6-ready as a candidate input**:
iasl 0 errors / 0 warnings, 0 duplicate namespace paths, SEC07150,
all snapshot fragments and applicable patches merged (13 pep0 duplicate
elements dropped, GPU handled by the perfect3 base, USB-SDC patch
proven N/A, storage SDC2 `_CID PNP0D40` in, MMU0/MMU1 `_HRV 0x0001`
inherited from perfect3), and checker v7 exit 0 (51/0/21) on both
merged2 and merged3. It is **not yet in any FD** (FD lane owns the
rebuild). The one pending merge input is BI's `pep0-lpi-fix.patch`;
folding it in later is a recipe re-run, not a merged3 defect fix.

## Files produced by this lane

- `acpi/merged3/a71-merged3.dsl` — merged3 candidate
- `scripts/test-merged3.py` — verify-mode harness (54 PASS)
- `MERGE3-REPORT.md` — this file
- `logs/phase-merge3-inventory.log`, `logs/phase-merge3-inbase.log`,
  `logs/phase-merge3-patches.log`, `logs/phase-merge3-midcheck.log`,
  `logs/phase-merge3-fragpatches.log`, `logs/phase-merge3-pep0trim.log`,
  `logs/phase-merge3-build.log`, `logs/phase-merge3-iasl.log`,
  `logs/phase-merge3-harness.log`, `logs/phase-merge3-validator.log`,
  `logs/phase-merge3-diff-merged2.log`,
  `logs/phase-merge3-diffsummary.log`, `logs/phase-merge3-save.log`,
  `logs/phase-merge3-validator-{perfect3,merged2,merged3}.log`

Scratch `tmp/phase-merge3/` removed at end of lane.
