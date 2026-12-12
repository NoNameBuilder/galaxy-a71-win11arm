# ACCFIX1 audit — merged8 DSDT discrepancies fixed by `patches/merged8-fixes.patch`

Lane ACCFIX1 (supersedes ACPIDEEP1; its scratch `tmp/phase-acpideep1/` removed, see §6). LIGHT only: NO EMULATION/QEMU, NO EDK2 build. `iasl` used only because already installed (`/usr/bin/iasl`, ACA 20251212) to regenerate AMLs from scratch copies (§4); checker also runs it internally as before. Python stdlib only, `nice -n 10`, ≤60s/run. **Originals never edited in place** — fix exists only as unified diff + scratch copies. Deliverables only: this audit, `patches/merged8-fixes.patch`, `scripts/test-accfix1.py`, `logs/phase-accfix1-*.log`.
FIXED_DISCREPANCIES 3
**Verdict: 3 proven discrepancies fixed (D1 LLC IRQ614, D2 BAME IRQ199, D3 QWLN window2), 3 one-line deletions, no other DSL change. Checker on patched copy: rc0 `SUMMARY pass=74 fail=0 warn=38` (before rc0 `pass=74 fail=0 warn=45`; warn −7, exactly the 7 lines those resources caused). Regenerated patched AML 16327B; regenerated original AML matches the briefed shipped AML byte-for-byte in size+sha (16357B, `76b4f20f…68b`).**

## 0. Sources / re-check this lane

- DSL: `acpi/merged8/a71-merged8.dsl` 161791B sha256 `4109e684e25d4f231651739b20a1c625d8bd8737fc03b4eb548eb0c7f4aba4d4` (unchanged on disk; patch is a file, not applied to it).
- Checker: `scripts/check-acpi.py` sha256 `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057` (live sha matches briefed). **Before (this lane, live): rc0 `SUMMARY pass=74 fail=0 warn=45` / `RESULT PASS`** (`logs/phase-accfix1-checker-before.log`) — matches expected rc0 74/0/45 exactly.
- DT ground truth trees: mainline `sm7150.dtsi` + `sm7150-samsung-a71.dts`, stock overlay r07, stock `sdmmagpie*.dtsi` incl. included `sdmmagpie-qupv3.dtsi`, `sdmmagpie-pinctrl.dtsi`, `sdmmagpie-coresight.dtsi`, `pm6150.dtsi` (checker pools + lane greps; same evidence base as ACPIDEEP1 §0).
- Python re-check this lane (`logs/phase-accfix1-recheck.log`, rc0): HID_count 88, UID_count 55; `_HRV` = `0x0001,0x0001,0x7C,0x0001` (MMU0/MMU1/GPU0/LLC); `_PS0/_PR0` methods 0, only `PowerResource (WRST)` defined; IRQ count 159, max 639, `irq_gt919 0`; UAR4/UARD/PRTC have `_STA`, UFS0 none (=ACPI default present, board DT `&ufs_mem_hc status="okay"`). No new proven discrepancies beyond D1–D3: HID/UID duplicates none (checker `PASS duplicate`), _HRV has no DT `version` field to contradict, CPAS SPI459 stock-clear, SPI2/I2C3/GIO0/QGP/SPMI clear via included files (ACPIDEEP1 §2 carried as evidence). Zero-discrepancy path NOT taken: 3 proven, patch below.

## 1. Discrepancy table (both-side quotes) → fix

