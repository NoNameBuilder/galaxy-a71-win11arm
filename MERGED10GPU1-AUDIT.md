# MERGED10GPU1-AUDIT — GPU1 §5 GPU0 _CRS SPEC validated on scratch copy

Lane MERGED10GPU1. Scratch-only validation of the GPU1-AUDIT.md §5
copy SPEC (merged9 GPU0 `_CRS` missing KGSL/GMU/GPUCC/RSCC/PDC windows
+ IRQ `0x14C` vs sister surya). No repo ACPI edits, no build, no
device/QEMU. Python stdlib + `scripts/check-acpi.py` only,
`nice -n 10`, each checker run ~1.5 s. Scratch:
`tmp/phase-merged10gpu1/` (deleted at lane end, verified absent).

## Verdict: MERGED10GPU-REJECTED

Checker regression: the §5-exact additions keep iasl clean and make
GPU0 IRQ completeness exact (1→2), but the sister-exact GMU window
`0x05060000+0x3F000` fully contains the GPUCC and RSCC windows, so the
checker pairwise-overlap gate emits 2 FAILs and `fail=0` is not
maintained. Exported patch is a faithful SPEC copy; do not apply
without resolving the overlap (see §3).

## 1. Inputs (read first)

- SPEC: `GPU1-AUDIT.md` §5, Patch SPEC block (lines 187–194), sister
  attribution surya `Silicium-ACPI/Platforms/Xiaomi/surya/Decompiled/DSDT.dsl:30018-30110`
  (GPU1 §1 lines 51–69), baseline checker `pass=74 fail=0 warn=38`.
- Checker: `scripts/check-acpi.py`. DSL mode (default positional arg,
  no `--dts`/`--stock-dts` overrides — same invocation GPU1 used for
  the baseline) compiles AML internally: §1 iasl gate runs
  `iasl -vw 6035 -p <tempdir>/DSDT <dsl>` in a `TemporaryDirectory`
  (lines 872–897), so no separate AML compile and no repo writes.
  Result both runs: `PASS iasl 0 errors 0 warnings` (99 remarks,
  unchanged before/after).
- Merged9 DSL: `/home/signalss/galaxy-a71-win11arm/acpi/merged9/a71-merged9.dsl`
  (sha256 `c7941fae…435b`, unchanged before/after every run below).
  GPU0 `_CRS` at lines 1033–1041: MDSS `0x0AE00000+0x151000` (1037) +
  IRQ `0x73` (1038) only.

## 2. SPEC application (scratch copy only)

Copied merged9 DSL to `tmp/phase-merged10gpu1/a71-merged9.dsl` and
inserted exactly the 6 SPEC lines (GPU1 §5 lines 188–193) after the
existing MDSS entry (after line 1038), merged9 indent preserved:

```asl
Memory32Fixed (ReadWrite, 0x05000000, 0x0003F010)   // KGSL GPU
Interrupt (ResourceConsumer, Level, ActiveHigh, Exclusive, ,, ) { 0x0000014C }  // SPI300+32
Memory32Fixed (ReadWrite, 0x05060000, 0x0003F000)   // GMU window
Memory32Fixed (ReadWrite, 0x0B290000, 0x0000FFFF)   // PDC
Memory32Fixed (ReadWrite, 0x05090000, 0x00009000)   // GPUCC
Memory32Fixed (ReadWrite, 0x0508D000, 0x00001C00)   // RSCC
```

Ambiguity resolution (no STOP needed): the GMU base `0x05060000` in
the SPEC block (line 190) differs from the DT node base
`gmu=0x0506a000` quoted in GPU1 §3 (lines 126–128; checker node
`gmu@506a000`). The SPEC resolves this itself: line 190 comments the
window "(covers gmu=0x0506a000)", line 185 requires sister-exact
values, and surya:30066 is the same `0x05060000+0x3F000`. Applied
SPEC/sister base exactly; the DT-interior base was not substituted
(no guessing). This choice does not affect the verdict: even at
`0x0506A000` the same size would still contain GPUCC/RSCC.

## 3. Checker delta (`scripts/check-acpi.py <scratch.dsl>`)

| run | pass | fail | warn | result | log |
|---|---|---|---|---|---|
| before (pristine scratch copy) | 74 | 0 | 38 | PASS rc0 | `logs/phase-merged10gpu1-before.log` |
| after (§5 additions) | 76 | 2 | 40 | FAIL rc1 | `logs/phase-merged10gpu1-after.log` |

