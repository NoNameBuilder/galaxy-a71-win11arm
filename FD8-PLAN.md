# FD8 plan — merged5 DSDT + FD7 stack unchanged

Host-only, no device/flashing, **no full build in this lane** (FD8 real
build is a later lane, after merge5 settles). Lane CN prep: create the
v8 build script (v7 structure, merged5 DSDT source), and dry-run the
patch stack + merged5 DSDT with a stdlib harness. Context:
`FD7-REPORT.md` (FD7 PASS `90806758…`, v7 script stack 8 patches incl.
GIC folded in, memmap 89 descriptors).

## Snapshot status

| Item | At lane start | Pre-harness / final | Note |
|---|---|---|---|
| `scripts/fd-build-windows7.sh` | sha256 `5c3bda84ff684eba7eb5e828890467966679fdca28420794b81fc4b0773e4076`, 9539 B | identical at every recheck incl. harness before/after | CF base verified; **not edited by this lane** |
| `acpi/merged5/a71-merged5.dsl` | **absent** (no `acpi/merged5/` dir at first probe) | see drift timeline below; final harness snapshot sha256 `7aca8f76d80cb08890f60eb1edaf2b4041c58982dfbd397250dcbd180ca1044a`, 143804 B, 3308 lines, unchanged during harness run | CM lane delivered + repeatedly edited merged5 mid-run; snapshot+recheck semantics applied |
| `scripts/fd-build-windows8.sh` (new) | absent | sha256 `544af2062cb8fc6b92ba59cb757a32d3c286fec917d1061eff14ffca39b66871`, 9542 B, mode 755 | this lane |
| `scripts/test-fd8-stack.py` (new) | absent | sha256 `0b621b2a6e5d9d120e10df2cf206d78c140fb150dec4550a15c5efd3b1d4a1d0`, 29438 B | this lane |
| `scripts/test-fd7-stack.py` | sha256 `48d2fccf…` | unchanged | read-only pattern source, not edited |
| `scripts/check-acpi.py` | sha256 `16b853c6…` at snapshot | sha256 `2c2c46a1d91b2be92579c2ed01622a584c403e36bde45bfe8e379f4f08ac2f6f` at harness runs 2-3, unchanged during each run | CI-edited mid-lane; harness records sha+counts only, no dependence on verdict |
| `acpi/merged4/a71-merged4.dsl` | sha256 `e044df83…`, 124475 B | unchanged | read-only base |

Merged5 drift timeline (CM lane active throughout this lane; detail in
`logs/phase-fd8prep-snapshot.log`, `logs/phase-fd8prep-preharness*.log`,
`logs/phase-fd8prep-harness-stale1.log`, `logs/phase-fd8prep-harness-run2.log`):

- first probe: absent (no dir) → snapshot log: `0b0ea580…`, 143042 B
- harness run 1 snapshot: `9a01ccba…`, 143133 B — iasl FAIL on that
  transient snapshot (4 line-count errors, premature-EOF parse abort;
  stale log preserved, superseded)
- manual probe: `29ef8de5…`, 143264 B — iasl 1 Error (`6062` at line
  2935, Package length), 98 remarks
- poll: `2b2370f5…` 143085 B → `8a797525…`, 142908 B — iasl 0/0/95,
  DSDT.aml 15498 B `99ba947d…` (harness run 2 PASS on this snapshot)
- post-run2 edit: `7aca8f76…`, 143804 B (+896 B, AML-identical: same
  15498 B `99ba947d…`) — stable ≥45 s, then **harness run 3 (final):
  PASS, sha unchanged before compile and after validator**
  (`logs/phase-fd8prep-harness.log`)

The harness snapshots DSL bytes at start and compiles/checks the
snapshot, so a concurrent merge5-lane edit cannot race iasl/validator;
MODE is fixed at harness start (`MODE=merged5-present` in runs 2-3).
Build lane must still recheck the merged5 sha256 immediately before
building (see Build command).

## v8 script: `scripts/fd-build-windows8.sh`

Clone of the v7 script structure (`scripts/fd-build-windows7.sh`,
sha `5c3bda84…`, untouched), deltas only:

