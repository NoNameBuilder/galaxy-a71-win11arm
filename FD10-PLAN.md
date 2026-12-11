# FD10 plan — adjudicated Mu stack (mu-sister-sync canonical, fv-trim-fix, no reclaim) + merged6 DSDT

Host-only, no device/flashing, **no full build in this lane** (FD10 real
build is a later lane). Lane DP prep: create v10 build script (v9
structure), adjudicate the Mu patch overlap and the DG/DE lane verdicts,
dry-run with a stdlib harness. Context: `FD9-REPORT.md` (FD9 PASS
`4a52da9a…`, 11-patch stack, FVMAIN 64 B free decompressed / compact
1533952 B free, no overflow), `acpi/MUPERFECT-AUDIT.md` (DI),
`acpi/DISPDXE-AUDIT.md` (DG), `acpi/FVSIZE-AUDIT.md` +
`patches/a71pkg-fv-reclaim.patch` (DE, landed mid-lane).

## Adjudication decisions

| Question | Evidence | Decision |
|---|---|---|
| `a71pkg-perfect-mu.patch` vs `a71pkg-mu-sister-sync.patch` (DI: 1 hunk overlaps) | Harness hunk-body parse: removed-line sets **identical (14 lines)**, non-comment added lines **both empty**; added comments differ only in prose. Same single `a71.dsc` hunk removing `PcdPlatformBootTimeOut\|0` + `PcdImageLargeAddressLoad\|FALSE`. Perfect-mu is therefore **not strictly superset** functionally, despite its header "supersedes" claim. | **Canonical = `a71pkg-mu-sister-sync.patch`** (FD9-proven rc0 in FD9 build + harness). Rule: a rival patch replaces the proven one only if its functional diff is a strict superset; comment-only differences keep the proven patch. Perfect-mu EXCLUDED, never stacked. |
| DG: DisplayReEnablerDxe (`acpi/DISPDXE-AUDIT.md`) | Verdict **INERT-BLOAT — drop the fv-trim hunk**. Panel-neutral protocol toggle, no Samsung pkg uses it, not NEEDED, not evidenced HARMFUL. DG delivered `patches/a71pkg-fv-trim-fix.patch` (comment-only documented omission, zero INF lines). | **Drop original `a71pkg-fv-trim.patch`; apply `a71pkg-fv-trim-fix.patch`** in its slot. DisplayReEnabler INF absent from DXE.inc/APRIORI.inc (inverted assert). MODE_DG=`dg-inert-drop-fvtrim-fix`. |
| DE: FV reclaim (`acpi/FVSIZE-AUDIT.md`, `patches/a71pkg-fv-reclaim.patch`) | Verdict **NEGATIVE**: FVMAIN `NumBlocks=0` auto-sizes (1080 B/64 B "free" is block slack, not a cap); binding compact cap had 1533952 B free in FD9 even after DisplayReEnabler+UiApp+DSDT growth. Patch file is a **zero-hunk placeholder, "do not apply"**. FD9 did not overflow. | **No reclaim patch in FD10 stack.** MODE_DE=`de-negative-excluded`. Revisit trigger per DE: recompute compact headroom if it approaches zero. |
| Merged7 DSDT | Absent at lane start + v10 script-write; file landed mid-lane (owner-edited). Probe: sha `315e300a…`, iasl 0/0/97, AML 16173 B `a27d8bb2…` (`logs/phase-fd10prep-merged7-iasl.log`). | V10 defaults to **merged6** (`MERGED6_DSDT`); `MERGED7_DSDT` override honored when set. Build lane decides source after rechecking merged7 sha + iasl (volatile). MODE_MERGED7=`merged7-present` at harness time. |

## Snapshots (start → harness → final recheck)

Lane-start snapshot: `logs/phase-fd10prep-snapshot.log` (18:06Z).
Several owner lanes landed mid-run; modes below are harness-start
snapshots with rechecks, per fd9 pattern.

