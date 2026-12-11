# FDMEMMAP audit — FD2..FD11 memory-relevant bisect map (lane FDMEMMAP)

Host-only docs/git-history analysis. No device ops, no build, no git
commit/push (`git log/show` read-only only). Scratch only
`tmp/phase-fdmemmap/` (deleted at end). Live FD/boot.img shas, sizes,
and raw `DXE Heap\0` / `DXE Heap Upper` counts recomputed in this lane
(`logs/phase-fdmemmap-inventory.log`); every other token traced to the
report/audit/script named in the row.

Sources read: `FD2-REPORT.md`, `FD3-REPORT.md`, `FD4-REPORT.md`,
`FD5-REPORT.md`, `FD6-REPORT.md`, `FD7-REPORT.md`, `FD8-REPORT.md`,
`FD9-REPORT.md`, `FD10-REPORT.md`, `FD11IASL-AUDIT.md`,
`FD11BUILD-AUDIT.md`, `BOOT10-AUDIT.md`, `BOOT11-AUDIT.md`,
`BISECT-AUDIT.md`, `acpi/HANG-AUDIT.md`, `acpi/FD10FV-AUDIT.md`,
`acpi/HOBZERO-AUDIT.md`, `acpi/SECPHIT-AUDIT.md`, `acpi/GCD-AUDIT.md`,
present `scripts/fd-build-windows9.sh`, `scripts/fd-build-windows10.sh`,
`scripts/fd-build-windows11.sh`, and `git log --follow` for the v2/v5/
v8/v9/v10/v11 scripts (see Git history). FD3/FD4/FD6/FD7 rows are
context/boundary only; the ranked table is FD2, FD5, FD8, FD9, FD10,
FD11 as tasked. All six have a report + artifact in tree.

## Per-FD table

`heap0` = raw-FD count of `DXE Heap\0` (SEC lookup literal +,
when present, the descriptor); `upper` = raw-FD count of
`DXE Heap Upper`. Live-recomputed 2026-12-11, `logs/phase-fdmemmap-inventory.log`.

