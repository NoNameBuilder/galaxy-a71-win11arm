# BUGLESSLANE2-AUDIT — FD18 patch stack applies on copies (live-target proof)

Lane BUGLESSLANE2 round 2. LIGHT host-only, NO builds, NO device/flash,
NO QEMU/network. Python stdlib + system `patch` on scratch copies only,
`nice -n 10`, timeout 10 s/patch. Scratch ONLY `tmp/phase-buglesslane2/`
(cleaned, verified absent at end). Logs `logs/phase-buglesslane2-*.log`.
Harness `scripts/test-buglesslane2.py`. Original trees read-only source;
never edited in place (harness re-hashes sources+patches before/after).

## Verdict

`BUGLESSLANE2-7OF8-CLEAN-HEAPFIX-REJECT` — on pristine live targets,
7 of 8 patches apply rc0 (`--fuzz=0`); `memmap-heap-fix` rejects rc1 in
the simplified reserved2-first stack (its fwregions precondition is
absent from this 8-patch set, expected per quoted audits below).
D3-before-reserved2 rejects rc1 (order dependence proven); D1-first
rc0 (independence proven). gpu-v2 post-copy sha MATCHES FD18BUILD1.

## 1. Target map (diff headers verbatim, live source sha256)

Strip level: every header is `a/<rel>` / `b/<rel>`; copies preserve
`<rel>` under the scratch tree root and apply is `patch -p1` (strip 1).
Distinct live target files: **4** (MemoryMapLib.c, Sec.c,
MemoryInitPei.c, a71-merged9.dsl).

| patch (size B, live sha256 = pin MATCH) | diff headers verbatim | hunk(s) verbatim | live source target (full path) | source size / sha256 |
|---|---|---|---|---|
| `patches/a71pkg-memmap-reserved2.patch` 3579 `9a560660440c4405f981ab30332422380862f248073d2899990722028f380b67` | `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` / `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `@@ -33,14 +33,40 @@` | `/home/signalss/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c`; hakios copy `/home/signalss/a71/hakios-devices/a71/uefi/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` (same sha, harness-asserted) | 9123 / `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| `patches/memmap-heap-fix.patch` 1282 `aefa63a1627be680f698fa01b7ec878b886b55d5fa3b4535e153b56a7d187975` | `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` / `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `@@ -94,7 +94,13 @@` | same MemoryMapLib.c paths as reserved2 | 9123 / `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| `patches/sec-heap-lookup-fix.patch` (D1) 1777 `daa822eb96f2035963734a04c401fb6e7537928941bbb0278b25f6ac79a574df` | `--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` / `+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | `@@ -55,19 +55,21 @@` | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` (hakios-devices skeleton has no Sec.c on disk; uefi tree is the hakios-copy equivalent, BUGLESSLANE1:39-44) | 5158 / `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| `patches/silicbug1-d2-framebuffer-zero.patch` (D2) 1847 `bf5515f73a4c9b2e9d27ae4771ba370a3241f2cced340b3c8573052a5d639792` | `--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` / `+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | `@@ -23,14 +23,17 @@` | same Sec.c path | 5158 / `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| `patches/silicbug1-d3-dram-unique.patch` (D3) 4033 `8465883d5f22ca386bc55af40efa7d86428fe94241db3b5a264b9696f4c5131f` | `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` / `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@` | same MemoryMapLib.c paths | 9123 / `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| `patches/silicbug1-d4-qtimer-skipdebug.patch` (D4) 3035 `1ee90d79a54f715a461bf2541083c572cfd75ab0c3ed50d23246e78d6a6d0828` | `--- a/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` / `+++ b/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c`; `--- a/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` / `+++ b/Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` | `@@ -63,6 +63,9 @@`, `@@ -101,7 +101,7 @@` | `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Library/MemoryInitPeiLib/MemoryInitPei.c` + MemoryMapLib.c paths above | 4891 / `dced274a5e31484b647e643fa255439a9a6f6eb5fc210671233614ed80ef2edb`; 9123 / `3f4872e58797ac920d0434f882d81a8a71a968064823d51ec38b9b599cbfde99` |
| `patches/silicbug1-d5-sec-deadloop.patch` (D5) 1978 `dc3bfb45656599deeda087529878609db252a92ed7baeca671770e0a7c24b055` | `--- a/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` / `+++ b/Silicon/Silicium/SiliciumPkg/Sec/Sec.c` | `@@ -103,6 +103,7 @@`, `@@ -117,6 +118,7 @@`, `@@ -129,6 +131,7 @@`, `@@ -145,6 +148,7 @@`, `@@ -152,6 +156,7 @@` | same Sec.c path | 5158 / `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754` |
| `patches/merged10-gpu0-crs-v2.patch` (gpu-v2) 1732 `44f75e77dc742a21e780620a99c70dd2056629131a338eaa0ff18422c95f13bc` | `--- a/acpi/merged9/a71-merged9.dsl` / `+++ b/acpi/merged9/a71-merged9.dsl` | `@@ -1036,6 +1036,14 @@` | `/home/signalss/galaxy-a71-win11arm/acpi/merged9/a71-merged9.dsl` (repo DSL; FD18BUILD1 scratch copy was `tmp/phase-fd18build1/acpi/merged9/a71-merged9.dsl`, FD18BUILD1:53) | 161533 / `c7941fae9d382711816e70bd0b2888daca10750466f052c438eee56c7bfe435b` |

