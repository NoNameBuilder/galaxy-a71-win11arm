# Phase-merge4 report — round 4 onto `acpi/merged3/a71-merged3.dsl`

Host-only, no device. Candidate: `acpi/merged4/a71-merged4.dsl`
(2805 lines, sha256 `e044df831bb59b2df2bb385270d0947dc01ac3d9a3e709327edbd46e447db9b9`).
Harness: `scripts/test-merged4.py` (stdlib verify-mode, **97 PASS / 2 FAIL**,
`logs/phase-merge4-harness.log`) — both FAILs are the checker-v7 validator
checks below (honest FAIL, root-caused; every merged4 DSL check passes).
Build was Python in `tmp/phase-merge4/` (removed at end of lane); logs:
`logs/phase-merge4-*.log`. No source DSL, fragment, patch or checker was
edited; every resolution lives only in the merged4 copy.
Recipe: merged3 copy → BTNS BP manual transplant → pep0-lpi no-op verify →
fragments inserted before the `\_SB` close in this order: adspcdsp,
auds-clean (present at build; supersedes auds), ipa, bam, rmnt
(present at build). vfe/dbus absent at build snapshot → not inserted.

## Snapshot (start / build / final recheck)

Three snapshots because parallel lanes landed files mid-run
(`logs/phase-merge4-inventory.log` start, `phase-merge4-inventory-build.log`
build moment, `phase-merge4-final-inventory.log` final):

| File | Start | Build | Final |
|---|---|---|---|
| `acpi/merged3/a71-merged3.dsl` (base, 2240 lines, sha `07418191…`) | present | present | present |
| `acpi/extra-adspcdsp.dsl` (sha `bfb2d580…`) | present | present | present |
| `acpi/extra-auds.dsl` (sha `7c7aa11d…`) | present | present (superseded) | present (superseded) |
| `acpi/extra-auds-clean.dsl` (CC lane) | **MISSING** | **PRESENT** sha `0c4ced81b865b5f15735766b6d386989b33028a807c929e24603040f72b84b0d`, 81 lines | present, same sha |
| `acpi/extra-ipa.dsl` (sha `83e2e40e…`) | present | present | present |
| `acpi/extra-bam.dsl` (sha `bf126ff7…`) | present | present | present |
| `acpi/extra-vfe.dsl` (BW lane) | **MISSING** | **MISSING** → PENDING | PRESENT sha `23ad4bcf…`, 127 lines (landed after build; pending re-merge) |
| `acpi/extra-rmnt.dsl` (BY lane) | **MISSING** | **PRESENT** sha `203d5e2864dde9538c2f24485e3f443d4d47a048b7f8c7d137772a8853373a8d`, 108 lines | present, same sha |
| `acpi/extra-dbus.dsl` (BZ lane) | **MISSING** | **MISSING** → PENDING | MISSING |
| `acpi/extra-pon-win.dsl` (sha `023f350e…`) | present | present (**not inserted**, below) | present |
| `patches/btns-pon-complete.patch` (BP, sha `60c9c85a…`) | present | present | present |
| `patches/pep0-lpi-fix.patch` (BI, sha `3a3de7fb…`) | present | present | present |

- `scripts/check-acpi.py` sha256 at start, at build, at harness and at
  final recheck: **`ac4d5fe120730e63a3391e4c41b82cada03ab807741dfcd3244c229a38c43d6b`**
  (v7, identical throughout — no concurrent-edit drift). All validator
  numbers below are that version, run as-is (default mode).
- Timeline note: `extra-auds-clean.dsl` (CC) and `extra-rmnt.dsl` (BY)
  landed between the start snapshot and the build; the build-time
  recheck caught both and they were included per the snapshot rule.
  `extra-vfe.dsl` (BW) landed after the build (present only at final
  recheck) and `extra-dbus.dsl` (BZ) never landed: both **PENDING**.

## Included / omitted

