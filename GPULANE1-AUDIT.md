# GPULANE1-AUDIT — full GPU/Display install+load chain (INF → CopyFiles → service → DXKM strings)

Lane GPULANE1. LIGHT host-only, read-only trees/binaries, no builds/device/flash/QEMU/network/disassemblers.
Python stdlib only, `nice -n 10`. Scratch only `tmp/phase-gpulane/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-gpulane1-census.log`, `logs/phase-gpulane1-harness.log`,
`logs/phase-gpulane1-harness-seed.log`, `logs/phase-gpulane1-harness-postcleanup.log`.

## Prior quotes (read-first, numbers checked live below)

- GPU1 (`GPU1-AUDIT.md`): merged9 `GPU0` :994 `_HID "QCOM143A"` :996, `_SUB` alias PSUB=`SEC07150` :997,
  `_HRV 0x7C` :1000, `_DEP` 10-target :1009-1021, `_CRS` MDSS-only `0x0AE00000,0x00151000` :1037 + IRQ `0x73` :1038;
  INF binds `qcdx7150.inf:102` plain, `:103` VEN, `:107` SUBSYS_SEC07150; `.mbn` files in DXKM;
  `qcdxkm7150.sys` 20 `Gmu*` hits; `gmu_token_hits_all_infs=0`.
- GPU12INFFW1: staged INF 77110 B sha256 `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b`,
  `.mbn` ×4 :60/:61/:310/:311, `CopyFiles` ×5 :112/:118/:124/:130/:136, NTarm_11→11 dests :310/:311,
  `AddService` ×5 :243/:246/:249/:252/:255, `ServiceBinary` :262; staged mbn shas in §2.
- QCDXHVID1: `[QC.NTARM64]:101` (no literal `Models`, ×0), entries :102–:108 (7), `QCOM143A` ×1 :102,
  `ACPI` ×7 :102-108, `SUBSYS` ×3 :106-108.
- QCDXSVC1: one service `QCDX`→`QCDX_Service`→`%13%\qcdxkm7150.sys` :262; `UpperFilters`/`LowerFilters`/`KmdfService` ×0;
  `Display` ×6, `Panel` ×7, `Proxy`/`KMDA`/`KMDF` ×0; Panelcfg at :288 values 200/319970.
- IDPSEC1: `[QCDX_Inst_IDP_7150.NT]:134` span :134-139, `[.NT.Services]:254` span :254-256;
  IDP-only substantive ref vs base `[QCDX_Inst.NT]:110` is `QCDX_PanelcfgOverrides` on `AddReg` :137.
- PANELCFG1/PANELCFGALL1: `[QCDX_PanelcfgOverrides]:288`, `PanelCfg` hits ×7 [119,125,131,137,288,289,290],
  values `PanelCfg1BrightnessMinLuminance`=`200` :289, `PanelCfg1BrightnessMaxLuminance`=`319970` :290.
- GPU19SYSROOTU1/GPU18SYSROOT1/GPU17FILEOPEN1: DXKM sys `\SystemRoot` A×1 @0x13da30 (`\SystemRoot\%s`),
  U×5 @0x142fd0,0x143030,0x18a7c0,0x18b270,0x18b330 — concrete `qcdxsrmstore.dat` ×2 (lowercase `system32`),
  `qcdispproxy.sys`/`paneldriver.sys`/`bridgedriver.sys` ×1 each; `\\SystemRoot` (double) ×0.
- GPU13SUCALL1: 27 Graphics binaries, 7150 `.mbn` filenames ×0 everywhere A/U, `SecureUcodeLoad` ×1 @0x2a3ec8 +
  `SecureUcodeAuthenticate` ×1 @0x2a3ed8 only in DXKM sys, `.mbn` A×1/U×18 DXKM only.
- GPU14LOADIMG1: `LoadImage`/`AuthenticateImage`/`VerifyImage` ×0 A/ci/U; `LoadAndReset` ×6, `TZ_AUTH` ×2 in VedPil
  cluster; first `IOCTL_PIL_TZ_LOAD_IMAGE` 38360 B (0x95d8) from `SecureUcodeLoad`; `PILRegistration` @0x2a3cc0,
  `PILActivation` @0x2a3cd0 are suc-window config keys.

## Verdict: GPULANE1-CHAIN-INFFW-NAMED-BINARYLITERAL-GAPS

INF install chain is fully named live (§1): 7 Models binds, 29 CopyFiles file-lines over 5 dest sections,
5 `AddService` rows → 1 service → `%13%\qcdxkm7150.sys`, `AddReg` refs to 3 sections. Staged `.mbn` payloads
are byte-equal to pristine (§2). Binary side gaps (§3–§4): **no literal 7150 firmware filename/path in any
DXKM `.sys`/`.dll` (A or U, 27/27 files)** — `.mbn` filename literals are other-SoC only except sampleap;
PIL↔GMU has **no shared run** (string-table proximity 56–72 B only, VedPil cluster ~38 kB away);
4 companion files named by DXKM `\SystemRoot` paths are **absent ×0** from staged Graphics (31 files),
whole `vendor/drivers` (770 files), and pristine Graphics (31 files). Load execution stays unproven.

Headline mismatches: **none** vs prior audits for INF size/sha (77110 B, `f8c319e4…e15b`), DXKM sys
(2875504 B, `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`), both `.mbn` (§2).
Staged INF ≠ pristine INF (77110/`f8c319e4…` vs 77692/`94734ad4cef055d9e2445eca0509a102611821dea78d6437609b9cfac560e3c1`,
369 vs 368 lines) — same mismatch GPU12INFFW1 already headlined; `.mbn`/`.sys`/`.cat` staged==pristine bytes (§2).

