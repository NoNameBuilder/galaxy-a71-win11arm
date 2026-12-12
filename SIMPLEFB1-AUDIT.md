# SIMPLEFB1 audit — DisplayDxe build-branch selection in a71Pkg

Lane SIMPLEFB1 (display priority). Caps LIGHT: no builds, no device/flash, no QEMU/network. Python stdlib grep/read only, `nice -n 10`, ≤45s. Scratch only `tmp/phase-simplefb1/` (harness-created, deleted + verified absent every run). Read-only trees + `out/*.img`. Read first: `GOP1-AUDIT.md` (§1 `USE_CUSTOM_DISPLAY_DRIVER` claim, dead `!else` SimpleFb, DisplayDxe `.c/.h`=0), `FD17BIN1-AUDIT.md` (Task2 row3 DisplayDxe FD17/FD16), `FD2BIN1-AUDIT.md` (Task4 row3 DisplayDxe inventories).

**VERDICT: SIMPLEFB-BRANCH-NAMED** — `USE_CUSTOM_DISPLAY_DRIVER = 1` (`a71.dsc:26`, both trees) → taken branch packages stock-binary `DisplayDxe.inf` (`PE32|DisplayDxe.efi`); `SimpleFbDxe` source GOP producer sits only under `!else` (dead on a71). FD17 confirms: one `DisplayDxe` FFS, PE byte-identical to tree stock `.efi`, zero `SimpleFbDxe` FFS. Residuals (none changes branch/module): DEPEX 126B (FD17/hakios) vs 162B (FD16/feed) tree split, PE identical (§3); stale `Build/` SimpleFb artifacts exist on disk but never land in FD17/FD16/orig (§3).

Machine tokens (harness re-counts live):
`FEED_SCOPE_FILES=13 FEED_USE_CUSTOM_DISPLAY_DRIVER=4 FEED_DISPLAYDXE_TOK=7 FEED_SIMPLEFBDXE_TOK=4`
`HAKIOS_SCOPE_FILES=13 HAKIOS_USE_CUSTOM_DISPLAY_DRIVER=4 HAKIOS_DISPLAYDXE_TOK=7 HAKIOS_SIMPLEFBDXE_TOK=4`
`DISPLAYDXE_SOURCE_C_H=0 DISPLAYDXE_EFI_SHA=d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`
`FD17_DISPLAYDXE_FFS=323770 FD17_DEPEX=126 FD17_SIMPLEFB_FFS=0 FD16_DISPLAYDXE_FFS=323806 FD16_DEPEX=162`

## 1. Flag hunt — definition/value (path+line, scope counts)

Scope: `a71Pkg` `*.dsc/*.fdf/*.dec/*.inf` (task scope) **plus `*.inc`** — branches live in `.inc` includes pulled in by `a71.fdf:82-83`, so `.inc` must be in scope or flag is invisible. Excl `Build`/`__pycache__`. Per tree: 13 files (`.dsc`1 `.fdf`1 `.dec`1 `.inf`7 `.inc`3), byte-identical relevant files (`a71.dsc`/`a71.fdf`/`DXE.inc`/`APRIORI.inc` sha-equal feed==hakios, harness-asserted).

Trees:
- feed `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg`
- hakios `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg`

Definition — exactly 1 per tree, in `[Defines]` (`a71.dsc:16`), both trees:
```
/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:26:   USE_CUSTOM_DISPLAY_DRIVER      = 1
/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Platforms/Samsung/a71Pkg/a71.dsc:26:   USE_CUSTOM_DISPLAY_DRIVER      = 1
```
No other `USE_*`/`USE_CUSTOM*` name in scope (substring `USE_CUSTOM` = same 4 hits/tree). Not in `.dec` (`a71.dec` 0B empty both), not in `.fdf`/`.inf` (0 hits).

