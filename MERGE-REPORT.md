# Phase-merge rehearsal report — all fragments onto `a71-perfect.dsl`

Host-only rehearsal, no device. Candidate: `acpi/merged/a71-merged.dsl`
(1741 lines, 54 `Device(`). Harness: `scripts/test-merged-dsl.py`
(verify-mode, PASS). Logs: `logs/phase-merge-*.log`. No source DSL,
fragment, patch, README, Makefile or FD file was edited; every
resolution below lives only in the merged copy.

## Snapshot (start → final)

Start (`logs/phase-merge-inventory.log`): PRESENT `extra-wlan-bt.dsl`,
`extra-amss-deps.dsl`, `extra-gpu.dsl`, `patches/moorea-a71-subsys.patch`.
PENDING (agents still running, expected): `extra-pep0.dsl`,
`extra-power.dsl`, `extra-usb-sdc-fix.dsl`, `patches/a71-dsl-gpio-completion.patch`,
`patches/moorea-amss-subsys.patch`.

All five pending items landed during the rehearsal (hash-stable on
re-check). The merge was rebuilt to include them. **Final snapshot:
nothing pending** from the candidate set. Final hashes are recorded in
the inventory log's re-inventory block.

## Included / pending

| Item | Start | Final | In merged DSL? |
|---|---|---|---|
| `acpi/extra-wlan-bt.dsl` | present | present | yes, verbatim (UAR4, BTH0, AMSS>QWLN, COEX) |
| `acpi/extra-amss-deps.dsl` | present | present | yes, verbatim (RPEN, GLNK, IPC0, PILC, PDSR, TFTP, SSDD, RFS0) |
| `acpi/extra-gpu.dsl` | present | present | `_CLS` by replacement; MMU1 dropped (duplicate, below) |
| `acpi/extra-pep0.dsl` | pending | present | yes, trimmed (duplicate scopes/elements dropped, below); CPU `_LPI` kept |
| `acpi/extra-usb-sdc-fix.dsl` | pending | present | yes, verbatim (`Scope (\_SB.SDC2)` `_PRS`/`_SRS`) |
| `acpi/extra-power.dsl` | pending | present | yes, verbatim (intentionally empty — zero methods by design) |
| `patches/a71-dsl-gpio-completion.patch` | pending | present | yes, applied to merged copy (below) |
| `patches/a71-dsl-usb-sdc-fix.patch` | not in start set | present | no — obsolete on perfect base (below) |
| `patches/moorea-a71-subsys.patch` | present | present | n/a (Moorea INF patch; used by validator PSUB check) |
| `patches/moorea-amss-subsys.patch` | pending | present | n/a (Moorea INF patch: AMSS `SUBSYS_SEC07150` ×2) |

## Collisions and resolutions (merged copy only)

Base is `acpi/a71-perfect.dsl` throughout. 15 duplicate elements
dropped/replaced; no fragment file dropped wholesale.

| # | Collision | Resolution | Rationale |
|---|---|---|---|
| 1 | GPU fragment `MMU1` vs perfect `MMU1` (Device + `_CRS` addr `0x05040000`) | dropped fragment block, kept perfect | byte-equivalent semantics: HID `QCOM1409`, UID 1, `_DEP {PEP0}`, MMIO `0x05040000/0x10000`, IRQs 261/263/396–403 Level. Perfect already integrated it (PERFECT-AUDIT GPU row) |
| 2 | GPU `_CLS`: fragment `Package(0x03)` vs perfect `Package(0x04)` (same `GPU0._CLS` name) | apply-by-replacement: perfect line deleted, fragment `Scope (\_SB.GPU0)` inserted after `\_SB` close | exactly the fragment header's documented recipe; removes iasl remark 2106 |
| 3 | PEP0 fragment `PEP0._SUB` vs perfect | dropped fragment element | perfect `_SUB` returns `\_SB.PSUB`; fragment adds a literal-match branch with same result |
| 4 | PEP0 fragment `PEP0._CRS` vs perfect (same 8 IRQs) + extra IRQ 613 | dropped fragment element | 613 has no SM7150 evidence; PERFECT-AUDIT UNRESOLVED #7 stands |
| 5 | PEP0 fragment `PEP0.GEPT` vs perfect | dropped | both return 1 |
| 6 | PEP0 fragment `PEP0.ROST` vs perfect | dropped | identical `Name (ROST, Zero)` |
| 7 | PEP0 fragment `SPMI._CRS`/`CONF` vs perfect | dropped both | identical window `0x0C400000/0x02800000` + CONF bytes |
| 8 | PEP0 fragment `PMIC.PMCF` vs perfect | dropped | identical `{0x03,{0,1},{0x10,0x10},{4,5}}` |
| 9 | PEP0 fragment `PM01._CRS`/`_DSM` vs perfect | dropped both | identical IRQ `0x201` + `_DSM` semantics |
| 10 | PEP0 fragment `PMAP._STA`/`GEPT`/`_CRS` vs perfect | dropped all three | identical (`0x0B`, 2, `{0x79,0x00}`) |
| 11 | PEP0 fragment `Device (AGR0)` vs perfect | dropped fragment device | identical HID/`_PUR`/`_OST` |
| 12 | PEP0 `_DEP {PMIC}` | kept (new; perfect PEP0 had none) | no collision |
| 13 | PEP0 `NPUR, INTR, STND, CTPM, DCVS/PGDS, PPPP/PPPM, PRRP/PPRR, FPDP/FPMD, DPRF, DMRF, MPRF, MMRF, THTZ` | kept | new methods; `INTR/STND/DPRF/DMRF/MPRF/MMRF` return 0 and `THTZ` returns `0xFFFF` — fragment-marked stubs, kept as-is |
| 14 | CPU0–7 `_LPI` (×8) | kept verbatim | new on perfect (presence-only CPUs); DT latencies from fragment evidence. Partially addresses PERFECT-AUDIT #3 — FFixedHW addresses (`0xFFFFFFFF`, `0x40000003/4`) remain sister-pattern, residual risk flagged |
| 15 | USB-SDC `_PRS`/`_SRS` on SDC2 | kept verbatim | perfect SDC2 has no `_DIS`/`_PRS`/`_SRS`, so no duplicate and no 3141; `_PRS` returns current `_CRS` |