## 0. Subjects hash-spot (read-only, live)

| Subject | Path | Size | sha256 | Staged==pristine? |
|---|---|---|---|---|
| INF staged | `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf` | 77110 | `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b` | no (see pristine row) |
| INF pristine | `tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM/qcdx7150.inf` | 77692 | `94734ad4cef055d9e2445eca0509a102611821dea78d6437609b9cfac560e3c1` | — |
| DXKM sys staged | `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys` | 2875504 | `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c` | **Y** |
| DXKM sys pristine | `tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/DXKM/qcdxkm7150.sys` | 2875504 | `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c` | **Y** |
| qcvss mbn staged/pristine | `.../DXKM/qcvss7150.mbn` (both trees) | 1159200 | `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d` | **Y** |
| suc mbn staged/pristine | `.../DXKM/qcdxkmsuc7150.mbn` (both trees) | 14272 | `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771` | **Y** |
| cat staged/pristine | `.../DXKM/qcdx7150.cat` (both trees) | 893233 | `049e703b7251c7501b15f4cf7570a434f3c27cc2e8c449d0a15c158b507f3970` | **Y** |
| ACPI spot | `acpi/merged9/a71-merged9.dsl` | 161533 | `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` | GPU0 :994, HID :996, _DEP :1009-1021, _CRS :1037-1038 MATCH GPU1 |

INF identity live: UTF-16LE BOM `ff fe`, 369 decoded lines, 31 `[` headers :14–:332.
Pristine INF: UTF-16LE BOM, 368 lines, `.mbn` lines [60,61,309,310], `CopyFiles` [111,117,123,129,135],
`AddService` [242,245,248,251,254], `ServiceBinary` :261 (all −1 vs staged from :111 onward; mbn source lines :60/:61 unchanged).

## 1. INF `qcdx7150.inf` (UTF-16LE, sha above) — Models / CopyFiles / AddService / AddReg

### 1.1 Version + DestinationDirs (DIRIDs)

```inf
:14 [Version]
:16 Class       = Display
:19 DriverVer   = 11/17/2023, 27.20.1000.0000
:20 CatalogFile = qcdx7150.cat
:23 [DestinationDirs]
:25 ; 11 = system32
:27 ; 13 = system32\FileRepository\DriverStore
:29 QCDX.Files.NTarm_13   = 13
:30 QCDX.Files.NTarm_11   = 11
:31 QCDX.Files.NTarm_10   = 10, SysWow64
:32 QCDX.Files.NTarm_10_2 = 10, SysArm32
:33 QCDX.Files.NTarm_10_3 = 10, SyChpe32
```

Literal token `Models` (CI) ×0; functional chain `[Manufacturer]:98` → `:99 %QC% = QC, NTARM64` → `[QC.NTARM64]:101`.

### 1.2 Models entries (every entry, `[QC.NTARM64]:101` span :101–:109)

| Line | HWID (verbatim) | Install section | Desc |
|---|---|---|---|
| 102 | `ACPI\QCOM143A` | `QCDX_Inst` | `%QC_Device%`→618 GPU :337 |
| 103 | `ACPI\VEN_QCOM&DEV_143A` | `QCDX_Inst` | `%QC_Device%`→618 |
| 104 | `ACPI\VEN_QCOM&DEV_143A&REV_0D13` | `QCDX_Inst` | `%QC_Device_PAD%`→675 :338 |
| 105 | `ACPI\VEN_QCOM&DEV_143A&REV_0912` | `QCDX_Inst` | `%QC_Device_PAD%`→675 |
| 106 | `ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150` | `QCDX_Inst_IDP_7150` | `%QC_Device%`→618 |
| 107 | `ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150` | `QCDX_Inst_IDP_7150` | `%QC_Device%`→618 (A71-exact vs GPU0 `_SUB SEC07150`) |
| 108 | `ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150` | `QCDX_Inst_IDP_7150` | `%QC_Device%`→618 |

Verbatim lines (stripped; full set, 7/7 ≤10):

```inf
:102 %QC_Device%     = QCDX_Inst,          ACPI\QCOM143A
:103 %QC_Device%     = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A
:104 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0D13
:105 %QC_Device_PAD% = QCDX_Inst,          ACPI\VEN_QCOM&DEV_143A&REV_0912
:106 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDP07150
:107 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_SEC07150
:108 %QC_Device%     = QCDX_Inst_IDP_7150, ACPI\VEN_QCOM&DEV_143A&SUBSYS_IDPA7150
```

### 1.3 Install sections `.NT` — CopyFiles/AddReg/AddProperty refs (every ref line)

5 install sections, every `CopyFiles` ref line lists the same 5 Files sections; `AddReg` differs only by Panelcfg (base omits it):

| Install .NT (header) | CopyFiles line | AddReg line (refs) | AddProperty |
|---|---|---|---|
| `[QCDX_Inst.NT]` :110 | :112 all 5 | :113 `QCDX_SoftwareDeviceSettings, QCDX_MftRegistration` | :114 `WDTFSOCDeviceCategory` |
| `[QCDX_Inst_CLS_8180.NT]` :116 | :118 all 5 | :119 + `QCDX_PanelcfgOverrides` | :120 same |
| `[QCDX_Inst_MTP_8180.NT]` :122 | :124 all 5 | :125 + `QCDX_PanelcfgOverrides` | :126 same |
| `[QCDX_Inst_CLS_7150.NT]` :128 | :130 all 5 | :131 + `QCDX_PanelcfgOverrides` | :132 same |
| `[QCDX_Inst_IDP_7150.NT]` :134 | :136 all 5 | :137 + `QCDX_PanelcfgOverrides` | :138 same |