1. **DSDT source**: `MERGED5_DSL="${MERGED5_DSDT:-$ROOT/acpi/merged5/a71-merged5.dsl}"`
   (env > `config/a71.env` > default, same convention as v5/v6/v7).
   Fail-clean if missing, naming the path + merge5 hint + FD7 fallback:
   `MERGED5_DSDT missing: $MERGED5_DSL (FD8 DSDT source not delivered
   yet: wait for merge5 lane to land acpi/merged5/a71-merged5.dsl, or
   set MERGED5_DSDT to the merged5 DSL path; to rebuild FD7 unchanged
   use scripts/fd-build-windows7.sh)`.
2. **Output**: `out/SILICIUM_UEFI-windows8.fd`. Scratch: `FD8_SCRATCH`
   default `$ROOT/tmp/phase-fd8` (guard also allows
   `tmp/phase-fd8prep[/…]`, which the harness clean-fail probe uses).
3. Everything else identical to v7: stack, moorea-fixed AML copy,
   BootShim/DXE/EDK2 steps, PCD grep asserts.

## Stack diagram (9 steps: 8 patch files + moorea-fixed AML copy)

Identical to FD7, in `fd-build-windows8.sh` order (each fatal unless
noted):

```
1. windows-acpi        patches/a71pkg-windows-acpi.patch        (a71.dsc/.fdf, creates AcpiTables.inf)
2. moorea-fixed-acpi   patches/a71pkg-moorea-fixed-acpi.patch   (AcpiTables.inf; drops CSRT/MCFG refs)
3. memmap-msa          patches/a71pkg-memmap-msa.patch          (MemoryMapLib.c)
4. memmap-fwregions    patches/a71pkg-memmap-fwregions.patch    (75 descriptors)
5. memmap-reserved     patches/a71pkg-memmap-reserved.patch     (78)
6. memmap-reserved2    patches/a71pkg-memmap-reserved2.patch    (89)
7. gic-timer-fix       patches/a71pkg-gic-timer-fix.patch       (a71.dsc ONLY; fatal; grep-asserted)
8. memmap-modem attempt patches/a71pkg-memmap-modem.patch       (MemoryMapLib.c comment-only; NON-FATAL)
9. moorea-fixed AML copy APIC/DBG2/FACP/FACS/GTDT/IORT/PPTT.aml; delete CSRT.aml/MCFG.aml
   + iasl $MERGED5_DSL -> DSDT.aml; BootShim make; stock DXE extract; EDK2 build; cp -> windows8.fd
```

**Order statement (modem position):** same as FD7 — gic inserted
immediately after reserved2 and before the modem attempt, so order is
**reserved2 -> gic -> modem-attempt**: gic is the **last fatal patch**,
modem non-fatal attempt follows (files disjoint; BQ/FD6/FD7 all-rc0).
Immediately after the gic apply, the script grep-asserts in the copied
tree, fail-clean on mismatch (kept verbatim from v7):

```bash
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerVirtIntrNum|19" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerVirtIntrNum|19 missing in a71.dsc"
grep -q "gArmTokenSpaceGuid.PcdArmArchTimerHypIntrNum|16" "$UEFI/Platforms/Samsung/a71Pkg/a71.dsc" || fail "gic-timer-fix: PcdArmArchTimerHypIntrNum|16 missing in a71.dsc"
```

## Dry-run result: `scripts/test-fd8-stack.py` — PASS (run 3, final)

Stdlib harness, modeled on `scripts/test-fd7-stack.py` (that file not
edited). Run log: `logs/phase-fd8prep-harness.log` (run 3; runs 1-2 on
superseded merged5 snapshots preserved as
`logs/phase-fd8prep-harness-stale1.log` / `logs/phase-fd8prep-harness-run2.log`).

- `RESULT: PASS MODE=merged5-present clean-fail=verified`, exit 0.
- **Clean-fail verified**: `MERGED5_DSDT` override → nonexistent path
  under `tmp/phase-fd8prep/` → v8 script exit **1**, message names
  `MERGED5_DSDT`, the missing path, the merge5 lane hint, and the
  `fd-build-windows7.sh` fallback. (Probe never starts a build: the
  MERGED5 check precedes rsync/iasl/build in the script.)
- **Stack rc per patch (minimal mirror, pristine copies from the Mu
  source tree, touched files derived from patch `+++` headers):**
  windows-acpi=0, moorea-fixed-acpi=0, memmap-msa=0,
  memmap-fwregions=0, memmap-reserved=0 (1 offset hunk), reserved2=0,
  **gic-timer-fix=0**, memmap-modem=0 (offset hunk; non-fatal in the
  build script, rc0 expected in mirror per BQ/FD6/FD7). No `.rej`.
