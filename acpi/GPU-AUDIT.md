# GPU0 / MDSS / Adreno-SMMU audit — Galaxy A71 (SM-A715F, SM7150)

Lane scope: `acpi/extra-gpu.dsl` + `scripts/test-gpu-acpi.py` only.
No base DSDT edited. GPU acceleration **not** claimed anywhere below.
Display = UEFI GOP / simple-framebuffer placeholder.

Sources (shorthand):

- **a71.dsl** = `acpi/a71.dsl` (read-only this lane)
- **dtsi** = `/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi`
- **a71dts** = same dir, `sm7150-samsung-a71.dts`
- **surya / a52q** = Silicium-ACPI@d95abf4 decompiled DSDTs, cloned to
  `tmp/phase-gpu/Silicium-ACPI/` this lane (scratch, removed after;
  recreate: `git clone --depth 1 https://github.com/Project-Silicium/Silicium-ACPI tmp/phase-gpu/Silicium-ACPI && git -C tmp/phase-gpu/Silicium-ACPI checkout d95abf48088db3ee186d9c218d924fdfecd0673d`)
- **Moorea IORT** = same clone, `Silicon/Qualcomm/Moorea/Decompiled/IORT.dsl`
- **INVENTORY.md / ACPI-CHECK.md** = project root

## Evidence table

