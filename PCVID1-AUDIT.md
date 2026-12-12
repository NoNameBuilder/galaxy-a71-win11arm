# PCVID1 audit — consumers of `PcdVideoHorizontalResolution` / `PcdVideoVerticalResolution` in tree source

Lane PCVID1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/read only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-pcvid1/` (seed copy, self-cleaned + verified absent every run). Read-only trees (hash spot §5, harness re-hashes). Read first: `DSCPCD1-AUDIT.md` (§1 DSC block 85-118, §2a DEC definitions, §2b scoped counts, §2c branch), `GOPMODE1-AUDIT.md` (§1 `GraphicsOutput.h` fields `:67/:71`, §3 dead/live branch), `SIMPLEFB1-AUDIT.md` (§1-2 branch map, `a71.dsc:26`, `DXE.inc:66-70`/`APRIORI.inc:81-85`).

**VERDICT: PCVID-CONSUMERS-NAMED** — live `PcdVideo*` DSC pin (4096/1080) has a named in-tree reader: `GraphicsConsoleDxe` `PcdGet32` at `GraphicsConsole.c:417-418` (§3), packaged via `DXE.inc:24`/`APRIORI.inc:96`. Five further C sites only *set* the PCDs (`PcdSet32S`, incl. Mu `GraphicsConsoleHelperLib`); no C site uses them for FB stride. Stock `DisplayDxe.efi` contains 0 name strings (§4) — consistent with no source / no `[Pcds]` in its INF, not with a hidden named consumer.

Machine tokens (harness re-counts live):
`FEED_FILES=18781 FEED_HITFILES=18 FEED_LINES=39 FEED_H=20 FEED_V=20 HAKIOS_FILES=110 HAKIOS_HITFILES=1 HAKIOS_LINES=2 HAKIOS_H=1 HAKIOS_V=1 MU_FILES=8731 MU_HITFILES=12 MU_LINES=27 MU_H=14 MU_V=14 FEED_C=12 FEED_INF=16 FEED_DSC=4 FEED_DEC=2 FEED_UNI=4 BIN_H_ASCII=0 BIN_H_UTF16=0 BIN_V_ASCII=0 BIN_V_UTF16=0 BIN_GUIDNAME_ASCII=0 BIN_GUIDNAME_UTF16=0 SFB_VIDEO=0 DSC_SHA=ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53 DEC_SHA=e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31 EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6 GC_SHA=9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f`

## 1. Scopes and method

Roots (Mu is a subtree of feed — its hits are a subset, counted separately per task):

| Scope | Root | Files | Hit files | Hit lines | H lines | V lines |
|---|---|---|---|---|---|---|
| feed | `/home/signalss/a71/uefi` | 18781 | 18 | 39 | 20 | 20 |
| hakios | `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi` | 110 | 1 | 2 | 1 | 1 |
| Mu | `/home/signalss/a71/uefi/Mu_Basecore` | 8731 | 12 | 27 | 14 | 14 |

Method (harness-identical): walk root pruning `.git`/`Build`/`__pycache__`, skip binary extensions `.pyc/.efi/.fd/.img/.bin/.dll/.so/.a/.o`, read remaining files as text (`errors='replace'`), a hit line contains `PcdVideoHorizontalResolution` and/or `PcdVideoVerticalResolution`. H/V counts are per-name line counts: feed 39 distinct lines but H+V=40 because `MdeModulePkg.dec:1994` names both on one line. Mu counts derived from the same feed walk by `Mu_Basecore/` prefix (identical prune/skip). Hakios hits are only the twin DSC setters.

Feed classification (39 lines): C macro use 12, INF 16, DSC set 4, DEC definition 2, `.uni` prompt/help 4, DEC comment prose 1 (dual-name line). No other class in feed scope.

## 2. Per-hit table — every feed occurrence (paired H/V lines grouped one row; hakios = rows marked †)

Roots: `feed/` = `/home/signalss/a71/uefi/`, `hakios/` = `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/`. Classes: DEC-def / DSC-set / INF / C-use / UNI / DEC-comment.

| # | Path:lines | PCD(s) | Class | Quoted line(s) (trimmed) |
|---|---|---|---|---|
| 1 | `feed/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1986,1991` | H,V | DEC-def | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution\|800\|UINT32\|0x40000009`; `…PcdVideoVerticalResolution\|600\|UINT32\|0x4000000a` |
| 2 | `feed/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec:1994` | H+V | DEC-comment | `#  To make text setup work in this resolution, PcdVideoHorizontalResolution, PcdVideoVerticalResolution,` |
| 3 | `feed/Mu_Basecore/MdeModulePkg/MdeModulePkg.uni:628,630` | H | UNI | `#string STR_…PcdVideoHorizontalResolution_PROMPT … "Video horizontal resolution"`; `…_HELP … "This PCD defines the video horizontal resolution. If this PCD is set to 0 then video resolution would be at highest resolution."` |
| 4 | `feed/Mu_Basecore/MdeModulePkg/MdeModulePkg.uni:632,634` | V | UNI | `#string STR_…PcdVideoVerticalResolution_PROMPT … "Video vertical resolution"`; `…_HELP … "This PCD defines the video vertical resolution. If this PCD is set to 0 then video resolution would be at highest resolution."` |
| 5 | `feed/Platforms/Samsung/a71Pkg/a71.dsc:116,117` †hakios same lines | H,V | DSC-set | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution\|4096`; `…PcdVideoVerticalResolution\|1080` |
| 6 | `feed/Silicon/Silicium/SiliciumPkg/SiliciumPkg.dsc.inc:108,109` | H,V | DSC-set | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution\|0`; `…PcdVideoVerticalResolution\|0` |
| 7 | `feed/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c:417,418` | H,V | C-use (get) | `HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);`; `VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);` |
| 8 | `feed/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf:62,63` | H,V | INF | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution ## SOMETIMES_CONSUMES`; `…PcdVideoVerticalResolution   ## SOMETIMES_CONSUMES` |
| 9 | `feed/Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.c:271,273` | H,V | C-use (set) | `Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);`; `Status = PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution);` |
| 10 | `feed/Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.inf:43,44` | H,V | INF | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution`; `…PcdVideoVerticalResolution` |
| 11 | `feed/Common/Mu/MsCorePkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf:76,77` | H,V | INF-only | `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution`; `…PcdVideoVerticalResolution` |
| 12 | `feed/Common/Mu_OEM_Sample/OemPkg/FrontPage/FrontPage.inf:107,108` | H,V | INF (commented) | `#gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution`; `#…PcdVideoVerticalResolution` |
| 13 | `feed/Mu_Basecore/MdeModulePkg/Library/BootManagerUiLib/BootManagerUiLib.inf:60,61` | H,V | INF | `…PcdVideoHorizontalResolution         ## CONSUMES`; `…PcdVideoVerticalResolution           ## CONSUMES` |
| 14 | `feed/Mu_Basecore/MdeModulePkg/Library/BootManagerUiLib/BootManager.c:260,262` | H,V | C-use (set) | `Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);`; `Status = PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution);` |
| 15 | `feed/Mu_Basecore/MdeModulePkg/Library/BootMaintenanceManagerUiLib/BootMaintenanceManagerUiLib.inf:94,95` | H,V | INF | `…PcdVideoHorizontalResolution  ## CONSUMES`; `…PcdVideoVerticalResolution    ## CONSUMES` |
| 16 | `feed/Mu_Basecore/MdeModulePkg/Library/BootMaintenanceManagerUiLib/BootMaintenance.c:295,297` | H,V | C-use (set) | `Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);`; `Status = PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution);` |
| 17 | `feed/Mu_Basecore/MdeModulePkg/Application/UiApp/FrontPage.c:854,856` | H,V | C-use (set) | `Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);`; `Status = PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution);` |
| 18 | `feed/Mu_Basecore/MdeModulePkg/Application/UiApp/UiApp.inf:72,73` | H,V | INF (PRODUCES) | `…PcdVideoHorizontalResolution       ## PRODUCES`; `…PcdVideoVerticalResolution         ## PRODUCES` |
| 19 | `feed/Mu_Basecore/MdeModulePkg/Application/BootManagerMenuApp/BootManagerMenu.c:962,964` | H,V | C-use (set) | `Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);`; `Status = PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution);` |
| 20 | `feed/Mu_Basecore/MdeModulePkg/Application/BootManagerMenuApp/BootManagerMenuApp.inf:54,55` | H,V | INF (PRODUCES) | `…PcdVideoHorizontalResolution          ## PRODUCES`; `…PcdVideoVerticalResolution            ## PRODUCES` |