- **PCD asserts PASS**: mirrored `a71.dsc` sets
  `PcdArmArchTimerVirtIntrNum|19` (line 74) and
  `PcdArmArchTimerHypIntrNum|16` (line 75); effective chain
  (ArmPkg.dec ← MooreaPkg.dsc.inc ← a71.dsc) Sec=17 (MooreaPkg.dsc.inc:52),
  Intr=18 (:53), Virt=19, Hyp=16. **Descriptor count == 89** parsed
  from mirrored `MemoryMapLib.c`.
- **iasl on merged5 snapshot (run 3): 0 errors / 0 warnings / 95 remarks**;
  DSDT.aml 15498 B, sha256 `99ba947dcae27e08d530cfeadd4c98036ffb0cfb5fa9c932f02b66869e2e9e37`
  (vs FD7 merged4 DSDT 14196 B `f397eb84…`; **+1302 B**). Run 2
  (142908 B DSL snapshot) yielded the identical AML hash.
- **Validator** (`scripts/check-acpi.py` sha `2c2c46a1…` at run time,
  CI-edited mid-lane, unchanged during the run) subprocess on the
  snapshot: SUMMARY parsed, **exit 0, pass=66 fail=0 warn=58,
  RESULT PASS** — recorded only (sha+counts; parsed SUMMARY required,
  exit recorded, fd7 pattern). The build lane must recheck the
  validator summary on the then-current merged5 bytes + checker sha
  before building; a validator FAIL there does not block the EDK2
  build (iasl 0/0 is the build gate) but must be tracked as a
  merge5-content residual.
- **Regression PASS**: v7 script sha256 identical before/after
  (`5c3bda84…`); v8 contains MERGED5+gic lines, order
  reserved2 < gic < modem verified in script text, `bash -n` clean on
  both v7 and v8.
- Missing-input mode: when merged5 is absent at the default path the
  harness prints `MODE=merged5-absent`, skips iasl/validator, and runs
  both explicit-missing and default-env clean-fail probes (not
  exercised in runs 2-3: merged5 present throughout).

## Real FD8 build command (next lane, not run here)

From the project root, after rechecking the merged5 sha256 (CM lane
may still be editing — harness snapshot `7aca8f76…` / AML `99ba947d…`
above are the prep-time values, recompute, do not hardcode) and
confirming iasl 0/0 on the then-current bytes:

```bash
bash scripts/fd-build-windows8.sh
# -> out/SILICIUM_UEFI-windows8.fd  (scratch tmp/phase-fd8/, iasl on
#    $MERGED5_DSDT default acpi/merged5/a71-merged5.dsl, sha+size printed)
```

Command ready conditional on that recheck (script `bash -n` clean,
stack dry-run PASS, merged5 iasl 0/0 at snapshot). It was **not
executed** in this lane per spec (no full build).

## Harness carry-over: `scripts/test-fd7.py` → future `scripts/test-fd8.py`

The real-build lane needs the artifact harness (adapt `test-fd7.py`,
read-only here; this lane's `test-fd8-stack.py` is the prep dry-run,
not a substitute):

- **Part (a) tables — DSDT size/hash change only.** Compiled-on-demand
  DSDT source swaps merged4 → `acpi/merged5/a71-merged5.dsl`. At this
  snapshot that yields 15498 B `99ba947d…` vs FD7 14196 B `f397eb84…`
  (+1302 B); the real-build lane must recompute from the then-current
  merged5 bytes, not hardcode the snapshot. The other **8 tables are
  expected byte-identical to FD7** (APIC `93bafa3b…`, DBG2 `91ec9472…`,
  FACP `e5e1cad2…`, FACS `8a2f3c6d…`, GTDT `723f7568…`, IORT
  `23de5c3c…`, PPTT `b9519214…`, SSDT `b388c764…`; full shas in
  FD7-REPORT §Tables), CSRT/MCFG absent. Discrimination seed: running
  part (a) against the **FD7 artifact must FAIL exactly the 2 DSDT
  asserts** (size + sha256) and nothing else — same shape as
  FD7-vs-FD6.