`CopyFiles` directive text (:112; :118/:124/:130/:136 identical refs, :136 whitespace-only variant per IDPSEC1):
`CopyFiles    = QCDX.Files.NTarm_13,         QCDX.Files.NTarm_11,  QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3`

AddReg-section references total: 5 directives = 14 target tokens —
`QCDX_SoftwareDeviceSettings` ×5 (:113/:119/:125/:131/:137, header :276),
`QCDX_MftRegistration` ×5 (same lines, header :140),
`QCDX_PanelcfgOverrides` ×4 (:119/:125/:131/:137, header :288; absent base :113).
Target-section key lines:

```inf
:276 [QCDX_SoftwareDeviceSettings]
:277 HKR,, InstalledDisplayDrivers,     %REG_MULTI_SZ%, qcdx11arm64xum7150,    qcdx11arm64xum7150,          qcdx11arm64xum7150,          qcdx12arm64xum7150
:279 HKR,, UserModeDriverName,          %REG_MULTI_SZ%, <>,                    %13%\qcdx11arm64xum7150.dll, %13%\qcdx11arm64xum7150.dll, %13%\qcdx12arm64xum7150.dll
:288 [QCDX_PanelcfgOverrides]
:289 HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMinLuminance, %REG_DWORD%, 200
:290 HKR, Miniport\DISPLAY\Config, PanelCfg1BrightnessMaxLuminance, %REG_DWORD%, 319970
```

`[QCDX_MftRegistration]:140` span :140–:238 (next header `[WDTFSOCDeviceCategory]:239`) — CLSID/MFT HKLM values only
(no GPU-service refs); component ref `:267 [QCDX_Inst.NT.Components]` → `:268 AddComponent = QDCMLibrary,, QDCMlib_Inst`
→ `:271 ComponentIDs = VEN_QCOM&DEV_143A&SWC_QDCM7150`.

### 1.4 SourceDisksFiles (source declarations, `:38` header, 29 nonblank rows :39–:72)

Counts: 29 rows (blanks at :42/:46/:50/:54/:68 excluded). `.mbn` source rows verbatim:

```inf
:60 qcvss7150.mbn              = 0,,
:61 qcdxkmsuc7150.mbn          = 0,,
```

All other 27 rows are `.sys`/`.dll` `= 0,,` declarations (:39 `qcdxkm7150.sys`, :40-67 UM/compiler/encoder DLLs,
:69-72 `qcdxsd*.dll`); full list in census log (`logs/phase-gpulane1-census.log` SourceDisksFiles block).
No other `.mbn` name in INF (`.mbn` CI count 4: :60/:61/:310/:311).

### 1.5 CopyFiles file sections — every row (source→dest DIRID), 29 file-lines

Dest per `[DestinationDirs]` §1.1: NTarm_13→13, NTarm_11→11, NTarm_10→10 SysWow64, NTarm_10_2→10 SysArm32, NTarm_10_3→10 SyChpe32.

`[QCDX.Files.NTarm_13]:292` → DIRID 13 (13 rows :293–:305):

```inf
:293 qcdxkm7150.sys
:294 qcdx11arm32um7150.dll
:295 qcdxarm32compiler7150.DLL
:296 qcdx12arm32um7150.dll
:297 qcdx11arm64xum7150.dll
:298 qcdx12arm64xum7150.dll
:299 qcdxarm64xcompiler7150.DLL
:300 qcvidencarm64xmfth2647150.DLL
:301 qcvidencarm64xmfthevc7150.DLL
:302 qcvidencmfth2647150.DLL
:303 qcvidencmfthevc7150.DLL
:304 qcdxsdarm32.dll
:305 qcdxsdarm64x.dll
```

`[QCDX.Files.NTarm_11]:307` → DIRID 11 `system32` (4 rows :308–:311; firmware dests here):

```inf
:308 qcvidencarm64xum7150.DLL,,, 0x00004000
:309 qchdcpumd7150.dll,,,        0x00004000
:310 qcvss7150.mbn,,,            0x00004000
:311 qcdxkmsuc7150.mbn,,,        0x00004000
```

`[QCDX.Files.NTarm_10]:313` → DIRID 10 SysWow64 (7 rows :314–:320; :317–:319 are dual-name lines dest,source):

```inf
:314 qcdx11x86um7150.dll,,,                                0x00004000
:315 qcdxx86compiler7150.DLL,,,                            0x00004000
:316 qcdx12x86um7150.dll,,,                                0x00004000
:317 qcvidencum7150.DLL,      qcvidencx86um7150.DLL,,      0x00004000
:318 qcvidencmfth2647150.DLL, qcvidencx86mfth2647150.DLL,, 0x00004000
:319 qcvidencmfthevc7150.DLL, qcvidencx86mfthevc7150.DLL,, 0x00004000
:320 qcdxsdx86.dll,,,                                      0x00004000
```

`[QCDX.Files.NTarm_10_2]:323` → DIRID 10 SysArm32 (1 row): `:324 qcvidencum7150.DLL,,, 0x00004000`

