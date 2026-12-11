# UKE UFS SM7150 port2 (host-only, stacked source patch)

Lane UKE2. Scratch `tmp/phase-uke2/` only (clones removed at lane end).
No device touched. **No driver build performed: no MSVC/WDK on this
Linux host** — source patch + harness proof only.
Deliverables: `patches/uke-ufs-sm7150-port2.patch`,
`scripts/test-uke-port2.py`, this file, `logs/phase-uke2-*.log`.

Base stack: `MuxYang/uke-woa-repository@7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`
→ `patches/uke-ufs-sm7150-port.patch` (port1, applied first) →
`patches/uke-ufs-sm7150-port2.patch` (this lane). Apply-test on a fresh
clone: port1 `rc=0`, port2 `rc=0` (harness `apply-port1` /
`apply-port2-stacked` checks).
Constants source: CA hunt `acpi/UKE-TODO-AUDIT.md` (FOUND records W7/W8/W10/
W12/W14, PARTIAL W2). Patched-tree `file:line` below are in the uke clone
after port1+port2.

## Per-W-item disposition

| Item | Disposition | Where |
|---|---|---|
| W1 lanes=1, W3 SYS1CLK, W4 CORECLKCTRL, W5 9007, W6 CFG split, W9 Samsung quirks, W11 USERDATA5, W13 HW_VERSION | DONE (port1, unchanged; regression-asserted) | port1 patch; harness `port1-defines`/`port1-code` PASS |
| W7 PHY/clock bring-up | **DONE-PORT2** (driver MMIO sequence; GCC clocks STILL-TODO, see below) | `uke_ufs_hwinit.c:685` table, `:764` `UkeUfsSm7150PhyPowerUp`, call `:925-937`; defines `uke_ufs_hw.h:56,98-133` |
| W8 device reset TLMM119 | **DONE-PORT2 (driver-side)** / mechanism STILL-TODO (no GpioIo in UFS0) | defines `uke_ufs_hw.h:138-142`; stub `uke_ufs_hwinit.c:870`, call `:1042-1047` |
| W10 ICE v3 | **DONE-PORT2** (enable sequence; allocator hw>=5 excluded; UFSDxe boot-LUN key state STILL-TODO) | defines `uke_ufs_hw.h:145-165`; `uke_ufs_hwinit.c:808` `UkeUfsSm7150IceEnable`, call `:968-983` |
| W2 GPT writable window | **DOC-ONLY** (no kernel code; host image side) | note below |
| W12 rebuild ARM64 | **DOC-ONLY** (recipe below; NOT-RUN on Linux host) | build section below |
| W14 INF cosmetics | **DONE-PORT2 (cosmetic section)** | separate final patch section after `# ===== W14 COSMETIC ONLY =====` marker; `uke_ufs.inf:4,78-80` |

Port2-ported W-items: **4** (W7, W8 driver-side, W10, W14-cosmetic).
Doc-only: W2, W12. Cumulative with port1: 8 + 4 = 12 of W1–W14 touched
(W2/W12 remain doc-only by scope).

## W7 — PHY / clock bring-up (DONE-PORT2)

Tables (`uke_ufs_hwinit.c:685-753`, one `UkeUfsSm7150PhyCal[]`, 63 entries,
MmioBase-relative offsets = PHY aperture `+0x3000` + block base):
serdes 36 = `sdm845_ufsphy_serdes` (COM `+0x0`), tx 3 = `sdm845_ufsphy_tx`
lane0 (`+0x400`), rx 16 = `sm7150_ufsphy_rx` (`+0x600`), pcs 8 =
`sm7150_ufsphy_pcs` (`+0xC00`); values verbatim from mainline
`phy-qcom-qmp-ufs.c:353-398,432-458` (harness re-parses them LIVE from the
mainline tree and compares the full 63-value sequence).
Cfg facts recorded as defines (`uke_ufs_hw.h:114-133`):
`UFS_SM7150_LANES=1`, `UFS_SM7150_MAX_GEAR_HS_G3=3` (`.lanes=1`,
`.max_supported_gear=UFS_HS_G3`, `phy-qcom-qmp-ufs.c:1440-1465`),
`VDDA_PHY=62900uA` / `VDDA_PLL=18300uA` (`sm7150_ufsphy_vreg_l`,
`:1198-1200`; stock overlay `0xf5b4`/`0x477c`) — rails are PMIC/UFSDxe-owned
on A71, recorded only, not re-driven. 8 HC clocks documented
(`uke_ufs_hw.h:120-129` comment + freq defines: core 50/200 MHz, unipro
37.5/150 MHz, **ICE 75/300 MHz**, bus/iface/ref/tx/rx-sync 0/0 per downstream
`sdmmagpie.dtsi` ufshc node; mainline DT omits `core_clk_ice`, downstream
list used).