- **Part (b) memmap — unchanged.** Same 4-patch tmp stack (msa →
  fwregions → reserved → reserved2, + `a71pkg-fd8-stackfix` if present
  — none produced here) on pristine `MemoryMapLib.c`: 89 descriptors,
  heap partition, 6 reserved2 carves, modem in-stock, DT classification
  SPLIT-NEEDED == 0 ({21 RESERV-OK, 9 NO-CONV-SAFE, 0 SPLIT-NEEDED,
  1 OUTSIDE-DRAM}); `--memmap-c` on the built tree; `--seed` (CDSP SEC
  +0x1000) must FAIL. No FD8 delta touches memmap.
- **Part (c) GIC — same asserts, different discrimination.** Source-based
  tmp stack (windows-acpi → moorea-fixed-acpi → gic) resolving
  Virt=19/Hyp=16/Sec=17/Intr=18 is unchanged and must PASS on the FD8
  tree (built `a71.dsc` lines 74–75, as FD7's was). FD7 already
  carried GIC in the project script, so FD8-vs-FD7 artifact
  discrimination is **DSDT-only, not GIC**; the gic-dropped `--seed`
  (Virt 19→27) is what must still FAIL part (c). FD size stays
  0x300000; FD hash will differ from FD7 `90806758…` by the DSDT delta
  alone (GIC PCDs were already in FD7's project script).

## FD9 residuals

- **Touch (CG lane, pending post-merged5)**: merged5 header states
  `patches/touch-complete.patch` was ABSENT at merged5 build → no
  touch transplant in merged5/FD8. The patch file itself landed at
  this lane's very end (sha256 `1495ed09…`, 1251 B, final recheck
  log), i.e. post-merged5. Folding touch in = merged6 recipe re-run /
  FD9 candidate, not an FD8 defect.
- **Charger (CH lane, post-merged5 device block)**: merged5 header
  states `patches/charger-complete.patch` present at merged5 build but
  transplanted **comment-only** (no device block in patch), so FD8
  still has no BAT1/charger device. The patch file itself landed
  mid-lane (sha256 `d37800bc…`, recorded in final recheck log). A real
  charger device block = FD9/merged6 item if CH delivers it.
- **UKE Windows-side**: `patches/uke-ufs-sm7150-port.patch` exists in
  the tree but is a Windows driver port item, not an FD DSDT/PCD/stack
  input; not in the FD8 build stack. Windows-side lane owns it
  (carried from FD6/FD7-REPORT §NOT included).
- **Final image**: final bootable-image assembly/packaging and any
  on-device Windows boot proof remain later-lane items. All FD lanes
  to date are host-only byte-level verification (build + harness);
  nothing flashed or booted, and FD8 prep is no exception.
- **Merged5 contents**: this lane audited only iasl 0/0 + validator
  summary + AML hash on snapshot bytes, plus the merged5 header's own
  fragment list (extra-camp/vfe/dbus, touch pending, charger
  comment-only). Item-by-item DSL audit belongs to MERGE5-REPORT /
  merge5 owner. Standing caveats from FD6/MERGE3/FD7 (`_TMP` stubs,
  PEP stub bodies, no BAT1/charger device, UCS0 pin104 stub, BTNS
  `_DSD` semantics, PEP0 IRQ 613 dropped, SVMJ `_HRV` contradiction,
  reserved2 allocator-only) are unchanged unless MERGE5-REPORT says
  otherwise.

## Files produced by this lane

- `scripts/fd-build-windows8.sh` — v8 build script (merged5 DSDT, windows8.fd output)
- `scripts/test-fd8-stack.py` — stdlib stack dry-run harness (above)
- `FD8-PLAN.md` — this file
- `logs/phase-fd8prep-snapshot.log`, `logs/phase-fd8prep-preharness.log`,
  `logs/phase-fd8prep-preharness2.log`,
  `logs/phase-fd8prep-harness-stale1.log` (run 1, superseded snapshot),
  `logs/phase-fd8prep-harness-run2.log` (run 2, superseded snapshot),
  `logs/phase-fd8prep-harness.log` (run 3, final PASS),
  `logs/phase-fd8prep-final-recheck.log`

Scratch `tmp/phase-fd8prep/` removed at end of lane (harness rebuilds
its mirror on re-run). No full build run; `out/` untouched;
`scripts/fd-build-windows7.sh` untouched (sha `5c3bda84…` at start,
pre-harness, post-harness and lane end).
