# DISPLAYIDS1 audit — DISPLAYSPEC1 stop-gaps GAP-DOD-ID / GAP-CHILD-HID / GAP-DXKM-ONDEVICE, evidence only

Lane DISPLAYIDS1 (display priority). Caps LIGHT: no builds, no device, no network, no QEMU, no repo edits. Python stdlib census/strings only, `nice -n 10`. Scratch only `tmp/phase-displayids1/` (harness-created, deleted + verified absent every run). Read first: `DISPLAYSPEC1-AUDIT.md` (gap tokens/definitions), `DISPLAY1-AUDIT.md` (INF bind table, GPU0/IMM/MMU binds, DXKM method, panel timings, staged paths).

**VERDICT: DISPLAYIDS-PARTIAL** — gaps remaining: GAP-DOD-ID open (NO-ID-EVIDENCE for an A71-valid `_DOD` id; sole candidate `0x00024321` disqualified, §1), GAP-CHILD-HID open (0 evidenced usable child `_HID`; INF evidences parent GPU0 only, DTSI compatibles are DTSI-only, §2), GAP-DXKM-ONDEVICE open (spec only, §4). DXKM string counts re-confirmed live (§3). Nothing invented.

## 1. GAP-DOD-ID — `_DOD` implementations / display-device-id constants

Search scope (exact, this lane):

| Tree | Extensions scanned | Files | `_DOD` result |
|---|---|---|---|
| `/home/signalss/galaxy-a71-win11arm/acpi` (project, excl. `tmp/` scratches) | `.dsl`, `.asl` | 15 `.dsl`, 0 `.asl` | only merged6/7/8/9 stub (below) |
| `/home/signalss/a71/uefi` (feed tree) | `.dsl` 144, `.asl` 51, `.c` 5216, `.h` 3653, `.inc` 396, `.dsc` 150 | 9610 | 18 hits, all `.dsl` sister DSDTs; 0 in `.c/.h/.inc/.dsc` (Mu display/GOP DXE C/H code: 0 `_DOD`, 0 `DisplayOutput`) |
| `/home/signalss/a71/hakios` | `.c` 392, `.h` 273, `.inc` 4 (`.dsl/.asl` 0) | 669 | 0 hits |
| `/home/signalss/a71-mainline` (whole tree) | `.dts` 5204, `.dtsi` 4330 | 9534 | 0 hits (DT has no `_DOD`) |

Project A71 state (unchanged): `acpi/merged9/a71-merged9.dsl:1046` `Name (_DOD, Package (0x01) { Zero })`, comment :1042-1045 "sister _DOD Package {0x24321} is the AVS0 camera child _ADR (surya:38609-38615), not a panel ID". No A71 stock DSDT exists in feed tree (`Silicium-ACPI/Platforms/Samsung/` = a10,a52q,a52sxq,b4q,b5q,gta3xllte,gtaxllte,gts8p,q2q,r0q,r9qb2,starlte,x1s — no `a71/`).

Every candidate value found — exactly one distinct value, `0x00024321`, in 18 sister/rule DSDTs (value line = `_DOD` line +2 in all 18):