| Item | Lane start | Harness / final | Note |
|---|---|---|---|
| `FD9-REPORT.md` | absent at first look | landed mid-lane, sha `146f5ea1…`, 12387 B | FD9 PASS, no FV overflow (64 B free decompressed auto-sized, compact 1533952 B free) |
| `scripts/fd-build-windows9.sh` | sha `bf58209c…`, 13411 B | identical before/after harness (harness-asserted; snapshot constant) | base script; **not edited** |
| `acpi/merged6/a71-merged6.dsl` | sha `428b5937…`, 150023 B | unchanged (harness snapshot sha match) | FD10 default DSDT |
| `acpi/merged7/a71-merged7.dsl` | absent | present at harness (transient sha `3df0269a…`), probe sha `315e300a…`, 155793 B | volatile/owner-edited; recheck before `MERGED7_DSDT` build |
| `patches/a71pkg-perfect-mu.patch` | sha `957cda3a…` | unchanged | excluded (see adjudication) |
| `patches/a71pkg-mu-sister-sync.patch` | sha `c128c0c7…` | unchanged | canonical |
| `patches/a71pkg-fv-trim.patch` | sha `7ea7ae99…` | unchanged | excluded per DG |
| `patches/a71pkg-fv-trim-fix.patch` | sha `700a42e7…` | unchanged | applied (comment-only) |
| `patches/a71pkg-fv-reclaim.patch` + `acpi/FVSIZE-AUDIT.md` | both absent | landed mid-lane: patch sha `79e51c6b…` (NEGATIVE zero-hunk), audit sha `32477bd2…` | excluded per DE |
| `patches/a71pkg-xhci-input.patch` | sha `4e837785…` | unchanged | UiApp keep, last Mu patch |
| `scripts/fd-build-windows10.sh` (new) | absent | sha `06207af4…` | this lane (+ heap step, see below) |
| `scripts/test-fd10-stack.py` (new) | absent | sha `2c1ee5d9…` | this lane |
| `patches/memmap-heap-fix.patch` | absent | landed mid-lane (HANG lane), sha `aefa63a1…` | integrated into v10 stack mid-lane by parent (see stack note) |

Worktree churn disclosure: mid-lane, parallel parent work put the repo
on a sparse-checkout pattern and deleted several tracked context files
from the worktree (fd9 script, merged6 DSL, patches, moorea-fixed AMLs,
check-acpi). Those files were materialized back **byte-identical from
git HEAD** (every sha above verified equal to the lane-start/FD9
snapshot shas; no content edited) solely so the harness could run.
The real FD10 build lane must confirm the same files are present in
its worktree before building (sparse-checkout add if needed) — see
build command prerequisites. `scripts/fd-build-windows9.sh` content
was not edited (sha `bf58209c…` throughout).

Logs: `logs/phase-fd10prep-snapshot.log`,
`logs/phase-fd10prep-harness.log` (PASS),
`logs/phase-fd10prep-seed.log` (expected FAIL),
`logs/phase-fd10prep-merged7-iasl.log`,
`logs/phase-fd10prep-final-recheck.log`.

## v10 script: `scripts/fd-build-windows10.sh`

Clone of v9 structure (v9 sha untouched), deltas only:

1. **DSDT source**: `MERGED6_DSL="${MERGED7_DSDT:-${MERGED6_DSDT:-$ROOT/acpi/merged6/a71-merged6.dsl}}"`
   (env > `config/a71.env` > default; `MERGED7_DSDT` wins over
   `MERGED6_DSDT` when set). Fail-clean naming `MERGED6_DSDT`, missing
   path, merge6 hint, `fd-build-windows9.sh` fallback.
2. **Output**: `out/SILICIUM_UEFI-windows10.fd`. Scratch: `FD10_SCRATCH`
   default `$ROOT/tmp/phase-fd10` (guard also allows
   `tmp/phase-fd10prep[/…]`, used by the harness clean-fail probe).
3. **Canonical Mu patch**: `PATCH_MU` = `a71pkg-mu-sister-sync.patch`
   only; perfect-mu absent (no assignment/apply). PCD grep asserts
   identical to v9 (Boot|3 / Large|TRUE cited, no active |0/|FALSE
   overrides, inherited defaults in SiliciumPkg.dsc.inc / MdeModulePkg.dec).
4. **DG slot**: `PATCH_FVTRIMFIX` = `a71pkg-fv-trim-fix.patch` applied
   fatal at stack step 3; asserts omission comment present in both inc
   files **and** DisplayReEnabler INF absent in both (fail-clean).
   Original fv-trim patch file never applied.
5. **No DE slot**: no reclaim patch variable/apply (DE negative).
6. Everything else identical to v9: GIC Virt19/Hyp16 asserts,
   moorea-fixed AML copy, xhci-input last, BootShim/DXE/EDK2 steps.

## Stack diagram (12 patch files + moorea-fixed AML copy)