Uses — 3 conditionals/tree (total `USE_CUSTOM_DISPLAY_DRIVER` bytecount 4/tree: 1 define + 3 `!if`):
```
Include/DXE.inc:47:     !if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
Include/DXE.inc:66:     !if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
Include/APRIORI.inc:81: !if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
```
Per-ext counts (each tree): `.dsc` USE=1 DisplayDxe=2 SimpleFbDxe=0 · `.fdf` 0/0/0 · `.dec` 0/0/0 · `.inf` 0/0/0 · `.inc` USE=3 DisplayDxe=5 SimpleFbDxe=4. Totals/tree: `USE_CUSTOM_DISPLAY_DRIVER`=4, `DisplayDxe`=7 (`.inc` path×2name per branch line + `DXE.inc:51` comment + `.dsc:101,105` comments), `SimpleFbDxe`=4 (only `.inc` `!else` lines).

GOP1-quoted sibling names (not branch flags — still defined regardless of branch):
- `a71.dsc:88-90` (`[PcdsFixedAtBuild]`, dead-branch SimpleFb PCDs): `gSiliciumPkgTokenSpaceGuid.PcdFrameBufferWidth|1080`, `…PcdFrameBufferHeight|2400`, `…PcdFrameBufferColorDepth|32` (1 hit each/tree).
- `a71.dsc:116-117` (`[PcdsDynamicDefault]`): `gEfiMdeModulePkgTokenSpaceGuid.PcdVideoHorizontalResolution|4096`, `…PcdVideoVerticalResolution|1080` (1 hit each/tree; pin for DisplayDxe `QueryMode(0)={4096,1080}`, GOP1 §3).

## 2. Branch map — which module lands in FD per branch

Selector is **FDF-only**: `a71.fdf:25` DSC `FLASH_DEFINITION = a71Pkg/a71.fdf`; `a71.fdf:82-84` `!include Include/APRIORI.inc` / `DXE.inc` / `RAW.inc` inside `[FV.FvMain]`. DSC `[Components]` (`a71.dsc:145-153`) lists only `A71KeysDxe.inf` + `HakiShim.inf` — no display component in DSC at all.

