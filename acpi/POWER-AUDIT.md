# Power-management audit (lane K) — Galaxy A71 DSDT devices

Host-only audit. No DSDT edited. Deliverables: `acpi/extra-power.dsl`
(zero `Scope` blocks — see verdict), `scripts/test-power-acpi.py`,
this file, `logs/phase-power-harness.log`.

## Sources (exact)

- Base DSDT: `acpi/a71.dsl` (466 lines; devices PEP0 L17, UFS0 L184,
  SDC2 L209, URS0 L246, USB0 L258, UARD L319, IC00 L341, IC07 L361,
  IC09 L381, GPU0 L405, plus SPMI/SCM0/PMIC/PM01/PMAP/GIO0/MMU0/UCS0/
  BTNS/CPU0–7).
- Sisters: Silicium-ACPI cloned to `tmp/phase-power/Silicium-ACPI` at
  `d95abf48088db3ee186d9c218d924fdfecd0673d` (shallow; recreated with
  `git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI
  tmp/phase-power/Silicium-ACPI && git -C tmp/phase-power/Silicium-ACPI
  checkout d95abf4...`; scratch clone removed after this lane):
  surya = `Platforms/Xiaomi/surya/Decompiled/DSDT.dsl` (SM7125),
  a52q = `Platforms/Samsung/a52q/Decompiled/DSDT.dsl`.
- Moorea common (`Silicon/Qualcomm/Moorea/Decompiled/`, 9 tables):
  contains **no PEP0 table and no `_PS0`/`_PS3`/`PowerResource`
  anywhere** (grep over the directory: 0 hits). The PEP0 machinery
  lives only inside the sister DSDTs. This lane makes no PEP0 edits
  (PEP0/`_LPI` owned by the PEP0 lane).
- A71 DT (local `/home/signalss/a71-mainline` checkout; the upstream
  `next`-branch name `sm7150-samsung-a715f.dts` is not present
  locally, the local board file actually read is
  `sm7150-samsung-a71.dts`, 1942 lines):
  `linux-mainline/.../qcom/sm7150.dtsi` (2933 lines, cited `dtsi:`)
  and `sm7150-samsung-a71.dts` (cited `a71:`). Every line number
  below was verified by script against these files.

## Gates applied to every candidate

A method is added only if **all** hold: (1) a sister `_PS0`/`_PS3`/
`_PR0`/`PowerResource` pattern exists **for the same device** in
surya/a52q; (2) A71 DT traces a clock/regulator for that device;
(3) the sister body compiles against `acpi/a71.dsl` as-is. A no-op
stub is emitted only if a sister body is itself exactly a no-op.
No invented frequencies/voltages/delays; no charger/battery devices.

## Sister pattern inventory (complete for surya + a52q)

Grep of both DSDTs: `_PS0`/`_PS3` occur only in the four devices
below; `_PR0` (and `_PS1`/`_PS2`) occur **nowhere**; `PowerResource`
occurs exactly once per DSDT (WRST).

| Pattern | surya source | a52q source | Body mechanism | Prereqs in sister | In `a71.dsl`? |
|---|---|---|---|---|---|
| `_PS0`/`_PS3` (PEP0 episode) | NFCD: dev L40995, `_PS0` L41177, `_PS3` L41188, PGID L41154, DBUF L41158 | — (no NFCD) | `DEID=Buffer(ESNL)`, `DVAL=0/3`, `DEID=PGID`, `If(\_SB.ABD.AVBL) \_SB.PEP0.FLD0=DBUF` | ABD L253 + AVBL L263; `\_SB.ESNL`/`DBFL` L273–274; PEP0 `Field(\_SB.ABD.ROP1...) FLD0` L1615 under PEP0 L559 | **No** ABD, no PEP0.FLD0, no ESNL/DBFL (PEP0 is HID/CID stub, a71.dsl L17–21) |
| `_PS0`/`_PS3` (PEP0 episode) | CAMS: L41585, `_PS0` L41636 | CAMS: L52388, `_PS0` L52439 | identical shape | same | No (and no CAMS device) |
| `_PS0`/`_PS3` (PEP0 episode) | CAMF: L41659, `_PS0` L41710 | CAMF: L52462, `_PS0` L52513 | identical shape | same | No (and no CAMF device) |
| `_PS0`/`_PS3` (PEP0 episode) | TSC1: L43486, `_PS0` L43538, `_PS3` L43549, PGID L43515 | TSC1: L54406, `_PS0` L54457 | identical shape | same | No (and no TSC1 device; touch population conflicted, INVENTORY.md) |
| `PowerResource WRST` (empty `_ON`/`_OFF`/`_RST`) + `_PRR` | QWLN under AMSS: dev L29403, `_PRR` L29418, WRST L29490, empty bodies L29492–29502 | QWLN: L40906, `_PRR` L40921, WRST L40993 | reset resource, bodies empty; `_STA` added later via `Scope(\_SB.AMSS.QWLN.WRST)` | AMSS/QWLN devices | No QWLN in `a71.dsl` (it lives in `acpi/extra-wlan-bt.dsl` L138, already shipped there) |

