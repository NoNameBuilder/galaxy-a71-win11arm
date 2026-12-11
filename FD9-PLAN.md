# FD9 plan — mu-sister-sync + fv-trim (+ xhci-input) on FD8 stack

Host-only, no device/flashing, **no full build in this lane** (FD9 real
build is a later lane, after this prep PASS). Lane DB prep: create the
v9 build script (v8 structure, merged5 DSDT source), fold in
`patches/a71pkg-mu-sister-sync.patch` and `patches/a71pkg-fv-trim.patch`,
include `patches/a71pkg-xhci-input.patch` iff present-positive at
script-write, and dry-run everything with a stdlib harness. Context:
`FD8-REPORT.md` (FD8 PASS `eb07c963…`, 8-patch stack, memmap 89,
FVMAIN 1080 B free decompressed), `acpi/MU-SISTER-AUDIT.md` (2 confirmed
PCD gaps), `acpi/FVINV-AUDIT.md` (DisplayReEnablerDxe packaging gap).

## Snapshot status

| Item | At lane start | Pre-harness / final | Note |
|---|---|---|---|
| `scripts/fd-build-windows8.sh` | sha256 `544af206…`, 9542 B | identical at every recheck incl. harness before/after | base script; **not edited** |
| `acpi/merged5/a71-merged5.dsl` | sha256 `7aca8f76…`, 143804 B | unchanged during harness (snapshot recheck before compile + after validator) | DSDT source for v9 (see merged6 row) |
| `acpi/merged6/a71-merged6.dsl` | **absent** (no dir) | empty `acpi/merged6/` dir landed mid-run (~19:56+0200); DSL file landed during harness run, sha256 `428b5937…`, 150023 B / 3420 lines at plan-write (still owner-edited, volatile — recompute) | **Snapshot rule:** no merged6 DSL file existed at v9 script-write time → no `MERGED6_DSDT` env/default in v9 (asserted by harness). Build lane decides: default merged5, or `MERGED5_DSDT=acpi/merged6/a71-merged6.dsl` for merged6 |
| `patches/a71pkg-xhci-input.patch` | sha256 `4e837785…`, 5581 B, present | unchanged during harness (snapshot + recheck before stack, after stack) | CX lane patch; verdict positive (next row) |
| `acpi/XHCI-AUDIT.md` | **absent** at first snapshot | landed mid-run (19:55:44+0200), sha256 `9d8b1cca…`; §Verdict: UiApp positive/traced, XhciDxe negative | verdict taken from audit + patch header token + CX harness `logs/phase-xhci-harness.log` PASS |
| `patches/a71pkg-mu-sister-sync.patch` | sha256 `c128c0c7…` | unchanged | 1 hunk, `a71.dsc` only |
| `patches/a71pkg-fv-trim.patch` | sha256 `7ea7ae99…` | unchanged | `DXE.inc` + `APRIORI.inc` only |
| `scripts/fd-build-windows9.sh` (new) | absent | sha256 `bf58209c…`, 13411 B, mode 755 | this lane |
| `scripts/test-fd9-stack.py` (new) | absent | sha256 `0add9585…`, 37209 B | this lane |
| `scripts/check-acpi.py` | sha256 `2c2c46a1…` | unchanged during harness run | validator; recorded sha+counts only |

Logs: `logs/phase-fd9prep-snapshot.log` (start),
`logs/phase-fd9prep-preharness.log` (before harness; note it predates
the harness merged6-check fix and the merged6 DSL landing),
`logs/phase-fd9prep-harness.log` (final PASS),
`logs/phase-fd9prep-seed.log`, `logs/phase-fd9prep-final-recheck.log`.

## v9 script: `scripts/fd-build-windows9.sh`

Clone of v8 structure (v8 sha untouched), deltas only:

1. **DSDT source**: `MERGED5_DSL="${MERGED5_DSDT:-$ROOT/acpi/merged5/a71-merged5.dsl}"`
   (env > `config/a71.env` > default). Fail-clean naming path + merge5
   hint + `fd-build-windows8.sh` fallback. Merged6 snapshot rule stated
   in script header: no `MERGED6_DSDT` because the merged6 DSL file was
   absent at script-write; env override can still point at merged6.
2. **Output**: `out/SILICIUM_UEFI-windows9.fd`. Scratch: `FD9_SCRATCH`
   default `$ROOT/tmp/phase-fd9` (guard also allows
   `tmp/phase-fd9prep[/…]`, used by the harness clean-fail probe).
3. **New patches** (all fatal; missing patch fails clean before build):
   `PATCH_MU`, `PATCH_FVTRIM`, `PATCH_XHCI` existence checks.