Taken branch (`== 1`, live on a71 both trees):
```
Include/DXE.inc:66-70:
!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf
!else
  INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf
!endif

Include/APRIORI.inc:81-85: (inside `APRIORI DXE {` block, :1)
!if $(USE_CUSTOM_DISPLAY_DRIVER) == 1
  INF Binaries/a71/QcomPkg/Drivers/DisplayDxe/DisplayDxe.inf
!else
  INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf
!endif
```
Same flag, third site `DXE.inc:47-53`: `!if ==1` → `INF Binaries/a71/QcomPkg/Drivers/CPRDxe/CPRDxe.inf`, `!endif` (no `!else`; CPRDxe included iff flag=1).

Dead `!else` branch contents (summarized): exactly one line per file — `INF SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf` (`DXE.inc:69`, `APRIORI.inc:84`). That INF is source-built: `[Sources] SimpleFb.c`, `ENTRY_POINT = RegisterFrameBuffer`, `FILE_GUID = DCFD1E6D-788D-4FFC-8E1B-CA2F75651A92`, `[Protocols] gEfiGraphicsOutputProtocolGuid` (`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFbDxe.inf`). Never selected while flag=1; its PCDs (§1) remain defined but unconsumed by any packaged module.

Naming note: flag name reads inverted — `USE_CUSTOM_DISPLAY_DRIVER=1` selects the **stock binary** DisplayDxe, not custom source SimpleFbDxe. Branch taken is proven by §3 FD contents, not by name intuition.

## 3. Binary-vs-source — DisplayDxe in FD17 is stock prebuilt `.efi`

Method (own spot + FD17BIN1/FD2BIN1 rows): (a) tree INF/dir listing bytes; (b) PE header offset in tree `.efi` vs FD PE32 section extracted by FD2BIN1 method (Android v1 hdr, kernel@2048 gzip, FD@+464, inner FV LZMA `FORMAT_ALONE` GUID `9E21FD93-…`, FFS walk base8 — same helpers as `scripts/test-gop1.py`); sha compare tree `.efi` vs FD PE32.

Tree module (feed `/home/signalss/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/`; hakios twin at `/home/signalss/a71/hakios/arch/arm64/boot/dts/a71/uefi/Binaries/a71/QcomPkg/Drivers/DisplayDxe/`, `.efi`+`.inf` sha-identical): dir = 3 files only (`DisplayDxe.inf` 394B, `DisplayDxe.efi` 323584B, `DisplayDxe.depex` 126B), **`.c`/`.h` = 0 — NO SOURCE** (both trees; filename walk under both uefi roots finds no DisplayDxe `.c/.h`, only these + stale `Build/` FFS dirs).
```
DisplayDxe.inf:
  FILE_GUID = 4138022F-06C7-4F79-9C94-7E33B511A4E7
  MODULE_TYPE = DXE_DRIVER
  ENTRY_POINT = EfiEntry
[Binaries.AARCH64]
  DXE_DEPEX|DisplayDxe.depex|*
  PE32|DisplayDxe.efi|*
[Depex] TRUE
```
No `[Sources]`, no `[Protocols]` — pure binary INF. Tree `.efi`: `MZ`, PE sig at `0xe58` (prebuilt signature per FD2BIN1: prebuilt PE `peoff 0xe58` vs source-built `0x78`), sha256 `d4c6d9b0ee4e5b07300841832ef9a43bdfc3231e18693162d93a2ce336c1dde6`, `S6E3FA9`×14, `GraphicsOutput`×1.
Contrast SimpleFbDxe (feed only; hakios uefi tree has no SimpleFb dir): `SimpleFb.c`+`SimpleFbDxe.inf` = 2 files, `[Sources] SimpleFb.c` — source-built if ever selected.

FD rows (own live extract this lane, matches FD17BIN1 Task2 row3 / FD2BIN1 Task4 row3):
| FD | DisplayDxe FFS | DEPEX | PE32 | SimpleFbDxe FFS |
|---|---|---|---|---|
| FD17 `out/Mu-hakios-fd17.img` (inner 9232392B, 97 FFS) | GUID `4138022F-…A4E7` type `0x07` 323770B | 0x13 126B | 0x10 323584B sha=`d4c6d9b0…c1dde6` = tree `.efi`, PEoff `0xe58` | 0 (name and GUID `DCFD1E6D-…` both absent) |
| FD16 `out/Mu-a71-boot16-fd16.img` (97 FFS) | same GUID type `0x07` 323806B | 0x13 162B (+2 GUIDs, FD17BIN1) | 0x10 323584B sha identical `d4c6d9b0…` | 0 |
| orig (92 FFS) | 323770B | 126B | identical sha | 0 |

Conclusion: FD17 DisplayDxe = stock prebuilt `.efi` packaged via `[Binaries.AARCH64] PE32`, **not built-from-source** (no source exists to build). FD16/FD17 differ only in DEPEX list (feed 9-GUID vs hakios 7-GUID), PE byte-identical — dispatch-gate delta, not module-selection delta. Stale `Build/a71Pkg/…/SimpleFbDxe.efi` artifacts under feed `Build/` (excluded scope) do not appear in any shipped FD above.

## 4. Harness

`scripts/test-simplefb1.py` (stdlib only, ≤30s): live re-grep asserts §1–§3 actuals — scope file/ext counts + token bytecounts both trees, exact lines (`a71.dsc:26/88-90/116-117` + `[Defines]`/`[Components]`-no-display, `DXE.inc:47/52/66-70`, `APRIORI.inc:81-85`, `a71.fdf:82-83`, feed==hakios shas), DisplayDxe bin dirs (3 files, `.c/.h`=0 both, INF `[Binaries]`/PE32/no-`[Sources]`, `.efi` 323584B sha + PE@0xe58 + `S6E3FA9`×14), SimpleFb source INF (`[Sources]`, GUID, GOP), FD17+FD16 img/FD/inner shas + DisplayDxe FFS rows (DEPEX 126/162, PE sha=tree) + SimpleFb 0/0, audit machine tokens. `--seed` flips `SIMPLEFB-BRANCH-NAMED`→`SIMPLEFB-SEEDFLIP` in a tmp copy of this audit under scratch → token check FAILs, rc1 (expected). Scratch `tmp/phase-simplefb1/` self-cleaned + verified absent every run. Logs: `logs/phase-simplefb1-harness.log`, `logs/phase-simplefb1-seed.log`, `logs/phase-simplefb1-harness-postclean.log`, `logs/phase-simplefb1-seed-postclean.log`, `logs/phase-simplefb1-cleanup.log`.
