# FD8 FV size budget audit — DisplayReEnablerDxe overflow risk (FD9)

Host-only, no device. Lane: FV-size audit for FD9.
Artifacts: `out/SILICIUM_UEFI-windows8.fd` (3145728 B, sha256
`eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4`) and,
as cross-check, `out/SILICIUM_UEFI-windows9.fd` (3145728 B, sha256
`4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc`,
already built by the FD9 lane — see FD9-REPORT.md).
Method: stdlib-only own parser (`scripts/test-fd8.py` pattern,
re-implemented in `scripts/test-fvsize.py`): find FV_IMAGE
`9E21FD93-9C72-4C15-8C4B-E77F1DB2D792` in the outer FV, decompress its
GUIDED LZMA section (`EE4E5898-3914-4259-9D6E-DC7BD79403CF`,
FORMAT_ALONE), walk inner FVMAIN FFS headers. Pristine Mu tree
`/home/signalss/a71/uefi` read-only (FDF rule check only).

## Verdict

**No overflow at either level. No reclaim patch needed (NEGATIVE).**

- FVMAIN `NumBlocks = 0` auto-sizes (`a71.fdf:63-64`); the FD8
  "1080 B free" is only slack to the next 0x1000 block boundary
  (always 0..4095), not a cap. FD9 proved it: FVMAIN total grew
  8953856 → 9162752 B, build rc0.
- The binding cap is FVMAIN_COMPACT vs the fixed 3 MiB FD. FD8
  compact free recomputed = **1548728 B**. DisplayReEnablerDxe FFS =
  **72288 B** (exact, from FD9). Even stored fully uncompressed it
  leaves 1476440 B; with the merged6 DSDT delta (+294 B) worst-case
  headroom is **1476146 B**. Empirically FD9 compact free is still
  1533952 B after DisplayReEnabler + UiApp + DSDT growth.

## 1. FD8 free bytes, recomputed independently

GenFv accounting reproduced from bytes (harness-asserted):

- inner taken = header(120) + Σ align8(FFS size); free = FvLength − taken
- compact taken = outer header(72) + Σ align8(outer FFS size) + 4096
  (constant GenFv-taken offset; identical FD5–FD8 in build logs and FD9)

| Level | FD8 recomputed | FD8-REPORT / build log claim |
|---|---|---|
| FD size | 3145728 B (sha above) | 3145728 B |
| Outer FV (FVMAIN_COMPACT) FvLength | 3145728 B | 3145728 B |
| Outer FFS | 2: SEC `9AFFB503-…-17E8588B1D35` 499640 B; FV_IMAGE 1093191 B | same |
| GUIDED section / LZMA payload | 1093167 B / 1093143 B, hdr usize 8953864 B | — |
| Inner FV base in blob | +8 B (tags prefix), FvLength 8953856 B, header 120 B | 8953856 B |
| Inner FFS | 94 files, raw sum 8952373 B | 94 (FVINV-AUDIT) |
| **FVMAIN used / free** | **8952776 / 1080 B** | 8952776 / 1080 B ✓ |
| **FVMAIN_COMPACT used / free** | **1597000 / 1548728 B** | 1597000 / 1548728 B ✓ |

For context FD7 (FD7-REPORT/FVINV-AUDIT): FVMAIN used 8951472/8953856
(2384 B free), compact used 1596328 (1549400 B free). The accounting
formula above was verified against FD5–FD8 GenFv logs during the lane
(exact match all four); the harness asserts FD8 and FD9 exactly.

FD9 cross-check (harness-asserted, `logs/phase-fvsize-harness.log`):

| Level | FD9 recomputed | vs FD8 |
|---|---|---|
| FVMAIN total / used / free | 9162752 / 9162688 / **64 B** | total +208896 (auto-sized), used +209912 |
| FVMAIN_COMPACT used / free | 1611776 / **1533952 B** | used +14776 |
| Inner FFS | 96 (added DisplayReEnablerDxe 72288 B + UiApp 136288 B; BdsDxe +1024, AcpiTables +292, APRIORI +16) | +2 |

## 2. DisplayReEnablerDxe vs the 1080 B — which limit binds?

| Item | Evidence |
|---|---|
| GUID / name | `BB137A47-96F3-4A7B-BFA3-BDBFF9678076` / DisplayReEnablerDxe |
| In FD8? | absent (harness GUID assert) |
| In FD9? | present, FFS **72288 B**: DEPEX sec 22 B (TRUE), PE32 sec 72196 B (payload 72192 B = build-tree .efi size, FD9-REPORT), UI sec 44 B |
| In fv-trim stack? | `patches/a71pkg-fv-trim.patch` adds INF to DXE.inc + APRIORI.inc (sister surya packaging); built into FD9 as above |