19 feed rows + hakios twin row 5 (†) = every occurrence. Mu scope = rows 1-4,7,8,13-20 minus nothing (27 lines: DEC 2 + comment 1 + UNI 4 + C 10 + INF 10; no DSC-set in Mu root). Hakios scope = row 5 only (2 DSC-set lines, 1 hit file).

## 3. Consumer code — C-use sites (±8 read live; quoted)

### 3a. The reader: `GraphicsConsole.c` (mode selection, not struct fill, not stride)

`feed/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c:409-425` (±8 around `:417`):

```
409:                  This->DriverBindingHandle,
410:                  Controller,
411:                  EFI_OPEN_PROTOCOL_BY_DRIVER
412:                  );
413:  if (EFI_ERROR (Status)) {
414:    goto Error;
415:  }
416:
417:  HorizontalResolution = PcdGet32 (PcdVideoHorizontalResolution);
418:  VerticalResolution   = PcdGet32 (PcdVideoVerticalResolution);
419:
420:  if (Private->GraphicsOutput != NULL) {
421:    //
422:    // The console is build on top of Graphics Output Protocol, find the mode number
423:    // for the user-defined mode; if there are multiple video devices,
424:    // graphic console driver will set all the video devices to the same mode.
425:    //
```

Downstream use (same function, read live): `:426` `if ((HorizontalResolution == 0x0) || (VerticalResolution == 0x0)) {` → highest-resolution `QueryMode` loop `:430-450` (`MaxMode = Private->GraphicsOutput->Mode->MaxMode;` `:430`, loop `:432`, `QueryMode (` `:433`, compare `Info->HorizontalResolution > HorizontalResolution` / `== … && Info->VerticalResolution > …` `:440-441`, adopt `HorizontalResolution = Info->HorizontalResolution; VerticalResolution = Info->VerticalResolution; ModeNumber = ModeIndex;` `:443-445`). Non-zero branch (the DSC pin case, DSCPCD1 §2c): exact-match `CheckModeSupported` path — PCD locals are the *target* mode compared against GOP `QueryMode` Info fields (`GraphicsOutput.h:67` `HorizontalResolution`, `:71` `VerticalResolution`, GOPMODE1 §1), never written into a mode struct and never used as FB stride/PixelsPerScanLine in this file.