Non-collision notes:

- **QWLN `0x9A700000/0x180000`** kept verbatim from wlan fragment. It is
  an exact DTS reg base (validator PASS `addr-dts`) but trips the
  validator's crude reserved map (DRAM = `0x80000000+`). Dropped
  nothing: adjudicate the INVENTORY map vs the DTS window in the final
  integration lane, do not silently drop the WLAN window.
- **AMSS `_DEP` not expanded.** `extra-amss-deps.dsl` supplies the
  devices but does not modify AMSS, whose `_DEP` stays `{PEP0}` in the
  merged copy. Expanding it to the sister list
  (GLNK/PILC/RFS0/RPEN/SSDD) is a final-integration decision for the
  fragment owners, not a merge collision.
- **Power fragment premise is stale but result stands.** It concluded
  "no methods" partly because ABD/PEP0-Field did not exist in old
  `a71.dsl`; perfect now has ABD, but the PEP0 episode Field (FLD0)
  still does not. Zero methods merged; revisit per its header.

## GPIO patch verdict

`patches/a71-dsl-gpio-completion.patch` (vs old `a71.dsl`, 2 hunks,
UFS0 only) landed mid-run. Dry-run on the merged copy
(`logs/phase-merge-gpio-patch.log`): **both hunks apply, offset +229
lines only, no fuzz, no hand-fixes**. Applied to the merged copy only
(UFS0 `_DEP {PEP0,GIO0}` + TLMM119 reset `GpioIo`). The feared rebase
conflict did not materialize: perfect changed GIO0's base
(`0x03500000`→`0x03400000`, len `0x300000`→`0x00DC2000`, added `OFNI`)
but the patch touches only UFS0, whose context is unchanged
old→perfect.

Companion patch `patches/a71-dsl-usb-sdc-fix.patch` dry-run on merged
copy (`logs/phase-merge-usbpatch.log`): hunk 1 FAILS (expected —
perfect already removed the `_DIS` line it deletes), hunk 2
(comment-only USB0 IRQ trace) applies at offset. **Not applied**:
obsolete on the perfect base; final integration may add the comment
if wanted. The `_PRS`/`_SRS` fragment alone is sufficient.

## iasl result

`logs/phase-merge-iasl.log`: **0 Errors, 0 Warnings, 71 Remarks**
(perfect base: 0/0/57). Remark codes: `2089`×2 (pre-existing),
`2120`×30 + `2173`×35 (sister-style named objects in `_CRS` methods —
5 new `_CRS` from wlan/amss fragments, CTPM), `2146`×4 (THTZ stub
unused Arg0–3). Remark 2106 (`_CLS` length) gone via collision #2.
AML: 403 named objects. Harness `scripts/test-merged-dsl.py`: PASS
(iasl 0/0, 0 duplicate paths among 377 objects, all fragment devices
present, `SEC07150` PSUB, SDC2 `_PRS`/`_SRS`, CPU `_LPI`×8, GPIO
patch applied). Log: `logs/phase-merge-harness.log`.

## Validator delta (`scripts/check-acpi.py`)

With Moorea tables (`--moorea`, Silicium-ACPI@d95abf4 clone borrowed
read-only from `tmp/phase-moorea/`; old-base rerun reproduces the
documented baseline exactly):

| Run | pass | fail | warn |
|---|---|---|---|
| old `acpi/a71.dsl` (documented + rerun) | 27 | 12 | 16 |
| merged `acpi/merged/a71-merged.dsl` | **34** | **11** | **22** |

Without a Moorea dir (default): old 12/1/6 → merged 18/1/13 (same
delta shape). Logs: `logs/phase-merge-validator-{old,merged}*.log`.