Heap-fix note: `patches/memmap-heap-fix.patch` (HANG lane: fwregions
renamed the only Conv heap segment "DXE Heap Upper"; SEC locates heap
by exact name "DXE Heap" and hung) landed mid-lane after the first
harness PASS, and the parent session integrated it into the v10 script
(step 9b, fatal, with exact-descriptor grep assert). It is kept here:
harness/stack/plan updated and re-run PASS (below). This is a parent
stack addition beyond the original DP spec list — flagged in the lane
brief for adjudication visibility.

```
 1. windows-acpi         patches/a71pkg-windows-acpi.patch        (a71.dsc/.fdf, creates AcpiTables.inf)
 2. mu-sister-sync       patches/a71pkg-mu-sister-sync.patch      (a71.dsc ONLY; fatal; PCD-asserted) [canonical; perfect-mu excluded]
 3. fv-trim-fix          patches/a71pkg-fv-trim-fix.patch         (DXE.inc + APRIORI.inc comments only; fatal; DisplayReEnabler-absent asserted)
    -- fv-reclaim        patches/a71pkg-fv-reclaim.patch          EXCLUDED (DE NEGATIVE zero-hunk placeholder)
    -- fv-trim (orig)    patches/a71pkg-fv-trim.patch             EXCLUDED (DG INERT-BLOAT drop)
 4. moorea-fixed-acpi    patches/a71pkg-moorea-fixed-acpi.patch   (AcpiTables.inf; drops CSRT/MCFG refs)
 5. memmap-msa           patches/a71pkg-memmap-msa.patch          (MemoryMapLib.c)
 6. memmap-fwregions     patches/a71pkg-memmap-fwregions.patch    (75 descriptors)
 7. memmap-reserved      patches/a71pkg-memmap-reserved.patch     (78; offset hunk)
 8. memmap-reserved2     patches/a71pkg-memmap-reserved2.patch    (89)
 9. gic-timer-fix        patches/a71pkg-gic-timer-fix.patch       (a71.dsc ONLY; fatal; grep-asserted; fuzz 1 after mu-sync)
10. memmap-modem attempt patches/a71pkg-memmap-modem.patch        (MemoryMapLib.c comment-only; NON-FATAL)
11. memmap-heap-fix      patches/memmap-heap-fix.patch            (MemoryMapLib.c; fatal; exact "DXE Heap" descriptor asserted; HANG lane, integrated mid-lane)
12. xhci-input           patches/a71pkg-xhci-input.patch          (DXE.inc + SiliciumPkg.dsc.inc; fatal; last Mu patch)
13. moorea-fixed AML copy APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT.aml; delete CSRT.aml/MCFG.aml
   + iasl $MERGED6_DSL -> DSDT.aml; BootShim make; stock DXE extract; EDK2 build; cp -> windows10.fd
```