Packaging (live): `a71Pkg/Include/DXE.inc:24` and `Include/APRIORI.inc:96` both `INF MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsoleDxe.inf` (unconditional, outside the `USE_CUSTOM_DISPLAY_DRIVER` display-driver branch); `SiliciumPkg.dsc.inc:463` same INF in `[Components]`.

### 3b. The setters: 5× `PcdSet32S` pattern (identical ±8 shape; one verbatim, four cited)

All five setter sites share, live-verified at each site: `//` + `// Set PCD to Inform GraphicsConsole to change video resolution.` + `// Set PCD to Inform Consplitter to change text mode.` + `//` immediately above the H set, `ASSERT_EFI_ERROR (Status);` between/after the pair, then `PcdSet32S (PcdConOutColumn, NewColumns)` / `(PcdConOutRow, NewRows)` below. Representative verbatim window (`feed/Mu_Basecore/MdeModulePkg/Library/BootManagerUiLib/BootManager.c:252-269`, i.e. H−8..V+7):

```
252:    //
253:    return EFI_UNSUPPORTED;
254:  }
255:
256:  //
257:  // Set PCD to Inform GraphicsConsole to change video resolution.
258:  // Set PCD to Inform Consplitter to change text mode.
259:  //
260:  Status = PcdSet32S (PcdVideoHorizontalResolution, NewHorizontalResolution);
261:  ASSERT_EFI_ERROR (Status);
262:  Status = PcdSet32S (PcdVideoVerticalResolution, NewVerticalResolution);
263:  ASSERT_EFI_ERROR (Status);
264:  Status = PcdSet32S (PcdConOutColumn, NewColumns);
265:  ASSERT_EFI_ERROR (Status);
266:  Status = PcdSet32S (PcdConOutRow, NewRows);
267:  ASSERT_EFI_ERROR (Status);
268:
269:  //
```