| # | Source path:line (`_DOD` Name / value) |
|---|---|
| 1 | `/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Kailua/Decompiled/DSDT_MTP.dsl`:10899 / :10901 |
| 2 | `/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Cedros/Decompiled/DSDT_IDP.dsl`:13086 / :13088 |
| 3 | `/home/signalss/a71/uefi/Silicium-ACPI/Silicon/Qualcomm/Lahaina/Decompiled/DSDT_MTP.dsl`:9709 / :9711 |
| 4 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl`:38609 / :38611 |
| 5 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/vayu/Decompiled/DSDT.dsl`:79818 / :79820 |
| 6 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/pipa/Decompiled/DSDT.dsl`:89519 / :89521 |
| 7 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/lisa/Decompiled/DSDT.dsl`:20174 / :20176 |
| 8 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/nabu/Decompiled/DSDT.dsl`:84466 / :84468 |
| 9 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/cepheus/Decompiled/DSDT.dsl`:78815 / :78817 |
| 10 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/renoir/Decompiled/DSDT.dsl`:12751 / :12753 |
| 11 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/venus/Decompiled/DSDT.dsl`:13360 / :13362 |
| 12 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/miatoll/Decompiled/DSDT.dsl`:49273 / :49275 |
| 13 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Xiaomi/alioth/Decompiled/DSDT.dsl`:16079 / :16081 |
| 14 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Samsung/a52sxq/Decompiled/DSDT.dsl`:14984 / :14986 |
| 15 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/Samsung/a52q/Decompiled/DSDT.dsl`:49648 / :49650 |
| 16 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/OnePlus/lemonade/Decompiled/DSDT.dsl`:9709 / :9711 |
| 17 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/LG/mh2/Decompiled/DSDT.dsl`:78702 / :78704 |
| 18 | `/home/signalss/a71/uefi/Silicium-ACPI/Platforms/LG/caymanslm/Decompiled/DSDT.dsl`:54126 / :54128 |

Disqualification (evidence, not opinion): in SM7150 sisters the same value is the AVS0 camera child — surya `Device (AVS0)` :38613 `_ADR 0x00024321` :38615, then `CHDV` CHILDDEV package `0x00024321` :38642 / `"QCOM_AVStream_7150"` :38643 / `"Qualcomm Camera AVStream Mini Driver"` :38645; a52q identical shape (`AVS0` :49652-49654, CHDV value :49681, AVStream :49682). DISPLAY1 §2/G1 and DISPLAYSPEC1 GAP-DOD-ID already adjudicate: copying `0x24321` as A71 panel `_DOD` id is wrong. Mu GOP/DXE C code adds no id (generic `GraphicsOutput`/`EDID` protocols only, `_DOD` 0 hits above; hakios panel code 0 hits).

**Token: NO-ID-EVIDENCE** — no A71-valid `_DOD` display id exists in searched scope. Candidate count: distinct values 1, A71-valid 0. GAP-DOD-ID remains open.

## 2. GAP-CHILD-HID — MDP/DSI/PANEL child `_HID` candidates (must not invent)

Staged INF census re-verified live: 110 INFs under `vendor/drivers/` (UTF-16LE decode, DISPLAY1 method), sole Display-class INF `Drivers/Graphics/DXKM/qcdx7150.inf` (`Class = Display` :16). Its full Models hardware-ID set (:102-108): `ACPI\QCOM143A`, `ACPI\VEN_QCOM&DEV_143A`, `…&DEV_143A&REV_0D13`, `…&DEV_143A&REV_0912` (QCDX_Inst), `…&DEV_143A&SUBSYS_IDP07150`, `…&DEV_143A&SUBSYS_SEC07150`, `…&DEV_143A&SUBSYS_IDPA7150` (QCDX_Inst_IDP_7150) = 7 model lines, 1 distinct HID. GPU0 `_DEP` companions (not display children): `Drivers/SOC/IOMMU/qciommu7150.inf:40` `ACPI\QCOM149B` (IMM0/1), `Drivers/SOC/SMMU/qcsmmu7150.inf:44,47` `ACPI\VEN_QCOM&DEV_1409&REV_0001` ×2 (MMU0/1). Display-token ACPI model lines across all 110 INFs: MDP 0, DSI 0, PANEL 0, DISP 0, MDSS 0, DPU 0; `S6E3FA9`/`AMB667` in 0 INFs.

Stock DTSI compatibles (`/home/signalss/a71-mainline/linux-mainline/arch/arm64/boot/dts/qcom/sm7150.dtsi` unless noted):