`[QCDX.Files.NTarm_10_3]:326` → DIRID 10 SyChpe32 (4 dual-name rows :327–:330):

```inf
:327 qcdx11x86um7150.dll,     qcdx11chpeum7150.dll
:328 qcdxx86compiler7150.DLL, qcdxchpecompiler7150.dll
:329 qcdx12x86um7150.dll,     qcdx12chpeum7150.dll
:330 qcdxsdx86.dll,           qcdxsdchpe.dll
```

Total CopyFiles file-lines: 13+4+7+1+4 = **29**. `.mbn` in CopyFiles sections: only NTarm_11 :310/:311 → DIRID 11.
Kernel `.sys` dest differs: NTarm_13 :293 → DIRID 13, matching `ServiceBinary = %13%\qcdxkm7150.sys` :262.

### 1.6 AddService rows (every row) + service section

| Line | Owning section | Row verbatim | Service section → binary |
|---|---|---|---|
| 243 | `[QCDX_Inst.NT.Services]` :242 | `AddService = QCDX, 0x00000002, QCDX_Service,` | `QCDX_Service` :257 → `%13%\qcdxkm7150.sys` :262 |
| 246 | `[QCDX_Inst_CLS_8180.NT.Services]` :245 | same | same |
| 249 | `[QCDX_Inst_MTP_8180.NT.Services]` :248 | same | same |
| 252 | `[QCDX_Inst_CLS_7150.NT.Services]` :251 | same | same |
| 255 | `[QCDX_Inst_IDP_7150.NT.Services]` :254 | same | same |

```inf
:257 [QCDX_Service]
:258 DisplayName   = %ServiceName%
:259 ServiceType   = %SERVICE_KERNEL_DRIVER%
:260 StartType     = %SERVICE_DEMAND_START%
:261 ErrorControl  = %SERVICE_ERROR_IGNORE%
:262 ServiceBinary = %13%\qcdxkm7150.sys
```

Distinct services **1** (`QCDX`), distinct binaries **1** (`qcdxkm7150.sys` under `%13%`), `AddService` ×5,
`ServiceBinary` ×1 :262, `UpperFilters`/`LowerFilters`/`KmdfService` ×0 (QCDXSVC1, re-verified counts in harness §5).

## 2. Staged binaries inventory — DXKM dir (exact names+sizes+sha256)

Scope: `vendor/drivers/Drivers/Graphics/DXKM/` = 31 files, 108658879 B total:
`.sys` ×1 (2875504 B), `.dll` ×26 (103639560 B), `.mbn` ×2 (1173472 B), `.inf` ×1 (77110 B), `.cat` ×1 (893233 B).
Task set `.sys`+`.dll`+`.mbn` = 29 files, full sha256 live:

| # | File | Size | sha256 |
|---|---|---|---|
| 1 | qcdx11arm32um7150.dll | 2003280 | `bc89636220ad68e1629edbafa5821305bef71dd5c036183854dfb805f035cc58` |
| 2 | qcdx11arm64xum7150.dll | 6601256 | `502b74ab64f0b4bf617de12c367553aa6e9470e9860c8723ec2e197836cc49b1` |
| 3 | qcdx11chpeum7150.dll | 3649088 | `8d2d7c5fa0b46085ea69645902fe360034368370f953cf00d61069aa20d1f762` |
| 4 | qcdx11x86um7150.dll | 2759432 | `31e76c61c4c82c20e68a3fdead7c8c834739a89e099f870387be66a7b405c137` |
| 5 | qcdx12arm32um7185.dll | 2811032 | `29e3d4b572fbc6c630c6ae269a5c4eca1b8a664184e4e9df8eca1d6e22e195d4` |
| 6 | qcdx12arm64xum7150.dll | 8472512 | `84a6d5dd5767de0c1c2c63c52a988a3c3eba46a422277c93f7be307188d63450` |
| 7 | qcdx12chpeum7150.dll | 4532280 | `dd7a10f931ce12f7a8539b7d927e5ffaa7cd3f0669d82a48951219cd9e67a7f7` |
| 8 | qcdx12x86um7150.dll | 3703544 | `7b5a2d046256395fded1e52c26553b405593fdd47f766af4b562de9dc46fa15a` |
| 9 | qcdxarm32compiler7150.dll | 8122248 | `7d728c6814cd3612e73ebfa0eda5e9f40a2cd55fff58c6ecc1741f6e6cc6cd78` |
| 10 | qcdxarm64xcompiler7150.dll | 23046080 | `a8126b18fdf2a0d6e4594c5aa77e6dfa16c756329d095bdd9848f61e467ffac8` |
| 11 | qcdxchpecompiler7150.dll | 13517904 | `e01ab514427f3acd0bca4ee9b50cf48694f45dcce83dbe4d53303c0f518cf4fd` |
| 12 | qcdxkm7150.sys | 2875504 | `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c` |
| 13 | qcdxkmsuc7150.mbn | 14272 | `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771` |
| 14 | qcdxsdarm32.dll | 912432 | `04a88312668ecf518cb33e331973e50af204ee7dc0c6698b586addf2763e8092` |
| 15 | qcdxsdarm64x.dll | 5016600 | `85b58bfdbae291c27477bb67fda0047114099df6824d5e352276fa5d310dbb7f` |
| 16 | qcdxsdchpe.dll | 2920216 | `17abb2f1855207c22a0d566cf4295a76f9d1c6001a452a25f231f7400fdde49d` |
| 17 | qcdxsdx86.dll | 1278608 | `71ab928a33820246980b2bc310140bea7614f3bcc225f1e0a10551c161c4a72e` |
| 18 | qcdxx86compiler7150.dll | 10083888 | `301b0315294772c71c42d8abdb0fef324ac7007fafd8e9deea479afd6999c5ad` |
| 19 | qchdcpumd7150.dll | 72920 | `60d984f110f1fad537b6ebf69dd7466044a3532afb17ad636a3fa6f18bd85795` |
| 20 | qcvidencarm64xmfth2647150.dll | 1018584 | `28eab6561cd2f5ee75235e74b65ff727408756f6a980b3bbbcbf96286d32d7ea` |
| 21 | qcvidencarm64xmfthevc7150.dll | 1018584 | `56f821ca085d30098b093ecf387ca3a38e485f4e119b9a334a4002a4e1a397ac` |
| 22 | qcvidencarm64xum7150.dll | 202352 | `5a15a7485ee63f24e318b81387ba4ced0c59c9308afc49ec77b6d3d37574825c` |
| 23 | qcvidencmfth2647150.dll | 404696 | `380824891e48f815dcfa54440eaf21a67032757cfa63d725f031e6cb7d4a4603` |
| 24 | qcvidencmfthevc7150.dll | 404696 | `a1b3edfc2ec5791c60415b9a4df3cf92296f4dd58719c6cf2c8140bf8a0f943f` |
| 25 | qcvidencum7150.dll | 89816 | `52544c69325d49acd509578f45bbbe6277a40a3e8a0bdc744a8e538fb55f7c3a` |
| 26 | qcvidencx86mfth2647150.dll | 449752 | `d88e806072b3d7b27a6c4e801d88519f1e236c4a30523ef14ad3a8bd3a87e553` |
| 27 | qcvidencx86mfthevc7150.dll | 449752 | `755a6a3f678e844f06c9c45e4ec84bd9020c05e267277eb4aa78e3788059af6f` |
| 28 | qcvidencx86um7150.dll | 98008 | `3c060d0b061002cbfb10ab5d19f6038a25de21067cfa7cf0fff3e1de564e87e7` |
| 29 | qcvss7150.mbn | 1159200 | `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d` |