Before-counts reproduce the GPU1 baseline exactly (74/0/38).
GPU0-attributed lines (the checker attributes in-method resources to
the innermost preceding `Device`, i.e. `MON0` nested in GPU0;
`_SB.GPU0` lines are the 5c/5d/5e per-device checks):

- New FAILs (the regression):
  `FAIL overlap MON0 line1041 [0x5060000+0x3f000) overlaps MON0 line1043 [0x5090000+0x9000)` (GMU ⊃ GPUCC)
  `FAIL overlap MON0 line1041 [0x5060000+0x3f000) overlaps MON0 line1044 [0x508d000+0x1c00)` (GMU ⊃ RSCC)
- New WARNs (+2): `WARN addr-unmatched MON0 line1041 0x05060000+0x3f000 NOT found in any DTS reg base`;
  `WARN addr-dts MON0 line1044 0x0508d000 inside a DTS reg range but not a reg base` (RSCC).
- New PASSes (+3 addr, net pass +2 after losing the `0 overlaps` PASS):
  exact DTS bases `0x05000000` (KGSL, line1039), `0x0b290000` (PDC), `0x05090000` (GPUCC).
- IRQ checks improve, no new IRQ WARN: `irq-trigger _SB.GPU0 matched=1/1 → 2/2`
  (new `0x14C` matches `gpu@5000000` SPI300), `irq-complete _SB.GPU0 exact gic-n=1 → 2`.
  The pre-existing `irq-dts` summary WARN persists (155/157 → 156/158
  matched; the 2 unmatched are elsewhere, e.g. CAMP ACPI-491).

Root cause is a SPEC/checker conflict, not an application error:
sister surya lists the GMU window as a container overlapping its own
GPUCC/RSCC sub-windows, but `check-acpi.py` §3 (lines 952–955) FAILs
any pairwise `Memory32Fixed` overlap with no same-device/containment
exemption. Resolving it (shrink/split the GMU window to the DT
`gmu@506a000` reg, or exempt containment in the checker) is a new
spec decision, out of scope here.

## 4. Diff scope + exported patch

Unified diff scratch vs repo merged9 DSL: **1 hunk**,
`@@ -1036,6 +1036,12 @@` (old lines 1036–1041, new lines 1036–1047),
6 added lines (new-file lines 1039–1044), 0 removed — entirely inside
the GPU0 `_CRS` ABUF block (orig lines 1033–1041). No out-of-scope hunk.

Exported to `patches/merged10-gpu0-crs.patch` (did not previously
exist; no STOP-PATCH-EXISTS). Header cites the GPU1 §5 SPEC source,
baseline counts 74/0/38, the scratch result 76/2/40 +
MERGED10GPU-REJECTED, and NOT-APPLIED status.

## 5. Harness

`scripts/test-merged10gpu1.py` (stdlib only; patch application via
subprocess `patch --batch -p1`, binary `/usr/bin/patch`, quoted in
each log). It recreates a fresh scratch copy from the repo merged9
DSL, applies the exported patch, runs the checker, asserts the 6
GPU0 window/IRQ tokens, the GPU0-only 1-hunk diff, and repo-DSL hash
stability (sha256 before=after=`c7941fae…435b` in every log).

Checker `fail=0` is evaluated and printed literally
(`checker-fail=2 fail0=False`). Because the audited outcome is
REJECTED, default post-cleanup PASS (rc0) means "harness reproduced
the audit verdict exactly" (fail=2 with precisely the two GMU
overlap FAILs); `--strict-fail0` requires literal fail=0 and
correctly FAILs rc1 on this patch. Logs:
`logs/phase-merged10gpu1-harness.log` (default, post-cleanup PASS rc0),
`logs/phase-merged10gpu1-harness-strict.log` (FAIL rc1, fail=2),
`logs/phase-merged10gpu1-harness-seed.log` (`--seed` pre-cleanup:
one hex digit flipped in a tmp patch copy, `0x05000000→0x05000001`
→ token missing + checker fail=3 → FAIL rc1, as required).
The harness deletes its own scratch (`harness-scratch-absent=True`
in all logs); repo untouched.

## 6. Cleanup

Lane scratch `tmp/phase-merged10gpu1/` deleted after patch export
and verified absent; the post-cleanup harness run (final
`logs/phase-merged10gpu1-harness.log`) then recreated and removed
its own scratch under that path, leaving it absent. Deliverables:
this audit, `patches/merged10-gpu0-crs.patch`,
`scripts/test-merged10gpu1.py`, `logs/phase-merged10gpu1-*.log`.