| FD | Patch stack (exact, build order) | DSDT | DisplayReEnablerDxe in FV | Memmap descriptors / named heap segment |
|---|---|---|---|---|
| **FD2** `0c30ac8a31ef3a4b5460fd7c67fec76bea1ac57c1745c0d3abbe377d40a0c82f` (3145728 B) | `windows-acpi` → `moorea-fixed-acpi` (+ moorea-fixed AML copy, CSRT/MCFG deleted). No memmap patch. (`FD2-REPORT.md` §Stack order steps 3–6) | merged (`acpi/merged/a71-merged.dsl`) 11250 B `10b8f8f5…` | absent (no fv-trim step; FD9 report: absent in FD8 line, and no module-add patch FD2→FD8) | 71. `DXE Heap 0x97700000+0x4500000` Conv single (pristine). FD2-heap0=2 upper=0 |
| **FD5** `b2aba2929ca94249e3bf9488627ff0cfb4c0bc556eb9f579ee47b5f1e3f3a852` (3145728 B) | `windows-acpi` → `moorea-fixed-acpi` → `memmap-msa` → `memmap-fwregions` → `memmap-reserved` → `memmap-reserved2` → `memmap-modem` (comment-only, non-fatal attempt). (`FD5-REPORT.md` §Stack) | merged2 12563 B `dcfebbd1…` (unchanged vs FD4) | absent (memmap-only delta vs FD4; `FD5-REPORT.md` §Tables) | 89 (75→78→89). 8-seg heap window, Conv tail `DXE Heap Upper 0x9A917000+0x12E9000`. FD5-heap0=1 upper=1 |
| **FD8** `eb07c96378856d172b328c18327e4616b4c59ca19b0aa9b6ce6ef7c51a3987e4` (3145728 B) | FD5 stack + `gic-timer-fix` folded in (order `reserved2 -> gic -> modem-attempt`, gic last fatal). No mu-sync, no fv-trim, no xhci. (`FD8-REPORT.md:5-7,54-65`) | merged5 15498 B `99ba947d…` | absent (`FD9-REPORT.md:119` "absent (DG: drop)" for FD8) | 89, unchanged vs FD5. `DXE Heap Upper 0x9A917000+0x12E9000`. FD8-heap0=1 upper=1 |
| **FD9** `4a52da9aa3e4d8cfcb19296153f43ed456759303e28e8299e9f4fe1646f794fc` (3145728 B) | 11 patches: `windows-acpi` → `mu-sister-sync` → `fv-trim` → `moorea-fixed-acpi` → `memmap-msa` → `memmap-fwregions` → `memmap-reserved` → `memmap-reserved2` → `gic-timer-fix` → `memmap-modem` → `xhci-input` (last Mu). (`FD9-REPORT.md:55-65`) | merged6 15792 B `dab10e0d…` | **present** 72288 B, GUID `BB137A47-96F3-4A7B-BFA3-BDBFF9678076` (`FD9-REPORT.md:119`, fv-trim as-is contrary to DG verdict :80-86) | 89, unchanged vs FD8 (`FD9-REPORT.md:128-129`). `DXE Heap Upper 0x9A917000+0x12E9000`. FD9-heap0=1 upper=1 |
| **FD10** `11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd` (3145728 B) | FD9 stack with `fv-trim`→`fv-trim-fix` (comment-only) and `memmap-heap-fix` inserted after modem, before xhci: `windows-acpi` → `mu-sister-sync` → `fv-trim-fix` → `moorea-fixed-acpi` → `memmap-msa` → `memmap-fwregions` → `memmap-reserved` → `memmap-reserved2` → `gic-timer-fix` → `memmap-modem` → `memmap-heap-fix` → `xhci-input`. (`scripts/fd-build-windows10.sh:2-6,166-174`; `FD10-REPORT.md:12-14`) | merged7 16173 B `a27d8bb2…` (`acpi/FD10FV-AUDIT.md:81-83`) | **absent** — DisplayReEnablerDxe absent, GONE in FD10 (`acpi/FD10FV-AUDIT.md:51`, "GUID absent"); UiApp present unchanged 136288 B (:54) | 89 (count unchanged, `FD10-REPORT.md:14`). `DXE Heap 0x9A917000+0x12E9000` (renamed back, exact name). FD10-heap0=2 upper=0 |
| **FD11** `5989059b2c50f770c6deff5f02b091fe588cfa177bc0598f67d9c99425250da1` (3145728 B) | FD10 stack + `memmap-heap2-fix` gate slot (absent at build, `FD11_ALLOW_NO_HEAP2=1` dry override) + `dwc3-host` last; `iasl -vw 6035` at sole DSL site. (`scripts/fd-build-windows11.sh:2-12,101-106,257`; `FD11IASL-AUDIT.md:10-12,31-32`) | merged8 16357 B `76b4f20f…` (`FD11IASL-AUDIT.md:63`) | absent (`FD11IASL-AUDIT.md:60`); DWC3 pair present: XhciDxe 98352 B, XhciPciEmulation 41266 B (:57-58) | 89, identical descriptors to FD10 (heap2 absent at build; when landed it is comment-only NEGATIVE, `acpi/GCD-AUDIT.md:8-9,23,171-176`). `DXE Heap 0x9A917000+0x12E9000`. FD11-heap0=2 upper=0 |

Context/boundary rows (not in ranked table): FD3 (`e5c80aaf…`) = FD2
+ `memmap-msa` + `memmap-fwregions` (+ comment-only modem), 75 desc,
`DXE Heap Upper 0x9A900000+0x1300000`, FD3-heap0=1 upper=1 live —
FIRST divergence vs pristine (`acpi/HANG-AUDIT.md` descriptor stages
§3: `memmap-fwregions` NOT-FOUND). FD4 (`86e5de24…`) = FD3 + merged2
DSDT only. FD6 (`a0bf7b35…`) = FD5 + merged3 DSDT + GIC tmp-inserted.
FD7 (`90806758…`) = FD6 stack with GIC folded into project script +
merged4 DSDT. FD6/FD7/FD8 memmap stays 89 with the FD5 heap window.