The PEP0-episode bodies are **not** no-ops, so the "stub only if
sister does exactly that" condition is met by no `_PS0` anywhere.
The one exactly-empty pattern (WRST) is a reset resource on a device
absent from the base DSDT, so it cannot be scoped here either.

Sister target devices carry **no** power methods at all (verified by
HID/block scan): surya UFS0 L110 (`QCOM24A5` L116), SDC2 L206
(`QCOM2466` L213), UARD L27161, I2C3 L27199, IC10 L27231, GPU0 L30018
(`QCOM143A`), URS0 L42234 (`QCOM1497`), USB0 L42257; a52q UFS0 L150
(HID L152), SDC2 L242 (HID L249), UARD L38396, I2C1 L38429, I2C5
L38456, I2C8 L38483, GPU0 L41603, URS0 L53154, USB0 L53177.

## Per-device verdicts

All rows: **skipped** (nothing added, nothing stubbed). `extra-power.dsl`
therefore contains zero `Scope` blocks; the harness passes vacuously
on scopes/power-resources and non-vacuously on merge/iasl/duplicates.

| Device (a71.dsl) | Verdict | A71 DT clock / regulator evidence | Sister source |
|---|---|---|---|
| UFS0 (L184) | skipped — no sister pattern; rails RPMH | `dtsi:1124` ufshc node, clocks `dtsi:1149`, `power-domains=<&gcc UFS_PHY_GDSC>` `dtsi:1135`; PHY `dtsi:1170`, clocks `dtsi:1173`, GDSC `dtsi:1179`. Supplies (board): `a71:1191` vcc=`pm6150_l19`, `a71:1192` vccq2=`pm6150_l12`; PHY `a71:1200`=`pm6150_l4`, `a71:1201`=`pm6150l_l3`. TLMM119 `a71:1195` is reset, not power. | surya UFS0 L110–149, a52q L150–185: no `_PS*`/`_PR*`/`PowerResource` |
| SDC2 (L209) | skipped — no sister pattern; rails RPMH, domain RPMHPD_CX | `dtsi:1984` sdhc2, clocks `dtsi:1990`, `power-domains=<&rpmhpd RPMHPD_CX>` `dtsi:1994`. Supplies: `a71:1516` vmmc=`pm6150l_l9`, `a71:1517` vqmmc=`pm6150l_l6` (block `a71:1512`). | surya SDC2 L206, a52q L242: no power methods |
| URS0 (L246) | skipped — no sister pattern; HS-PHY rails RPMH, QMP disabled | `dtsi:1242` usb@a600000, clocks from `dtsi:1249` (`clock-names` ends `dtsi:1252`), `power-domains=<&gcc USB30_PRIM_GDSC>` `dtsi:1276`. Board: only HS-PHY used, `phys=<&usb_hsphy>` `a71:1233` (block `a71:1221`); HS-PHY supplies `a71:1206` l4, `a71:1207` l11, `a71:1208` l17 (block `a71:1205`). | surya URS0 L42234, a52q L53154: no power methods |
| USB0 (L258, child of URS0) | skipped — no separate DT node; same DWC3 evidence as URS0 | No distinct node/regulator in DT (part of `dtsi:1242`); wake IRQs already in `_CRS`. | surya USB0 L42257, a52q USB0 L53177: no power methods |
| UARD (L319, GENI SE8) | skipped — clock only, no regulator traced | `dtsi:1960` uart0, single SE clock `dtsi:1964` (`GCC_QUPV3_WRAP1_S2_CLK`); board block `a71:1558` has pinctrl only, no supply/power-domain. | surya UARD L27161 (`QCOM1418`), a52q UARD L38396: no power methods |
| IC00 (L341, GENI SE0 I2C) | skipped — clock only on controller | `dtsi:1903` i2c0, clock `dtsi:1907` (`GCC_QUPV3_WRAP0_S0_CLK`); board block `a71:1596`, child tas2562 carries no supply property in the board file. | surya I2C3 L27199 / IC10 L27231, a52q I2C1 L38429/I2C5 L38456/I2C8 L38483: no power methods |
| IC07 (L361, GENI SE7 I2C) | skipped — clock only on controller; child rails belong to absent touch device | Controller: `dtsi:1946`, clock `dtsi:1950` (`GCC_QUPV3_WRAP1_S1_CLK`), board `a71:1532`. Touch child (not an ACPI device here) supplies `a71:1546`=`pm6150_l10`, `a71:1547`=`pm6150l_l7` — TSC1-class rails, but no TSC1 ACPI device exists in `a71.dsl` to attach them to. | Sister I2C controllers: no power methods. Sister TSC1 (`_PS0` surya L43538) is a different device on a different bus (SPI+GPIO9), not this controller |
| IC09 (L381, GENI SE9 I2C) | skipped — clock only on controller | `dtsi:1969` i2c9, clock `dtsi:1973` (`GCC_QUPV3_WRAP1_S3_CLK`); board `a71:1566`, child fsa4480 disabled, no controller supply. | as IC00 row: sister I2C controllers have no power methods |
| GPU0 (L405) | skipped — no sister pattern; GX voltage via RPMH OPP levels, domains via GPUCC | GPU node `dtsi:1380` has no clocks/supply of its own; `gpu_opp_table` `dtsi:1409` with `RPMH_REGULATOR_LEVEL_*` `dtsi:1420`, `dtsi:1427`. GMU `dtsi:1493`, clocks `dtsi:1505`–`dtsi:1509`, `power-domains=<&gpucc GPU_CX_GDSC>,<&gpucc GPU_GX_GDSC>` `dtsi:1511`. Board: `a71:1673` status only. | surya GPU0 L30018, a52q GPU0 L41603: no `_PS*`/`_PR*`/`PowerResource` |