Size-estimate discrepancy flagged: a stale pristine-tree build
(`/home/signalss/a71/uefi/Build/…/DisplayReEnablerDxe.efi`, 9216 B)
circulated in earlier notes is **not representative** of the FD9
stack build (72192 B .efi). The FD9 artifact FFS size (72288 B) is
authoritative and is what the harness asserts.

Why 1080 B free does not overflow (FVMAIN level):

- `a71.fdf` `[FV.FvMain]`: `BlockSize = 0x1000`, `NumBlocks = 0`
  ("This FV gets compressed so make it just big enough").
- GenFv (`Mu_Basecore/BaseTools/Source/C/GenFv/GenFvInternalLib.c`,
  `Size == 0` branch): `NumBlocks = ceil(CurrentOffset / BlockSize)`,
  `Size = NumBlocks * BlockSize`; taken = CurrentOffset (header +
  aligned FFS sum). Free is therefore always the <4096 B slack after
  the last file — the "[99%Full]" line is cosmetic. FD9 used grew by
  209912 B and total simply followed (+208896 B = 51 blocks), free 64 B.

Why the compact level fits (binding cap):

- `[FD.SILICIUM_UEFI]` maps the whole FD (`0x00000000|$(FD_SIZE)`,
  3145728 B) to FVMAIN_COMPACT (`a71.fdf:46-48`); GenFv errors (3000)
  if required size exceeds the set FV size. That set size is the
  3 MiB FD — the only hard FV limit here.