## Classification per change

Classes: **HIGH** = affects SEC HOBs/PHIT; **MED** = FV layout /
DxeCore image placement; **NONE** = ACPI only (for the early hang);
**LOW** = DXE driver added, runs after DxeCore init.

| Change (first FD) | Class | Why / evidence |
|---|---|---|
| `windows-acpi` (FD2) | NONE for SEC heap; MED-small FV | Touches no `MemoryMapLib.c` (`acpi/HANG-AUDIT.md` stage 1: FOUND unchanged, 71). Enables AcpiTables component (FV content) but heap lookup/PHIT segment untouched. |
| `moorea-fixed-acpi` + AML copy (FD2) | NONE | ACPI payloads only (CSRT/MCFG drop, `FD2-REPORT.md:55-68`); no descriptor or FV-module effect beyond table bytes. |
| `memmap-msa` (FD3) | HIGH (non-failing) | Shrinks named `DXE Heap` to `0x97700000+0x3000000`, still FOUND (`acpi/HANG-AUDIT.md` stage 2). PHIT segment length changes; GCD fallback length shrinks vs pristine. |
| `memmap-fwregions` (FD3) | **HIGH (critical)** | Renames last Conv segment: no descriptor named `DXE Heap`/`DXE_Heap` remains (HANG verdict :5-14). SEC returns before HOB list/MMU/FV decompress/DxeCore load (:77-82). Proven FD9 hang; fixed FD10 by rename-back. |
| `memmap-reserved` (FD5) | HIGH | Carves `DXE Heap Upper` tail with PIL IPA FW/GSI/GPU (FD5 :99-102), moving the eventual Conv tail to `0x9A917000+0x12E9000` (FD5 table). This is the segment FD10 renames to `DXE Heap`, so its size directly sets FD10 PHIT length. 75→78 desc. |
| `memmap-reserved2` (FD5) | HIGH (small magnitude) | +11 desc (78→89): splits DRAM Above Kernel/Payload, 6 Reserv carves (`FD5-REPORT.md:109-112`). SECPHIT §3: +18 resource HOBs (+864 B) +5 alloc HOBs (+240 B) vs pristine, HOB list `0x11C0`→`0x1610`. Named heap segment itself unchanged. |
| `memmap-modem` (FD3+) | NONE | Comment-only negative every build (`FD5-REPORT.md:44-45`); zero descriptor bytes. |
| `gic-timer-fix` (FD6 tmp, FD7+ project) | LOW/NONE for DxeCore-init | a71.dsc PCDs only (Virt 19/Hyp 16, `FD8-REPORT.md:63`). Timer PPI consumers run after DxeCore GCD init; no PHIT/FV effect. |
| `mu-sister-sync` (FD9) | MED | `PcdImageLargeAddressLoad|TRUE` (was FALSE override) + BootTimeOut 3 (`FD9-REPORT.md:136-138`). LargeAddressLoad governs DxeCore image placement — the only MED-class DxeCore-placement change in the stack. No Length link proven in any audit. |
| `fv-trim` (FD9 only) | LOW (+MED FV-size side effect) | Adds DisplayReEnablerDxe DXE driver 72288 B (`FD9-REPORT.md:119`). Driver runs after DxeCore init (LOW); decompressed FVMAIN grows, and SEC top-down FV dst allocation grows with it (FD10FV §5 arithmetic). |
| `fv-trim-fix` (FD10+) | NONE (removal) | Comment-only documented omission, zero INF lines (`scripts/fd-build-windows10.sh:14-17`). DisplayReEnablerDxe absent in FD10/FD11 FV. |
| `memmap-heap-fix` (FD10+) | HIGH (fix) | Renames `DXE Heap Upper 0x9A917000+0x12E9000` → exact `DXE Heap`; addr/size/type/count 89 unchanged (`FD10-REPORT.md:12-14`). Restores SEC lookup (heap0 1→2 live). |
| `xhci-input` / UiApp (FD9+) | LOW (+MED FV-size side effect) | UiApp DXE driver 136288 B, packaged inert, no BDS launcher (`FD9-REPORT.md:120-124`). Runs after DxeCore init; FVMAIN decompressed size effect as fv-trim. |
| `dwc3-host` (FD11) | LOW (+MED FV-size side effect) | XhciDxe + XhciPciEmulationDxe DXE drivers after DxeCore init (`FD11IASL-AUDIT.md:57-58`); inner modules 95→97 (:61). Cannot affect FD10 (introduced after). |
| `memmap-heap2-fix` (FD11 slot, absent at build) | NONE | Comment-only NEGATIVE patch; GCD lane: no memmap patch justified (`acpi/GCD-AUDIT.md:8-9,171-176`). FD11 built without it = same GCD assert expected (`FD11IASL-AUDIT.md:10-12`). |
| DSDT merged→merged2→…→merged8 (every FD) | NONE | ACPI AML payload only; size deltas ≤1619 B per step, FVMAIN auto-sized (FD10FV §5). Sequence proof below. |