Plus non-task-set files in same dir: `qcdx7150.inf` 77110 `f8c319e4…e15b` (§0), `qcdx7150.cat` 893233
`049e703b7251c7501b15f4cf7570a434f3c27cc2e8c449d0a15c158b507f3970`.
Staged==pristine byte-equal (live compare): `qcvss7150.mbn` **Y**, `qcdxkmsuc7150.mbn` **Y**,
`qcdxkm7150.sys` Y, `qcdx7150.cat` Y; INF **N** (size/sha/line shift §0, GPU12 headline stands).

## 3. DXKM binary string census — `qcdxkm7150.sys` (2875504 B, sha §0)

Method: raw substring counts (A=ASCII exact bytes, U=UTF-16LE exact) whole file + printable runs ≥4
(A: bytes 32–126; U: even-offset char+NUL pairs), absolute offsets. Token table = count + first ≤10 offsets.

| Token | A count / offsets (first ≤10) | U count / offsets (first ≤10) |
|---|---|---|
| `SecureUcodeLoad` | 1 @0x2a3ec8 | 0 |
| `SecureUcodeAuthenticate` | 1 @0x2a3ed8 | 0 |
| `SecureUcode` | 2 @0x2a3ec8, 0x2a3ed8 | 0 |
| `LoadImage` | 0 | 0 |
| `AuthenticateImage` | 0 | 0 |
| `VerifyImage` | 0 | 0 |
| `LoadAndReset` | 6 @0x2ad1e9,0x2ad219,0x2ad270,0x2ad2b8,0x2adef4,0x2adf2c | 0 |
| `TZ_AUTH` | 2 @0x2ad248,0x2ad290 | 0 |
| `LOAD_IMAGE` | 5 @0x2ad4ad,0x2ad57b,0x2ad5b3,0x2ad5fa,0x2ad632 | 0 |
| `AUTH_IMAGE_AND_RESET` | 2 @0x2ad24b,0x2ad293 | 0 |
| `ECDSA` | 0 | 0 |
| `PILRegistration` | 1 @0x2a3cc0 | 0 |
| `PILActivation` | 1 @0x2a3cd0 | 0 |
| `PIL` | 9 @0x2a3cc0,0x2a3cd0,0x2ad244,0x2ad28c,0x2ad4a6,0x2ad574,0x2ad5ac,0x2ad5f4,0x2ad62c | 0 |
| `IOCTL_PIL` | 7 @0x2ad23e,0x2ad286,0x2ad4a0,0x2ad56e,0x2ad5a6,0x2ad5ee,0x2ad626 | 0 |
| `IOCTL_PIL_TZ_LOAD_IMAGE` | 3 @0x2ad4a0,0x2ad56e,0x2ad5a6 | 0 |
| `IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET` | 2 @0x2ad23e,0x2ad286 | 0 |
| `VedPilLoad` | 10 @0x2ad1ce,0x2ad1e3,0x2ad1fe,0x2ad213,0x2ad26a,0x2ad2b2,0x2ad590,0x2ad5c8,0x2adeee,0x2adf26 | 0 |
| `GMU` (exact case) | 0 | 0 |
| `Gmu` | 20 first-10 @0x1490ca,0x149113,0x14911f,0x149134,0x14914c,0x14915b,0x16a99a,0x16a9cc,0x16a9da,0x16a9e6 (+10 more, §3.2) | 0 |
| `7150` | 0 | 0 |
| `qcvss7150` / `qcvss7150.mbn` | 0 / 0 | 0 / 0 |
| `qcdxkmsuc7150` / `qcdxkmsuc7150.mbn` | 0 / 0 | 0 / 0 |
| `qcvss` | 0 | 13 first-10 @0x2b6090,0x2b60b0,0x2b60d0,0x2b60f0,0x2b6110,0x2b6130,0x2b6150,0x2b6170,0x2b6190,0x2b61b0 (+3 @0x2b61d0,0x2b61f0,0x2b6210) |
| `qcdxkmsuc` | 0 | 4 @0x2a3e28,0x2a3e50,0x2a3e78,0x2a3ea0 |
| `.mbn` | 1 @0x2a66b8 | 18 first-10 @0x2a3e40,0x2a3e6a,0x2a3e92,0x2a3eba,0x2a66f2,0x2b60a2,0x2b60c2,0x2b60e2,0x2b6102,0x2b6122 (+8 more) |
| `.dat` | 2 @0x278,0x18c494 | 2 @0x143012,0x143072 |
| `.sys` | 1 @0x2b73e4 | 5 @0x18a810,0x18b2c0,0x18b382,0x2b7ccc,0x2b7de8 |
| `qcdxsrmstore.dat` | 0 | 2 @0x142ffa,0x14305a |
| `paneldriver.sys` | 0 | 1 @0x18b2aa |
| `bridgedriver.sys` | 0 | 1 @0x18b36a |
| `qcdispproxy.sys` | 0 | 1 @0x18a7fa |
| `\SystemRoot` (single) | 1 @0x13da30 | 5 @0x142fd0,0x143030,0x18a7c0,0x18b270,0x18b330 |
| `\\SystemRoot` (double) | 0 | 0 |
| `SystemRoot` (bare) | 1 @0x13da31 | 5 @0x142fd2,0x143032,0x18a7c2,0x18b272,0x18b332 |