Order notes: mu-sister right after windows-acpi (disjoint a71.dsc
hunks, asserts immediately). fv-trim-fix next (disjoint Include files).
GIC after reserved2: anchors on the `PcdImageLargeAddressLoad|FALSE`
line mu-sync removes — applies rc0 with fuzz 1, offset −1 (expected;
Virt/Hyp grep asserts are the gate). Xhci last: fv-trim-fix → xhci
order holds, anchors disjoint; xhci hunk offset +2 in mirror (fv-trim-fix
adds 2 comment lines to DXE.inc vs fv-trim's 4 in FD9).

## Dry-run result: `scripts/test-fd10-stack.py` — PASS

Stdlib harness modeled on `scripts/test-fd9-stack.py` (not edited).
Run log: `logs/phase-fd10prep-harness.log`.

- `RESULT: PASS MODE_MERGED6=merged6-present MODE_MERGED7=merged7-present MODE_DG=dg-inert-drop-fvtrim-fix MODE_DE=de-negative-excluded MODE_MU=mu-sister-sync-canonical MODE_XHCI=xhci-present-positive clean-fail=verified`, exit 0 (87 PASS / 0 FAIL; final run incl. heap-fix step).
- **Clean-fail verified**: `MERGED6_DSDT` → nonexistent path under
  `tmp/phase-fd10prep/` (`MERGED7_DSDT` cleared) → v10 script exit **1**,
  message names `MERGED6_DSDT`, missing path, merge6 hint,
  `fd-build-windows9.sh` fallback. Probe never starts a build.
- **Stack rc per patch (minimal mirror, pristine Mu copies):**
  windows-acpi=0, mu-sister-sync=0, fv-trim-fix=0, moorea-fixed-acpi=0,
  memmap-msa=0, memmap-fwregions=0, memmap-reserved=0 (offset −6),
  memmap-reserved2=0, gic-timer-fix=0 (fuzz 1, offset −1),
  memmap-modem=0 (offset 26; non-fatal in script),
  memmap-heap-fix=0 (offset +6), xhci-input=0
  (offset +2). No `.rej`. Heap asserts PASS: exact
  `{"DXE Heap", 0x9A917000` descriptor present, `{"DXE Heap Upper"`
  descriptor absent, descriptors still == 89.
- **PCD asserts PASS**: Boot=3 / Large=TRUE effective (no active
  overrides), Virt=19/Hyp=16 in a71.dsc, effective chain
  Sec=17/Intr=18/Virt=19/Hyp=16. **Descriptors == 89.**
- **DG inverted asserts PASS**: DisplayReEnabler INF absent in patched
  DXE.inc + APRIORI.inc; omission comments present; UiApp INF/DSC
  present (xhci), UiApp absent from APRIORI.
- **iasl merged6 snapshot: 0/0/95**; DSDT.aml **15792 B
  `dab10e0d…` — identical to FD9** (same merged6 input).
  Validator (`check-acpi.py` sha `2c2c46a1…`): counts recorded only
  (final run pass=71 fail=2 warn=46; counts varied slightly between
  runs — iasl 0/0 remains the gate, fd9 pattern).
- **Seed FAIL as required**: `--seed` swaps
  `a71pkg-mu-sister-sync.patch` → `a71pkg-perfect-mu.patch` in a tmp
  copy of the v10 script → exit 1, exactly 3 seeded asserts fail
  (canonical-name presence, PATCH_MU assignment, excluded-other
  assignment) — `logs/phase-fd10prep-seed.log`.
- **Regression PASS**: v9 script sha `bf58209c…` identical
  before/after; v10 contains canonical assignment, excludes perfect-mu
  apply/assignment, fv-trim original, and fv-reclaim per MODE; order
  indices windows < mu < fv-trim-fix < moorea and reserved2 < gic <
  modem < xhci verified in script text; `bash -n` clean on v9+v10.

## Real FD10 build command (next lane, not run here)

Prerequisites recheck first (owner lanes + worktree churn above):
all stack patch files present (`patches/a71pkg-*.patch` list in stack
diagram), `acpi/moorea-fixed/*.aml` present, `acpi/merged6/a71-merged6.dsl`
sha `428b5937…` (or sparse-checkout'd back / restored from HEAD), and
if using merged7: its sha + iasl 0/0 re-verified (probe sha
`315e300a…`, iasl 0/0/97, AML 16173 B `a27d8bb2…` — volatile).

```bash
bash scripts/fd-build-windows10.sh
# -> out/SILICIUM_UEFI-windows10.fd  (scratch tmp/phase-fd10/, sha+size printed)
# merged7 variant (only if build lane decides so, after sha+iasl recheck):
# MERGED7_DSDT=$PWD/acpi/merged7/a71-merged7.dsl bash scripts/fd-build-windows10.sh
```

Command ready conditional on that recheck (script `bash -n` clean,
12-patch dry-run PASS, merged6 iasl 0/0 at snapshot; merged7 iasl
0/0 at probe). **Not executed** in this lane per spec (no full build).

Repack note (after FD10 build lane):

```bash
python3 scripts/pack-bootimg.py --fd out/SILICIUM_UEFI-windows10.fd
# --fd explicit: pack-bootimg.py auto-choice prefers windows8.fd
```

## Harness carry-over: `scripts/test-fd9.py` -> future `scripts/test-fd10.py`

Adapt the FD9 artifact harness (read-only here):

- **Part (a) tables.** Decide DSDT source first. Merged6 path: same
  DSDT.aml 15792 B `dab10e0d…` as FD9, other 8 tables byte-identical
  to FD9 inputs (APIC `93bafa3b…`, DBG2 `91ec9472…`, FACP `e5e1cad2…`,
  FACS `8a2f3c6d…`, GTDT `723f7568…`, IORT `23de5c3c…`, PPTT
  `b9519214…`, SSDT `b388c764…`), CSRT/MCFG absent. Merged7 path:
  recompute DSDT size/sha from merged7 iasl (probe was 16173 B
  `a27d8bb2…` at sha `315e300a…` — recompute at build time).
  Discrimination: running part (a) against the FD9 artifact should
  FAIL only the DisplayReEnabler-absence assert below (merged6) —
  if merged7 chosen, DSDT asserts also fail on FD9 by design.
- **FV content — the FD10 delta (inverted vs FD9).** DisplayReEnablerDxe
  FFS (GUID `BB137A47-96F3-4A7B-BFA3-BDBFF9678076`) **absent** in FD10
  (present in FD9); UiApp FFS (`462CAA21-7614-4503-836E-8AB6F4662331`)
  present in both. FV size expectation (merged6 path, estimate only —
  recompute from bytes in harness): removing the 72288 B DisplayReEnabler
  FFS from FD9 used 9162688 B gives ≈9090400 B used, auto-sized total
  ≈9093120 B, ≈2720 B free decompressed; compact free grows by the
  compressed size of that FFS (FD9 compact free 1533952 B, DE worst-case
  headroom ≈1.47 MB). Do not hardcode — assert absence + recompute.
- **Part (b) memmap — plus heap-fix.** Source tmp stack now includes
  `memmap-heap-fix.patch` after modem-attempt: 89 descriptors,
  exact `DXE Heap` Conv descriptor present / `DXE Heap Upper`
  descriptor absent, SPLIT-NEEDED == 0, `--seed` must FAIL.
- **Part (c) GIC/PCD — same values.** Boot=3/Large=TRUE effective,
  Virt=19/Hyp=16/Sec=17/Intr=18; gic-dropped and BootTimeOut-flip
  seeds must FAIL. FD size stays 0x300000; FD hash differs from FD9
  `4a52da9a…` by FV content (DisplayReEnabler removed), not by DSDT
  on the merged6 path.

## FD11 residuals

- **Merged7 decision pending.** Default remains merged6; merged7 file
  is owner-edited/volatile (gpu-imm and other post-merged6 transplants
  belong to their owner lanes). Build lane choosing merged7 owns
  recomputing DSDT expectations + validator counts.
- **DE reclaim: closed negative, revisit trigger only.** If
  FVMAIN_COMPACT free ever falls below worst-case (uncompressed) size
  of pending additions, remove UFP trio + MassStorage.bmp a71-locally
  first (1120186 B decompressed per DE), keeping SetupBrowser while
  UiApp is packaged. No patch authored here.
- **DisplayReEnabler: reopen only on device evidence** (panel left
  off after XBL handoff despite GOP pins, fixed by the toggle); then
  re-add at surya placement exactly (DG §6).
- **UiApp packaged but inert** — no BDS launcher/FrontPage hook; no
  DWC3 host DXE (generic XhciDxe PCI-bound, stock pair absent), so
  UsbKbDxe still has no host controller.
- **Worktree materialization:** sparse-checkout/deletions churn means
  the build lane must verify stack patches + merged6/merged7 +
  moorea-fixed AMLs are present (HEAD blobs verified identical to
  snapshot shas in this lane) before building; the v10 script fails
  clean naming any missing input.
- Validator counts on merged6 vary slightly between runs and show
  FAIL-level counts in this lane's runs (71/2/46 final); recorded
  only — iasl 0/0 is the build gate. No Windows boot proof; nothing
  flashed. Mu-sync GIC fuzz 1 remains expected; if either hunk
  changes, re-run `scripts/test-fd10-stack.py` before building.

## Files produced by this lane

- `scripts/fd-build-windows10.sh` — v10 build script (12-patch adjudicated stack incl. heap-fix, windows10.fd)
- `scripts/test-fd10-stack.py` — stdlib stack dry-run harness (above)
- `FD10-PLAN.md` — this file
- `logs/phase-fd10prep-snapshot.log`, `logs/phase-fd10prep-harness.log`
  (PASS), `logs/phase-fd10prep-seed.log` (expected FAIL),
  `logs/phase-fd10prep-merged7-iasl.log`,
  `logs/phase-fd10prep-final-recheck.log`

Scratch `tmp/phase-fd10prep/` removed at end of lane (harness rebuilds
its mirror on re-run). No full build run; `out/` untouched;
`scripts/fd-build-windows9.sh` untouched (sha `bf58209c…` at start,
pre-harness, post-harness and lane end); Mu tree read-only (tmp copies).
Context files deleted/sparse-hidden mid-lane by parallel work were
materialized byte-identical from git HEAD for the harness (disclosed
above; shas verified, contents not edited).