## First-risky verdict + ranked candidates (FD10 DxeCore Length hang)

**First-risky change vs pristine: `memmap-fwregions`, first in FD3**
(context row above; in the tasked six-FD table the first FD carrying
it is **FD5**). It is the only proven HIGH-critical change: SEC exact
name lookup fails, boot stops in SEC before any HOB list
(`acpi/HANG-AUDIT.md:12-14,77-82`). `memmap-heap-fix` (FD10) repairs
the name, so the FD9 hang cannot recur on FD10/FD11 (live heap0=2).

For the FD10 hang (passes DXE Heap line, hangs at DxeCore
Length-paraphrase assert; `BOOT10-AUDIT.md:58-63`, `acpi/GCD-AUDIT.md:135-138`),
ranked candidates among HIGH/MED changes still present in FD10:

1. **`memmap-fwregions` + `memmap-reserved` residual shrink (HIGH).**
   Named segment is now the carved tail `DXE Heap 0x9A917000+0x12E9000`
   vs pristine `0x97700000+0x4500000` (`acpi/SECPHIT-AUDIT.md:132`).
   Modelled GCD fallback Length FD10 ≈`0x966000`–`0x9F5000` vs
   pristine ≈`0x3C0C000`, Minimal `0x1D2000`, margin ≥`0x794000`
   (`acpi/GCD-AUDIT.md:92-104`). Top candidate by class, but GCD
   verdict is NEGATIVE modelled — a device Length < Minimal would
   falsify the model, not confirm this segment alone.
   Best textual match by elimination is instead
   `MemoryProtectionSupport.c:529 (*Length & 0xFFF)==0`
   (`acpi/GCD-AUDIT.md:139-140`), whose unaligned source would lie
   outside the descriptor table (MEMPROT lane owns it, :119-131).
2. **`memmap-reserved2` HOB growth (HIGH, tiny).** +1104 B HOB list
   vs pristine (`acpi/SECPHIT-AUDIT.md:143-145`). Two orders below
   the Minimal margin; cannot alone explain a Length-paraphrase hang.
   HOBZERO also rules out zero/sub-page descriptors in FD10
   (min size `0x1000`, 89/89 aligned, `acpi/HOBZERO-AUDIT.md:5-12`).
3. **`mu-sister-sync` LargeAddressLoad=TRUE (MED, FD9+).** Only
   DxeCore-placement change in stack (`FD9-REPORT.md:136-138`).
   No audit links it to a Length value; keep as placement suspect
   only until a photographed assert line names Gcd vs MemProt.
4. **FVMAIN decompressed-size deltas (MED side effect / LOW driver).**
   FD10 vs FD9: DisplayReEnabler −72288, AcpiTables +384, net
   FVMAIN taken 9090768 B, DxeCore identical 216112 B
   (`acpi/FD10FV-AUDIT.md:36,51-54`). UiApp (FD9+) is inert DXE.
   DxeCore.efi size identical FD9→FD10 argues against a placement
   shift from these deltas alone.

Excluded for FD10: `dwc3-host` (FD11 only), `memmap-heap2-fix`
(comment-only, absent), DSDT swaps (NONE, proof below), `gic-timer-fix`
(LOW), `memmap-modem` (NONE).

