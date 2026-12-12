# LOCATEBYNAME1 audit — every `LocateMemoryRegionByName` searched name

Lane LOCATEBYNAME1 (LIGHT, read-only). Host-only static grep/read, Python
stdlib, `nice -n 10`, ≤45 s/run. No builds, no QEMU/emulation, no
device/flash, no network. Scratch only `tmp/phase-locatebyname1/` (seed
copy there during seeded run, deleted at end, verified absent). Logs:
`logs/phase-locatebyname1-*.log`. Scoped trees read-only (hash spot
before/after in harness; never written).

**VERDICT: `LOCATEBYNAME-SITES-NAMED`** — full name table below. Scoped
trees: 90 `LocateMemoryRegionByName` lines, all in uefi tree (hakios 0,
feed 0) = 1 definition + 1 declaration + 1 function-pointer assignment
+ **87 call sites** (83 literal-name sites, 34 distinct literal names;
4 VARIABLE sites). No call site searches `DRAM Above Kernel` /
`DRAM Above Payload` (literal or variable-backing). `DXE Heap` site
re-verified below (Sec.c:62, MATCH D1 audit).

## Read-first sources (quoted)

- `NAMELOOKUP1-AUDIT.md:10-18`: verdict `NAMELOOKUP-NO-CONSUMERS`;
  zero call sites pass either DRAM name; helper `MemoryMapHelper.c:21-31`
  first-match-return.
- `NAMELOOKUP1-AUDIT.md:49-53` scopes: hakios 1742 / uefi 19064 /
  feed 11280 `files_scanned` (walk prunes `.git`/`Build`/`out`, NUL-in-
  first-8192-bytes binary skip) — reused verbatim, re-asserted live.
- `NAMELOOKUP1-AUDIT.md:79-80` definitions (same sha both trees):
  `MemoryMapLib.c:36`: `{"DRAM Above Kernel", 0xA2B00000, 0x04D500000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`
  `MemoryMapLib.c:43`: `{"DRAM Above Payload", 0xF4000000, 0x0108B00000, AddMem, SYS_MEM, SYS_MEM_CAP, Conv, WRITE_BACK_XN},`
- `SILICIUMBUG1-AUDIT.md:85` D1 row: `Sec.c:58-73`
  `LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);` …
  `if (UefiMemoryBase == 0 && UefiMemorySize == 0) {`; helper returns
  `EFI_NOT_FOUND` without writing out-param (`MemoryMapHelper.c:33`).
- `SECFIX1-AUDIT.md:40-41,58,62-63`: D1 patch target lines 62-63
  `LocateMemoryRegionByName ("DXE Heap", …)` / `("DXE_Heap", …)`.

## Scopes (exact, read-only)

| Scope | Root | files_scanned | `LocateMemoryRegionByName` lines |
|---|---|---|---|
| hakios clone | `/home/signalss/a71/hakios-devices` | 1742 | 0 |
| uefi build tree | `/home/signalss/a71/uefi` | 19064 | 90 |
| feed (Mu basecore) | `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb` | 11280 | 0 |

Hash spot (sha256, pinned = SILICIUMBUG1-AUDIT.md:41-46 /
NAMELOOKUP1-AUDIT.md:57-62, spot-stable in harness):

| File | sha256 |
|---|---|
| uefi + hakios `a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` (both) | `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| uefi `SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c` | `ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79` |
| uefi `SiliciumPkg/Sec/Sec.c` | `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| uefi `a71Pkg/Application/HakiShim/HakiShim.c` | `d651109ce13d4c39b463476aef0bd62bab366c0841711b7d088f23708497a7a5` |

## Task 1 — call sites (87 total; first 30 quoted verbatim)

Non-call lines (3, excluded from 87): definition
`Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c:5`
`LocateMemoryRegionByName (`; declaration
`Silicon/Silicium/SiliciumPkg/Include/Library/MemoryMapHelperLib.h:18`
`LocateMemoryRegionByName (`; function-pointer assignment
`Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/ShimLoader.c:18`
`LocateMemoryRegionByName,` (in `ConfigLib` struct, :15-23).

First 30 of 87 call sites (walk order, line text stripped of leading
whitespace; full site list per name in Task 2 table):