### 3.1 Filename / firmware-path runs (verbatim, all runs containing `.mbn`/`.dat`/`.sys`/`SystemRoot`)

ASCII runs: `.mbn` ×1 `sampleap.mbn` @0x2a66b0; `.dat` ×2 `H.data` @0x277 + `.data` @0x18c494 (section-name fragments,
not firmware filenames); `.sys` ×1 `ksecdd.sys` @0x2b73de; `SystemRoot` ×1 `\SystemRoot\%s` @0x13da30 (format, GPU18).

UTF-16LE `.mbn` ×18 (all): `qcdxkmsuc850.mbn` @0x2a3e28, `qcdxkmsuc8180.mbn` @0x2a3e50,
`qcdxkmsuc7180.mbn` @0x2a3e78, `qcdxkmsuc8280.mbn` @0x2a3ea0, `C:\Data\Test\bin\sampleap.mbn` @0x2a66c0,
`qcvss8974.mbn` @0x2b6090, `qcvss8626.mbn` @0x2b60b0, `qcvss8916.mbn` @0x2b60d0, `qcvss8994.mbn` @0x2b60f0,
`qcvss8909.mbn` @0x2b6110, `qcvss8996.mbn` @0x2b6130, `qcvss8952.mbn` @0x2b6150, `qcvss8953.mbn` @0x2b6170,
`qcvss8998.mbn` @0x2b6190, `qcvss850.mbn` @0x2b61b0, `qcvss8180.mbn` @0x2b61d0, `qcvss7180.mbn` @0x2b61f0,
`qcvss8280.mbn` @0x2b6210. **No 7150 entry in either table** (suc ×4: 850/8180/7180/8280; qcvss ×13: 8974/8626/8916/8994/8909/8996/8952/8953/8998/850/8180/7180/8280).

UTF-16LE `.dat` ×2 + `.sys` ×5 + `SystemRoot` ×5 (same 5 runs, GPU19 verbatim):
`\SystemRoot\system32\qcdxsrmstore.dat` @0x142fd0 + @0x143030,
`\SystemRoot\System32\drivers\qcdispproxy.sys` @0x18a7c0,
`\SystemRoot\System32\drivers\paneldriver.sys` @0x18b270,
`\SystemRoot\System32\drivers\bridgedriver.sys` @0x18b330,
plus bare-name `.sys` runs `qcdxkm7180.sys` @0x2b7cb8 + @0x2b7dd4 (only other `.sys` runs).

SecureUcode runs verbatim: `SecureUcodeLoad` @0x2a3ec8, `SecureUcodeAuthenticate` @0x2a3ed8 (adjacent pair, suc table ends @0x2a3ea0+).

### 3.2 PIL / GMU runs (verbatim) + overlap test

ASCII `PIL` runs ×9 (all): `PILRegistration` @0x2a3cc0, `PILActivation` @0x2a3cd0,
`FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset` @0x2ad238 (+ variant @0x2ad280),
`Calling IOCTL_PIL_TZ_LOAD_IMAGE` @0x2ad498,
`FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad` @0x2ad568 (+ variant @0x2ad5a0),
`FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in VedPilUnload` @0x2ad5e8 (+ variant @0x2ad620).
UTF-16LE `PIL` runs ×0.