Remaining `a71.dsl` devices (PEP0 — other lane, untouched; SPMI,
SCM0, PMIC, PM01, PMAP, GIO0, MMU0, UCS0, BTNS, CPU0–7): likewise
skipped, no sister `_PS`/`_PR` pattern exists for any of them.

## RPMH-vs-discrete verdict

**PEP0/RPMH-mediated, not discrete — for every listed device.**
All board regulators feeding UFS/SDC2/USB-HS-PHY/GPU-class rails are
children of `qcom,pm6150-rpmh-regulators` (`a71:833`) /
`qcom,pm6150l-rpmh-regulators` (`a71:926`) under `&apps_rsc`: they are
voted through RPMH to the AOP/RSC firmware, with no GPIO enable and
no ACPI regulator handle traced in DT or in either sister DSDT.
Clocks are GCC/GPUCC phandles and power domains are GDSC
(`&gcc *GDSC`) or `&rpmhpd RPMHPD_CX` — clock-controller/firmware
owned. The only discrete pins traced near these devices are not
power controls: UFS reset TLMM119 (`a71:1195`) and SDC2 card-detect
TLMM88 (`a71:1519`). The sister `_PS0` mechanism confirms the
same architecture from the ACPI side: power state is an episode
buffer written through PEP0's GenericSerialBus Field (ABD.ROP1),
not a per-device regulator toggle. An empty `_PS0`/`PowerResource`
here would falsely claim ACPI control of RPMH rails, and a copied
PEP0-episode body cannot compile until the PEP0 lane provides its
half (below). Hence: no methods, no stubs, TODO recorded.

**Unblock list (PEP0 lane):** ABD device + `AVBL` (sister surya
L253/L263), `Field(\_SB.ABD.ROP1,...) FLD0` inside PEP0 (surya
L1615), `\_SB.ESNL`/`DBFL` (surya L273–274), then per-device
PGID/DBUF objects. Once those exist **and** a TSC1/CAMS/CAMF/NFCD-class
ACPI device is present in the base DSDT, transfer the sister body
verbatim (no new delays/values needed — the sister body has none
beyond the `ESNL`/`DBFL` sizes). Until then, re-running this lane
must still produce zero methods.

## Harness result

`python3 scripts/test-power-acpi.py` → **RESULT PASS** (0 failures),
full output `logs/phase-power-harness.log`: merged temp compile
(`a71.dsl` + `extra-power.dsl`, merge in `tmp/phase-power/harness/`)
iasl **0 errors**; warnings=1/remarks=19 identical to base-alone
(pre-existing SDC2 warning 3141, a71.dsl L231 — not introduced here,
no new warnings); 0 duplicate paths among 171 objects; 0 fragment
scopes (by design above); 0 PowerResources to reference-check
(sister-traced allowlist for future bodies: AVBL, DBFL, DBUF, DEID,
DVAL, ESNL, FLD0, GEPT, PGDS, PGID, ROP1, ROST, STAT, WRST).

Negative tests run in scratch (all exit 1, as required):
(a) fragment with `Scope(\_SB.NOPE0)` + `Scope(\_SB.PEP0)` → FAIL
scope-target-exists/no-pep0-scope/iasl-errors;
(b) fragment with `PowerResource._ON` storing to undefined `UNDEF1`
→ FAIL powerresource-refs + iasl-errors;
(c) control: well-formed empty PowerResource under existing
`\_SB.UFS0` → PASS (proves the checks are not vacuous for the
sister WRST shape). Test fragments were scratch-only and are removed.