| Item | In merged4? |
|---|---|
| `extra-adspcdsp.dsl` | yes, verbatim (ARPC, ADSP `QCOM141D`, CDSP `QCOM1423`) |
| `extra-auds-clean.dsl` | yes, verbatim (AUDS `QCOM14D2`, QSM `QCOM1420`, SEN2 `QCOM149F`/`_CID QCOM146C`, full `_DEP {IPC0,ADSP,ARPC}`) — supersedes `extra-auds.dsl` |
| `extra-auds.dsl` | **not inserted** (clean lane present at build; clean = auds minus ARPC + full SEN2 `_DEP`) |
| `extra-ipa.dsl` | yes, verbatim (GSI `QCOM1483`, TREE `QCOM1476`, IPA `QCOM1470`) |
| `extra-bam.dsl` | yes, verbatim (BAM1/BAME `QCOM140A`, QGP0/QGP1 `QCOM1493`, LLC `QCOM148C`) |
| `extra-rmnt.dsl` | yes, verbatim (RMNT `QCOM14A1`, MBRG `QCOM1407`, RMAT `QCOM1408`, CCID `QCOM14A7`, GPS `QCOM1472`, RVRM `QCOM14A8`) — present at build snapshot |
| `extra-vfe.dsl` | **PENDING** — absent at start + build (landed after build, final recheck only) |
| `extra-dbus.dsl` | **PENDING** — absent at start, build and final recheck |
| `extra-pon-win.dsl` | **not inserted** — BP patch integrated supersedes it (task rule); BP BTNS transplant below carries pins 0/1 + pin2 |
| BTNS BP (`btns-pon-complete.patch`) | yes, **manual transplant** in merged4 copy only (below) |
| pep0-lpi-fix (BI) | **skipped, verified no-op** (below) |

## Manual transplants list