1. `Platforms/Lenovo/a850lcPkg/Library/KeypadDeviceLib/KeypadDeviceLib.c:243`: `Status = LocateMemoryRegionByName ("Keypad", &mKeypadRegion);`
2. `Silicon/Qualcomm/MooreaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:86`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`
3. `Silicon/Qualcomm/MooreaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:91`: `if (!EFI_ERROR (LocateMemoryRegionByName ("ADSP_EFS", &ADSPEFSRegion))) {`
4. `Silicon/Qualcomm/MooreaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:98`: `if (!EFI_ERROR (LocateMemoryRegionByName ("TGCM", &TGCMRegion))) {`
5. `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/PlatformSec.c:20`: `Status = LocateMemoryRegionByName ("APSS_WDT_TMR1", &WDogRegion);`
6. `Silicon/Qualcomm/NicobarPkg/Library/PlatformSecLib/PlatformSec.c:20`: `Status = LocateMemoryRegionByName ("APSS_WDT_TMR1", &WDogRegion);`
7. `Silicon/Qualcomm/CedrosPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:94`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`
8. `Silicon/Qualcomm/CedrosPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:99`: `if (!EFI_ERROR (LocateMemoryRegionByName ("ADSP_EFS", &ADSPEFSRegion))) {`
9. `Silicon/Qualcomm/CedrosPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:106`: `if (!EFI_ERROR(LocateMemoryRegionByName("TGCM", &TGCMRegion))) {`
10. `Silicon/Qualcomm/NazgulPkg/Library/PlatformSecLib/PlatformSec.c:19`: `Status = LocateMemoryRegionByName ("APCS_CC", &ApcsRegion);`
11. `Silicon/Qualcomm/NapaliPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:76`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`
12. `Silicon/Qualcomm/NapaliPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:81`: `if (!EFI_ERROR (LocateMemoryRegionByName ("ADSP_EFS", &ADSPEFSRegion))) {`
13. `Silicon/Qualcomm/NapaliPkg/Library/PlatformSecLib/PlatformSec.c:20`: `Status = LocateMemoryRegionByName ("APSS_WDT_TMR1", &WDogRegion);`
14. `Silicon/Qualcomm/DivarPkg/Library/PlatformSecLib/PlatformSec.c:20`: `Status = LocateMemoryRegionByName ("APSS_WDT_TMR1", &WDogRegion);`
15. `Silicon/Qualcomm/PalimaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:188`: `Status = LocateMemoryRegionByName ("MPSS_EFS", &MpssEfsRegion);`
16. `Silicon/Qualcomm/PalimaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:198`: `Status = LocateMemoryRegionByName ("ADSP_EFS", &AdspEfsRegion);`
17. `Silicon/Qualcomm/PalimaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:210`: `Status = LocateMemoryRegionByName ("TGCM", &TgcmRegion);`
18. `Silicon/Qualcomm/HanaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:88`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`
19. `Silicon/Qualcomm/HanaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:93`: `if (!EFI_ERROR (LocateMemoryRegionByName ("ADSP_EFS", &ADSPEFSRegion))) {`
20. `Silicon/Qualcomm/HanaPkg/Library/PlatformSecLib/PlatformSec.c:20`: `Status = LocateMemoryRegionByName ("APSS_WDT_TMR1", &WDogRegion);`
21. `Silicon/Qualcomm/KailuaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:87`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`
22. `Silicon/Qualcomm/KailuaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:92`: `if (!EFI_ERROR (LocateMemoryRegionByName ("ADSP_EFS", &ADSPEFSRegion))) {`
23. `Silicon/Qualcomm/KailuaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:99`: `if (!EFI_ERROR(LocateMemoryRegionByName("TGCM", &TGCMRegion))) {`
24. `Silicon/Qualcomm/WaipioPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:188`: `Status = LocateMemoryRegionByName ("MPSS_EFS", &MpssEfsRegion);`
25. `Silicon/Qualcomm/WaipioPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:198`: `Status = LocateMemoryRegionByName ("ADSP_EFS", &AdspEfsRegion);`
26. `Silicon/Qualcomm/WaipioPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:210`: `Status = LocateMemoryRegionByName ("TGCM", &TgcmRegion);`
27. `Silicon/Qualcomm/LahainaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:93`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`
28. `Silicon/Qualcomm/LahainaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:98`: `if (!EFI_ERROR (LocateMemoryRegionByName ("ADSP_EFS", &ADSPEFSRegion))) {`
29. `Silicon/Qualcomm/LahainaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:105`: `if (!EFI_ERROR (LocateMemoryRegionByName ("TGCM", &TGCMRegion))) {`
30. `Silicon/Qualcomm/KodiakPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:95`: `if (!EFI_ERROR (LocateMemoryRegionByName ("MPSS_EFS", &MPSSEFSRegion))) {`

Remaining 57 call sites: enumerated by name in Task 2 with exact
`path:line` per name (all 87 accounted: 83 literal + 4 VARIABLE).

## Task 2 — name table (distinct=34 literal names, 83 sites)

| Searched name (exact literal) | Sites | Site `path:line` (uefi tree) |
|---|---|---|
| `ADSP_EFS` | 11 | `Silicon/Qualcomm/MooreaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:91`; `CedrosPkg/.../AcpiTableUpdate.c:99`; `NapaliPkg/.../AcpiTableUpdate.c:81`; `PalimaPkg/.../AcpiTableUpdate.c:198`; `HanaPkg/.../AcpiTableUpdate.c:93`; `KailuaPkg/.../AcpiTableUpdate.c:92`; `WaipioPkg/.../AcpiTableUpdate.c:198`; `LahainaPkg/.../AcpiTableUpdate.c:98`; `KodiakPkg/.../AcpiTableUpdate.c:100`; `RennellPkg/.../AcpiTableUpdate.c:90`; `BlackboltPkg/.../AcpiTableUpdate.c:86` (full pkg prefix `Silicon/Qualcomm/` each) |
| `AP Mixed` | 1 | `Silicon/MediaTek/MediaTekPkg/Drivers/ClockDxe/ClockDxe.c:629` |
| `APCS_CC` | 1 | `Silicon/Qualcomm/NazgulPkg/Library/PlatformSecLib/PlatformSec.c:19` |
| `APSS_HM` | 1 | `Silicon/Qualcomm/KonaPkg/Library/PlatformSecLib/PlatformSec.c:20` |
| `APSS_WDT_TMR1` | 6 | `Silicon/Qualcomm/MooreaPkg/Library/PlatformSecLib/PlatformSec.c:20`; `NicobarPkg/.../PlatformSec.c:20`; `NapaliPkg/.../PlatformSec.c:20`; `DivarPkg/.../PlatformSec.c:20`; `HanaPkg/.../PlatformSec.c:20`; `KamortaPkg/.../PlatformSec.c:20` (prefix `Silicon/Qualcomm/`) |
| `CPUXGPT` | 1 | `Silicon/MediaTek/MT6735Pkg/Library/PlatformSecLib/PlatformSec.c:36` |
| `Chip Info` | 1 | `Silicon/Samsung/SamsungPkg/Drivers/ChipInfoDxe/ChipInfo.c:80` |
| `DRM Decon` | 1 | `Silicon/Samsung/S5E9945Pkg/Library/PlatformSecLib/PlatformSec.c:36` |
| `DXE Heap` | 1 | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:62` — see D1 re-verify below |
| `DXE_Heap` | 1 | `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:63` |
| `Decon` | 6 | `Silicon/Samsung/S5E7885Pkg/Library/PlatformSecLib/PlatformSec.c:19`; `S5E9830Pkg/.../PlatformSec.c:19`; `S5E9810Pkg/.../PlatformSec.c:19`; `S5E9820Pkg/.../PlatformSec.c:19`; `S5E7870Pkg/.../PlatformSec.c:19`; `S5E8895Pkg/.../PlatformSec.c:19` (prefix `Silicon/Samsung/`) |
| `Display OVL` | 2 | `Silicon/MediaTek/MT6735Pkg/Library/PlatformSecLib/PlatformSec.c:68`; `Silicon/MediaTek/MT6768Pkg/Library/PlatformSecLib/PlatformSec.c:35` |
| `Display Reserved` | 3 | `Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c:228`; `Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c:97`; `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:29` |
| `Display_Reserved` | 3 | `Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c:229`; `Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c:98`; `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:30` |
| `EMI` | 1 | `Silicon/MediaTek/MediaTekPkg/Library/RamManagerLib/RamManager.c:125` |
| `FD Reserved` | 1 | `Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/XblProtocols.c:113` |
| `FD_Reserved` | 1 | `Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/XblProtocols.c:114` |
| `Info Blk` | 1 | `Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c:85` |
| `Info_Blk` | 1 | `Silicon/Qualcomm/QcomPkg/Library/PlatformPeiLib/PlatformPei.c:86` |
| `Infra Cfg AO` | 1 | `Silicon/MediaTek/MediaTekPkg/Drivers/ClockDxe/ClockDxe.c:643` |
| `Keypad` | 1 | `Platforms/Lenovo/a850lcPkg/Library/KeypadDeviceLib/KeypadDeviceLib.c:243` |
| `MPSS EFS` | 1 | `Silicon/Qualcomm/QcomPkg/Library/RfsProtectionLib/RfsProtection.c:125` |
| `MPSS_EFS` | 12 | `Silicon/Qualcomm/MooreaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:86`; `CedrosPkg/.../AcpiTableUpdate.c:94`; `NapaliPkg/.../AcpiTableUpdate.c:76`; `PalimaPkg/.../AcpiTableUpdate.c:188`; `HanaPkg/.../AcpiTableUpdate.c:88`; `KailuaPkg/.../AcpiTableUpdate.c:87`; `WaipioPkg/.../AcpiTableUpdate.c:188`; `LahainaPkg/.../AcpiTableUpdate.c:93`; `KodiakPkg/.../AcpiTableUpdate.c:95`; `RennellPkg/.../AcpiTableUpdate.c:85`; `BlackboltPkg/.../AcpiTableUpdate.c:81`; `QcomPkg/Library/RfsProtectionLib/RfsProtection.c:126` (prefix `Silicon/Qualcomm/`) |
| `MSHC` | 2 | `Silicon/Samsung/S5E9830Pkg/Library/PlatformMshcLib/BoardInit.c:254`; `Silicon/Samsung/S5E7870Pkg/Library/PlatformMshcLib/BoardInit.c:41` |
| `NS_IRAM` | 1 | `Silicon/Samsung/SamsungPkg/Library/RamManagerLib/RamManager.c:75` |
| `PMIC Wrapper` | 1 | `Silicon/MediaTek/MediaTekPkg/Drivers/PmicWrapperDxe/PmicWrapperDxe.c:137` |
| `PMU` | 3 | `Silicon/Samsung/S5E9830Pkg/Library/ResetSystemLib/ResetSystem.c:204`; `Silicon/Samsung/S5E9820Pkg/Library/ResetSystemLib/ResetSystem.c:134`; `Silicon/Samsung/SamsungPkg/Drivers/PmicDxe/S2mps18/S2mps18.c:167` |
| `Pinctrl` | 1 | `Silicon/MediaTek/MediaTekPkg/Drivers/GpioDxe/GpioDxe.c:153` |
| `QTIMER` | 1 | `Silicon/Qualcomm/RennellPkg/Library/PlatformSecLib/PlatformSec.c:20` |
| `SMMU` | 1 | `Silicon/Qualcomm/QcomPkg/Library/ArmSmmuDetachLib/ArmSmmuDetachLib.c:215` |
| `TGCM` | 8 | `Silicon/Qualcomm/MooreaPkg/Library/AcpiTableUpdateLib/AcpiTableUpdate.c:98`; `CedrosPkg/.../AcpiTableUpdate.c:106`; `PalimaPkg/.../AcpiTableUpdate.c:210`; `KailuaPkg/.../AcpiTableUpdate.c:99`; `WaipioPkg/.../AcpiTableUpdate.c:210`; `LahainaPkg/.../AcpiTableUpdate.c:105`; `KodiakPkg/.../AcpiTableUpdate.c:107`; `RennellPkg/.../AcpiTableUpdate.c:97` (prefix `Silicon/Qualcomm/`) |
| `Top Ck Gen` | 1 | `Silicon/MediaTek/MediaTekPkg/Drivers/ClockDxe/ClockDxe.c:636` |
| `WatchDog Timer` | 4 | `Silicon/MediaTek/MT6735Pkg/Library/PlatformSecLib/PlatformSec.c:19`; `Silicon/MediaTek/MT6735Pkg/Library/ResetSystemLib/ResetSystem.c:135`; `Silicon/MediaTek/MT6789Pkg/Library/PlatformSecLib/PlatformSec.c:19`; `Silicon/MediaTek/MT6768Pkg/Library/PlatformSecLib/PlatformSec.c:19` |
| `Watchdog Timer` | 1 | `Silicon/Samsung/S5E9945Pkg/Library/PlatformSecLib/PlatformSec.c:20` |

Total check: 11+1+1+1+6+1+1+1+1+1+6+2+3+3+1+1+1+1+1+1+1+1+12+2+1+1+3+1+1+1+8+1+4+1 = 83 literal sites, distinct=34.

### DXE Heap re-verification (D1)

Live `Silicon/Silicium/SiliciumPkg/Sec/Sec.c:62-63` (sha `9977edb1…8754` pinned):

```c
  LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
  LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
```

**MATCH** `SILICIUMBUG1-AUDIT.md:85` D1 row and `SECFIX1-AUDIT.md:40-41,62`
(guard `Sec.c:70` `if (UefiMemoryBase == 0 && UefiMemorySize == 0) {`
also live). `DXE Heap` x1, `DXE_Heap` x1 — the only such sites in any
scoped tree.

### VARIABLE sites (4, listed separately)

Token = first-argument expression; ±3-line context quoted.

1. `Silicon/Qualcomm/QcomPkg/Drivers/IortDtDxe/IortDtDxe.c:50` token `XblDtMemoryName[i]`:
```c
  // Locate XBL DT Memory Region
  for (UINT8 i = 0; i < ARRAY_SIZE (XblDtMemoryName); i++) {
    LocateMemoryRegionByName (XblDtMemoryName[i], &XblDtRegion);
  }
```
Backing `:9`: `STATIC CHAR8 *XblDtMemoryName[] = {"DT BLOB", "XBL DT", "XBL_DT"};`

2. `Silicon/MediaTek/MediaTekPkg/Drivers/MsdcDxe/MsdcDxe.c:1394` token `MsdcName`:
```c
    ZeroMem(MsdcName, sizeof(MsdcName));
    AsciiSPrint(MsdcName, sizeof(MsdcName), "MSDC-%u", i);
    Status = LocateMemoryRegionByName (MsdcName, &Region);
```

3. `Silicon/MediaTek/MediaTekPkg/Drivers/MsdcDxe/MsdcDxe.c:1405` token `MsdcName`:
```c
    ZeroMem(MsdcName, sizeof(MsdcName));
    AsciiSPrint(MsdcName, sizeof(MsdcName), "MSDC Top-%u", i);
    Status = LocateMemoryRegionByName (MsdcName, &Region);
```

4. `Silicon/Samsung/S5E7885Pkg/Library/PlatformMshcLib/BoardInit.c:300` token `RegionName`:
```c
  RegionName = (Index == MSHC_CTRL_EMMC) ? "MSHC" : "MSHC2";
  Status = LocateMemoryRegionByName (RegionName, &MemRegion);
```

No VARIABLE backing value contains `DRAM Above`.

## Task 3 — helper semantics (live re-confirm)

`Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c:21-31`
(sha `ec9c5e0f…5c79`):

```c
  // Go thru each Memory Region
  for (UINT8 i = 0; i < MemoryDescriptorCount; i++) {
    // Compare Memory Region Names
    if (AsciiStriCmp (RegionName, MemoryDescriptor[i].Name)) {
      continue;
    }

    // Pass Memory Region
    *MemoryRegionDescriptor = MemoryDescriptor[i];

    return EFI_SUCCESS;
  }

  return EFI_NOT_FOUND;
```

First-match loop: mismatch `continue` (:24), first match copied (:28)
and `return EFI_SUCCESS` (:30) inside loop. Not-found return token
(`:33`): `return EFI_NOT_FOUND;` — out-param unwritten on that path.

## Verdict

`LOCATEBYNAME-SITES-NAMED` — basis: call sites 87 (83 literal + 4
VARIABLE; 90 lines incl. def/decl/ptr), distinct=34 literal names
table above with per-name site counts, `DXE Heap`/`DXE_Heap` x1 each
at Sec.c:62-63 MATCH D1, VARIABLE x4 with backing values enumerated,
helper `MemoryMapHelper.c:21-31` first-match + `return EFI_NOT_FOUND;`
at :33. No DRAM Above name is searched at any site.

## Harness

`scripts/test-locatebyname1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-grep of the three scoped trees — pinned `files_scanned` 1742/19064/
11280, `LocateMemoryRegionByName` lines 0/90/0, uefi call sites 87,
non-call 3, literal sites 83, distinct=34, per-name counts exact dict,
VARIABLE sites 4 with backing-value tokens, Sec.c:62-63 lines, helper
lines 21/23/24/28/30/33 tokens, pinned sha256 spot stability, audit
tokens. Seed `--seed`: scratch consumer
`LocateMemoryRegionByName ("DRAM Above Kernel", &R);` under
`tmp/phase-locatebyname1/seedtree/` → census mismatch vs expected
(87/34/no-DRAM) → FAIL rc1 by design; production hashes untouched,
scratch removed.

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-locatebyname1.py` | PASS rc0 (pre-cleanup) | `logs/phase-locatebyname1-harness.log` |
| `python3 scripts/test-locatebyname1.py --seed` | FAIL as required rc1 | `logs/phase-locatebyname1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-locatebyname1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-locatebyname1-seed-postcleanup.log` |

Cleanup: `tmp/phase-locatebyname1/` deleted entirely at end, verified
absent (`logs/phase-locatebyname1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-locatebyname1.py`,
`logs/phase-locatebyname1-*.log`. No other files changed; no
flash/device test performed (static grep evidence only).