FAIL swap (12→11): old iasl-warning FAIL (3141, SDC2 `_DIS`) gone;
IORT `\_SB.AMSS.QWLN` now present (wlan fragment resolves 1 of 11);
new FAIL is QWLN `0x9A700000` reserved-map hit (above). Remaining
10 IORT absent refs: ADSP.ADCM, ARPC, GPU0.AVS0, IPA, JPGE, NPU0,
QDSS, QUP, USB0, USBA.

WARN +6: +3 `addr-unmatched` (SPMI arbiter window, GIO0 stock
`0x03400000` vs mainline bank bases, QWLN `0x0C250000`), +4
`irq-unmatched` (SPI2/I2C3/SP07/UAR4 GENI IRQs from stock FDT, absent
from mainline dtsi), −1 `moorea-absent-dsdt` (MMU1 `0x05040000` now
has a DSDT node). PASS +7: iasl, MMU1/UAR4/QWLN addr-dts, AMSS.QWLN
namepath. Devices 25→46 top-level, `Memory32Fixed` 9→18, IRQs 94→136.

## Integration recipe for final integration

Base file: **`acpi/a71-perfect.dsl`** (never old `a71.dsl`). All
fragments were written against old `a71.dsl`; rebase each as follows,
then re-run `iasl` + `scripts/check-acpi.py --strict` (expected to
still fail on remarks, QWLN reserved-map, and 10 IORT refs — see
blockers; those are not merge defects).

1. **gpu**: edit `GPU0._CLS` `Package(0x04)` → `Package(0x03)` in
   place (or keep merged copy's Scope-after-`\_SB` form). Nothing
   else — perfect already carries the fragment's MMU1.
2. **gpio patch**: `patch -p1` applies offset-only onto perfect (and
   onto merged). No rebase work needed.
3. **usb-sdc**: insert `extra-usb-sdc-fix.dsl` verbatim (Scope form).
   Skip `a71-dsl-usb-sdc-fix.patch` (hunk 1 obsolete on perfect;
   hunk 2 is comment-only).
4. **wlan-bt**: insert verbatim inside `\_SB`.
5. **amss-deps**: insert verbatim inside `\_SB` (before or after
   wlan-bt; dependency-first order preferred). Owner decision:
   expand `AMSS._DEP` beyond `{PEP0}`.
6. **pep0**: do not insert verbatim. Port only: `PEP0._DEP`, the
   `NPUR`…`THTZ` method block, and CPU0–7 `_LPI` scopes. Drop the
   duplicate elements in collision rows 3–11. Better: rebase the
   fragment file itself against perfect in its owning lane.
7. **power**: nothing to insert (empty by design).
8. **INF patches**: apply both `moorea-a71-subsys.patch` and
   `moorea-amss-subsys.patch` to Moorea INFs (validator PSUB check
   reads only the first).

Include order in one DSDT (as rehearsed): wlan-bt, amss-deps,
usb-sdc-fix, power (comments), pep0-trimmed, then GPU `_CLS` Scope
after `\_SB` if the in-place edit (step 1) is not preferred.

## Remaining blockers (unchanged drivers, none introduced silently)

1. **PEP thermal/power bodies** (PERFECT-AUDIT #4): `THTZ` stub
   (`0xFFFF`), `INTR`/`STND` stubs, no TZ devices. Blocks any
   thermal claim.
2. **CPU `_LPI` residual risk** (#3): now present from pep0 fragment
   (DT latencies), but FFixedHW PSCI state encodings remain
   sister-pattern (`0x40000003/4`), not SM7150-proven.
3. **Fuel gauge/charger** (#2): no BAT1/BCL/charger devices.
4. **UCS0 pin104** (#8): stub kept; sister pin conflicts with A71
   fuel IRQ.
5. **BTNS 3-button map** (#5): single-entry map kept.
6. **PEP0 IRQ 613** (#7): dropped with duplicate `_CRS`; no SM7150
   evidence.
7. **QWLN reserved-map FAIL**: INVENTORY DRAM map vs DTS-proven WLAN
   window at `0x9A700000` — adjudicate before `--strict` can pass.
8. **IORT 10 absent refs** + CSRT/FACP/MCFG Moorea issues from
   ACPI-CHECK.md (unchanged).
9. **Remarks gate**: 71 remarks (2120/2173 style + 2146 THTZ stub)
   block a 0-remark `--strict` pass.

## Files produced by this lane

- `acpi/merged/a71-merged.dsl` — merged candidate (this artifact)
- `scripts/test-merged-dsl.py` — verify-mode harness (PASS)
- `MERGE-REPORT.md` — this file
- `logs/phase-merge-inventory.log`, `logs/phase-merge-iasl.log`,
  `logs/phase-merge-harness.log`, `logs/phase-merge-gpio-patch.log`,
  `logs/phase-merge-usbpatch.log`,
  `logs/phase-merge-validator-old.log`,
  `logs/phase-merge-validator-old-moorea.log`,
  `logs/phase-merge-validator-merged.log`,
  `logs/phase-merge-validator-merged-moorea.log`

Scratch `tmp/phase-merge/` removed at end of lane.