| ID | DSL side (file:line) | DT side (file:line) | Fix in patch |
|---|---|---|---|
| D1 LLC IRQ | `a71-merged8.dsl:3015` `Memory32Fixed (ReadWrite, 0x09600000, 0x00050000)`; `:3016` `Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x00000266 }` (614 = SPI582+32) | `sm7150.dtsi:2479-2485` `system-cache-controller@9200000 { compatible="qcom,sm7150-llcc"; reg=<0 0x09200000…>,<0 0x09280000…>,<0 0x09600000 0x50000>; reg-names="llcc0_base","llcc1_base","llcc_broadcast_base" }` — no `interrupts`. Stock `sdmmagpie.dtsi:1507-1512` `qcom,llcc@9200000` also no `interrupts`. `\b582\b` 0 hits in all searched DT files. Base itself matches DT reg3 exactly. | Delete `:3016` Interrupt line only. Memory window (clear) kept. |
| D2 BAME IRQ | `a71-merged8.dsl:2955` `Memory32Fixed (ReadWrite, 0x06064000, 0x00015000)`; `:2956` `Interrupt (…) { 0x000000C7 }` (199 = SPI167+32) | Owner `sdmmagpie-coresight.dtsi:105-126` `tmc_etr: tmc@6048000 { reg=<0x6048000 0x1000>,<0x6064000 0x15000>; reg-names="tmc-base","bam-base"; interrupts=<GIC_SPI 270 …>; }` — sole DT IRQ is SPI270. `\b167\b` in stock = only `sdmmagpie-gpu.dtsi:519 qcom,speed-bin=<167>`; no node owns SPI167. Base matches `bam-base` reg exactly. | Delete `:2956` Interrupt line only. Memory window (clear) kept. |
| D3 QWLN window2 | `a71-merged8.dsl:1497-1499` `Memory32Fixed … 0x18800000/0x00800000`, `0x0C250000/0x00000010`, `0x9A700000/0x00180000`; IRQs 446–457 | Windows 1+3 and IRQs clear: `sdmmagpie.dtsi:2714-2730` icnss regs + SPI414–425, `sm7150.dtsi:2752,2755` same; window3 = reserved `wlan-msa@9a700000`. `c250000` 0 hits in `sdmmagpie*.dtsi`, `sm7150.dtsi`, board DTS, overlay. | Delete `:1498` `0x0C250000` Memory32Fixed line only. Other windows/IRQs kept. |

## 2. Patch (`patches/merged8-fixes.patch`, sha256 `4ad0b0854ee54999d592e3ee5471dfb8af6059220fbc60e374a47e619b61872f`, 3 hunks, deletions only)

```diff
--- a/acpi/merged8/a71-merged8.dsl
+++ b/acpi/merged8/a71-merged8.dsl
@@ -1495,7 +1495,6 @@
                 Name (RBUF, ResourceTemplate ()
                 {
                     Memory32Fixed (ReadWrite, 0x18800000, 0x00800000)
-                    Memory32Fixed (ReadWrite, 0x0C250000, 0x00000010)
                     Memory32Fixed (ReadWrite, 0x9A700000, 0x00180000)
                     Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                     { 0x01BE }
@@ -2953,7 +2952,6 @@
             Name (RBUF, ResourceTemplate ()
             {
                 Memory32Fixed (ReadWrite, 0x06064000, 0x00015000)
-                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x000000C7 }
             })
             Return (RBUF)
         }
@@ -3013,7 +3011,6 @@
             Return (ResourceTemplate ()
             {
                 Memory32Fixed (ReadWrite, 0x09600000, 0x00050000)
-                Interrupt (ResourceConsumer, Edge, ActiveHigh, Exclusive, ,, ) { 0x00000266 }
             })
         }
     }
```

Rationale per hunk: align DSL `_CRS` to DT ground truth by removing the unsupported resource claim; no replacement IRQ/window invented (DT offers none for SPI582/SPI167/`0x0C250000`). Skipped: adding DT-side nodes or firmware routing — out of lane scope (DSL patch only); add only if a DT/firmware source for those resources surfaces.

## 3. Checker before → after (patched copy in scratch only)

| Run | Input | rc | SUMMARY | RESULT |
|---|---|---|---|---|
| Before | `acpi/merged8/a71-merged8.dsl` (original, untouched) | 0 | `pass=74 fail=0 warn=45` | PASS |
| After | scratch copy with patch applied (`tmp/phase-accfix1/tree/…`, removed at cleanup) | 0 | `pass=74 fail=0 warn=38` | PASS |

