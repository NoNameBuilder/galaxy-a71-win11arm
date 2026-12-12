# SECFIX1 audit — SILICIUMBUG1 D1 Sec.c heap-lookup fix, validated on scratch copy only

Lane SECFIX1. LIGHT/static. No builds/compiles, no device, no QEMU.
Python stdlib + `patch`/`diff` only, `nice -n 10`. Scratch only
`tmp/phase-secfix1/` (single Sec.c copy + diff body + harness seed;
deleted by lane, verified absent). Logs `logs/phase-secfix1-*.log`.
Harness `scripts/test-secfix1.py`. Nothing applied to any source tree.

## Verdict

`SECFIX-VALIDATED` — D1 spec fix from SILICIUMBUG1-AUDIT.md applied
exactly to a scratch copy, exported as an applyable unified patch.
NOT-APPLIED anywhere; FD17 owns applying.

## Source (exact path, read-only)

`/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
(rel `Silicon/Silicium/SiliciumPkg/Sec/Sec.c` in the uefi tree).

Why this tree: SILICIUMBUG1-AUDIT.md:24-30 states hakios-original
(`/home/signalss/a71/hakios-devices`) holds no Sec.c on disk and the
uefi-tree Sec.c is the file FD16 built; the feed tree
(`mu_basecore-89034cbb`) likewise has no Sec.c (its hunt list has
PrePiLib/Gcd/DxeMain/timer files only). So the uefi tree read above
is the hakios-copy/feed-tree equivalent for this file.

- sha256 before: `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
  (matches SILICIUMBUG1-AUDIT.md:41 pin; harness re-pins it)
- sha256 after (spot, end of lane): see `logs/phase-secfix1-cleanup.log`,
  identical (`logs/phase-secfix1-source-hash.log` before/after-copy).
- File is CRLF throughout (184 CRLF lines); scratch edits preserved CRLF
  (patched copy 186 CRLF lines), matching the existing
  `patches/sec-dxe-trace.patch` precedent for Sec.c.

## D1 spec applied (exact, from SILICIUMBUG1-AUDIT.md:93-107)

```diff
-  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;
+  EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion = {0};
-  LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
-  LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
+  Status = LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
+  if (EFI_ERROR (Status)) {
+    Status = LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
+  }
-  if (UefiMemoryBase == 0 && UefiMemorySize == 0) {
+  if (EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0) {
```

No ambiguity: `EFI_STATUS Status;` already exists at Sec.c:57 in
`InitializeMemory`, so the sketch needs no new declaration. Each of
the 3 replacements matched exactly once in the scratch copy
(asserted in-lane). No STOP-SPEC-AMBIGUOUS.

## Diff scope (scratch vs source)

Exactly 1 hunk, 1 file: `@@ -55,19 +55,21 @@` (`InitializeMemory`).
Original lines touched: 58 (decl), 62-63 (lookups), 70 (guard).
Removed 4 lines, added 6 lines, net +2 lines (184 -> 186).
Full diff: `logs/phase-secfix1-diff.log`. No other hunk, no other file.

## Brace/logic sanity read of patched hunk (no compile)

Patched `InitializeMemory` (scratch lines 53-91):

- Line 57 `Status` pre-declared, now assigned at line 62.
- Line 58 `UefiMemoryRegion = {0}`: both-fail case now yields
  `Address=Length=0` deterministically instead of stack garbage.
- Lines 62-65: fallback `DXE_Heap` lookup runs only on `EFI_ERROR`;
  helper writes the out-param only on success (SILICIUMBUG1 D1/
  MemoryMapHelper.c:33), so a first-call success is no longer
  re-looked-up — spec-prescribed, and with `DXE_Heap` x0 in the FD16
  table the success path is unchanged.
- Line 72 guard `EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0`:
  short-circuit `||` returns `EFI_NOT_FOUND` before
  `HobConstructor` (line 78) on any failure/zero — the wild-PHIT
  write path is closed.
- Braces: file 13/13 open/close before, 15/15 after (`{0}` pair +
  `if { }` pair); function braces close at patched line 91. Balanced.

## Latent/unreachable note (why MED-latent, not a live hang)

FD16 89-descriptor table: exact "DXE Heap" x1 at
`0x9A917000+0x012E9000`, `"DXE Heap Upper"` x0, `"DXE_Heap"` x0
(SILICIUMBUG1 C4, model log; FD16BUILD-AUDIT parse). First lookup
succeeds with nonzero base/size, so both the uninitialised read and
the `&&` guard hole are unreachable today. Trigger needs name drift
(both lookups fail) — exactly the pre-`memmap-heap-fix` state.

## Exported patch

`/home/signalss/galaxy-a71-win11arm/patches/sec-heap-lookup-fix.patch`
(did not exist before this lane; no STOP-PATCH-EXISTS). Header states
SILICIUMBUG1 D1 ref, latent/unreachable note (FD16 89-descriptor,
exact "DXE Heap" x1), source path+sha, and NOT-APPLIED / FD17 owns
applying. Body is the `diff -u` output above with `a/`/`b/` labels
for `Silicon/Silicium/SiliciumPkg/Sec/Sec.c`.

## Harness

`scripts/test-secfix1.py` (stdlib): pins source sha256
(`9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`)
with before/after spot print, header tokens, exact diff-scope check
(1 hunk `@@ -55,19 +55,21 @@`, 4 removed / 6 added lines verbatim),
then fresh scratch copy from source -> `patch -p1` via subprocess ->
asserts D1 tokens present (`UefiMemoryRegion = {0}`,
`Status = LocateMemoryRegionByName ("DXE Heap", ...)`,
`if (EFI_ERROR (Status)) {`, `EFI_ERROR (Status) || UefiMemoryBase == 0 || UefiMemorySize == 0`)
and absent (`UefiMemoryBase == 0 && UefiMemorySize == 0`, bare
uninitialised decl, bare unchecked `DXE Heap`/`DXE_Heap` calls), brace balance 15/15,
186 lines, audit tokens. `--seed` flips the guard `||` -> `&&` in a
patch copy under `tmp/phase-secfix1/seed/` -> FAIL rc1. Default run
removes its own scratch; post-cleanup run -> PASS rc0 (≤30s).

Evidence: `logs/phase-secfix1-harness.log` (PASS),
`logs/phase-secfix1-seed.log` (seed FAIL rc1),
`logs/phase-secfix1-cleanup.log` (scratch deleted, verified absent,
source sha after == before),
`logs/phase-secfix1-harness-postcleanup.log` (PASS rc0 after cleanup).

Deliverables only: this audit, `patches/sec-heap-lookup-fix.patch`,
`scripts/test-secfix1.py`, `logs/phase-secfix1-*.log`.
Scratch `tmp/phase-secfix1/` deleted at end of lane, verified absent.
Source tree untouched (read-only + scratch copy only).