Shared-file note: reserved2, heap-fix, D3, D4 all touch
MemoryMapLib.c (reserved2 @@~33, heap-fix @@~94, D3 @@~45/66,
D4 QTIMER @@~101 pristine); D1/D2/D5 share Sec.c at disjoint
regions (~55, ~23, ~103+).

## 2. Copy + apply (main order, fuzz=0, never forced)

Form per invocation: `nice -n 10 patch --batch --fuzz=0 -p1 -d <scratch-tree> -i <patch>`
(timeout 10 s). Order: reserved2 → memmap-heap-fix → D1 → D2 → D3 →
D4 → D5 on the uefi-target copy tree; gpu-v2 separately on its DSL
copy tree. Full stdout in `logs/phase-buglesslane2-harness.log`.

| # | patch | rc | fuzz | result verbatim (key lines) |
|---|---|---|---|---|
| 1 | reserved2 | 0 | 0 | `patching file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` (clean) |
| 2 | memmap-heap-fix | **1** | 0 | `Hunk #1 FAILED at 94.` / `1 out of 1 hunk FAILED -- saving rejects to file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c.rej` |
| 3 | D1 | 0 | 0 | `patching file Silicon/Silicium/SiliciumPkg/Sec/Sec.c` (clean) |
| 4 | D2 | 0 | 0 | `patching file Silicon/Silicium/SiliciumPkg/Sec/Sec.c` (clean) |
| 5 | D3 | 0 | 0 | `patching file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` (clean, post-reserved2) |
| 6 | D4 | 0 | 0 | `Hunk #1 succeeded at 127 (offset 26 lines).` (MemoryMapLib QTIMER hunk; MemoryInitPei hunk clean) |
| 7 | D5 | 0 | 0 | 5 hunks `succeeded at 108/123/136/153/161 (offset 5 lines).` ×5 (text `offset 5 lines`) |
| 8 | gpu-v2 | 0 | 0 | `patching file acpi/merged9/a71-merged9.dsl` (clean, separate tree) |

Extra probe (harness `heapprobe` tree, reserved2 then heap-fix with
default fuzz, i.e. fuzz factor 2): rc1, same
`Hunk #1 FAILED at 94.` — fuzz does not save it; the removed line
`{"DXE Heap Upper", 0x9A917000, 0x012E9000, ...}` is absent pristine
(count x0; pristine has `{"DXE Heap", ...}` x1). No `--force` used.

## 3. Dependence proof

Dependence tree (fresh pristine copies, `--fuzz=0`):

| probe | rc | verbatim |
|---|---|---|
| D3 BEFORE reserved2 | **1** | `Hunk #1 FAILED at 45.` + `Hunk #2 FAILED at 66.` / `2 out of 2 hunks FAILED` → order dependence on reserved2 PROVEN |
| D1 first (after D3 reject, Sec.c pristine) | 0 | `patching file Silicon/Silicium/SiliciumPkg/Sec/Sec.c` clean |
| reserved2 after D1 | 0 | `patching file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c` clean |