Other four setter sites, same ±8 pattern (harness asserts comment/H/V/ConOut lines at each):

| Site | H line | V line | Module (INF) |
|---|---|---|---|
| `feed/Common/Mu/PcBdsPkg/Library/GraphicsConsoleHelperLib/GraphicsConsoleHelper.c` | 271 | 273 | `GraphicsConsoleHelperLib` (row 10; mapped at `SiliciumPkg.dsc.inc:222`) |
| `feed/Mu_Basecore/MdeModulePkg/Library/BootMaintenanceManagerUiLib/BootMaintenance.c` | 295 | 297 | `BootMaintenanceManagerUiLib` (row 15) |
| `feed/Mu_Basecore/MdeModulePkg/Application/UiApp/FrontPage.c` | 854 | 856 | `UiApp` (row 18, `## PRODUCES`) |
| `feed/Mu_Basecore/MdeModulePkg/Application/BootManagerMenuApp/BootManagerMenu.c` | 962 | 964 | `BootManagerMenuApp` (row 20, `## PRODUCES`) |

Setter semantics: UI/BDS code publishes a *new* requested resolution into the Dynamic PCDs for GraphicsConsole to consume later — values flow `NewHorizontalResolution/NewVerticalResolution → PCD → GraphicsConsole PcdGet32`. None of the five sites reads the PCD, fills a GOP mode struct, or computes stride from it.

### 3c. INF-only consumers (INF declares, no C use in module)

- `PlatformBootManagerLib` (`feed/Common/Mu/MsCorePkg/Library/PlatformBootManagerLib/PlatformBootManagerLib.inf:76-77`, row 11): no `## CONSUMES` annotation (bare `[Pcds*]` entry); module sources (`BdsPlatform.c`, `MsPlatform.c`, `MemoryTest.c`) contain 0 `PcdVideo*` hits (harness-asserted). INF-only declaration.
- `OemPkg/FrontPage` sample (`feed/Common/Mu_OEM_Sample/OemPkg/FrontPage/FrontPage.inf:107-108`, row 12): both lines commented out (`#gEfi…`) — not a consumer at all.

All other INF rows (8,10,13,15,18,20) pair with a C site in §3a/§3b.

## 4. Binary cross-check — stock `DisplayDxe.efi` name strings

Method: raw byte-substring census (`bytes.count`) on the PE for both ASCII bytes and UTF-16LE encodings of each name — stricter than `strings` extraction (catches either encoding). This tests *name* presence only: PCDs are normally referenced in firmware by token-space GUID + token number, not by name string (DEC: GUID `gEfiMdeModulePkgTokenSpaceGuid = { 0xA1AFF049, 0xFDEB, 0x442a, … }` at `MdeModulePkg.dec:261`, tokens `0x40000009`/`0x4000000a` at `:1986/:1991`), so 0 name hits does not by itself prove/disprove a GUID-keyed runtime PCD access. GUID-byte census was not run (out of strings-method scope, §6).

Binary: `feed/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi`, 323584 B, sha256 in machine tokens (hakios twin byte-identical, harness-asserted). Its INF (`DisplayDxe.inf`, 394 B) is pure `[Binaries.AARCH64] PE32` with no `[Pcds]` section and no source (SIMPLEFB1 §3) — a prebuilt binary INF binds no PCD by name at build time.

| Token | ASCII | UTF-16LE |
|---|---|---|
| `PcdVideoHorizontalResolution` | 0 | 0 |
| `PcdVideoVerticalResolution` | 0 | 0 |
| `PcdVideo` | 0 | 0 |
| `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution` (GUID-name form) | 0 | 0 |
| `PcdFrameBufferWidth` / `Height` / `ColorDepth` | 0 / 0 / 0 | 0 / 0 / 0 |