Sequence (`UkeUfsSm7150PhyPowerUp`, `uke_ufs_hwinit.c:764-798`, downstream
`ufs_qcom_power_up_sequence` `ufs-qcom.c:268-315`):
1. assert PHY reset: CFG1 `| UFS_QCOM_CFG1_PHY_SOFT_RESET` (bit1, `0x2`,
   `uke_ufs_hw.h:56`; `:771`), settle `UFS_SM7150_PHY_RESET_MAX_US=1100`
   (range 1000–1100);
2. calibrate: write all 63 table entries; if `HSSeries==2` (Rate-B, uke
   default) write Rate-B override `VCO_TUNE_MAP=0x44` @`0x30F0`
   (`:778`); lanes=1 ⇒ no 2nd-lane table (downstream rule
   `phy-qmp-v3.c:20-41`);
3. deassert CFG1 bit1 (`:782`), settle 1100 µs;
4. serdes start: RMW bit0 @`UFS_SM7150_PHY_SERDES_START_OFF=0x3C00`
   (=`+0x3000`+`PHY_OFF(0x00)=0xC00`; `:785`);
5. poll PCS ready @`UFS_SM7150_PHY_PCS_READY_OFF=0x3D60`
   (=`+0x3000`+`PHY_OFF(0x160)=0xD60`), mask `0x1`, step 10 µs,
   timeout 1000000 µs, else fail.

Offset note: the lane brief's shorthand "PCS poll @0xD60 +0xC000" resolves
via the headers as PCS-block offset (`PHY_BASE 0xC00` + `0x160` = `0xD60`
inside the PHY aperture) + PHY file offset `0x3000` = `0x3D60`;
`+0xC000` is the ICE aperture, a separate block. Call site
(`uke_ufs_hwinit.c:925-937`): pre-V4 only, after `StopController` and
before the W6 CFG1 block / HCE enable (downstream HCE PRE_CHANGE
equivalent), guarded by `MmioLength >= UFS_SM7150_PHY_END_OFF (0x3DDC)`;
short BAR skips with telemetry `Reserved=1006`, PCS timeout fails init
with `Reserved=1005`.

STILL-TODO (W7 mechanism): GCC clock/BCR/GDSC programming —
`UFS_SM7150_GCC_UFS_PHY_BCR_OFF=0x77000`, `..._GDSC_OFF=0x77004`
(`uke_ufs_hw.h:132-133`, mainline `gcc-sm7150.c:2672-2678,2914`) are
TODO-register notes only: GCC base `0x100000` is outside the `0x14000`
UFS0 mapping, and no Windows source proves UFSDxe leaves PHY+GCC clocks
live across the Stop→HCE cycle. Driver-side MMIO calibrate (above) is
this port's chosen approach; if GCC clocks are in fact off after Stop,
calibrate/PCS-poll will fail closed — **PHY calibration success on the
A71 unit is the device arbiter**. Lane-clock (`tx/rx_lane0_sync_clk`)
enable, `QUNIPRO_SEL` ordering (W6, port1), RX LineCfg toggles, and
regulator drives are not ported. Divergence noted: downstream
`phy_cal_table_rate_A` additionally writes `UCDR_FO_GAIN=0x0C` and
TX post-emp `0x12/0x0F`; the mainline SM7150 tables (CA-audit FOUND set)
used here do not include them.

## W8 — device reset (DONE-PORT2 driver-side; ACPI gap STILL-TODO)

Constants (`uke_ufs_hw.h:138-142`): `TLMM_PIN=119`, ACTIVE_LOW
(`sm7150-samsung-a71.dts:1413`), pulse `10/15 µs` both edges
(`usleep_range(10,15)`, mainline `ufs-qcom.c:1940-1959`), suspend
assert `10000/11000 µs` (`:744-757`). Driver-side artifact is the stub
`UkeUfsSm7150DeviceResetPulse` (`uke_ufs_hwinit.c:870-873`, returns
`FALSE`=unsupported) called pre-V4 before `UkeUfsWaitNopAndDeviceInit`
(`:1042-1047`); the QUERY `DEVICE_INIT` path is retained unchanged.

