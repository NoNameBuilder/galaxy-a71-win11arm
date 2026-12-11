# HOBLINE-AUDIT — Hob.c(169) binary vs Hob.c(170) HOBPOOL claim

Host-only static. No device ops, no Mu edits, no git. Scratch only
`tmp/phase-hobline/` (deleted at end). Logs `logs/phase-hobline-*.log`.
Binary: `out/SILICIUM_UEFI-windows10.fd` (3145728 B, sha256
`11e997300a25db0125d674b1c28aaaa0837b322ad62689d631f56730d73ed1dd`;
SECASSERT/HOBPOOL lanes). Sources snapshot-first (a71 snapshot tree for
the 170 claim) and build feed `/home/signalss/a71/UniXNU/out/feeds/
mu_basecore-8f10084c` for the compiled source (see §1 path finding).

## Verdict (reconcile, 1 line)

**Same site, source drift: FD10 was compiled from the feed source where
`BuildResourceDescriptorHob`'s `ASSERT (Hob != NULL);` is Hob.c:169;
HOBPOOL's 170 is the same line in the newer snapshot/live a71 tree
(+1 `#include <Guid/ZeroGuid.h>` inserted before it) — not a macro-header
line offset and not a second site.**

## 1. Source truth — exact ASSERT line, expression, enclosing function

Path finding (probe log): no `MdePkg/Library/BaseHobLib/HobLib.c` exists
in feed, snapshot, or live trees (only `BaseHobLibNull` and
Pei/Dxe/DxeCore `HobLib.c`, basename ≠ binary literal `Hob.c`). Actual
SEC file (basename `Hob.c`, PrePiHobLib linked into SEC per HOBPOOL §1):

- Feed (compiled): `/home/signalss/a71/UniXNU/out/feeds/mu_basecore-8f10084c/EmbeddedPkg/Library/PrePiHobLib/Hob.c`
  (967 lines, sha256 `fa94f385…56f73`)
- Snapshot: `tmp/phase-fd10/uefi/Mu_Basecore/EmbeddedPkg/Library/PrePiHobLib/Hob.c`
  (996 lines, sha256 `93ef2e5e…66b62`; live a71 tree identical hash)

Feed verbatim (first `Hob != NULL` assert in file):

```
159: BuildResourceDescriptorHob (
160:   IN EFI_RESOURCE_TYPE            ResourceType,
161:   IN EFI_RESOURCE_ATTRIBUTE_TYPE  ResourceAttribute,
162:   IN EFI_PHYSICAL_ADDRESS         PhysicalStart,
163:   IN UINT64                       NumberOfBytes
164:   )
165: {
166:   EFI_HOB_RESOURCE_DESCRIPTOR  *Hob;
167:
168:   Hob = CreateHob (EFI_HOB_TYPE_RESOURCE_DESCRIPTOR, sizeof (EFI_HOB_RESOURCE_DESCRIPTOR));
169:   ASSERT (Hob != NULL);
170:   if (Hob == NULL) {
171:     return;
172:   }
```

Enclosing function: **`BuildResourceDescriptorHob`** (not GetHobList /
generic BuildHob). Snapshot verbatim is line-for-line identical context
shifted +1: CreateHob at 169, `ASSERT (Hob != NULL);` at **170**,
`if (Hob == NULL) {` at 171. Preceding-line and following-line identity
proves same site; next feed assert (210, `BuildResourceDescriptorV2`)
is a different function and has no SECASSERT binary site.

All `ASSERT (Hob != NULL);` lines — feed vs snapshot vs binary
(SECASSERT 75-site census, Hob subset):

| Feed (compiled) site | Snapshot line | In FD10 binary? |
|---|---|---|
| 169 `BuildResourceDescriptorHob` | 170 | yes, imm 169 (§3) |
| 210 `BuildResourceDescriptorV2` | 210 (rewritten `…2Hob`, assert under `if`) | no site |
| 451 `BuildModuleHob` | 484 | yes |
| 503 `BuildGuidHob` | 536 | yes |
| 574 `BuildFvHob` | 607 | yes |
| 609 `BuildFv2Hob` | 642 | yes |
| 654 `BuildFv3Hob` | 687 | yes |
| 713 `BuildCpuHob` | 746 | yes |
| 754 `BuildStackHob` | 787 | yes |
| 838 `BuildMemoryAllocationHob` | 867 | yes |

Feed list `[169,210,451,503,574,609,654,713,754,838]`; snapshot list
`[170,210,484,536,607,642,687,746,787,867]` (harness live-parsed).
Offset starts at +1 and grows (+33 by the module site) as the snapshot
tree drifts (V2→2Hob rewrite etc.). Cause of the first +1, diff-proven:
snapshot line 24 adds `#include <Guid/ZeroGuid.h>` (feed lines 20-23 end
at `MemoryAllocationHob.h`, blank 24) — the only change before line 169.

## 2. ASSERT macro semantics — `__LINE__` at invocation, not header line

`MdePkg/Include/Library/DebugLib.h`, identical relevant lines in feed
and snapshot (their diff is only post-line-681 `DUMP_HEX`):

```
87:  // Default is use the to compiler provided __LINE__ macro value. …
96: #define DEBUG_LINE_NUMBER  __LINE__
361: #define _ASSERT(Expression)  DebugAssert (__FILE_NAME__, DEBUG_LINE_NUMBER, DEBUG_EXPRESSION_STRING (Expression))
405: #define ASSERT(Expression)        \
409:           _ASSERT (Expression);     \
```