| Candidate | Source | Class |
|---|---|---|
| `ACPI\QCOM143A` (+ VEN_QCOM&DEV_143A variants, 7 lines :102-108) | `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf` | EVIDENCED-IN-STOCK-INF — but GPU0 **parent**, not MDP/DSI/PANEL child; not usable as child `_HID` |
| `qcom,sm7150-mdss` (mdss node :1992) | `sm7150.dtsi:1993` | EVIDENCED-DTSI-ONLY |
| `qcom,sm7150-dpu` (mdp node `display-controller@ae01000` :2015) | `sm7150.dtsi:2016` | EVIDENCED-DTSI-ONLY |
| `qcom,sm7150-dsi-ctrl`, `qcom,mdss-dsi-ctrl` (dsi0 node :2177) | `sm7150.dtsi:2178`, `:2179` | EVIDENCED-DTSI-ONLY |
| `qcom,dsi-phy-10nm` (phy node :2242) | `sm7150.dtsi:2243` | EVIDENCED-DTSI-ONLY |
| `samsung,s6e3fa9-amb667um06` (panel@0 :2205) | `sm7150-samsung-a71.dts:2206` | EVIDENCED-DTSI-ONLY |
| `Device (MDP0/DSI0/PANEL)` + invented `_HID "QCOM…"` / any MDP/DSI/PANEL ACPI HID | no INF/DTSI/DSL source | INVENTED — excluded, unusable (DISPLAYSPEC1: binds nothing) |

Counts: child-HID candidates considered — INF display HWIDs 1 distinct (parent only), DTSI-only compatible strings 6 across 5 nodes, INVENTED excluded. **Evidenced usable child `_HID` = 0.** DTSI `compatible` strings are not ACPI `_HID`s; translating one into `_HID "QCOM…"` would be inventing. GAP-CHILD-HID remains open.

## 3. GAP-DXKM-ONDEVICE (disk half) — DXKM `.sys` string census re-run

Method (DISPLAY1 §3, quoted gist): byte-count patterns in `qcdxkm7150.sys` (2875504 B, `vendor/drivers/Drivers/Graphics/DXKM/`) in ASCII and UTF-16LE, plus ASCII/UTF-16 string extraction for context. DISPLAY1 result to reproduce: generic `DSI` ×105 ASCII, `mdss` ×65, `S6E3FA9` count 0 (ASCII and UTF-16), `AMB667` 0.

Live actuals this lane (`S6E3FA9 ascii=0 utf16le=0` — CONFIRMED, denied any nonzero):

