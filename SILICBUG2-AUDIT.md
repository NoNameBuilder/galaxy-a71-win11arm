# SILICBUG2 audit — SILICIUMBUG1 D2–D5 validated on scratch copies only

Lane SILICBUG2. LIGHT/static. No builds/compiles, no device, no QEMU.
Python stdlib + `patch`/`diff` only, `nice -n 10`. Scratch only
`tmp/phase-silicbug2/` (single-file Sec.c copies per defect + diff bodies +
harness seed; deleted by lane, verified absent). Logs
`logs/phase-silicbug2-*.log`. Harness `scripts/test-silicbug2.py`.
Nothing applied to any source tree; FD17 owns applying.

## Verdict

`SILICBUG2-D2D5: D2 VALIDATED, D3 STOP-SPEC-AMBIGUOUS, D4 STOP-SPEC-AMBIGUOUS, D5 VALIDATED`

Patches exported: 2 (`silicbug1-d2-framebuffer-zero.patch`,
`silicbug1-d5-sec-deadloop.patch`). No patch exported for D3/D4.
All exported patches NOT-APPLIED anywhere; FD17 owns applying.

## Sources (exact paths, read-only)

- D2/D5: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
  (rel `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` in the uefi tree;
  hakios-original has no Sec.c and the feed tree has none either —
  SILICIUMBUG1-AUDIT.md:24-30, same basis as SECFIX1).
  sha256 `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
  (matches SILICIUMBUG1-AUDIT.md:41 pin; harness re-pins it).
  File is CRLF throughout (184 CRLF lines); scratch edits preserved CRLF,
  patch bodies CRLF like `patches/sec-heap-lookup-fix.patch` (D1 precedent).
- D3: `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
  sha256 `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`,
  plus `.../MemoryMapHelperLib/MemoryMapHelper.c` sha256
  `ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79`.
- D4: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`
  sha256 `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`,
  plus the MemoryMapLib.c above.

Spot hashes before/after in `logs/phase-silicbug2-spec.log` /
`logs/phase-silicbug2-patches.log` / `logs/phase-silicbug2-cleanup.log`:
all four files identical before == after (source trees untouched).

## D2 — VALIDATED (LOW latent, debug-only)

`ClearFrameBuffer`, Sec.c:26-35 (`#ifndef MDEPKG_NDEBUG`). Audit spec
(SILICIUMBUG1-AUDIT.md:86,109): zero-init + `EFI_SUCCESS` check, same
pattern as validated D1. Applied to scratch copy, each replacement matched
exactly once:

```diff
-  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;
+  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion = {0};
+  EFI_STATUS                   Status;
-  LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);
-  LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);
+  Status = LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);
+  if (EFI_ERROR (Status)) {
+    Status = LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);
+  }
-  if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {
+  if (EFI_SUCCESS (Status) && FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {
```

Diff scope: exactly 1 hunk, 1 file: `@@ -23,14 +23,17 @@`.
Removed 4 lines, added 7 lines, net +3 (184 -> 187).
Full diff: `logs/phase-silicbug2-patches.log`; exported patch body in
`patches/silicbug1-d2-framebuffer-zero.patch`.

Brace/logic sanity (no compile): file braces 13/13 before, 15/15 after
(`{0}` pair + `if { }` pair). Both lookups fail => descriptor stays
`{0}` and `Status` is `EFI_ERROR`, so the `EFI_SUCCESS` guard blocks
`ZeroMem` (was: garbage Address/Length read). First-lookup success =>
no second lookup (helper writes out-param only on success); fallback
preserved. `EFI_SUCCESS` is `RETURN_SUCCESS` (feed
`MdePkg/Include/Uefi/UefiBaseType.h:114`). Latent today: debug builds
only, and `"Display Reserved"` is present in pristine and built89
tables at `0x9C000000+0x01800000` (MemoryMapLib.c:50) — LOW latent
per SILICIUMBUG1 D2.

## D3 — STOP-SPEC-AMBIGUOUS (no patch exported)

Audit spec (SILICIUMBUG1-AUDIT.md:87): "Unique names
(`DRAM Above Kernel 2/3…`) **or** assert-uniqueness in
ValidateMemoryMap". Two disjoint fixes in two different files
(MemoryMapLib.c rename vs MemoryInitPei.c ValidateMemoryMap assert);
choosing between them is guessing, and they are not equivalent:
the assert branch would `CpuDeadLoop()` on the current built89 table
(duplicates present), a boot-behavior change the rename branch avoids.

Rename branch is also not a single pristine source site: pristine
MemoryMapLib.c has each name exactly 1x (lines 36 and 43, grep counts
in `logs/phase-silicbug2-spec.log`). The 5x`DRAM Above Kernel` /
2x`DRAM Above Payload` duplicates exist only in the built89 composite,
created by standing patch `patches/a71pkg-memmap-reserved2.patch`
(Kernel split lines 18-27, Payload split lines 40-42). A rename patch
against pristine would not match; against built89 there is no single
on-disk source file; suffix numbering (which segments get 2/3/4/5,
source order vs post-sort order) is unspecified. No guessing:
**D3 STOP-SPEC-AMBIGUOUS**. FD17 needs a spec decision: rename in
reserved2 (or post-stack) vs assert in ValidateMemoryMap.

## D4 — STOP-SPEC-AMBIGUOUS (no patch exported)