So the compiled line argument is the __LINE__ virtual location of the
`ASSERT(...)` invocation in Hob.c (default, line 96; lines 87-92 note
DEBUG_LINE_NUMBER could be predefined to a fixed value — no evidence
of that here: binary lines track per-site feed Hob.c lines 169…838,
not one fixed/header line such as DebugLib.h:409). Macro-header-offset
hypothesis rejected; the 169↔170 delta is Hob.c file drift (§1).

## 3. Binary truth — strings counts, compiled immediate 169

Whole-FD counts = SEC TE counts (TE is inside FD10; harness checks both):

| Literal | FD | TE | Note |
|---|---|---|---|
| `Hob.c(169)` | 0 | 0 | line is `%d`, not a literal |
| `Hob.c(170)` | 0 | 0 | idem |
| `Hob.c` | 1 | 1 | @FD `0xa77c` / TE `0xa624` |
| `Hob != ((void *) 0)` | 1 | 1 | NULL macro-expanded (SECASSERT) |
| `Hob != NULL` | 0 | 0 | source form absent |
| `ASSERT [%a] %a(%d): %a` | 1 | 1 | DebugLib format |

Compiled immediate at the SECASSERT site VA `0x9fc025b4` (DebugAssert
call, TE+0x245c; `logs/phase-hobline-binary2.log` capstone slice,
harness re-decodes stdlib-only):

```
0x9fc025a4: adrp x0, 0x9fc0a000   ; 40000090
0x9fc025a8: add  x0, x0, #0x77c   ; 00f01d91  -> 0x9fc0a77c = TE+0xa624 "Hob.c"
0x9fc025ac: mov  w1, #0xa9        ; 21158052  -> imm 169 (0xa9), x1 = line arg
0x9fc025b0: mov  x2, x20          ; e20314aa  (expr literal reg, count x1 above)
0x9fc025b4: bl   0x9fc03ff4       ; 90060094  DebugAssert (SECASSERT TE+0x3e9c)
```

**Binary line = 169.** Neighbour corroboration: next site decodes
`mov w1,#0x2d8` = 728 = SECASSERT `ArmMmuLibCore.c(728)`.

## 4. Reachability restate (HOBPOOL numbers) + photo row

Pool = `DXE Heap` segment (HOBPOOL §1-2, harness recomputed live from
snapshot `MemoryMapLib.c:109`): addr `0x9A917000`, length **`0x12E9000`**.
FD10 bottom-up HOB-list demand **`0x1618`** (64 PHIT+END + 504 fixed +
48×87 resource + 48×19 alloc descriptors; 89 desc total):

```
list-only margin: 0x12E9000 - 0x1618                          = 0x12E79E8
joint margin:     0x12E9000 - 0x1618 - 0x960 - 0x981000       = 0x966088
                  (modelled top-down bytes+HOBs per HOBPOOL §2)
```

**Dead confirmed: YES** (failing unreachable on FD10). `CreateHob`'s
guard (`FreeMemory < HobLength -> NULL`, feed Hob.c:124-126) never
trips at 0x1618 B demand against a 0x12E9000 segment (joint margin
0x966088 > 0). If it ever did on other inputs, debug form is the
corrected line below (deadloop), release silently skips the record
(HOBPOOL §3 behavior stands; only its `(170)`/`NULL` text was wrong).

Photo-match row (exact line to match; SECASSERT §4 top candidate,
silent predecessor since heap locate):

```
ASSERT [Sec] Hob.c(169): Hob != ((void *) 0)
```

The `(170)` / `Hob != NULL` form cannot be produced by this FD10
binary: immediate is 169 and NULL is expanded in the literal.
Predecessor: silent (no SEC DEBUG line in this window).

## 5. Harness / seed / logs

- `scripts/test-hobline.py` — stdlib only, 34 asserts. Live-reads feed
  + snapshot Hob.c (lines/context/lists/ZeroGuid delta), feed+snapshot
  DebugLib.h tokens (96/361/405), FD10 sha/size, SEC TE extraction,
  whole-FD+TE string counts, hand-decoded adrp/add file arg + MOVZ
  immediate + bl target at the site, source==binary equality,
  HOBPOOL pool arithmetic (snapshot descriptor parse, fallback-labelled
  aggregates if absent), exact photo row. PASS live + post-cleanup.
- Seed `--seed`: copies feed Hob.c to `tmp/phase-hobline/seed-Hob.c`,
  inserts one blank line before the ASSERT (flips tmp copy __LINE__
  169→170); source==binary assert FAILs rc1 (1 fail); copy removed.
- Logs: `logs/phase-hobline-probe.log`, `-source.log`, `-source2.log`,
  `-heads.log`, `-diff.log`, `-paths.log`, `-debugmacro.log`,
  `-debugmacro2.log`, `-binary.log`, `-binary2.log` (probes/disasm),
  `-harness.log`, `-seed.log`, `-harness-postclean.log`, `-cleanup.log`.

## Cleanup

Scratch only `tmp/phase-hobline/`; deleted before finish, verified
absent, harness re-run PASS post-cleanup. No device ops, no Mu edits,
no git. Deliverables only this audit, `scripts/test-hobline.py`, and
`logs/phase-hobline-*.log`.