ACPI gap row (DSL deliberately NOT edited this lane): perfect3 UFS0
(`acpi/perfect3/a71-perfect3.dsl:407-430`) has no `GpioIo` output
resource and `_DEP` is `PEP0` only, so this StorPort miniport has no pin
to toggle. DSDT lane must add `GpioIo(GPIO119, ActiveLow/output)` to
UFS0 `_CRS` + `_DEP GIO0` (pattern exists: SDC2 `_DEP` includes `\_SB.GIO0`)
before the stub can drive the pulse; until then DEVICE_INIT-only stands,
exactly the audit condition ("only if device test shows need").

## W10 — ICE v3 (DONE-PORT2)

`UkeUfsSm7150IceEnable` (`uke_ufs_hwinit.c:808-859`), called pre-V4 after
HCE enable poll (mainline HCE POST_CHANGE equivalent,
`ufs-qcom.c:159-163,611-612`), guarded by
`MmioLength >= UFS_SM7150_ICE_END_OFF (0xD004)` (short BAR: skip,
telemetry `1008`; failure: telemetry `1007` + init fails closed).
Gate: read `REG_UFS_CCAP @0x100` (`uke_ufs_hw.h:147`); `num_crypto_cap==0`
or no AES-256-XTS entry in `CRYPTOCAP @0x104[...]` (alg byte0 `0x0`,
key-size byte2 `0x3`) ⇒ skip (uke programs no keyslots; bypass posture).
Sequence for the advertised case (mainline `drivers/soc/qcom/ice.c`):
`VERSION@0x8` major (bits 31:24) must be `3` (`uke_ufs_hw.h:151,157-159`);
`FUSE@0x10` bits 0/1/2 must be clear (`:152,160`), else fail closed;
`ADVANCED_CONTROL@0x1000 |= 0x7000` (`:154,162`; `:843`), then
`|= 0xd807100` with 5 µs delays either side (`:163`; `:845`);
BIST wait `@0x70` mask `0xF0000000` clear, step 50 µs, timeout 5000 µs
(`:153,161,164`; `:851`). **Allocator excluded**: `ICE_CONFIG 0x260C` /
`ICE_NUM_CORE 0x2664` writes are `hw>=5`-only (mainline gate) — no such
defines or writes in port2 (harness `W10-allocator-excluded`).

STILL-TODO (W10 firmware state): whether stock UFSDxe left ICE enabled
with a key on the boot LUN is unproven (no UFSDxe source). This port
enables ICE v3 registers when CCAP advertises AES-256-XTS but never
programs keyslots/`crypto_enable` per UTRD; if UFSDxe did program a boot
key, bypass-only access still corrupts — device/runtime evidence decides.
Per-request crypto, HWKM, and suspend/resume ICE handling are not ported.

## W2 — writable window (DOC-ONLY)

No kernel code this lane. CA-audit formula stands: window is a build
parameter derived from the flashed image GPT (`scripts/make-gpt.py`:
`ESP=[34,1048609]`, Windows first 512B-LBA `1048610`, last `67108829` for
the 32768 MiB config), passed via the existing
`WriteAllowLun/StartLba/EndLba` registry params with `ReadOnlyMode=0`
only for an aligned valid window. Alignment blocker unchanged: first
Windows byte `536888320 % 4096 = 1024`, so a 512B-sector GPT window cannot
be expressed exactly in 4096B logical blocks — image build must present a
4096-aligned window (or confirm device block size at runtime; A71 unit-desc
exponent remains runtime-read, port1 fail-safe RO retained). Pad7 window
constants stay hw>=4-only.

## W12 — build on Windows (DOC-ONLY, NOT-RUN here)

No Dockerfile exists in the uke repo and none is added; the shipped recipe
is `drivers/uke-ufs/build.py` on a Windows host (a Linux container cannot
run MSVC/WDK ARM64 `cl.exe`; a Windows container with VS2022+WDK images
would follow the same steps). Exact steps:

1. Windows host: Visual Studio 2022 with MSVC v143 toolset (14.51-class)
   + WDK/SDK `10.0.26100.0` ARM64. Set env `UKE_MSVC_DIR` (MSVC toolset
   dir) and `UKE_WDK_ROOT` (extracted WDK root) — `build.py:15-24` hard-
   fails without them; `VERSION='10.0.26100.0'` (`build.py:24`).