4. **Mu PCD grep asserts** immediately after mu-sister-sync applies
   (fail-clean): a71.dsc cites `PcdPlatformBootTimeOut|3` +
   `PcdImageLargeAddressLoad|TRUE`; no active `…BootTimeOut|0` /
   `…LargeAddressLoad|FALSE` override lines; inherited defaults present
   in copied `SiliciumPkg.dsc.inc` (`|3`) and `MdeModulePkg.dec`
   (`|TRUE`). Mu-sync removes both overrides, so a71.dsc effective
   values **are** the sister defaults 3 / TRUE (audit rows 6–7).
5. DisplayReEnabler + UiApp INF grep asserts after fv-trim / xhci-input.
   GIC Virt19/Hyp16 asserts kept verbatim from v8. Descriptor count 89
   is harness-asserted (FD8 split kept: script asserts PCD greps only).
6. Everything else identical to v8: moorea-fixed AML copy,
   BootShim/DXE/EDK2 steps.

## Stack diagram (11 patch files + moorea-fixed AML copy)

```
 1. windows-acpi         patches/a71pkg-windows-acpi.patch        (a71.dsc/.fdf, creates AcpiTables.inf)
 2. mu-sister-sync       patches/a71pkg-mu-sister-sync.patch      (a71.dsc ONLY; fatal; PCD-asserted)
 3. fv-trim              patches/a71pkg-fv-trim.patch             (DXE.inc + APRIORI.inc; fatal; INF-asserted)
 4. moorea-fixed-acpi    patches/a71pkg-moorea-fixed-acpi.patch   (AcpiTables.inf; drops CSRT/MCFG refs)
 5. memmap-msa           patches/a71pkg-memmap-msa.patch          (MemoryMapLib.c)
 6. memmap-fwregions     patches/a71pkg-memmap-fwregions.patch    (75 descriptors)
 7. memmap-reserved      patches/a71pkg-memmap-reserved.patch     (78; offset hunk)
 8. memmap-reserved2     patches/a71pkg-memmap-reserved2.patch    (89)
 9. gic-timer-fix        patches/a71pkg-gic-timer-fix.patch       (a71.dsc ONLY; fatal; grep-asserted; fuzz 1 after mu-sync)
10. memmap-modem attempt patches/a71pkg-memmap-modem.patch        (MemoryMapLib.c comment-only; NON-FATAL)
11. xhci-input           patches/a71pkg-xhci-input.patch          (DXE.inc + SiliciumPkg.dsc.inc; fatal; last Mu patch)
12. moorea-fixed AML copy APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT.aml; delete CSRT.aml/MCFG.aml
   + iasl $MERGED5_DSDT -> DSDT.aml; BootShim make; stock DXE extract; EDK2 build; cp -> windows9.fd
```

(10 patches if a future harness run finds xhci pending; this run:
11, xhci present-positive.)

**Order statements:**

- **Mu-sync right after windows-acpi.** Windows-acpi is the v8/FD2 base
  patch touching `a71.dsc` at lines 127+ (components/lib overrides);
  mu-sync touches `a71.dsc` lines 43–66 (adjacent PCD override blocks).
  Disjoint hunks — stacked rc0 proven in the harness mirror (and
  mu-sync alone was verified rc0 on pristine by its own lane). Base
  first, then extension, asserts immediately after.
- **Mu-sync -> fv-trim.** Both stack after windows-acpi (fv-trim:
  FVINV stacked rc0 proof). Files disjoint (mu = `a71.dsc`, fv-trim =
  `Include/*.inc`), so this order is for determinism only.
- **GIC after reserved2 -> modem-attempt -> xhci-input last.**
  `reserved2 -> gic -> modem` unchanged from FD8 (gic last fatal there).
  Mu-sync removes the `PcdImageLargeAddressLoad|FALSE` line that gic's
  hunk anchors on (MU-SISTER-AUDIT §6 warning): gic still applies rc0
  with **fuzz 1, offset -1** (harness log) — expected, not a failure;
  the Virt/Hyp grep asserts after it are the real gate. Xhci-input sits
  last among Mu patches at parent-lane direction; CX stackfix order
  `fv-trim -> xhci` still holds (fv-trim applied at step 3). Xhci
  anchors (BdsDxe block in DXE.inc, BootManagerMenuApp block in
  SiliciumPkg.dsc.inc) are disjoint from fv-trim's DisplayDxe block —
  rc0 with offset 4 proven by CX harness and re-proven here.

## Dry-run result: `scripts/test-fd9-stack.py` — PASS

Stdlib harness modeled on `scripts/test-fd8-stack.py` (not edited).
Run log: `logs/phase-fd9prep-harness.log`.

- `RESULT: PASS MODE=merged5-present MODE_XHCI=xhci-present-positive clean-fail=verified`, exit 0 (83 PASS / 0 FAIL).
- **Clean-fail verified**: `MERGED5_DSDT` override → nonexistent path
  under `tmp/phase-fd9prep/` → v9 script exit **1**, message names
  `MERGED5_DSDT`, missing path, merge5 hint, `fd-build-windows8.sh`
  fallback. Probe never starts a build (check precedes rsync/patch/build).