Per-patch independence from header targets: D1/D2/D5 touch only
Sec.c (disjoint from reserved2's MemoryMapLib.c) — independent of
reserved2 order (D1-first probe rc0; D5 offset +5 is same-file
D1/D2 inserts, not reserved2). D4 MemoryInitPei.c hunk independent
of reserved2; its MemoryMapLib.c QTIMER hunk content-independent
of reserved2 but offset +26 lines by reserved2's +26 lines.
D3 and heap-fix are MemoryMapLib.c-dependent: D3 on reserved2
(proven above); heap-fix on the fwregions split
(`DXE Heap Upper` context), which is NOT in this 8-patch set and
is not created by reserved2 — hence rc1 both with fuzz=0 and
default fuzz. gpu-v2 (DSL only) fully independent/separate.

## 4. Final-state spot checks vs FD18BUILD1 claims

Post-apply sha256 (main/gpu copy trees, harness-asserted):

| target copy | size B | post sha256 | FD18BUILD1 claim | verdict |
|---|---|---|---|---|
| MemoryMapLib.c | 11114 | `be9fc8a7e1be52d587a0c8d48ef62549f797f2a4a558944f7f1705a823598814` | `0fec3c1dddaa59301ac6a8257fed835cda918979a527e48e9083c7bfe435b` (FD18BUILD1:41) | DRIFT expected: FD18 ran full canonical stack (msa/fwregions/reserved/modem/heap-fix…); this lane runs only the 8 named patches and heap-fix rejected |
| Sec.c | 5469 | `6c33400b7cc74595b11aadf79353fe12d27950ae2ba8e00c0d14bb7af39ad688` | `61108ddc405bc507bdfad1e0b68078718e26e4e3ed31073a3601e5d9db3c980b` (FD18BUILD1:47) | DRIFT explained: FD18BUILD1:43-47 scratch-only D2 fix `EFI_SUCCESS (Status)` -> `!EFI_ERROR (Status)`; patch verbatim here keeps `EFI_SUCCESS (Status)` x1, `!EFI_ERROR (Status)` x0 |
| MemoryInitPei.c | 5110 | `6a225a3feb4cb50e5f6c4ceedbeffdb2b0ee8629fb34e1b047cbce0c3cdd845c` | (no sha quoted) | — |
| a71-merged9.dsl | 162122 | `92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4` | `92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4` (FD18BUILD1:53) | **MATCH** exact |

Marker counts post-apply (copies): D3 names in MemoryMapLib.c —
`"DRAM Above Kernel",` x1, `"DRAM Above Kernel 2",` x1,
`"DRAM Above Kernel 3",` x1, `"DRAM Above Kernel 4",` x1,
`"DRAM Above Kernel 5",` x1, `"DRAM Above Payload",` x1,
`"DRAM Above Payload 2",` x1 (addr-anchored counts in harness).
D4 QTIMER line verbatim:
`{"QTIMER", 0x17C00000, 0x00100000, AddDev, MMAP_IO, UNCACHEABLE, MmIO, NS_DEVICE},`
x1; old length `0x00110000` x0 in file. (Task text `0x100000` =
patch literal `0x00100000` here.) D1 guard verbatim tokens:
`UefiMemoryRegion = {0}` x1, `EFI_ERROR (Status) ||` x1;
D2 `FrameBufferRegion = {0}` x1, `EFI_SUCCESS (Status)` x1;
D5 `CpuDeadLoop ();` x5; D4 `Overlap!` x2 in MemoryInitPei.c.
Matches FD18BUILD1:39-41 G6 token claims for D1-D5 (except the
documented D2 scratch-fix token) and PATCHSTACK1 C-stack rc0s.

Heap note: `"DXE Heap",` x1 post-apply is the pristine line
(pristine x1, heap-fix rejected) — NOT heap-fix evidence.

## 5. Failures table (rc!=0 / fuzz>0 / reject — never forced)

| patch | target | fuzz | failed hunk header(s) verbatim | stdout verbatim |
|---|---|---|---|---|
| memmap-heap-fix | Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c | 0 (also default-2 probe rc1) | `@@ -94,7 +94,13 @@` | `Hunk #1 FAILED at 94.` / `1 out of 1 hunk FAILED -- saving rejects to file Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c.rej` |
| D3 (dependence probe only) | Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c | 0 | `@@ -45,14 +45,14 @@`, `@@ -66,7 +66,7 @@` | `Hunk #1 FAILED at 45.` / `Hunk #2 FAILED at 66.` / `2 out of 2 hunks FAILED` |

No other rejects. Offsets (D4 `offset 26 lines`, D5 `offset 5 lines`
×5) are exact-context shifts at fuzz=0, not failures.
Heap-fix precondition quoted: FD17HAKIOS1:62 `APPLIES (in canonical
sequence; alone on pristine it would be NO-OP)`; BUGLESSLANE1:49
`ABSENT pristine (expected: post-fwregions split)`; FD18BUILD1:35
full-stack order places heap-fix after fwregions/modem. This lane's
pristine+reserved2-only context therefore cannot reproduce its
FD18 rc0 — precondition drift, patch sha itself MATCH (§1).

## Harness

`scripts/test-buglesslane2.py` (stdlib, ≤60 s): re-runs copy+apply
in its own scratch `tmp/phase-buglesslane2/` (main, gpu, heapprobe,
depend trees), asserts 8 patch pins+headers, 4 source pins
(hakios MemoryMapLib.c == uefi pristine), pristine heap
precondition, main rc table (reserved2 0, heap-fix 1, D1-D5 0,
gpu-v2 0), D4/D5 offset texts, heap default-fuzz probe rc1,
depend D3-before rc1 hunks 45/66 + D1-first rc0 + reserved2 rc0,
`.rej` sets (main/depend: MemoryMapLib.c.rej only), post shas
(§4 incl. `92f0bd22941d82b1e6e20f59ace960b432609541d88c1961c02658ec7298abd4`),
D1/D2/D3/D4/D5/gpu markers, audit tokens; sources+patches
re-hashed after (unchanged). `--seed` flips D4 QTIMER
`0x00100000` -> `0x00110000` in a patch copy under
`tmp/phase-buglesslane2/seed/` -> marker FAIL rc1 (seed dir
self-removed). Default run removes scratch; post-cleanup run ->
PASS rc0, scratch absent.

Evidence: `logs/phase-buglesslane2-harness.log` (PASS),
`logs/phase-buglesslane2-seed.log` (seed FAIL rc1),
`logs/phase-buglesslane2-cleanup.log` (scratch deleted, verified
absent), `logs/phase-buglesslane2-harness-postcleanup.log`
(PASS rc0). Deliverables only: this audit,
`scripts/test-buglesslane2.py`, `logs/phase-buglesslane2-*.log`.
Scratch `tmp/phase-buglesslane2/` deleted, verified absent.