2. Fresh clone `MuxYang/uke-woa-repository`, checkout
   `7051f4a6b0376fd01fc9b2f9d90ec65c7d826060`, then
   `git apply patches/uke-ufs-sm7150-port.patch` and
   `git apply patches/uke-ufs-sm7150-port2.patch`.
3. From `drivers/uke-ufs`: `python build.py` — x64 host test
   (`Hostx64/x64` `cl.exe` over `tests/uke_ufs_host_test.c` +
   `src/uke_ufs_codec.c`), then ARM64 `/kernel /D_ARM64_` build of the
   3 `.c` files (`Hostx64/arm64`) → `out/arm64/uke_ufs_unsigned.sys`,
   dumpbin imports asserted == `['storport.sys']` (`build.py:106-117`).
4. Packaging: InfVerif + Inf2Cat `/os:10_VB_ARM64` →
   `uke_ufs.cat` (`build.py:120-137`). **Required after this lane**: the
   W14 INF string change alters the INF, so the catalog must be
   regenerated by this step (never reuse a stale `.cat`).
5. Signing: output is **unsigned** (manifest `signing: unsigned`,
   `build.py:150`). For dev test use a test-signing certificate
   (`signtool sign /fd SHA256 ...uke_ufs_unsigned.sys`, then re-run
   Inf2Cat/sign the catalog per WDK docs) with test-signing enabled;
   for Secure Boot deployment use a production code-signing cert.
   Do not claim boot-readiness from an unsigned build.

Build-ready? **Recipe ready, not executed**: steps above are exact for a
Windows host; this Linux host has no MSVC/WDK and no `.sys`/`.cat` was
produced or claimed by this lane.

## W14 — INF cosmetics (DONE-PORT2, cosmetic section)

Separate final section of `uke-ufs-sm7150-port2.patch` after the
`# ===== W14 COSMETIC ONLY (non-functional INF display strings) =====`
marker (harness `inf-section-separated`): header comment
`uke_ufs.inf:4`, `DiskName` (`:78`), `UkeUfs.DeviceDesc` (`:79`),
`UkeUfs.ServiceDesc` (`:80`) — `SM7675` → `SM7150` display strings only.
Functional INF values are untouched: `ACPI\QCOM24A5` plain bind,
`NumLanes=2`/`ReadOnlyMode=1` defaults (pre-V4 runtime forces lanes=1/RO
in port1, so dual Pad7/A71 binding in one package is preserved).

## Remaining unknowns (device/firmware arbiters)

- UFSDxe handoff state across uke Stop→HCE: PHY clocks/regulators live?
  ICE key programmed on boot LUN? (W7/W10 STILL-TODO above.)
- PHY calibration + PCS-ready success on the actual A71 unit with GCC
  clocks untouched; downstream-only table extras (see W7 divergence).
- Device-reset need: does the A71 device require the TLMM119 pulse after
  the HCE cycle, and can the DSDT lane add the `GpioIo` resource? (W8.)
- A71 unit-descriptor block-size exponent + 4096-aligned GPT window (W2);
  port1 W9 Samsung manufacturer-ID gate remains unverified.
- `HwMajor==0` (HW_VERSION reads 0) still falls into the pre-V4 path.

## Harness

`python3 scripts/test-uke-port2.py` (stdlib): fresh clone → port1 →
port2 (all `rc=0`), parses patched sources, asserts every CA constant at
its expected file/function (list in the harness docstring), re-parses the
63-entry PHY value sequence LIVE from mainline when present (embedded
spots = stated fixture fallback, also used wholesale if the clone fails
offline: `FIXTURE-FALLBACK` mode vs patch text), asserts port1 items
(no regression), INF cosmetic separation, brace balance.
`--seed` flips `UFS_QCOM_ICE_ADV_OPTIMIZATION 0x0D807100u→0x0D807101u`
in the tmp clone copy → must FAIL.

- Live: `logs/phase-uke2-harness.log` → PASS 25/25
- Seed: `logs/phase-uke2-seed.log` → RESULT FAIL (1 check), exit 1

Recreate scratch (deleted at lane end):

```sh
mkdir -p tmp/phase-uke2
git clone --depth 1 https://github.com/MuxYang/uke-woa-repository tmp/phase-uke2/uke
git -C tmp/phase-uke2/uke checkout 7051f4a6b0376fd01fc9b2f9d90ec65c7d826060
git -C tmp/phase-uke2/uke apply ../../patches/uke-ufs-sm7150-port.patch
git -C tmp/phase-uke2/uke apply ../../patches/uke-ufs-sm7150-port2.patch
```
