# A71DTSINC1-AUDIT — `sm7150-samsung-a71.dts` head/includes read + name delta

Lane A71DTSINC1. LIGHT: no builds, no device, no network, no QEMU. Python stdlib read/name-match only, `nice -n 10`, ≤30s. Scratch only `tmp/phase-a71dtsinc1/`, removed and verified absent (§5). DTS file read-only (size+sha spot §1).

Found file path verbatim (from A715FDTS1-AUDIT.md §1/§2): `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts`

Verdict: A71DTSINC-HEAD-NAMED — head lines 1–40 live, model/compatible MATCH A715FDTS1 (no drift), includes 11 (1 same-dir Y, 10 same-dir N), name delta E3 expected `sm7150-samsung-a715f.dts` vs found `sm7150-samsung-a71.dts` named below. No rename/copy executed.

## 1. Live file spot — size/sha (read-only)

| item | live actual |
|---|---|
| path | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| exists | Y |
| size | 59218 |
| sha256 | `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed` |
| total lines | 2454 |

Size 59218 matches A715FDTS1 §1 row 7 (59218) and DTSMAP1 E2 found size (59218).

## 2. Head lines 1–40 verbatim (cap 40, live re-read)

```text
1: // SPDX-License-Identifier: GPL-2.0-only
2: /*
3:  * Samsung Galaxy A71 (SM-A715F)
4:  *
5:  * Hardware values are taken from the Samsung/LineageOS downstream A71 device
6:  * tree (sm7150-sec-a71-eur-overlay-r06.dts, the overlay ABL applies on this
7:  * unit: androidboot.dtbo_idx=6; r06/r07 content is identical) and the stock
8:  * A71 boot image DTB.
9:  */
10:
11: /dts-v1/;
12:
13: #include <dt-bindings/clock/qcom,rpmh.h>
14: #include <dt-bindings/gpio/gpio.h>
15: #include <dt-bindings/iio/qcom,spmi-vadc.h>
16: #include <dt-bindings/input/linux-event-codes.h>
17: #include <dt-bindings/leds/common.h>
18: #include <dt-bindings/regulator/qcom,rpmh-regulator.h>
19: #include <dt-bindings/usb/pd.h>
20: #include <dt-bindings/sound/qcom,q6afe.h>
21: #include <dt-bindings/sound/qcom,q6asm.h>
22: #include <dt-bindings/thermal/thermal.h>
23: #include "sm7150.dtsi"
24:
25: / {
26: 	model = "Samsung Galaxy A71 (SM-A715F)";
27: 	compatible = "samsung,a71", "qcom,sm7150";
28: 	chassis-type = "handset";
29: 	/* Stock root IDs (ABL/bootloader checks). */
30: 	qcom,msm-id = <0x16d 0x00>;
31: 	qcom,board-id = <0x00 0x00>;
32:
33: 	/* Label required for Samsung ABL ufdt overlay fixups (dtc -@ adds a
34: 	 * phandle here, which dtschema aliases.yaml rejects: the one known
35: 	 * dtbs_check error for this DTB; harmless at runtime). */
36: 	aliases: aliases {
37: 		serial0 = &uart0;
38: 		/* Stock adapter numbering: SE0/SE7/SE9 = i2c0/i2c1/i2c2. */
39: 		i2c0 = &i2c0;
40: 		i2c1 = &i2c7;
```

Model/compatible vs A715FDTS1-AUDIT.md (§2 lines 1–2, §1 hit lines): MATCH, no headline drift.

| line | live verbatim (stripped) | A715FDTS1 verbatim | match? |
|---|---|---|---|
| 3 | `* Samsung Galaxy A71 (SM-A715F)` | ` * Samsung Galaxy A71 (SM-A715F)` (`sm7150-samsung-a71.dts:3`) | MATCH |
| 26 | `model = "Samsung Galaxy A71 (SM-A715F)";` | `model = "Samsung Galaxy A71 (SM-A715F)";` (`sm7150-samsung-a71.dts:26`) | MATCH |
| 27 | `compatible = "samsung,a71", "qcom,sm7150";` | `compatible = "samsung,a71", "qcom,sm7150";` (`sm7150-samsung-a71.dts:27`) | MATCH |

## 3. Includes — every `#include` line (actuals)

Count: **11** (lines 13–23, consecutive; no other `#include` in file, 2454 lines scanned). Target existence spot = same dir only (`/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/`), by name-match only: full relative (`dir/target`) exists Y/N and basename in same-dir listing Y/N. Angle `<dt-bindings/…>` targets are include-path names, not same-dir files — N here is spot result only, not a build-resolution claim.