## Sequence proof — DSDT/merged cannot cause the pre-ACPI hang

1. SEC: `DecompressFirstFv()` (`Sec.c:145`) → `LoadDxeCoreFromFv` (`:152`) (`acpi/SECPHIT-AUDIT.md:72-74`); GCD init is DxeCore-internal at `DxeMain:275` (`acpi/GCD-AUDIT.md:35`) — both before any DXE driver runs.
2. ACPI tables are installed by `AcpiTableDxe`, a DXE driver loaded after DxeCore entry, so DSDT bytes are never read at PHIT/GCD-init time; merged→merged8 swaps cannot move PHIT/GCD Length values.

## Recommended device bisect order (existing artifacts only)

Live-verified (inventory log; FD inside boot10/boot11 per
`BOOT10-AUDIT.md`/`BOOT11-AUDIT.md`, boot-bisect payload FD2 sha per
`BISECT-AUDIT.md:115-119`):

| Order | Artifact | FD | Size / sha256 | Known result / expected |
|---|---|---|---|---|
| 1 (test first) | `out/Mu-a71-boot-bisect.img` | FD2 (pre-memmap, 71 desc, pristine heap) | 1517568 B `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82` | Untested on device. Splits base-stack (windows-acpi/moorea/merged DSDT) vs memmap window in one flash. |
| — (done, do not reflash) | `out/Mu-a71-boot10.img` | FD10 | 1533952 B `ccc3478ce91fc487e284852c04f9644d55fd15ec1e891eeef306ece3a2abc032` | Known: passes DXE Heap, hangs DxeCore Length assert. |
| 2 (only if FD2 passes DxeCore) | `out/Mu-a71-boot11.img` | FD11 (= FD10 memmap + DWC3 pair) | 1564672 B `592331d97f6d4a1786841ba22e7d51cbd58614f8b2250d2ad0594d2db8e94c17` | Expected same GCD assert (`FD11IASL-AUDIT.md:85`, `BOOT11-AUDIT.md:62-65`). Value: isolates DWC3/FV delta vs FD10 only — low information, never a flash-fix candidate as built. |
| last / skip | `out/Mu-a71-boot9.img` | FD9 (pre heap-fix) | 1533952 B `4e8d31c83ecf82762b187b8b5994f28ac8a2de16e4f4fa0c457a0aa0d39c4143` | Known: hangs at DXE Heap line (proven fwregions rename). Masks DxeCore stage — zero bisect value for the FD10 hang. |

Reading: FD2 hangs at same DxeCore assert → fault is in FD2 base
stack or pristine base, not memmap (stage-0 pristine build remains
unavailable, `BISECT-AUDIT.md:175-182`; pristine author evidence says
pristine passes memory init, `acpi/HANG-AUDIT.md:35-40`). FD2 passes
DxeCore → fault entered FD3–FD10 window; no existing artifact covers
FD3–FD8 at the DxeCore stage (boot9 masks it), so a fresh FD5- or
FD8-stack boot.img build is the next bisect step (not done here).

## Git history (scripts)

`git log --follow` (read-only): v2/v5/v8 scripts absent from sparse
working tree, single commit `483dc51`; v9 present, `483dc51` only;
v10 present, `6e64f19` then `483dc51`; v11 present, `83ee59b`,
`378512f`, `6e64f19`, `483dc51` (`logs/phase-fdmemmap-inventory.log`).
Present v9/v10/v11 script stacks match their reports (spot-checked:
v10 header stack `fd-build-windows10.sh:2-6`, v11 `:2-12`).

## Harness

`scripts/test-fdmemmap.py` (stdlib): asserts this audit's FD shas,
heap0 tokens, DisplayReEnabler FD10-absent token, and boot.img shas
against the named reports/audits and live `out/` bytes (sha256 +
raw heap counts). `--seed` copies this audit to
`tmp/phase-fdmemmap/audit-seed.md`, flips `FD10-heap0=2`→`=1`,
verifies → FAIL rc1, production audit untouched, seed copy removed.
Logs: `logs/phase-fdmemmap-*.log`.