- Worst-case (this lane's proof, no LZMA assumption): additions
  stored at 100% — DisplayReEnabler 72288 B + merged6 DSDT delta
  294 B = 72582 B ≪ FD8 compact free 1548728 B → ≥1476146 B spare.
- Empirical: FD9 added +209912 B decompressed (DisplayReEnabler +
  UiApp 136288 B + BdsDxe/DSDT growth) and compact grew only
  +14776 B (51%Full, 1533952 B free). DisplayReEnabler alone is
  inside that delta.

Residual (not a size overflow): decompressed FVMAIN grows unbounded
with `NumBlocks = 0`; SEC decompresses by the LZMA header usize.
Runtime RAM for the decompressed FV was not device-verified in this
host-only lane (FD9-REPORT residuals: no boot proof). Any future
lane adding large modules should re-check compact free, which the
harness now asserts exactly.

DG note: FD9-REPORT flags DisplayReEnablerDxe as INERT-BLOAT per
`acpi/DISPDXE-AUDIT.md` (drop recommended next build). That is a
functional keep/drop decision, not a size problem: it fits either
way; dropping it would reclaim its 72288 B decompressed.

## 3. Five UNUSED-BLOAT files — exact reclaim, removable proof

Present in FD8 inner FVMAIN (harness asserts GUID + UI name + size):

| GUID | UI name | FFS size | 8-aligned | Packaging (shared Extra.fdf.inc) |
|---|---|---|---|---|
| `EBF342FE-B1D3-4EF8-957C-8048606FF671` | SetupBrowser | 162438 | 162440 | line 5 INF SetupBrowserDxe |
| `CC680C97-94CE-4C09-A377-4BED5E6E9CB9` | UFPLoader | 75316 | 75320 | line 12 INF UFPLoader |
| `643D4788-63C8-40D2-BD7A-6842E66850D1` | ufpdevicefw | 443974 | 443976 | line 13 INF ufpdevicefw |
| `FB14ECD8-9432-48B8-A692-AE4BC19D568B` | MassStorage | 349752 | 349752 | line 14 INF MassStorage |
| `1201F964-E3D0-C840-AED1-C46C3391DC43` | MassStorage.bmp | 251144 | 251144 | lines 36-39 FILE FREEFORM PCD MassStorageBmp |
| **Total** | | **1282624** | **1282632** | via a71.fdf:108 `!include QcomPkg/Extra.fdf.inc` |

Removable proof (FD8 scope, FVINV-AUDIT §UNUSED-BLOAT + this lane):

- Harness DEPEX scan of all 94 FD8 FFS: zero DEPEX sections reference
  any bloat file GUID or the FormBrowser2 (`B9D4C360-…`) /
  FormBrowserEx2 (`A770C357-…`) protocol GUIDs. Nothing in FD8
  dispatch-depends on them.
- SetupBrowser (FD8): orphaned — no UiApp in FD8; BootManagerMenuApp
  builds its own pages via HiiDatabase+HiiLib, no SetupBrowser
  protocol in its INF (FVINV-AUDIT).
- UFPLoader/ufpdevicefw/MassStorage: Silicium UFP alternate-mode
  (USB flash-programming / device-firmware / mass-storage) apps,
  not on the Windows ESP boot path; MassStorage.bmp is consumed
  only by the MassStorage app path.

Why NOT removed now (patch is NEGATIVE):

1. No size need (§2: ≥1.47 MB worst-case compact headroom).
2. **FD9 change:** UiApp is now packaged (`a71pkg-xhci-input.patch`)
   and consumes the FormBrowser2 protocol SetupBrowser produces
   (UiApp `FrontPage.c` LocateProtocol). SetupBrowser is no longer
   orphaned in the FD9 stack — removing it would break UiApp.
3. The five arrive via shared `SiliciumPkg/Extra.fdf.inc` (75+ board
   FDFs include the chain). Editing the shared file is not
   sister-safe; an a71-local inline would be packaging-safe but is
   a feature removal (UFP flashing modes) taken for zero size need.

Quantified reclaim if ever needed (exact decompressed; compressed
only knowable at rebuild): all five = 1282624 B raw (1282632 B
aligned). Keeping SetupBrowser for UiApp, the UFP subset
(UFPLoader+ufpdevicefw+MassStorage+MassStorage.bmp) = 1120186 B raw
(1120192 B aligned). Python LZMA1 (dict 16 MiB, preset 9) strip-and-
recompress estimate during the lane: ~195 KB compact saving (all 5)
/ ~161 KB (subset 4) — estimate only, EDK2 exactness needs a rebuild.

## 4. merged5 → merged6 DSDT growth effect on COMPACT

| Item | merged5 (FD8) | merged6 (FD9) | Delta |
|---|---|---|---|
| DSL | 143804 B, sha256 `7aca8f76…04a` | 150023 B, sha256 `428b5937…2f8` | +6219 B source |
| DSDT AML payload (in FD) | 15498 B, sha256 `99ba947d…e37` | 15792 B, sha256 `dab10e0d…eb6` | **+294 B** |
| AcpiTables FFS | 19558 B | 19850 B | +292 B |

`iasl(merged6 DSL)` compiled during this lane produced the 15792 B /
`dab10e0d…` AML, byte-identical to the FD9 payload (also
FD9-REPORT.md). Effect on FVMAIN_COMPACT: the +294 B is inside FD9's
total +14776 B compressed delta. Standalone bound: ≤294 B
uncompressed worst-case; expected ~150 B compressed (FD7→FD8:
+1302 B AML → +672 B compact, ratio ≈0.52). Either way negligible
against 1533952 B free. Note: the merged5/merged6 DSL trees were
removed from `acpi/` by a later lane after FD8/FD9 were built; the
harness notes their absence and asserts the FD payloads, which
remain authoritative.

## 5. Options, ranked

1. **Ship as-is, NEGATIVE reclaim patch (chosen).** Fits proven
   (FD9 rc0, compact 51%Full). Zero functional change.
2. **If compact headroom ever nears zero:** remove the UFP subset
   (UFPLoader, ufpdevicefw, MassStorage, MassStorage.bmp;
   1120186 B decompressed, ~161 KB compressed est.) via an a71-local
   inline of the Extra.fdf.inc subset in `a71.fdf` (never edit the
   shared file; 75+ boards). Keep SetupBrowser while UiApp ships.
3. **Compression settings:** no per-FV level knob exists in the FDF
   GUIDED section (only `PROCESSING_REQUIRED`); EDK2 LzmaCompress
   defaults (dict 16 MiB in-stream) are already strong — the FD9
   delta compressed at ~7%. Tool-default changes would affect every
   board for marginal gain. Not recommended.
4. **Split FV / enlarge FD:** FD size is fixed by the memmap
   (UEFI FD descriptor 0x9FC00000+3 MiB); enlarging means memmap +
   BootShim surgery. Last resort only.

## 6. Deliverables

- `acpi/FVSIZE-AUDIT.md` — this file.
- `patches/a71pkg-fv-reclaim.patch` — **NEGATIVE** (zero diff hunks):
  headroom math + revisit trigger. Harness asserts NEGATIVE form and
  cited numbers; no apply-test applies to a no-op patch.
- `scripts/test-fvsize.py` — stdlib harness. PASS rc0 on FD8+FD9
  (`logs/phase-fvsize-harness.log`): recomputes both FV levels,
  asserts 94/96 FFS, bloat GUID/name/size exact, DisplayReEnabler
  absent FD8 / 72288 B FD9, DEPEX scan, FDF auto-size rule, DSDT
  delta, patch NEGATIVE math. `--seed` GUID byte-flip FAILs rc1
  (`logs/phase-fvsize-seed.log`, 3 asserts).
- `logs/phase-fvsize-harness.log`, `logs/phase-fvsize-seed.log`.

Scratch `tmp/phase-fvsize/` removed at lane end (harness recreates
`tmp/phase-fvsize/merged6-harness/` only when recompiling a present
merged6 DSL). Mu tree untouched.