Expectation vs SimpleFbDxe source: the dead-branch source consumer `SimpleFbDxe` (2 files) reads only the FrameBuffer trio — `SimpleFb.c:107-109` `*Width = FixedPcdGet32 (PcdFrameBufferWidth);` etc. (DSCPCD1 §2b) — and has **0** `PcdVideo*` hits in both files (`SFB_VIDEO=0`). So neither GOP producer (stock DisplayDxe binary, source SimpleFbDxe) is a `PcdVideo*` consumer in any form visible here; the PCDs' reader is the separate console driver (§3a), exactly as the DSC comment (`a71.dsc:99-114`, DSCPCD1 §1) describes. Binary name-token absence is therefore the expected result, not evidence against the source consumer.

## 5. Hash spot (read-only trees, harness re-hashes)

| File | Size | sha256 |
|---|---|---|
| `feed/Platforms/Samsung/a71Pkg/a71.dsc` | 5712 | `ed82f9d778b5f1686f38a1ba926e68d7c3c4a7bc169d48863dc750f11f58cc53` |
| `hakios/Platforms/Samsung/a71Pkg/a71.dsc` | 5712 | identical bytes to feed — **byte-identical: YES** |
| `feed/Mu_Basecore/MdeModulePkg/MdeModulePkg.dec` | 156367 | `e9ec98a74017dc5a15e7a23191e3c5658370464a9948e7a6201a5911f9827b31` |
| `feed/Mu_Basecore/MdeModulePkg/Universal/Console/GraphicsConsoleDxe/GraphicsConsole.c` | 60678 | `9cf8b1a4e3f53930221034bbeda75b0249ec45801fcc6e0c1046a2cb4721655f` |
| `feed/Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.efi` | 323584 | `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6` |

## 6. Gaps / residuals (none blocks consumer naming)

- GUID-byte census in `DisplayDxe.efi` not run (§4): a GUID+token-keyed dynamic PCD read inside the prebuilt binary can neither be confirmed nor excluded by name strings. It is also unnecessary for the verdict — the named source reader (§3a) fully accounts for the DSC pin's purpose.
- `PlatformBootManagerLib` INF-only declaration (§3c) may be vestigial/copy-paste from sibling BDS libs; no C use found in its 3 `.c` files. Listed as declared-not-consuming, not guessed.
- Scope limit: text census excludes binary-extension files in feed/hakios/Mu roots (§1 method) except the §4 DisplayDxe byte census; `Build/` trees pruned (stale artifacts, SIMPLEFB1 §3).

## 7. Harness

`scripts/test-pcvid1.py` (stdlib only, ≤30s): live re-grep asserts §1 scope/file/hit counts (feed single walk + Mu prefix subset + hakios walk), exact 39-line feed hit set (path+line+H/V/both) and classification counts (C12/INF16/DSC4/DEC2/UNI4/comment1), §3 C context lines at all 6 sites (comment/H/V/ConOut offsets, GraphicsConsole `:426/:430/:440-441/:443-445`), INF-only checks (PlatformBootManagerLib `.c` files 0 hits, OEM FrontPage lines commented), packaging lines (`DXE.inc:24`, `APRIORI.inc:96`, `SiliciumPkg.dsc.inc:108-109/:222/:463`, `a71.dsc:26/:116-117` both copies), §4 binary ASCII/UTF-16LE counts + DisplayDxe INF no-`[Pcds]` + DEC GUID/token lines + SimpleFb 0-`PcdVideo*`, §5 hashes, audit machine tokens. `--seed` flips `PCVID-CONSUMERS-NAMED`→`PCVID-SEEDFLIP` in a scratch copy under `tmp/phase-pcvid1/` → token check FAILs, rc1 (expected). Scratch self-cleaned + verified absent every run. Logs: `logs/phase-pcvid1-harness.log`, `logs/phase-pcvid1-seed.log`, `logs/phase-pcvid1-harness-postclean.log`.