Audit spec (SILICIUMBUG1-AUDIT.md:88): "DEBUG-count/print skipped
overlaps; split QTIMER coarse entry". Two sub-fixes in two files:
DEBUG reporting in `MemoryInitPei.c` ValidateMemoryMap (skip branch
lines 64-67, `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`)
and the QTIMER entry in MemoryMapLib.c:104
(`0x17C00000+0x110000`, overlapping `APSS_WDT_TMR1` at
`0x17C10000+0x1000`, line 105). Unspecified: count-only vs per-region
print, DEBUG level/format string, and the QTIMER split form (shrink
length to `0x100000` vs two entries — and if two, the second entry's
name, which interacts with D3 name uniqueness). The other three
sub-`0x80000000` overlaps (GPU_CC/GPU_CPR, MDSS/DISP_CC,
IMEM Base/IMEM Cookie Base) are untouched by either reading.
Exact hunks cannot be written without guessing: **D4 STOP-SPEC-AMBIGUOUS**.

## D5 — VALIDATED (LOW diagnosability)

`SecMain`, Sec.c:105-155. Audit spec (SILICIUMBUG1-AUDIT.md:89):
"`CpuDeadLoop()` after the DEBUG line on each fatal return
(release-visible)". Applied to scratch copy: inserted
`    CpuDeadLoop ();` at all 5 fatal sites — the 4 enumerated silent
returns (SerialPortInitialize :106, InitializeMemory :120,
PlatformPeim :132, DecompressFirstFv :148) plus LoadDxeCoreFromFv
(:153-155, DEBUG-only fall-through named in the same audit row).
Sites 106/120/132 have no DEBUG line in source, so insertion is
immediately before `return;` there; sites 148/153-155 insert after
the DEBUG line (148 before its `return;`; 153-155 deadloop replaces
the fall-through, there is no return). Each plain `    return;`
matched the same 4 sites (asserted count 4); success paths untouched.

Diff scope: exactly 5 hunks, 1 file, 0 removed / 5 added lines,
net +5 (184 -> 189): `@@ -103,6 +103,7 @@`, `@@ -117,6 +118,7 @@`,
`@@ -129,6 +131,7 @@`, `@@ -145,6 +148,7 @@`, `@@ -152,6 +156,7 @@`.
Braces unchanged 13/13 (straight-line insertions, no new blocks).
`CpuDeadLoop` declared at feed `MdePkg/Include/Library/BaseLib.h:5319`;
in-module precedent without explicit BaseLib include:
`Sec/AArch64/ArchSec.c:46`, `MemoryInitPei.c:80`. Release-visible:
plain call, not inside a DEBUG macro (the :106 site sits in the
`#ifndef MDEPKG_NDEBUG` block, so it stays debug-only by construction).
LOW diagnosability per SILICIUMBUG1 D5: on failure the hang was
indistinguishable from a later-stage hang (OUTCOME R11 pattern).

## Exported patches (2)

- `/home/signalss/galaxy-a71-win11arm/patches/silicbug1-d2-framebuffer-zero.patch`
  (did not exist before this lane; no STOP-PATCH-EXISTS)
- `/home/signalss/galaxy-a71-win11arm/patches/silicbug1-d5-sec-deadloop.patch`
  (did not exist before this lane; no STOP-PATCH-EXISTS)

Headers mirror `patches/sec-heap-lookup-fix.patch` (D1/SECFIX1):
defect ref, severity/reachability from SILICIUMBUG1-AUDIT.md, source
path+sha256, NOT-APPLIED, FD17 owns applying. Bodies are `diff -u`
output (scratch vs pristine) with `a/`/`b/` labels for
`Silicon/Silicium/SiliciumPkg/Sec/Sec.c`, CRLF preserved. Each patch
is independent (both context pristine lines; D2 :21-36, D5 :102-155,
no overlap with each other or D1 :55-73).

## Harness

`scripts/test-silicbug2.py` (stdlib, ≤45s): pins Sec.c sha256
(`9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`)
with before/after spot print per patch, header tokens, exact
diff-scope checks (D2: 1 hunk `@@ -23,14 +23,17 @@`, 4 removed / 7
added verbatim; D5: 5 hunks, 0 removed / 5 added), then per patch a
fresh scratch copy from source -> `patch -p1` via subprocess ->
asserts defect tokens present (`FrameBufferRegion = {0}`,
`Status = LocateMemoryRegionByName ("Display Reserved", ...)`,
`if (EFI_SUCCESS (Status) && FrameBufferRegion.Address != 0 ...`,
`CpuDeadLoop ();` x5 with 4x deadloop-before-return) and absent
(bare uninitialised decl/guard, bare unchecked lookups), brace
balance (D2 15/15, D5 13/13), line counts (187/189), audit tokens,
and no `silicbug1-d3-*`/`silicbug1-d4-*` patch present. `--seed`
flips D2 guard `EFI_SUCCESS` -> `EFI_ERROR` in a patch copy under
`tmp/phase-silicbug2/seed/` -> FAIL rc1. Default run removes its own
scratch; post-cleanup run -> PASS rc0.

Evidence: `logs/phase-silicbug2-patches.log` (diff generation),
`logs/phase-silicbug2-spec.log` (D3/D4 stop evidence + hashes),
`logs/phase-silicbug2-harness.log` (PASS),
`logs/phase-silicbug2-seed.log` (seed FAIL rc1),
`logs/phase-silicbug2-cleanup.log` (scratch deleted, verified absent,
source sha after == before),
`logs/phase-silicbug2-harness-postcleanup.log` (PASS rc0 after cleanup).

Deliverables only: this audit, `patches/silicbug1-d2-framebuffer-zero.patch`,
`patches/silicbug1-d5-sec-deadloop.patch`, `scripts/test-silicbug2.py`,
`logs/phase-silicbug2-*.log`.
Scratch `tmp/phase-silicbug2/` deleted at end of lane, verified absent.
Source trees untouched (read-only + scratch copies only).