1. **BTNS BP transplant** (`logs/phase-merge4-build.log`): BP patch is vs
   perfect3. Dry-run vs perfect3: rc=0 (clean). Dry-run vs merged3 copy:
   rc=1, both hunks FAILED (merged3 BTNS already carries the
   `a71-dsl-btns-complete` single-pin PullUp transform) → manual transplant
   in merged4 copy only, extracted mechanically from the patch file's
   added/context lines (build asserts 11 comment + 9 `_CRS` lines +
   4 `_DSD` entries):
   - preceding comment block → BP 11-line comment (pins 0/2/1 rationale),
     preceded by a `MERGED4: BTNS manual transplant …` marker line;
   - `_CRS` single `GpioInt … PullUp { 2 }` → 3 GpioInts in order:
     pin `0x0000` ActiveBoth/ExclusiveAndWake/PullDown,
     pin `0x0002` ActiveLow/ExclusiveAndWake/**PullUp**,
     pin `0x0001` ActiveBoth/Exclusive/PullDown (all `\_SB.PM01`);
   - `_DSD` `Package (0x01)` single entry → `Package (0x04)` with the 4 BP
     entries (`{Zero,One,Zero,One,0x0D}`, `{One,Zero,One,One,0x81}`,
     `{One,One,One,0x0C,0xE9}`, `{One,0x02,One,0x0C,0xEA}`).
   Old single-entry `_DSD` and old btns-complete comment are gone
   (harness asserts). Semantics caveat is BP's own: pin0=KPDPWR is
   corpus inference (15/15 sisters, PM01 `_DSM1 {0,1}`), no Qualcomm text
   names it on 7150; worst case inert (BTNSPON-AUDIT).
2. **Header**: merged3 header block replaced with a merged4 header
   (base merged3 sha, BP transplant note, pep0-lpi skip note, actual
   fragment order/pending list at build). Original perfect3 header text
   follows unchanged.

No other hand edits. In particular the auds original-path fallback
(remove ARPC Device in copy) was **not needed**: the CC clean fragment
already carries that dedup.

## Collisions

| Collision | Resolution in merged4 copy |
|---|---|
| ARPC emitted by both `extra-adspcdsp.dsl` (BS, first) and `extra-auds.dsl` (BV) | **Resolved by CC clean lane**: `extra-auds-clean.dsl` (present at build) has ARPC removed; BS ARPC (identical `_DEP {MMU0,GLNK,SCM0}` + `_HID QCOM1460`, plus sister `_SUB` Alias BV lacks) is the sole copy. ARPC exactly once (harness). Had clean been absent, the auds-copy ARPC-removal fallback was staged in the build recipe and would have applied (logged manual). |
| SEN2 `_DEP` trimmed `{IPC0,ARPC}` (BV, compiles vs merged3 alone) vs full `{IPC0,ADSP,ARPC}` (sister) | **Full form kept** — clean fragment restores it, and ADSP (from adspcdsp, inserted earlier) + ARPC (BS copy) both resolve. Trimmed form absent (harness asserts both directions by marker). |
| BTNS BP patch context vs merged3 btns-complete BTNS | Manual transplant (above); patch dry-run FAILED both hunks vs merged3 (rc=1), clean vs perfect3 (rc=0). |
| pep0-lpi-fix patch vs merged3 `_LPI`×8 | **No-op skip verified**: patch adds 16 lines, all `//` comments, 0 deletions, 0 code lines (`logs/phase-merge4-build.log`; harness re-asserts). Nothing to apply; `_LPI`×8 unchanged. |
| Any other fragment device vs merged3 | None: build asserts every fragment `Device` name absent from merged3 before insert (all 20 new devices: ARPC/ADSP/CDSP/AUDS/QSM/SEN2/GSI/TREE/IPA/BAM1/BAME/QGP0/QGP1/LLC/RMNT/MBRG/RMAT/CCID/GPS/RVRM absent; only BTNS pre-existed). Final scan: 566 objects, 0 duplicates (`logs/phase-merge4-harness.log`, seed duplicate detected). |

Delta vs merged3 (`logs/phase-merge4-diff-merged3.log`,
`phase-merge4-diffsummary.log`): +592/−27 lines, net +565, 4 hunks
(header, BTNS comment, BTNS `_CRS`/`_DSD`, fragment block tail).
Nothing else changed.

## iasl result

`logs/phase-merge4-iasl.log`: **0 Errors, 0 Warnings, 85 Remarks**
(merged3 0/0/69; +16 remarks are the new `_CRS` named-object remarks per
fragment precedent). Harness: PASS — iasl 0/0, AML produced, 0 duplicate
paths among 566 objects (seed detected), every build-snapshot fragment
device present once with HID/window checks, BTNS pins `[0x0000, 0x0002,
0x0001]` in order with PullUp×1/PullDown×2, inherited SDC2 `_CID
PNP0D40` once and CPU `_LPI`×8.

## Validator before/after (`scripts/check-acpi.py` v7 sha256 `ac4d5fe1…`, default mode, run as-is)

| Run | Exit | pass | fail | warn |
|---|---|---|---|---|
| merged3 (base) | 0 | 51 | 0 | 21 |
| **merged4** | **1** | **62** | **2** | **38** |

Exact merged4 FAIL lines (`logs/phase-merge4-validator-merged4.log`):

```
FAIL irq-complete missing-_SB.GSI ACPI=[343] SPI=[311] expected-n=2 actual-gic-n=1 source-set=stock:sdmmagpie.dtsi nodes=[ipa_hw: qcom,ipa@1e00000 (sdmmagpie.dtsi:2760)]
FAIL irq-complete missing-_SB.IPA ACPI=[464] SPI=[432] expected-n=2 actual-gic-n=1 source-set=mainline:sm7150-samsung-a71.dts nodes=[ipa: ipa@1e40000 (sm7150-samsung-a71.dts:896)]
```

Root cause (checker §5e, `scripts/check-acpi.py:1001-1092`): the checker
maps each ACPI device to DT nodes by MMIO base and requires the exact
direct-GIC IRQ set of the matched node on that one device. GSI base
`0x1E04000` matches stock `ipa_hw` (expected `{343, 464}`); IPA base
`0x1E40000` matches mainline `ipa@1e40000` (expected `{343, 464}`).
The fragment instead **splits** the pair's interrupts across the two
devices, as both sisters do (surya IPA IRQ `0x157`=343, GSI IRQ
`0x1D0`=464; IPA-AUDIT.md) and as the DT interrupt names say (mainline
`ipa` node: SPI311 EDGE_RISING "ipa" :908, SPI432 LEVEL_HIGH "gsi"
:909): IPA carries 343/Edge, GSI carries 464/Level (DT trigger wins over
sister Edge). Each device is therefore flagged "missing" the other's
IRQ. The checker has no split-device exception for two ACPI devices
sharing one DT node's interrupt list.

Disposition: **not fixed in the DSL** (adding both IRQs to both devices
would double-claim interrupts and contradict IPA-AUDIT + BU lane +
`scripts/test-ipa-acpi.py:310-312`; swapping them would contradict the
DT names) and **not fixed in the checker** (out of lane scope; v7 sha
unchanged). This is a checker-model vs fragment-model disagreement for
the checker/FD owner to adjudicate (split-aware mapping or recorded
waiver). The harness FAILs honestly on exactly these two checks; all
other 62 validator checks pass or warn.

## Pending / blockers

Pending inputs:

1. **`acpi/extra-vfe.dsl` (BW)** — absent at start + build snapshots,
   present at final recheck (landed after build). Fold into a round-5
   re-merge (same recipe; harness conditional INFO already handles its
   marker).
2. **`acpi/extra-dbus.dsl` (BZ)** — absent at start, build and final
   recheck. Same re-merge path when it lands.

Blockers owned elsewhere (none is a merged4 DSL defect):

1. **Validator irq-complete IPA/GSI split** (above) — FD7 gate until
   the checker owner adjudicates or waives. This is the one reason the
   harness verdict is FAIL despite iasl 0/0 and 97/97 DSL checks.
2. **FD rebuild** (FD lane): FD files untouched by this lane; merged4
   is the FD7 candidate input (below), not yet in any FD.
3. Standing merged3 blockers unchanged: `_TMP` bodies still stub `Zero`
   (no thermal protection from temperature), PEP stub bodies, no
   BAT1/charger, UCS0 pin104 stub, PEP0 IRQ 613 dropped, AMSS `_DEP`
   still `{PEP0}` only, iasl remarks gate (85 remarks block a 0-remark
   `--strict` pass), SVMJ sister contradiction, SDC2 `_CID PNP0D40`
   device test. (BI pep0-lpi is now adjudicated: comment-only no-op,
   no longer pending.)
4. Round-4 device caveats (lane audits): AUDS header-only gives no
   audio path alone (AUDS-AUDIT NO_DRV consequence); BAME/LLC IRQs
   untraced in DT (sister-agreed values, BAM-AUDIT); IPA/GSI DT windows
   vs sister apertures unproven until device test (IPA-AUDIT §3);
   BTNS pins 0/1 emulated-PON corpus inference (above). Enumeration ≠
   live clocks/vendors on device for any of these.

## FD7-ready statement

`acpi/merged4/a71-merged4.dsl` is **FD7-ready as a candidate input
conditional on the validator adjudication above**: iasl 0 errors /
0 warnings, 0 duplicate namespace paths (566 objects), all
build-snapshot fragments merged (adspcdsp, auds-clean with ARPC deduped
to the BS copy and SEN2 full `_DEP` restored, ipa, bam, rmnt), BTNS BP
3-pin transplant in with PullUp on pin2, pep0-lpi verified no-op skip,
checker v7 sha unchanged throughout. It is **not** unconditionally
FD7-ready: checker v7 exits 1 with the 2 `irq-complete` FAILs
(root-caused to its base-match exact-set model vs the sister/DT
IPA–GSI IRQ split), and vfe/dbus are pending inputs landed/absent after
the build snapshot. It is **not yet in any FD** (FD lane owns the
rebuild). Folding vfe/dbus in later is a recipe re-run, not a merged4
defect fix.

## Files produced by this lane

- `acpi/merged4/a71-merged4.dsl` — merged4 candidate
- `scripts/test-merged4.py` — verify-mode harness (97 PASS / 2 FAIL, both validator)
- `MERGE4-REPORT.md` — this file
- `logs/phase-merge4-inventory.log`, `logs/phase-merge4-inventory-build.log`,
  `logs/phase-merge4-final-inventory.log`, `logs/phase-merge4-build.log`,
  `logs/phase-merge4-iasl.log`, `logs/phase-merge4-harness.log`,
  `logs/phase-merge4-validator-merged3.log`,
  `logs/phase-merge4-validator-merged4.log`,
  `logs/phase-merge4-diff-merged3.log`, `logs/phase-merge4-diffsummary.log`

Scratch `tmp/phase-merge4/` removed at end of lane.