- **Xhci snapshot+recheck**: patch sha `4e837785…` at start, snapshot
  copy applied from scratch; live sha unchanged before stack and after
  stack. Audit file was absent at first snapshot, present (positive
  verdict) by pre-harness — mode fixed at harness start = present-positive.
- **Stack rc per patch (minimal mirror, pristine Mu copies):**
  windows-acpi=0, mu-sister-sync=0, fv-trim=0, moorea-fixed-acpi=0,
  memmap-msa=0, memmap-fwregions=0, memmap-reserved=0 (offset -6),
  memmap-reserved2=0, gic-timer-fix=0 (fuzz 1, offset -1, see above),
  memmap-modem=0 (offset 26; non-fatal in script), xhci-input=0
  (offset 4). No `.rej` (`.orig` backups only, as FD8).
- **PCD asserts PASS**: a71.dsc cites `PcdPlatformBootTimeOut|3` /
  `PcdImageLargeAddressLoad|TRUE`, zero active override lines for both;
  effective Boot=3 (`SiliciumPkg.dsc.inc:89`), Large=TRUE
  (`MdeModulePkg.dec:1366`); a71.dsc sets Virt=19 (line 73) / Hyp=16
  (line 74); effective chain Sec=17 (`MooreaPkg.dsc.inc:52`), Intr=18
  (`:53`), Virt=19, Hyp=16. **Descriptors == 89.**
- **fv-trim/xhci asserts PASS**: `DisplayReEnablerDxe.inf` INF in
  patched `DXE.inc` + `APRIORI.inc`; `UiApp.inf` INF in `DXE.inc` +
  DSC component in `SiliciumPkg.dsc.inc`, UiApp absent from APRIORI.
- **iasl merged5 snapshot: 0/0/95**; DSDT.aml **15498 B `99ba947d…` —
  identical to FD8** (same merged5 input).
- **Validator** (`check-acpi.py` sha `2c2c46a1…`, unchanged in run):
  exit 0, pass=66 fail=0 warn=58, RESULT PASS — recorded only.
- **Seed FAIL as required**: `--seed` flips `PcdPlatformBootTimeOut|3`
  -> `|0` in the tmp mirror a71.dsc → exit 1, exactly 1 failed assert
  (`a71.dsc cites PcdPlatformBootTimeOut|3`) — `logs/phase-fd9prep-seed.log`.
- **Regression PASS**: v8 script sha identical before/after (`544af206…`);
  v9 contains mu/fv/xhci patch names + vars, all grep-assert tokens,
  order indices windows < mu < fv < moorea and reserved2 < gic < modem
  < xhci verified in script text; no merged6 default (DSL absent inside
  harness run); `bash -n` clean on v8+v9.

## Real FD9 build command (next lane, not run here)

Recheck first (all owner lanes may still be editing): merged5 sha
(`7aca8f76…` at prep) **and merged6 DSL presence/sha** — if the build
lane wants merged6, run with `MERGED5_DSDT=acpi/merged6/a71-merged6.dsl`
(script default remains merged5 per snapshot rule; merged6 changes the
DSDT expectations below). Confirm iasl 0/0 on the chosen DSL.

```bash
bash scripts/fd-build-windows9.sh
# -> out/SILICIUM_UEFI-windows9.fd  (scratch tmp/phase-fd9/, sha+size printed)
# merged6 variant (only if build lane decides so, after iasl 0/0 recheck):
# MERGED5_DSDT=$PWD/acpi/merged6/a71-merged6.dsl bash scripts/fd-build-windows9.sh
```

Command ready conditional on that recheck (script `bash -n` clean,
11-patch dry-run PASS, merged5 iasl 0/0 at snapshot). **Not executed**
in this lane per spec (no full build).

Repack note (after FD9 build lane):

```bash
python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows9.fd
# --fd explicit: pack-bootimg.py auto-choice prefers windows8.fd
```

## Harness carry-over: `scripts/test-fd8.py` -> future `scripts/test-fd9.py`

The real-build lane needs the artifact harness (adapt `test-fd8.py`,
read-only here; sha `c1f563a6…`):

- **Part (a) tables — DSDT identical expected vs FD8 (merged5 input).**
  Same merged5 DSL → DSDT.aml 15498 B `99ba947d…`, and the other 8
  tables byte-identical to FD8 (APIC `93bafa3b…`, DBG2 `91ec9472…`,
  FACP `e5e1cad2…`, FACS `8a2f3c6d…`, GTDT `723f7568…`, IORT
  `23de5c3c…`, PPTT `b9519214…`, SSDT `b388c764…`), CSRT/MCFG absent.
  **If build lane calls merged6 instead, part (a) expectations must be
  recomputed from merged6 bytes** (size/hash will differ) — decide
  DSDT source before writing test-fd9.py asserts. Discrimination:
  running part (a) against the FD8 artifact must FAIL only the new
  FV-content asserts below (tables pass); `--seed` must still FAIL.