| Item | a71.dsl (current) | Sister GPU0/MMU1 | A71 DT | Verdict |
|---|---|---|---|---|
| GPU0 HID | `QCOM143A` (a71.dsl:407) | surya `QCOM143A` (surya:30020); a52q `QCOM083A` SM7125 (a52q:41605) | gpu `qcom,adreno-618.0` (dtsi:1380-1381); `a618_gmu.bin` firmware (INVENTORY:31) | A71 HID = SM7150 value, correct |
| GPU0 `_CLS` | `Package(0x04){1,3,0,0}` (a71.dsl:410) → iasl Remark 2106 "length is 4, only 3 required" (measured `logs/phase-gpu-baseline-iasl.log`) | decompiled as Integer `0x0003000000000000` (surya:30023, a52q:41608) — **not recompilable**: iasl Error 6105 "Package required" (measured) | n/a (ACPI-object rule) | Fix = 3-byte package, see below |
| GPU0 `_HRV` | `0x7C` (a71.dsl:411) | `0x7C` (surya:30024, a52q:41609) | n/a | Unchanged |
| GPU0 child | `MON0` `_ADR 0` (a71.dsl:412-415) | same (surya:30025-30031) | panel cmd-mode 1080×2400 (INVENTORY:24-27) | Unchanged |
| GPU0 `_CRS` | none (placeholder) | full regs blob (surya:30046-30110): MDSS `0xAE00000`+`0x151000`, GPU `0x5000000`, GMU `0x5060000`, GPUCC `0x5090000`, `0x508D000`, `0x88E0000`, GMU-PDC `0xB290000`/`0xB490000`, `0xAA00000`, `0xC200000`; IRQs `0x73`,`0x14C`,`0xCE`; GpioIo pin `0x21` | see mismatch row below | **Not added** (see verdicts) |
| GPU0 `_DEP` | none | 10 deps: MMU0,MMU1,IMM0,IMM1,PEP0,PMIC,PILC,RPEN,TREE,SCM0 (surya:30033-30045) | PILC/RPEN/TREE/IMM* absent from a71.dsl | **Not added** — deps unsatisfiable |
| `GPU0.AVS0` (IORT ref, defect #3) | absent → Moorea IORT FAIL (ACPI-CHECK:91, IORT:1043) | camera AVStream child: `_ADR 0x24321`, `_CRS Buffer{0x79,0x00}`, `_DEP{MMU0,IMM0,VFE0}` (surya:38613-38631); CHDV names "QCOM_AVStream_7150" camera mini-driver (surya:38633-38656) | no VFE0/IMM0 on A71 DSDT | **Not added**: sister-only camera child, `_ADR` sister values flagged not copied; IORT ref stays a trim item |
| Adreno SMMU MMIO | no node (only MMU0 apps-SMMU `0x15000000`, a71.dsl:95) → IORT 2nd SMMU hangs (ACPI-CHECK defect #4) | MMU1: `0x05040000`+`0x10000` (surya:29964-29967, a52q:41549-41552) | `adreno_smmu: iommu@5040000`, reg `<0 0x05040000 0 0x10000>` (dtsi:1545-1548) | **Added as MMU1** — exact DT reg base |
| Adreno SMMU IRQs | — | ACPI `0x18C-0x193` = 396-403, **Edge** (surya:29968-29999) | SPI 229,231,364-371 **LEVEL_HIGH** (dtsi:1551-1560) → ACPI 261,263,396-403 (+32, AUDIT convention) | DT wins: fragment lists all 10, Level. Sister omits 229/231 — divergence preserved here, not hidden |
| Adreno SMMU HID | — | surya `QCOM1409` (surya:29952, = MMU0's HID, _UID 1); a52q `QCOM0809` (a52q:41537, SM7125) | compatible `qcom,sm7150-smmu-v2` (dtsi:1546) implies SM7150-family value | `QCOM1409` by surya analogy, **flagged** in fragment comment |
| MDSS | no node | **no DSS0/MDSS device on either sister** — MDSS regs live inside GPU0._CRS (surya:30050-30053) | `mdss: display-subsystem@ae00000` reg `0xAE00000`+`0x1000` (dtsi:1569-1572), SPI83 Level (dtsi:1584), `iommus=<&apps_smmu 0x800 0x440>` (dtsi:1579); MDP `0xAE01000`+`0x8F000`, VBIF `0xAEB0000` (dtsi:1592-1596); INVENTORY:115-116 `0x0AE00000` enumerated | **No standalone node**: no traced HID/shape; inventing one barred |
| Framebuffer path | comment only (a71.dsl:401-404) | GOP on sisters' UEFI | `framebuffer@9c000000` simple-framebuffer 1080×2400 (a71dts:52-59); DisplayDxe GOP exercised, `{4096,1080}` QueryMode pin quirk (INVENTORY:26-27) | Placeholder stands; not an ACPI device |

Sister GPU0._CRS bases vs A71 dtsi reg set (parsed, `logs/phase-gpu-test.log` parser):
`0xAE00000` ✓, `0x5000000` ✓ (dtsi:1382), `0xB290000` ✓/`0xB490000` ✓ (dtsi:1497-1498),
`0x5090000` ✓ (dtsi:1533), `0xAA00000` ✓ (some other node) — but
`0x5060000` ✗ (DT GMU reg is `0x506A000`, dtsi:1496), `0x508D000` ✗,
`0x88E0000` ✗, `0xC200000` ✗ (no such reg base). Verbatim sister `_CRS`
would fail this lane's MMIO gate and assert unverified wiring. Rejected.

## `_CLS` fix evidence

- Baseline: `iasl acpi/a71.dsl` → Remark 2106 at a71.dsl:410
  (ACPI-CHECK defect #5), 19 remarks total (`logs/phase-gpu-baseline-iasl.log`).
- `Package(0x03){0x01,0x03,0x00}` in temp copy → 2106 gone, 18 remarks.
- Sister integer form `0x0003000000000000` → iasl **Error 6105**
  "Invalid object type (_CLS: found Integer, Package required)".
  Decompiler rendering; not valid ASL source. Not copied.
- `Scope(\_SB.GPU0){ Name(_CLS,...) }` **appended** over a71.dsl:410 →
  iasl **Error 6074** "Name already exists in scope". Therefore the
  fragment's Scope block is apply-by-**replacement** of a71.dsl:410;
  the harness performs exactly that on its temp copy and says so.
- Values: first three elements of a71.dsl:410 preserved; only the
  trailing `0x00` (4th element) dropped. Class bytes semantics beyond
  that are not re-derived here.

## SMMU stream-ID dilemma (preserved, unresolved)

Three sources, three answers; none silently preferred in the fragment
(the DSDT MMU1 node carries no stream IDs at all — they live in IORT):

1. **A71 DT (SoC-specific):** gpu `iommus = <&adreno_smmu 0>` (dtsi:1389),
   gmu `iommus = <&adreno_smmu 5>` (dtsi:1515). `#iommu-cells = <1>`
   (dtsi:1549) → stream IDs **0 and 5**. MDSS goes through the *apps*
   SMMU: `<&apps_smmu 0x800 0x440>` (dtsi:1579).
2. **Moorea IORT (QRD reference transplant, ACPI-CHECK:65-72 "FAIL as-is"):**
   2nd SMMU at `0x05040000` (IORT:148), global IRQs `0x105`/`0x107`
   (=261/263 = SPI229/231+32, corroborates DT), context IRQs
   `0x18C-0x193`, PMU `0xE1` (IORT:154-174). GPU0 named component
   (IORT:234) maps via output-ref `0x33C` (that 2nd SMMU) with input
   bases like `0x03030000`, `0x00030000`, `0x0C030000` and output bases
   0,2,4,5,`0x800`… (IORT:238+). These encoded input bases do **not**
   reconcile trivially with DT stream IDs 0/5.
3. **Sister DSDTs:** silent — stream IDs are not DSDT objects.

**What resolves it:** A71 retail-stock IORT (from Samsung firmware, not
the Moorea/QRD table), or stock-DTB `iommus` cells cross-checked on
hardware, then an IORT rewritten to DT stream IDs 0/5 (GPU/GMU) +
apps-SMMU `0x800/0x440` (MDSS) and MMU1's DSDT node present.
Until then: MMU1 node is safe to add (MMIO+IRQ only, DT-traced);
the Moorea IORT GPU0/AVS0 mappings are **not** shipped as-is.

## DXKM / SUBSYS binding status

- `patches/moorea-a71-subsys.patch:40` adds
  `ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150` → `QCDX_Inst_IDP_7150`
  (patch:37-41 context shows REV_0D13/0912 + IDP07150/IDPA7150 lines).
  GPU0 inherits `_SUB` from `\_SB.PSUB`="SEC07150" (a71.dsl:408,12).
- Match-on-INF ≠ bound-and-working: INVENTORY:32-34 records Windows GPU
  driver-bound on QRD/IDP only, sister Mu-Silicium marks GPU ❌ in
  Windows, **not exercised on A71**. Full GPU0._CRS+_DEP+IMM/VFE chain
  is absent by design here; a partial bind attempt is worse than GOP.
- Display claim for this lane: **GOP/basicfb only** (a71dts:52-59
  simple-framebuffer @0x9C000000; DisplayDxe GOP pin quirk
  INVENTORY:26-27). No GPU accel claimed.

## Fragment contents (final)

`acpi/extra-gpu.dsl` contains exactly:
1. `Scope(\_SB.GPU0)` `_CLS` 3-byte package (replacement of a71.dsl:410).
2. `\_SB.MMU1`: HID `QCOM1409` (surya-analogy, flagged), `_UID 1`,
   `_SUB`/`_HRV` aliases, `_DEP{PEP0}`, `_CRS` = MMIO
   `0x05040000`+`0x10000` + IRQs 261,263,396-403 Level (DT-traced).

Name-collision check: base devices (31 incl. nested) contain PEP0, SPMI,
SCM0, PMIC, PM01, PMAP, GIO0, MMU0, UFS0, SDC2, UCS0, URS0, UARD, IC00,
IC07, IC09, GPU0(+MON0), BTNS, CPU0-7 — **MMU1 free**. Names added by
`extra-wlan-bt.dsl` lane (UAR4,BTH0,AMSS,COEX) also disjoint.

Deliberately absent: GPU0._CRS/_DEP, DSS0/MDSS device, GPU0.AVS0,
IMM0/IMM1/VFE0, any stream ID, clock, or voltage value.

## Harness result

`scripts/test-gpu-acpi.py` (stdlib): PASS — iasl 0 errors, 2106 absent,
`0x05040000` ∈ DT reg set (164 bases parsed), duplicate device names 0,
AML produced. Remaining iasl noise is pre-existing base-DSDT:
1 warning (SDC2 3141) + 18 remarks (2120/2173). Seeded-bad fragment
(duplicate `MMU0` + base `0x0BADF000`) → harness FAIL exit 1 on all
four checks. Logs: `logs/phase-gpu-test.log`,
`logs/phase-gpu-test-negative.log`, `logs/phase-gpu-baseline-iasl.log`.