| Pattern group | ASCII count | UTF-16LE count | Context strings (≤20) |
|---|---|---|---|
| `PNP` | 0 | 0 | none |
| `QCOM` | 2 | 9 | ASCII: `\REGISTRY\MACHINE\Software\QCOM\Drivers\DxKMD`, `\REGISTRY\MACHINE\Software\QCOM\Drivers\DxKMD\Miniport\QDSS`. UTF-16LE (9): `\Registry\Machine\Software\QCOM\Drivers\DxKMD\Miniport\Calibration\Default`, `\REGISTRY\MACHINE\Software\QCOM\Drivers\DxKMD`, `\REGISTRY\MACHINE\Software\QCOM\Drivers\DxShared`, `QCOM_AVStream_8974`, `VEN_QCOM&DEV__AVSTREAM`, `QCOM_AVSTREAM`, `QCOM\OPM_PUB.PROVISION`, `QCOM\OPM_PRIV.PROVISION`, `\Device\QCOM_PEPDriver` |
| `ACPI\` / `VEN_QCOM` / `DEV_143A` / `SEC07150` / `143A` | 0 / 0 / 0 / 0 / 0 | 0 / 1 / 0 / 0 / 0 | sole VEN_QCOM hit is camera `VEN_QCOM&DEV__AVSTREAM` (UTF-16LE), not display |
| Panel-id group: `S6E3FA9`, `AMB667`, `AMB667UM06`, `NT36672`, `ANA6705`, `sw43404` | 0 each | 0 each | none |
| DISPLAY1 generics (reproduction): `DSI`, `mdss`, `MDP`, `Panel`/`panel` | 105 / 65 / 5 / 5 | 3 / 0 / 0 / 7+4 | e.g. `Connection: DSI Video mode`, `Connection: DSI Command mode)`, `MDP_REGS`, `MIPI_DSI_REGS` (DISPLAY1 dxkm2.log) |

`S6E3FA9=0` CONFIRMED. DXKM binary carries no A71 panel identity and no PNP/QCOM143A hardware-id strings (bind is INF/ACPI-side, §2). Disk half of GAP-DXKM-ONDEVICE re-confirmed; on-device half still missing (§4).

## 4. GAP-DXKM-ONDEVICE — what on-device evidence would close it (spec only, no device ops attempted)

All three gaps close with one booted-Windows capture set (FD image, DXKM installed, GPU0 bound). Tools/outputs named, none run this lane:

1. **Bind proof (INF section actually matched):** Device Manager (`devmgmt.msc`) → display/GPU0 device → Properties → Details → Hardware Ids + Compatible Ids (screenshot/text), and/or PowerShell `Get-PnpDevice -InstanceId 'ACPI\QCOM143A*' | Get-PnpDeviceProperty` / `pnputil /enum-devices /instanceid "ACPI\QCOM143A" /ids /drivers`. Output distinguishes plain `QCDX_Inst` vs `QCDX_Inst_IDP_7150` (SEC07150/IDP07150) match.
2. **DXKM runtime vs panel:** does display survive DXKM start past GOP handoff lit at cmd-mode 1080x2400, or black/garbled — timestamped photo/screen capture + Event Viewer display/DxKMD events, `%WINDIR%\INF\setupapi.dev.log`, `dxdiag` Display section. This is the DISPLAY1 G1 device log.
3. **`_DOD`/child expectation:** on-device registry export `reg export HKLM\Software\QCOM\Drivers\DxKMD` (key evidenced in binary strings, §3) + setupapi log, showing which `_DOD` entry/child DXKM enumerates or ignores. Only such output can validate any `_DOD` id or child `_HID`; until then both stay uninvented.
4. **Offline catalog partial (disk, no closure):** `qcdx7150.cat` present on disk next to INF/sys (893233 B) — presence only. Closure needs Windows-side `signtool verify /pa` / `pnputil` driver-package validation output post-boot; host-side strings cannot prove SEC07150 catalog membership.

## 5. Harness

`scripts/test-displayids1.py` (stdlib only, ≤30s): live re-grep/re-count asserts audit tokens + actuals — INF count 110, sole Display INF = qcdx, qcdx model lines 7 exact HWIDs, display-token ACPI model lines 0; `_DOD` sweep (project merged9 Zero stub; uefi `.dsl/.asl` 18 hits all value `0x00024321`; uefi `.c/.h/.inc/.dsc` + hakios `.c/.h/.inc` 0); DTSI compatible lines exact; DXKM counts exact (`PNP` 0/0, `QCOM` 2/9, `S6E3FA9 ascii=0 utf16le=0`, `DSI` 105, `mdss` 65). `--seed` flips `DISPLAYIDS-PARTIAL`→`DISPLAYIDS-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-displayids1/` self-cleaned + verified absent every run. Logs: `logs/phase-displayids1-harness.log`, `logs/phase-displayids1-seed.log`, `logs/phase-displayids1-harness-postclean.log`, `logs/phase-displayids1-cleanup.log`.

Verdict: **DISPLAYIDS-PARTIAL** — GAP-DOD-ID (NO-ID-EVIDENCE, A71-valid), GAP-CHILD-HID (0 evidenced child `_HID`), GAP-DXKM-ONDEVICE (spec §4) all remain. Next step is the §4 on-device capture; no ACPI `_DOD`/child edit is evidence-safe before it.