- **FV content — the FD9 delta (new asserts needed).** DisplayReEnablerDxe
  FFS (GUID `BB137A47-96F3-4A7B-BFA3-BDBFF9678076`) and UiApp FFS
  (GUID `462CAA21-7614-4503-836E-8AB6F4662331`) present in FD9 FV,
  absent in FD8 FV. **FV size delta UNKNOWN until build** — FD8
  FVMAIN had only 1080 B free decompressed (99%Full), but FVMAIN is
  auto-sized (`NumBlocks=0`); the binding cap is compressed FD size
  (FD8 FVMAIN_COMPACT 1597000/3145728, ~1.55 MB headroom). UiApp.efi
  size has no tree artifact (CX estimate UNKNOWN; neighbor
  BootManagerMenuApp.efi 66048 B). GenFv fails loudly if over — flag,
  do not predict fit.
- **Part (b) memmap — unchanged.** Same 4-patch tmp stack, 89
  descriptors, SPLIT-NEEDED == 0, `--seed` must FAIL. No FD9 patch
  touches `MemoryMapLib.c` beyond the existing stack.
- **Part (c) GIC/PCD — same values, shifted lines, wider chain.**
  Source tmp stack now windows-acpi -> mu-sister-sync -> … ->
  gic-timer-fix resolves Virt=19/Hyp=16/Sec=17/Intr=18 (a71.dsc lines
  73/74 after mu-sync, was 74/75) and must PASS on the FD9 tree; add
  Boot=3/Large=TRUE effective asserts (a71.dsc cites tokens, no active
  overrides; SiliciumPkg.dsc.inc:89 / MdeModulePkg.dec:1366 defaults).
  The gic-dropped `--seed` (Virt 19->27) and a BootTimeOut flip seed
  must FAIL. FD size stays 0x300000 by construction; FD hash differs
  from FD8 `eb07c963…` by FV content (DisplayReEnabler + UiApp), not
  by DSDT (merged5 path).

## PENDING / residuals

- **Xhci-input: INCLUDED** (present-positive at script-write + harness
  start). Residuals carried from CX audit: UiApp packaged but **inert**
  — no BDS launcher/FrontPage hook in tree (follow-up needed);
  **no DWC3 host DXE exists** (generic XhciDxe PCI-bound, stock pair
  absent) so UsbKbDxe still has no host controller — NEGATIVE part of
  the patch, nothing to build. FV delta unknown pre-build (above).
- **Merged6 DSDT: PENDING decision.** DSL file landed after v9
  script-write snapshot (sha `428b5937…` at plan-write, volatile).
  V9 defaults to merged5; build lane must explicitly choose merged6
  via `MERGED5_DSDT` env (and recompute part-(a) expectations) or stay
  on merged5. Touch/charger/VFE0/WiFi status inside merged6 belongs to
  its owner lane's report, not audited here.
- **FV headroom:** FD8 decompressed FVMAIN 1080 B free. DisplayReEnabler
  (small source DXE) + UiApp (APPLICATION, size unknown) growth is
  absorbed only if compressed FD stays under 0x300000 — build lane
  verifies; no trim authored here.
- **Mu-sync GIC fuzz:** gic applies with fuzz 1 after mu-sync (rc0).
  If a future patch refresh changes either hunk, re-run this harness
  before building; the Virt/Hyp grep asserts are the gate.
- Validator 58 WARNs on merged5 are SKIP-completeness warnings (FD8
  record); iasl 0/0 remains the build gate. No Windows boot proof;
  nothing flashed. BootShim.S hakios residue and panel-XML RAW gap
  (MU-SISTER/FVINV audits) unchanged by FD9.

## Files produced by this lane

- `scripts/fd-build-windows9.sh` — v9 build script (11-patch stack, windows9.fd)
- `scripts/test-fd9-stack.py` — stdlib stack dry-run harness (above)
- `FD9-PLAN.md` — this file
- `logs/phase-fd9prep-snapshot.log`, `logs/phase-fd9prep-preharness.log`,
  `logs/phase-fd9prep-harness.log` (PASS),
  `logs/phase-fd9prep-seed.log` (expected FAIL),
  `logs/phase-fd9prep-final-recheck.log`

Scratch `tmp/phase-fd9prep/` removed at end of lane (harness rebuilds
its mirror on re-run). No full build run; `out/` untouched;
`scripts/fd-build-windows8.sh` untouched (sha `544af206…` at start,
pre-harness, post-harness and lane end); Mu tree read-only (tmp copies).
