# SILICBUG3 audit — SILICBUG2 D3/D4 STOP-SPEC-AMBIGUOUS resolved from source evidence

Lane SILICBUG3. LIGHT/static. No builds/compiles, no device, no QEMU/network.
Python stdlib + `patch`/`diff` only, `nice -n 10`. Scratch only
`tmp/phase-silicbug3/` (deleted by lane, verified absent). Logs
`logs/phase-silicbug3-*.log`. Harness `scripts/test-silicbug3.py`.
Nothing applied to any source tree; FD17 owns applying.

## Verdict

`SILICBUG3-D3D4: D3 VALIDATED, D4 VALIDATED`

Patches exported: 2 (`silicbug1-d3-dram-unique.patch`,
`silicbug1-d4-qtimer-skipdebug.patch`). All exported patches NOT-APPLIED
anywhere; FD17 owns applying.

## Sources (exact paths, read-only, LF files)

- D3/D4: `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
  sha256 `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`
  (rel `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` in the uefi tree).
- D4: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`
  sha256 `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`
  (rel `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`).
- D3 evidence: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c`
  sha256 `ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79`;
  header `.../SiliciumPkg/Include/Library/MemoryMapLib.h` sha256
  `c60c4b80e81388d40148cc014a25f22a20a89a1722c6dd0f1e784efa3268816b`.
- Standing prerequisite patch: `patches/a71pkg-memmap-reserved2.patch` (D3 only).

Spot hashes before/after in `logs/phase-silicbug3-harness*.log` /
`logs/phase-silicbug3-cleanup.log`: all pinned files identical
before == after (source trees untouched). Pristine name counts
(`logs/phase-silicbug3-spec.log`): `"DRAM Above Kernel"` x1,
`"DRAM Above Payload"` x1 in pristine MemoryMapLib.c:36,43;
reserved2 adds 5 Kernel + 2 Payload lines at ascending addresses
`0xA2B00000, 0xA4C00000, 0xB0400000, 0xC0000000, 0xE7800000` and
`0xF4000000, 0x105900000` (`a71pkg-memmap-reserved2.patch:18-27,40-42`).

## D3 — VALIDATED (LOW latent)

SILICBUG2 ambiguity: rename duplicates vs assert-uniqueness in
`ValidateMemoryMap`; not a single pristine site; suffix numbering
order unspecified.

Resolved from code evidence:

- Deciding helper lines, `MemoryMapHelper.c:21-31`: first
  `AsciiStriCmp` match (`:23`) is copied out and returned (`:28-30`);
  duplicates silently truncate any future lookup to segment 1.
- No in-tree lookup exists: uefi-tree grep for `DRAM Above` hits only
  `MemoryMapLib.c:36,43` and a comment at
  `Platforms/Samsung/a71Pkg/Application/HakiShim/HakiShim.c:392`;
  the full `LocateMemoryRegionByName` call-site list contains
  neither name. Rename changes no lookup behavior today.
- Numbering order is decidable: `ValidateMemoryMap` sorts by
  Address (`MemoryInitPei.c:29-36` comparator, `:53` PerformQuickSort)
  and reserved2 segments are added in ascending address order
  (above), so source order == post-sort order. Segment 1 keeps the
  bare name, preserving the exact first-match return of the helper.
  Spec template itself gives the form (`SILICIUMBUG1-AUDIT.md:87`:
  "`DRAM Above Kernel 2/3…`"); `MEMMAP1-AUDIT.md:90-96` already
  numbers the segments 1/5..5/5, 1/2..2/2 in this same order.
  Longest new name 20 chars < 32 (`MemoryMapLib.h:12`).
- Assert branch rejected on evidence: `ValidateMemoryMap` sets
  `IsInvalid` on overlap (`MemoryInitPei.c:71-75`) and ends in
  `CpuDeadLoop()` (`:79-81`); an assert-uniqueness branch alone
  would deadloop the current built89 table (duplicates present) —
  a boot break, not a LOW-latent fix. Rename is addresses/lengths/
  types untouched (names only).
- Site: post-reserved2 `MemoryMapLib.c`, precedent
  `patches/memmap-heap-fix.patch` (post-stack rename of a split
  segment, applies in canonical sequence after fwregions).
  Exported patch header states: apply AFTER
  `patches/a71pkg-memmap-reserved2.patch`; does NOT apply to
  pristine (loud context failure, no silent misapply).

Diff scope: exactly 2 hunks, 1 file, 5 removed / 5 added lines,
no line-count change (149 post-reserved2):
`@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@`. Segments 2/3/4/5 at
`0xA4C00000/0xB0400000/0xC0000000/0xE7800000` and Payload 2 at
`0x105900000` renamed; segment 1 (`0xA2B00000`) and Payload 1
(`0xF4000000`) keep bare names. Braces unchanged (name strings only).
Full diff: `logs/phase-silicbug3-patches.log`; exported patch body in
`patches/silicbug1-d3-dram-unique.patch`.

## D4 — VALIDATED (LOW)

SILICBUG2 ambiguity: count-only vs per-region print, DEBUG
level/format unspecified; QTIMER split form (shrink vs two entries,
second name) unspecified.

Resolved from code evidence (every added token copied from existing
lines or pure arithmetic on them):

- DEBUG form/level decided by the adjacent checked branch,
  `MemoryInitPei.c:70-71`:
  `if (EndAddress > NextRegion->Address) {` +
  `DEBUG ((EFI_D_ERROR, "\"%a\" (0x%llx) and \"%a\" (0x%llx) Overlap!\n", CurrentRegion->Name, CurrentRegion->Address, NextRegion->Name, NextRegion->Address));`
  The skip branch (`:64-67`, comment "Skip Register Regions",
  `PcdSystemMemoryBase=0x80000000` at `a71.dsc:68`) now runs that
  exact condition + statement before `continue`. Per-region print
  chosen because `:71` is the in-function reporting form (no
  counting precedent anywhere in the file; a count summary would
  need an invented format string). `IsInvalid` deliberately NOT
  set: the skip is intentional (`:64`), and setting it would
  `CpuDeadLoop()` (`:79-81`) on the 4 known device-space overlaps
  (`logs/phase-silicbug1-memmap-model.log:4`) — boot break, same
  rejection logic as D3 assert.
- QTIMER form decided by arithmetic on `MemoryMapLib.c:104-105`:
  `{"QTIMER", 0x17C00000, 0x00110000, ...}` overlaps
  `{"APSS_WDT_TMR1", 0x17C10000, 0x00001000, ...}` (identical
  `AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE` fields).
  Shrink length to `0x00100000` `= 0x17C10000 - 0x17C00000`:
  mapped union unchanged (shrunk QTIMER ends where WDT starts;
  WDT end `0x17C11000` == old QTIMER end). Two-entry split is
  degenerate: the tail past WDT would be zero-length, and its name
  would be invented. No standing patch touches the QTIMER line
  (grep `patches/`: no QTIMER/APSS_WDT hits).
- Other three overlaps (GPU_CC/GPU_CPR, MDSS/DISP_CC,
  IMEM Base/IMEM Cookie Base) untouched, per spec.

Diff scope: exactly 2 hunks, 2 files, 1 removed / 4 added lines:
`MemoryInitPei.c @@ -63,6 +63,9 @@` (+3 lines, 158 -> 161,
one new `{ }` pair, braces balanced), `MemoryMapLib.c
@@ -101,7 +101,7 @@` (QTIMER length only, 123 lines unchanged).
Full diff: `logs/phase-silicbug3-patches.log`; exported patch body in
`patches/silicbug1-d4-qtimer-skipdebug.patch`.

## Exported patches (2)

- `/home/signalss/galaxy-a71-win11arm/patches/silicbug1-d3-dram-unique.patch`
  (did not exist before this lane; no STOP-PATCH-EXISTS)
- `/home/signalss/galaxy-a71-win11arm/patches/silicbug1-d4-qtimer-skipdebug.patch`
  (did not exist before this lane; no STOP-PATCH-EXISTS)

Headers mirror `patches/silicbug1-d2-framebuffer-zero.patch`
(SILICBUG2): defect ref, severity/reachability from
SILICIUMBUG1-AUDIT.md D3/D4, source path+sha256, NOT-APPLIED,
FD17 owns applying; D3 header additionally states the reserved2
apply-order prerequisite. Bodies are `diff -u` output (scratch vs
pristine/post-reserved2) with `a/`/`b/` labels. D3 and D4 are
independent: disjoint lines of MemoryMapLib.c (D3 post-reserved2
segments ~:45-66, D4 QTIMER :104) plus D4's MemoryInitPei.c hunk.

## Harness

`scripts/test-silicbug3.py` (stdlib, ≤45s): pins MemoryMapLib.c
(`3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`),
MemoryInitPei.c (`dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`)
and MemoryMapHelper.c (`ec9c5e0f7b9a23fabb8ad7316906742139e0c8f8e49fec74f91a7822b41d5c79`)
with before/after spot print per patch, header tokens, exact
diff-scope checks (D3: 2 hunks `@@ -45,14 +45,14 @@` +
`@@ -66,7 +66,7 @@`, 5 removed / 5 added verbatim; D4: 2 hunks
`@@ -63,6 +63,9 @@` + `@@ -101,7 +101,7 @@`, 1 removed / 4 added),
then per patch a fresh scratch copy from source (D3: pristine +
reserved2 applied first in scratch) -> `patch -p1` via subprocess ->
asserts defect tokens present (`"DRAM Above Kernel 2"`..`"5"`,
`"DRAM Above Payload 2"`, QTIMER `0x00100000`, skip-branch DEBUG
x2 total) and absent (bare DRAM names at segments 2-5/Payload 2,
QTIMER `0x00110000`), descriptor-name uniqueness over the whole
patched MemoryMapLib.c, brace balance, line counts (D3 149,
D4 MemoryInitPei.c 161 / MemoryMapLib.c 123), audit tokens.
`--seed` flips D4 QTIMER added length `0x00100000` -> `0x00110000`
in a patch copy under `tmp/phase-silicbug3/seed/` -> FAIL rc1.
Default run removes its own scratch; post-cleanup run -> PASS rc0.

Evidence: `logs/phase-silicbug3-spec.log` (counts/hashes/addresses),
`logs/phase-silicbug3-patches.log` (diff generation),
`logs/phase-silicbug3-harness.log` (PASS),
`logs/phase-silicbug3-seed.log` (seed FAIL rc1),
`logs/phase-silicbug3-cleanup.log` (scratch deleted, verified absent,
source sha after == before),
`logs/phase-silicbug3-harness-postcleanup.log` (PASS rc0 after cleanup).

Deliverables only: this audit, `patches/silicbug1-d3-dram-unique.patch`,
`patches/silicbug1-d4-qtimer-skipdebug.patch`, `scripts/test-silicbug3.py`,
`logs/phase-silicbug3-*.log`.
Scratch `tmp/phase-silicbug3/` deleted at end of lane, verified absent.
Source trees untouched (read-only + scratch copies only).