Logs: `logs/phase-accfix1-checker-before.log`, `logs/phase-accfix1-checker-after.log`. Fails before 0 → after 0 (patch introduces no FAIL). Warn 45→38 (−7): gone are `addr-unmatched QWLN 0x0c250000`, `irq-unmatched BAME/LLC`, `irq-trigger SKIP BAME/LLC`, `irq-complete SKIP BAME/LLC`. DSL counts move exactly as the deletions predict: `mem32=38→37`, `irqs=159→157` (checker INFO lines). Remaining 38 warns are pre-existing checker-pool coverage gaps already resolved/cleared in ACPIDEEP1 §2–§3 (e.g. BAME `addr-unmatched` persists because checker pool lacks `sdmmagpie-coresight.dtsi`; base is clear via that file — not a discrepancy, not patched).

## 4. AML delta (iasl already installed; scratch only, binaries not delivered)

Command (both): `iasl -vw 6035 -p DSDT a71-merged8.dsl` in scratch subdirs, `nice -n 10 timeout 60`. `-vw 6035` = same suppression checker uses (`scripts/check-acpi.py:797`): pre-existing Error 6035 `_HID suffix must be all hex digits` on `TAS256X` (`:908`) is unrelated to D1–D3 and untouched; plain `iasl` fails rc255 on it for both original and patched (first attempt, superseded logs overwritten by flagged runs).

| AML (scratch) | iasl rc | Size | sha256 |
|---|---|---|---|
| Original DSL regen | 0 | 16357 B | `76b4f20fedc3b950a08fdddec544acc7397a7f6a841b3471f7a0dcd66dc9e68b` |
| Patched DSL regen | 0 | 16327 B | `801873cae236f0475ebfafe332b08dfb33829aab3751806ee5c92b81cdaa23dc` |

Original regen size+sha exactly match the briefed shipped merged8 AML (16357B `76b4f20f…68b`) — independent confirmation the patched source is that AML's source. **AML delta: 16357→16327 (−30 B), 301 opcodes / 695 named objects unchanged, 0 errors both.** Logs: `logs/phase-accfix1-iasl-orig.log`, `logs/phase-accfix1-iasl-patched.log` (`Compilation successful. 0 Errors, 0 Warnings, 99 Remarks`). AMLs kept only in scratch, deleted at cleanup; values reported here only.

## 5. Harness / seed

`scripts/test-accfix1.py` (stdlib, `nice -n 10`, ≤60s): asserts audit tokens (`FIXED_DISCREPANCIES 3`, before/after SUMMARYs, AML sizes+shas, patch sha, D1/D2/D3) + patch-file deletion tokens; applies `patches/merged8-fixes.patch` with `patch -p1` to a fresh scratch copy (`tmp/phase-accfix1/harness-tree/acpi/merged8/a71-merged8.dsl`), asserts the 3 resources absent, runs checker on the patched copy asserting rc0 + `SUMMARY pass=74 fail=0 warn=38`. Harness scratch self-cleans (tree removed; scratch dir removed if empty).
- Normal: PASS rc0 (`logs/phase-accfix1-harness.log`).
- Seed `--seed`: copies audit to `tmp/phase-accfix1/seed-audit.md`, flips `FIXED_DISCREPANCIES 3`→`4`, token check FAILs, rc1 (`logs/phase-accfix1-seed.log`); seed file self-cleans.
- Post-cleanup rerun: normal PASS + seed FAIL again (`logs/phase-accfix1-harness-postclean.log`, `logs/phase-accfix1-seed-postclean.log`), then final scratch removal verified absent (`logs/phase-accfix1-cleanup-final.log`, `SCRATCH_ABSENT_OK`).

## 6. Cleanup / scope notes

Originals untouched (`acpi/merged8/a71-merged8.dsl` sha unchanged §0; patch file is the only change carrier). Scratch `tmp/phase-accfix1/` and superseded-lane scratch `tmp/phase-acpideep1/` both removed and verified absent (§5 final log covers both). Prior-lane `logs/phase-acpideep1-*.log` and `ACPIDEEP1-AUDIT.md` on disk are superseded-lane artifacts, not ACCFIX1 deliverables. No EDK2 build, no emulation, no AML binary delivered.