ASCII `Gmu` runs ×20 (all, run-start offsets): `GmuDCacheOp` @0x1490ca, `GmuPwrStart` @0x149113,
`GmuPwrRequestPowerOn` @0x14911f, `GmuPwrQueryGxPowerState` @0x149134, `GmuPwrGxBwVote` @0x14914c,
`GmuPwrGetCurVote` @0x14915b, `GmuDCacheOp` @0x16a99a, `GmuGetMemInit` @0x16a9cc, `GmuGateLock` @0x16a9da,
`GmuGateUnlock` @0x16a9e6, `GmuPwrStart` @0x16aab6, `GmuPwrRequestPowerOn` @0x16aac2,
`GmuPwrQueryGxPowerState` @0x16aad7, `GmuPwrGxBwVote` @0x16aaef, `GmuPwrGetCurVote` @0x16aafe,
`GraphicsGmuPT` @0x2a3140, `GmuCached` @0x2a3150, `GmuInternal` @0x2a3160,
`DisableGmuCG` @0x2a3d08, `DisableGmuACD` @0x2a3d18. UTF-16LE `gmu` runs ×0; exact `GMU` ×0 A/U.
Matches GPU1 count (20 `Gmu*` hits).

Overlap: runs containing **both** `PIL` and `gmu` (CI) = **×0** in both encodings (harness-asserted).
Proximity only: suc-window config-key runs in offset order …`GpuResetValue` @0x2a3ca0, `BusResetValue` @0x2a3cb0,
`PILRegistration` @0x2a3cc0, `PILActivation` @0x2a3cd0, `SleepMode` @0x2a3ce0, `DisableICG` @0x2a3cf8,
`DisableGmuCG` @0x2a3d08, `DisableGmuACD` @0x2a3d18… — nearest Gmu run is 56 B from `PILActivation`
(0x2a3d08−0x2a3cd0) / 72 B from `PILRegistration` (0x2a3d08−0x2a3cc0). That is string-table adjacency of
config keys, not a shared run. The functional-looking PIL load cluster (`IOCTL_PIL*`/`VedPil*` @0x2ad238–0x2ad620)
is 37750 B (0x9376) past `SecureUcodeLoad` @0x2a3ec8 to first `IOCTL_PIL` @0x2ad23e, and 38176–39176 B from the
nearest Gmu run — no Gmu token in any VedPil run.

### 3.3 Settled questions (evidence only)

- **Literal 7150 firmware filename/path in DXKM binary? NO.** Basis: `7150` A×0/U×0, `qcvss7150` A×0/U×0,
  `qcdxkmsuc7150` A×0/U×0 in `qcdxkm7150.sys` raw counts (§3 table); `.mbn` run tables (§3.1) contain no 7150 name;
  `\SystemRoot` paths (§3.1) name `.dat`/companion `.sys` only (+ `%s` format @0x13da30 A with no in-window filename, GPU18).
  Extended live (census log APPEND): same four tokens A×0/U×0 in **all 27** DXKM `.sys`/`.dll` files (1 sys + 26 dll),
  matching GPU13SUCALL1 27-binary census. The 7150 names exist as INF text (§1.4/§1.5) + on-disk payloads (§2) only.
- **Does PIL path touch GMU tokens? NOT-EVIDENCED as a path.** Basis: both-in-one-run ×0 (§3.2); VedPil/IOCTL_PIL
  runs contain no `Gmu`; Gmu power runs contain no `PIL`. Only evidence is 56–72 B string-table proximity of
  `PILRegistration`/`PILActivation` to `DisableGmuCG`/`DisableGmuACD` config keys — quoted verbatim above, not a loader link.
  `LoadImage`-class concatenated tokens ×0 (§3); `LoadAndReset`/`TZ_AUTH`/`LOAD_IMAGE` live only in the VedPil cluster.

## 4. Companion-missing check (staged Graphics trees, own recount)

Targets named by DXKM `\SystemRoot` U-runs (§3.1): `qcdxsrmstore.dat`, `paneldriver.sys`, `bridgedriver.sys`, `qcdispproxy.sys`.
Case-insensitive basename search, live:

| Scope (quoted) | Files | qcdxsrmstore.dat | paneldriver.sys | bridgedriver.sys | qcdispproxy.sys |
|---|---|---|---|---|---|
| `vendor/drivers/Drivers/Graphics/DXKM/` | 31 | 0 | 0 | 0 | 0 |
| `vendor/drivers/Drivers/Graphics/` (sole subdir DXKM) | 31 | 0 | 0 | 0 | 0 |
| `vendor/drivers/` (whole staged tree) | 770 | 0 | 0 | 0 | 0 |
| `tmp/phase-drivers2/moorea-pristine/Drivers/Graphics/` | 31 | 0 | 0 | 0 | 0 |

Re-verifies prior ZERO claims (DISPPROXYINF1 via QCDXSVC1: trio ZERO in Graphics; GPU19 paths) by independent
recount: **all four ×0 in every scope**. No `.dat` file exists anywhere under staged Graphics (DXKM ext counts §2);
DXKM references these paths as strings (§3.1) but no staged copy exists to satisfy them in-tree.

## 5. Conclusion table — chain links

