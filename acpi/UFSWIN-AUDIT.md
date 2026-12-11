# UFSWIN audit — Moorea UFS Windows driver-stack coverage for SEC07150 (host-only)

Lane UFSWIN. Scratch `tmp/phase-ufswin/` only (deleted at lane end,
verified empty). No device touched, no Windows build, no git ops on the
project. Deliverables: this file, `patches/ufs-inf-fix.patch` (**NEGATIVE**,
comment-only), `scripts/test-ufswin.py`, `logs/phase-ufswin-*.log`.

## Sources

- `acpi/merged8/a71-merged8.dsl` UFS0 block (§1, quoted verbatim).
- `INVENTORY.md`:55 (UFSDxe stock note), :73-74 (WLAN SUBSYS situation —
  no UFS rows in INVENTORY beyond :19/:54-55 storage declarations).
- `acpi/UKEBUILD-AUDIT.md` (§ Integration verdict: no Moorea `UfsUcode.inf`,
  no BSP INF for UFS0 `QCOM24A5`), `acpi/UKEFIX-AUDIT.md` (uke INF now
  SUBSYS-wired), `patches/uke-wiring-fix.patch:90-99`.
- `DRIVERS-AUDIT.md:71-72,84-89,230` (`NO-INF-INBOX-STORAGE` rows).
- BSP: local copy found first (bounded search) at
  `tmp/phase-drivers2/moorea-pristine/` @ `3a2f39bc612f648c1e12c6dfa38821229b0e95c7`
  (read-only scan; no clone performed, other lane's tree untouched).
  Provenance URL: `https://github.com/Project-Aloha/windows_silicon_qcom_moorea`
  (`acpi/PILFW-AUDIT.md:12`; `RESEARCH.md:13` pins the same commit.
  `INVENTORY.md` itself carries no Moorea URL.) Scans:
  `logs/phase-ufswin-scan.log`, `logs/phase-ufswin-sisters.log` (UTF-16 decoded).

## 1. UFS0 ACPI identity (merged8, verbatim)

`acpi/merged8/a71-merged8.dsl:429-457` (PSUB defined :35
`Name (PSUB, "SEC07150")`):

```
        Device (UFS0)
        {
            Name (_DEP, Package (0x02) { \_SB.PEP0, \_SB.GIO0 })
            Name (_HID, "QCOM24A5")
            Alias (\_SB.PSUB, _SUB)
            Name (_UID, Zero)
            Name (_CCA, Zero)
            Method (_CRS, 0, NotSerialized)
            {
                Name (RBUF, ResourceTemplate ()
                {
                    Memory32Fixed (ReadWrite, 0x01D84000, 0x00014000)
                    Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, )
                    { 297 }
                    // UFS device reset: TLMM119, active-low (mainline
                    // &ufs_mem_hc reset-gpios; stock dev-reset states
                    // pull-down, drive low/high). See acpi/GPIO-AUDIT.md.
                    GpioIo (Exclusive, PullDown, 0x0000, 0x0000, IoRestrictionNone,
                        "\\_SB.GIO0", 0x00, ResourceConsumer, ,)
                    { 119 }
                })
                Return (RBUF)
            }
            Device (DEV0)
            {
                Method (_ADR, 0, NotSerialized) { Return (0x08) }
                Method (_RMV, 0, NotSerialized) { Return (Zero) }
            }
        }
```

Facts: `_HID "QCOM24A5"` → hardware ID `ACPI\QCOM24A5`. `_SUB` is an
alias of `\_SB.PSUB` = `"SEC07150"`, so Windows can form
`ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150`. **No `_CID`** in UFS0 (unlike
SDC2's doc-proven `PNP0D40` added by the merged3 storage fragment,
:1738-1741; DSL comment :1722-1723 records Microsoft documents no UFS
`_CID` and no sister UFS0 `_DSM/_DMA`). **No `_HRV`** in UFS0, so a
`&REV_0001` hardware ID is format-proven but match-unproven (inert if
Windows never generates it; cf. UKEFIX-AUDIT §1).

## 2. BSP INF inventory (Moorea @3a2f39b, 109 INFs decoded)

Filename/content sweep for `*Ufs*` / `*UKE*` / `*stor*` (any file type):

| Pattern | Hits | Detail |
|---|---|---|
| INF filename `*ufs*`/`*uke*`/`*stor*` | **0** | no Storage directory in BSP (top-level: Audio…WLAN, no Storage) |
| Any filename matching | **0** | scan log §FILENAME |
| `.sys` filename matching `ufs`/`stor`/`uke`/`disk`/`sdhci` | **0** | of 83 `.sys` total, none storage |
| Content `QCOM24A5` / `24A5` / `VEN_QCOM&DEV_24A5` | **0 / 0 / 0** | decoded text, all 109 INFs |
| Content `storport` / `ufshc` / `UfsUcode` / `UKE` / `sdhci` / `storahci` / `stornvme` / `PNP0D40` | **0** each | `TOKEN_TOTALS`, scan log |

So the BSP inventory table for UFS/stor INFs is **empty**: no path, no
Models lines, no Class, no service binary — there is no BSP INF to quote.
This independently reproduces `DRIVERS-AUDIT.md:230` and the merged8 DSL
comment :1714-1716 ("No INF in Moorea BSP @3a2f39b (109 INFs, UTF-16
decoded) binds QCOM24A5 (UFS0) or QCOM2466 (SDC2)").

**Which INF binds merged8 UFS0 `ACPI\QCOM24A5`?** None in the BSP. The
sole binder is outside the BSP: `drivers/uke-ufs/uke_ufs.inf`
(MuxYang/uke-woa-repository @7051f4a…), a clean-room StorPort miniport
INF (`UkeUfs.ServiceDesc = "UKE SM7150 UFS StorPort Miniport"` after
port2). Its Models section after `patches/uke-wiring-fix.patch`
(`uke_ufs.inf:32-35`, applied rc=0 in the UKEFIX lane):

```
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\UKE0001
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\QCOM24A5
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\VEN_QCOM&DEV_24A5&SUBSYS_SEC07150
%UkeUfs.DeviceDesc% = UkeUfs_Inst, ACPI\VEN_QCOM&DEV_24A5&REV_0001
```

Service binary: `uke_ufs.sys` (`acpi/UKEBUILD-AUDIT.md:97`; build output
is unsigned `uke_ufs_unsigned.sys`, imports asserted `== ['storport.sys']`).
The INF `[Version]` Class/ClassGuid lines are not carried by any patch
context in this repo and are **not asserted here** (no invention); the
miniport role is proven by `StorPortInitialize` + the import invariant
(UKEFIX-AUDIT §3). Plain `ACPI\QCOM24A5` alone already matches UFS0
`_HID` as a compatible ID; the SUBSYS line only improves ranking.

## 3. SUBSYS_SEC07150 coverage

BSP Models lines (RHS of `=`) containing `&SUBSYS_`: **90 lines in 21
files, SEC07150 among them: 0**. `SEC07150` token count per file is 0 in
all 109 INFs (88 files have no `&SUBSYS_` Models lines at all; the 21
below each have 0 SEC07150):

| &SUBSYS_ Models lines | SEC07150 | INF |
|---|---|---|
| 8 | 0 | `Drivers/Audio/Device/qcauddev7150.inf` |
| 4 | 0 | `Drivers/Bluetooth/BTFMUART/qcbtfmuart7150.inf` |
| 2 | 0 | `Drivers/Graphics/DXKM/qcdx7150.inf` |
| 8 | 0 | `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` |
| 4 | 0 | `Drivers/WLAN/qcwlan7150.inf` |
| 2 | 0 | `Extensions/Audio/ACDB/qcacsp7150.inf` |
| 3 | 0 | `Extensions/Audio/AudMiniport/qcaudminiport_Extension7150.inf` |
| 1 | 0 | `Extensions/Audio/Device/qcauddev_ext7150.inf` |
| 4 | 0 | `Extensions/Bluetooth/qcbtfmuart_ext7150.inf` |
| 4 | 0 | `Extensions/Cellular/RILComponentExtension/qcWMRil_mbb_ext7150.inf` |
| 4 | 0 | `Extensions/HexagonLoader/qcpilEXT7150.inf` |
| 4 | 0 | `Extensions/PMIC/BatteryCurrentLimiter/qcfgbclext7150.inf` |
| 12 | 0 | `Extensions/Subsystems/Audio/qcsubsys_ext_adsp7150.inf` |
| 12 | 0 | `Extensions/Subsystems/Compute/qcsubsys_ext_cdsp7150.inf` |
| 6 | 0 | `Extensions/Subsystems/Modem/qcsubsys_ext_mpss7150.inf` |
| 2 | 0 | `Extensions/Subsystems/ModemConfig/mcfg_subsys_ext7150.inf` |
| 2 | 0 | `Libraries/Cellular/VideoOverLTESink/qcimssink_mbb_ext7150.inf` |
| 2 | 0 | `Libraries/Cellular/VideoOverLTESource/qcimssrc_mbb_ext7150.inf` |
| 2 | 0 | `Services/Cellular/IMSData/QcIMSDataDaemon_mbb_ext7150.inf` |
| 2 | 0 | `Services/Cellular/IMSQMI/QcIMSQMIDaemon_mbb_ext7150.inf` |
| 2 | 0 | `Services/RCS/QcRCSPresSvc_mbb_ext7150.inf` |

Sister SUBSYS values present are `IDP07150`/`QRD07150`/`IDPA7150`/
`QRDA7150` (plus `CLS07150`/`QSIP7150` audio extras) — never `SEC*`.
`&REV_0001` Models lines in the whole BSP: **2**, both in
`Drivers/SOC/SMMU/qcsmmu7150.inf:44,47`:
`%SMMU.DeviceDesc% = SMMU_Device_7150[_TI], ACPI\VEN_QCOM&DEV_1409&REV_0001`.

**Consistency of our uke SUBSYS wiring:** same format, proven verbatim
from live BSP INFs (`logs/phase-ufswin-sisters.log`):

- SUBSYS separate-line form — `qcdx7150.inf:106`
  `%QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150`;
  `qcbtfmuart7150.inf:44`
  `%UartBtAPQ7150% = QCABTUART, ACPI\VEN_QCOM&DEV_1471&SUBSYS_IDP07150`.
  Sister rule (`qcdx7150.inf:102-107`): plain `ACPI\QCOM143A`, then
  `VEN_…&REV_…` lines, then `VEN_…&SUBSYS_…` lines — separate lines per
  qualifier; no combined `&SUBSYS_…&REV_…` line exists in the BSP.
  Our uke lines follow exactly this (separate SUBSYS and REV lines,
  plain kept).
- REV_0001 exact token — `qcsmmu7150.inf:44,47` above; our
  `ACPI\VEN_QCOM&DEV_24A5&REV_0001` matches that format byte-for-byte
  in shape. Match on UFS0 remains unproven (no `_HRV`, §1); the SUBSYS
  line is the load-bearing one and its `_SUB` source is proven.

Verdict: uke wiring is **consistent** with the Moorea sister pattern;
BSP SEC07150 coverage is **0/109 INFs** because the BSP predates any SEC
board and ships no storage INF at all.

## 4. Boot-critical chain for installing Windows on UFS

| # | Link | Verdict for A71 ACPI ids | Evidence |
|---|---|---|---|
| 1 | StorPort miniport (uke_ufs) | **BOUND (textual)** — `ACPI\QCOM24A5` plain + `&SUBSYS_SEC07150` + `&REV_0001` | `patches/uke-wiring-fix.patch:96-99`; Windows ARM64 build + signing still pending (host-only lane, UKEBUILD §Build spec) |
| 2 | Qualcomm `UfsUcode`-style stock miniport in BSP | **NO-INF** | 0 hits for `UfsUcode`/`ufshc`/`storport` in 109 INFs; no storage `.sys` (§2) |
| 3 | Disk class above the miniport | **NO-INF in BSP; inbox-expected, device-unproven** | no BSP disk INF and no UFS `_CID` contract (§1); Windows disk stack attaches to StorPort LUNs once link 1 enumerates — claimed nowhere in-tree, needs on-device proof |

**UFSDxe vs Windows-side (2 lines):** UFSDxe is a UEFI DXE driver inside
the stock XBL DXE volume (GUID `0D35CD8E-97EA-4F9A-96AF-0F0D89F76567`,
`INVENTORY.md:55`); it brings UFS up before the OS so firmware can read
the ESP — the phoenix copy resets the phone (`TZBSP_ERR_FATAL_SMMU_FAULT`),
hence A71 stock extraction is mandatory. The Windows-side uke StorPort
miniport is a different binary with an INF, taking over only after
Windows boots; UFSDxe has no INF and is never loaded by Windows.

## 5. Gaps patch — NEGATIVE

`patches/ufs-inf-fix.patch` is **comment-only, zero hunks**. A POSITIVE
patch requires a BSP INF that must bind UFS0, lacks an `SEC07150` line,
while a sister `SECxxxx` pattern exists in the same file family. Neither
half holds: no BSP INF binds `QCOM24A5` at all (§2), and no `SECxxxx`
pattern exists anywhere in the BSP (§3 — sister patterns are
IDP/QRD-prefixed, in non-storage families). Patchable BSP gaps: **0**.
The one missing BSP INF (UFS0) is by-design covered by uke, whose INF
must not be patched here (already SUBSYS-wired, UKEFIX lane). Inventing
a BSP storage INF or editing uke_ufs.inf would both be wrong.

## 6. Harness

`python3 scripts/test-ufswin.py` (stdlib only):

- **Live mode** (`--bsp <dir>`, e.g. the local Moorea copy or
  `tmp/phase-ufswin/moorea`): re-decodes all INFs; asserts INF count
  109, zero `*ufs/*uke/*stor*` filenames, token totals 0 for
  `QCOM24A5`/`SEC07150`/`storport`/`UfsUcode`…, 90 `&SUBSYS_` Models
  lines with 0 SEC07150, `REV_0001` = 2 (qcsmmu only), 0 matching `.sys`
  of 83, sister lines verbatim in qcdx/qcsmmu/bt INFs, plus DSL checks.
- **Static mode** (default when no BSP dir present — the post-cleanup
  state): asserts the embedded tables above against
  `patches/ufs-inf-fix.patch`, `patches/uke-wiring-fix.patch`, this
  audit, and the merged8 DSL. Prints its mode.
- **Seed** (`--seed`): flips `IDP07150`→`SEC07150` in a tmp INF copy →
  coverage assert FAILs, exit 1 (`logs/phase-ufswin-seed.log`).

Recreate scratch (deleted at lane end):
```sh
mkdir -p tmp/phase-ufswin
git clone --depth 1 https://github.com/Project-Aloha/windows_silicon_qcom_moorea tmp/phase-ufswin/moorea
git -C tmp/phase-ufswin/moorea checkout 3a2f39bc612f648c1e12c6dfa38821229b0e95c7
python3 scripts/test-ufswin.py --bsp tmp/phase-ufswin/moorea
python3 scripts/test-ufswin.py --seed --bsp tmp/phase-ufswin/moorea
```
