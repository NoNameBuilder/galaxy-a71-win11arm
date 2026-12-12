# PATCHSTACK1 audit — sequential apply-check of SILICIUMBUG1 D1-D5

Lane PATCHSTACK1. LIGHT, no builds/compiles, no device, no QEMU.
Python stdlib + `patch` only, `nice -n 10`. Scratch only
`tmp/phase-patchstack1/` (deleted by lane, verified absent). Logs
`logs/phase-patchstack1-*.log`. Harness `scripts/test-patchstack1.py`.
Nothing applied to any repo/source tree; FD-next owns applying.

## Verdict

`PATCHSTACK-APPLIES-CLEAN (reserved2 -> D1 -> D2 -> D3 -> D4 -> D5)`

Conditional exactly as named: all five apply rc0 (offsets only, see
below) when `patches/a71pkg-memmap-reserved2.patch` is applied first
to the pristine MemoryMapLib.c copy. Strict pristine-only D1->D5
fails D3 alone (inherent missing reserved2 prerequisite, D3 header:
"APPLY ORDER: after patches/a71pkg-memmap-reserved2.patch"; "Does NOT
apply to pristine"). No conflict pair among D1-D5: reverse order
post-reserved2 also all rc0 with byte-identical finals.

## Sources (exact paths, read-only)

Pristine targets under `/home/signalss/a71/uefi` (sha256 pinned,
identical before/after, see logs):

- `Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
  `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
- `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`
  `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99`
- `Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`
  `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`

## Task 1 — per patch (headers quoted verbatim)

Method: `grep -E '^(\+\+\+|---|@@)'` + python line/`+`/`-` counts.
All five patch files exist.

- D1 `patches/sec-heap-lookup-fix.patch`
  sha256 `daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df`,
  33 lines, 1 file, 1 hunk, +6/-4:
  `--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`,
  `+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`, `@@ -55,19 +55,21 @@`
- D2 `patches/silicbug1-d2-framebuffer-zero.patch`
  sha256 `bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792`,
  29 lines, 1 file, 1 hunk, +7/-4:
  `--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`,
  `+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`, `@@ -23,14 +23,17 @@`
- D3 `patches/silicbug1-d3-dram-unique.patch` (SILICBUG3)
  sha256 `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f`,
  36 lines, 1 file, 2 hunks, +5/-5:
  `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`,
  `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`,
  `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@`
- D4 `patches/silicbug1-d4-qtimer-skipdebug.patch`
  sha256 `1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828`,
  28 lines, 2 files, 2 hunks, +4/-1:
  `--- a/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`,
  `+++ b/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`,
  `@@ -63,6 +63,9 @@`;
  `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`,
  `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`,
  `@@ -101,7 +101,7 @@`
- D5 `patches/silicbug1-d5-sec-deadloop.patch`
  sha256 `dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055`,
  47 lines, 1 file, 5 hunks, +5/-0:
  `--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`,
  `+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`,
  `@@ -103,6 +103,7 @@`, `@@ -117,6 +118,7 @@`, `@@ -129,6 +131,7 @@`,
  `@@ -145,6 +148,7 @@`, `@@ -152,6 +156,7 @@`
- Prerequisite (not one of five) `patches/a71pkg-memmap-reserved2.patch`
  sha256 `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67`,
  45 lines, 1 file, 1 hunk, +28/-2: `@@ -33,14 +33,40 @@` on
  `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`.

Distinct target files (3): Sec.c (D1,D2,D5), MemoryMapLib.c (D3,D4),
MemoryInitPei.c (D4). Sec.c hunks are disjoint by region (D2 ~23,
D1 ~55, D5 ~103+); D3/D4 MemoryMapLib hunks disjoint (D3 ~45/~66,
D4 QTIMER ~101 pristine).

## Task 2 — sequential strict apply (`patch --batch --fuzz=0 -p1`)

Evidence `logs/phase-patchstack1-apply.log`. Classification: rc0
clean = exact line match; rc0 OFFSET = exact context found at
shifted line (GNU patch offset search, no fuzz); REJECT = rc1.

A. Strict pristine D1->D5 (3 targets copied once, no prerequisite):
D1 rc0 clean; D2 rc0 clean; D3 REJECT rc=1 (`Hunk #1 FAILED at 45.`,
`Hunk #2 FAILED at 66.`, `2 out of 2 hunks FAILED`, MemoryMapLib.c.rej
left in scratch stack, did not affect later patches); D4 rc0 clean;
D5 rc0 OFFSET (all 5 hunks `offset 5 lines`: D2 +3 and D1 +2 inserted
before SecMain).

B. Isolation (each patch alone on fresh pristine copies): D1 rc0
clean; D2 rc0 clean; D3 REJECT rc=1 (same 2 failed hunks at 45/66);
D4 rc0 clean; D5 rc0 clean. D3 failure is inherent vs pristine, not
order-dependence on D1/D2/D4/D5. Cause: D3 context is the
post-reserved2 split table (5x "DRAM Above Kernel", 2x
"DRAM Above Payload"); pristine has x1 each (one 0x04D500000 /
0x0108B00000 entry), so no D1-D5 permutation can create D3 context.

C. Recommended `reserved2 -> D1 -> D2 -> D3 -> D4 -> D5`:
reserved2 rc0 clean; D1 rc0 clean; D2 rc0 clean; D3 rc0 clean;
D4 rc0 OFFSET (MemoryInitPei hunk clean; QTIMER hunk `succeeded at
127 (offset 26 lines)` from reserved2 +26 lines before QTIMER);
D5 rc0 OFFSET (5 hunks, offset 5 lines as in A). All rc0, no .rej.

D. Reverse probe post-reserved2 (D5->D1): all rc0 (D5 clean,
D4 rc0 OFFSET 26, D3 clean, D2 clean, D1 rc0 OFFSET 3: D1 hunk
succeeded at 58, offset 3, after D2 inserted +3 lines above it).
Final 3 files byte-identical to C.
Among-five order independence proven on this baseline; only line
offsets move.

E/F. Extra probe (`logs/phase-patchstack1-fullstack.log`): five rc0
both (E) after the full FD memmap substack (msa, fwregions,
reserved, reserved2, modem, heap-fix; D4 QTIMER offset 61) and
(F) immediately after reserved2 with modem/heap-fix/heap2-fix
applied after the five (D4 offset 49). Note: `memmap-heap2-fix.patch`
rejects under `--fuzz=0` in both E and F (pre-existing: its hunk
header `@@ -106,6 +106,12 @@` counts 6 old lines but carries 5
context lines) — unrelated to D1-D5 (fails with and without them),
flagged for FD owner only, outside this verdict.

## Task 3 — final stacked diff + brace balance

Method: python `difflib.unified_diff` (n=3) scratch-final vs
pristine source text per file; hunks = `@@` lines. Brace-balance
method: simple raw whole-file character counts `count('{')` vs
`count('}')` (no string/comment awareness), before and after.

C-final vs pristine (reserved2 + D1-D5):

| file | hunks | +/- | hunks |
|---|---|---|---|
| Sec.c | 7 | +18/-8 | `@@ -23,14 +23,17 @@`, `@@ -55,19 +58,21 @@`, `@@ -103,6 +108,7 @@`, `@@ -117,6 +123,7 @@`, `@@ -129,6 +136,7 @@`, `@@ -145,6 +153,7 @@`, `@@ -152,6 +161,7 @@` |
| MemoryMapLib.c | 2 | +29/-3 | `@@ -33,14 +33,40 @@` (reserved2 split, D3-renamed lines coalesced), `@@ -101,7 +127,7 @@` (QTIMER) |
| MemoryInitPei.c | 1 | +3/-0 | `@@ -63,6 +63,9 @@` |
| TOTAL | 10 hunks | +50/-11 | |

Five-only vs post-reserved2 snapshot (separation): 11 hunks,
+27/-14 (Sec.c 7 hunks +18/-8; MemoryMapLib.c 3 hunks +6/-6;
MemoryInitPei.c 1 hunk +3/-0). A-final (pristine-only, D3 rejected)
vs pristine for contrast: 9 hunks, +22/-9.

Brace balance (open/close, lines):

| stage | Sec.c | MemoryMapLib.c | MemoryInitPei.c |
|---|---|---|---|
| pristine | 13/13 (184) | 73/73 (123) | 17/17 (158) |
| post-reserved2 | 13/13 (184) | 84/84 (149) | 17/17 (158) |
| C-final | 17/17 (194) | 84/84 (149) | 18/18 (161) |

All balanced before/after. Sec.c +4 pairs (D1 if-block, D2
if-block, plus D5 none... count is raw: D1/D2 add one `{}` pair
each in code plus `= {0}` initializer braces x2 = +4 total);
MemoryInitPei +1 pair (D4 skip-branch if-block).

## Task 4 — apply-order recommendation

Recommended FD-next order (tested, C above):
`patches/a71pkg-memmap-reserved2.patch` first, then D1, D2, D3,
D4, D5 in numeric order. No pair conflict exists among the five
(D probe: reverse order also all rc0, identical finals); offsets
are expected and harmless with exact context (no fuzz needed).
D3 must never be placed before reserved2. Placement of the five
relative to the other FD memmap substack patches is flexible per
E/F probe (rc0 both placements); heap2-fix `--fuzz=0` reject is
pre-existing and not caused by the five.

## Harness

`scripts/test-patchstack1.py` (stdlib, <=45s): pins 3 sources +
5 patches + reserved2 by sha256 with before/after spot print,
per-patch header/file/hunk scope checks, fresh scratch stack in
named order (reserved2 -> D1 -> D2 -> D3 -> D4 -> D5) with
`patch --batch --fuzz=0 -p1` asserting all rc0 and no .rej, final
token presence per patch (D1 `UefiMemoryRegion = {0}` + `EFI_ERROR
(Status) ||` guard, old `&&` guard absent; D2 `FrameBufferRegion
= {0}` + `EFI_SUCCESS (Status)` guard; D3 `"DRAM Above Kernel 2"`
..`"DRAM Above Kernel 5"` + `"DRAM Above Payload 2"`, bare names
x1 each at segment 1 only; D4 skip-branch DEBUG `Overlap!` x2 +
QTIMER `0x00100000`, old `0x00110000` absent; D5 `CpuDeadLoop ();`
x5 in Sec.c), brace balance + line counts (194/149/161) + final
diff totals (10 hunks +50/-11 vs pristine), audit tokens.
`--seed` flips D4 QTIMER added length `0x00100000` ->
`0x00110000` in a patch copy under `tmp/phase-patchstack1/seed/`
-> token assert FAIL rc1. Default run removes its own scratch;
post-cleanup run -> PASS rc0.

Evidence: `logs/phase-patchstack1-apply.log` (A/B/C/D + braces +
diffs + hash spot), `logs/phase-patchstack1-fullstack.log` (E/F),
`logs/phase-patchstack1-harness.log` (PASS),
`logs/phase-patchstack1-seed.log` (seed FAIL rc1),
`logs/phase-patchstack1-cleanup.log` (scratch deleted, verified
absent, source sha after == before),
`logs/phase-patchstack1-harness-postcleanup.log` (PASS rc0).

Deliverables only: this audit, `scripts/test-patchstack1.py`,
`logs/phase-patchstack1-*.log`. No new patches. Scratch
`tmp/phase-patchstack1/` deleted at end of lane, verified absent.
Source trees untouched (read-only + scratch copies only).