| # | Chain link | Verdict | Exact quoted evidence (line/run) |
|---|---|---|---|
| 1 | ACPI GPU0 HID → INF Models bind | **PROVEN** (declared) | `_HID "QCOM143A"` :996 (merged9 spot §0) + `qcdx7150.inf:102 %QC_Device% = QCDX_Inst, ACPI\QCOM143A`; A71-exact `:107 …&SUBSYS_SEC07150` vs `_SUB SEC07150` |
| 2 | Models → install section dispatch | **PROVEN** | `:102-105 → QCDX_Inst` (`[QCDX_Inst.NT]:110`), `:106-108 → QCDX_Inst_IDP_7150` (`[.NT]:134`) §1.2 |
| 3 | Install → CopyFiles dests (sys) | **PROVEN** (declared) | `CopyFiles` ×5 :112/:118/:124/:130/:136 → `[QCDX.Files.NTarm_13]:293 qcdxkm7150.sys` DIRID 13 (`:29 = 13`) |
| 4 | Install → CopyFiles dests (firmware .mbn) | **PROVEN** (declared) | `:310 qcvss7150.mbn,,, 0x00004000` + `:311 qcdxkmsuc7150.mbn,,, 0x00004000` in `[QCDX.Files.NTarm_11]:307` → DIRID 11 (`:30 = 11`, `:25 ; 11 = system32`) |
| 5 | CopyFiles source payloads on disk, staged==pristine | **PROVEN** | §2: qcvss 1159200 `da69392b…`, suc 14272 `7f0744e2…`, both trees byte-equal |
| 6 | INF → service start declaration | **PROVEN** (declared) | `AddService = QCDX, 0x00000002, QCDX_Service,` ×5 :243/:246/:249/:252/:255 → `:262 ServiceBinary = %13%\qcdxkm7150.sys`, `:260 StartType = %SERVICE_DEMAND_START%` |
| 7 | Service binary present staged | **PROVEN** | `qcdxkm7150.sys` 2875504 B `02b3e5ab…` §2 (staged) |
| 8 | AddReg → Panelcfg values declared | **PROVEN** (declared) | `:137 AddReg = …, QCDX_PanelcfgOverrides` → `:289 …200` / `:290 …319970` (§1.3) |
| 9 | Binary literal 7150 firmware filename/path (loader names it) | **NOT-EVIDENCED** | `qcvss7150`/`qcdxkmsuc7150`/`7150` A×0/U×0 in sys + all 27 sys/dll (§3.3); suc/qcvss tables other-SoC only (§3.1) |
| 10 | Binary `SecureUcode*` loader tokens exist | **PROVEN** (strings only) | `SecureUcodeLoad` @0x2a3ec8 + `SecureUcodeAuthenticate` @0x2a3ed8 (§3) — no 7150 filename near them |
| 11 | `LoadImage`-class function tokens | **NOT-EVIDENCED** | `LoadImage`/`AuthenticateImage`/`VerifyImage` ×0 A/ci/U (§3, GPU14) |
| 12 | PIL load path → GMU tokens | **NOT-EVIDENCED** | both-in-one-run ×0; VedPil runs @0x2ad238+ contain no `Gmu`; nearest Gmu–PILconfig proximity 56 B is string-table adjacency `PILActivation`@0x2a3cd0 / `DisableGmuCG`@0x2a3d08 (§3.2) |
| 13 | Companion files (`qcdxsrmstore.dat` etc.) staged | **NOT-EVIDENCED** (absent ×0) | §4 table: ×0 in Graphics 31, vendor/drivers 770, pristine Graphics 31 — despite `\SystemRoot\system32\qcdxsrmstore.dat` U×2 @0x142fd0/@0x143030 |
| 14 | On-device install/load/start execution | **NOT-EVIDENCED** | INF/binary strings prove declaration only; GPU1 G1 `_CRS` MDSS-only gap (:1037) + no device test in scope — bind ≠ start |

## 6. Harness

`scripts/test-gpulane1.py` (stdlib only, `nice -n 10`, ≤60s/run): independent live re-extract — INF size/sha/BOM/369 lines,
Models ×7 verbatim + install/CopyFiles/AddService/AddReg line sets, DestinationDirs, 29 CopyFiles file-lines grouped by
dest, `.mbn` ×4, staged==pristine mbn/sys + pristine INF sha/lines, DXKM inventory counts (31 files; 1 sys/26 dll/2 mbn)
+ spot shas (sys/both mbn + full 29-file size/sha table), DXKM sys token counts/offsets (§3 table incl. first-10 `Gmu`,
`.mbn` A1/U18, `\SystemRoot` A1/U5, PIL/GMU both-run ×0, 7150-filename ×0 in sys), companion ×0 in quoted scopes,
this audit's tokens (verdict, INF/sys/mbn shas). `--seed` flips INF sha prefix `f8c319e4` in a tmp copy under
`tmp/phase-gpulane/` → FAIL rc1 (expected). Scratch self-cleaned in all modes; post-cleanup default run PASS rc0 with
scratch absent. Logs: `logs/phase-gpulane1-census.log`, `logs/phase-gpulane1-harness.log`,
`logs/phase-gpulane1-harness-seed.log`, `logs/phase-gpulane1-harness-postcleanup.log`.

## 7. Gaps

- Strings/INF text only: proves declaration, not on-device install/load/start (links 9/11/12/14).
- 7150 load route, if any, is non-literal (constructed/numeric/TZ-side) — strings neither evidence nor exclude it (GPU13 reading stands).
- Companion `.dat`/`.sys` paths are DXKM strings with no staged payload in any quoted scope (§4); whether DXKM tolerates
  their absence (optional open vs required) is not decidable from strings.
- PIL–GMU proximity (56 B) is quoted both ways (§3.2): not hidden, not promoted to a path claim.