| line# | target verbatim | full line verbatim | same-dir exists? (full / basename) |
|---|---|---|---|
| 13 | `<dt-bindings/clock/qcom,rpmh.h>` | `#include <dt-bindings/clock/qcom,rpmh.h>` | N / N |
| 14 | `<dt-bindings/gpio/gpio.h>` | `#include <dt-bindings/gpio/gpio.h>` | N / N |
| 15 | `<dt-bindings/iio/qcom,spmi-vadc.h>` | `#include <dt-bindings/iio/qcom,spmi-vadc.h>` | N / N |
| 16 | `<dt-bindings/input/linux-event-codes.h>` | `#include <dt-bindings/input/linux-event-codes.h>` | N / N |
| 17 | `<dt-bindings/leds/common.h>` | `#include <dt-bindings/leds/common.h>` | N / N |
| 18 | `<dt-bindings/regulator/qcom,rpmh-regulator.h>` | `#include <dt-bindings/regulator/qcom,rpmh-regulator.h>` | N / N |
| 19 | `<dt-bindings/usb/pd.h>` | `#include <dt-bindings/usb/pd.h>` | N / N |
| 20 | `<dt-bindings/sound/qcom,q6afe.h>` | `#include <dt-bindings/sound/qcom,q6afe.h>` | N / N |
| 21 | `<dt-bindings/sound/qcom,q6asm.h>` | `#include <dt-bindings/sound/qcom,q6asm.h>` | N / N |
| 22 | `<dt-bindings/thermal/thermal.h>` | `#include <dt-bindings/thermal/thermal.h>` | N / N |
| 23 | `"sm7150.dtsi"` | `#include "sm7150.dtsi"` | Y / Y |

Summary: count 11 = 10 angle + 1 quoted (`"sm7150.dtsi"`). Same-dir Y: 1 (`sm7150.dtsi`). Same-dir N: 10 (all `dt-bindings/…`).

## 4. Name-delta spec (string compare only, no rename/copy executed)

Checker E-row quoted verbatim from DTSMAP1-AUDIT.md §2 (row E3):

```text
| E3 | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts` | `sm7150-samsung-a715f.dts` | no row — DTSHUNT1 §2: `` `sm7150-samsung-a715f.dts` absent `` in both scopes (no hit) | no found file | MISSING | — | n/a — expected infix `linux-mainline/`; no found infix to compare |
```

| item | verbatim |
|---|---|
| expected (DTSMAP1 E3 basename) | `sm7150-samsung-a715f.dts` |
| found basename (live, same dir) | `sm7150-samsung-a71.dts` |
| expected full path (DTSMAP1 E3) | `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts` |
| found full path (live) | `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` |
| string equal? | N (`sm7150-samsung-a715f.dts` != `sm7150-samsung-a71.dts`) |
| lengths | expected 24, found 22 |
| common prefix | 18 chars: `sm7150-samsung-a71` |
| first diff (index 18) | expected `5f.dts` vs found `.dts` |
| expected exists in found dir? | N (absent at `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a715f.dts`) |
| found exists? | Y |

Spec only: supplying/renaming is not executed this lane. DTSMAP1 §3: E3 has no found file to rename/copy (checker-input-complete-after-rename-spec: N there); this lane names the delta only.

## 5. Harness / cleanup

`scripts/test-a71dtsinc1.py` (stdlib only, ≤30s): live re-read of found DTS — exists/size 59218/sha256 `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, lines 1–40 verbatim, model/compatible lines 3/26/27, all 11 `#include` lines + same-dir Y/N spot, name-delta strings (expected `sm7150-samsung-a715f.dts` vs found `sm7150-samsung-a71.dts`, lengths 24/22, common prefix 18), and this audit's tokens. `--seed` flips `A71DTSINC-HEAD-NAMED` → `A71DTSINC-HEAD-NAMEX` in a scratch copy under `tmp/phase-a71dtsinc1/seed/`, token check FAILs rc1, scratch copy removed by the seed run itself. Results: normal PASS rc0 (`logs/phase-a71dtsinc1-harness.log`), seed FAIL rc1 (`logs/phase-a71dtsinc1-seed.log`), post-cleanup PASS rc0 (`logs/phase-a71dtsinc1-harness-postclean.log`).

Scratch `tmp/phase-a71dtsinc1/` created only by seed run, removed by it, verified absent after seed and after post-cleanup PASS (§5 logs). Read-only DTS untouched; no modifications outside deliverables (`A71DTSINC1-AUDIT.md`, `scripts/test-a71dtsinc1.py`, `logs/phase-a71dtsinc1-*.log`).

## Verdict

A71DTSINC-HEAD-NAMED — table complete: found `/home/signalss/a71-mainline/arch/arm64/boot/dts/qcom/sm7150-samsung-a71.dts` size 59218 sha256 `a3375aa9b2d19e5b420b477076a49300528b7ba117c9ff8d90bb3fd534060bed`, lines 1–40 MATCH A715FDTS1 (line 3 `* Samsung Galaxy A71 (SM-A715F)`, line 26 `model = "Samsung Galaxy A71 (SM-A715F)";`, line 27 `compatible = "samsung,a71", "qcom,sm7150";`), includes 11 (lines 13–23; same-dir Y only line 23 `"sm7150.dtsi"`, N for 10 `dt-bindings/…` targets), name delta expected `sm7150-samsung-a715f.dts` (24) vs found `sm7150-samsung-a71.dts` (22), common prefix `sm7150-samsung-a71` (18), first diff expected `5f.dts` vs found `.dts`, no rename/copy executed. Gaps: none for head/includes/name-delta scope; angle-include resolution outside same dir not checked (name-match spot only).
