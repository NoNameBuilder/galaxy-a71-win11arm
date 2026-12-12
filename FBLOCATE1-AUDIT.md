# FBLOCATE1 audit — `Display Reserved`/`Display_Reserved` call-site contexts

Lane FBLOCATE1 (LIGHT, read-only). Host-only static grep/read, Python
stdlib, `nice -n 10`, ≤45 s/run. No builds, no QEMU/emulation, no
device/flash, no network. Scratch only `tmp/phase-fblocatel1/` (seed
copy there during seeded run, deleted in-run, verified absent at end).
Logs: `logs/phase-fblocatel1-*.log`. Scoped uefi tree read-only
(hash spot before/after in harness; never written).

**VERDICT: `FBLOCATE-SITES-NAMED`** — 6 sites (3 space + 3 underscore)
in 3 files, each a space→underscore pair into one out-struct, return
value discarded at every site, handling indirect via post-call field
checks. Underscore sites: 3, NOT_FOUND-by-construction vs the space
descriptor (string evidence only, §3). Descriptor (`Display Reserved`,
`0x9C000000` + `0x01800000`) MATCHES in all FDs per FB1 (not re-parsed
here).

## Read-first sources (quoted)

- `LOCATEBYNAME1-AUDIT.md:117-118` site table: `Display Reserved` x3 —
  `FrameBufferSerialPortLib.c:228`; `SimpleFb.c:97`; `Sec.c:29` —
  and `Display_Reserved` x3 — `FrameBufferSerialPortLib.c:229`;
  `SimpleFb.c:98`; `Sec.c:30` (full prefix
  `Silicon/Silicium/SiliciumPkg/...` each).
- `FB1-AUDIT.md:52-64`: `Display Reserved` x1 in all 4 FDs (orig/FD2
  idx12, FD16/FD17 idx30), Address `0x9C000000`, Length `0x01800000`,
  byte-identical 72 B record; `:96` source
  `{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES,
  SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN}` at `MemoryMapLib.c:50`
  (live re-read §3).
- `NAMELOOKUP1-AUDIT.md:108-128` / live helper
  `Silicon/Silicium/SiliciumPkg/Library/MemoryMapHelperLib/MemoryMapHelper.c:21-33`:
  first-match loop, `AsciiStriCmp` mismatch `continue` (:23-25), copy
  only on match (:28), `return EFI_SUCCESS` (:30) in-loop,
  `return EFI_NOT_FOUND;` (:33) with out-param unwritten.

Hash spot (sha256, pinned live in harness, stable before/after):
`Sec.c` `9977edb1…8754` (matches LOCATEBYNAME1 pin); `SimpleFb.c`
`926136fb…a05d6`; `FrameBufferSerialPortLib.c` `85e7dba5…ab7fe`;
`MemoryMapHelper.c` `ec9c5e0f…5c79`; `MemoryMapLib.c` (a71Pkg)
`3f4872e5…de99`; `Sec.inf` `0d4a9f6a…392`; `SimpleFbDxe.inf`
`46a6ebe2…ff53`; `FrameBufferSerialPortLib.inf` `1f396141…2722`;
`SiliciumPkg.dsc.inc` `8938eec2…8232`.

## Task 1 — per-site context (±12 lines, live re-read)

Common pattern at all 6 sites: consecutive bare statements
`LocateMemoryRegionByName ("Display Reserved", &X);` then
`LocateMemoryRegionByName ("Display_Reserved", &X);` — **return value
discarded at all 6** (no `Status =`, no `EFI_ERROR`, no `if` on the
site lines; harness asserts). Handling is only the post-pair field
check quoted per file below.

### Pair A — SEC: `Sec.c:29` space + `Sec.c:30` underscore

`Silicon/Silicium/SiliciumPkg/Sec/Sec.c:17-42` (±12 union of 29/30):

```c
#include <Library/HobLib.h>

#include "Sec.h"

#ifndef MDEPKG_NDEBUG
STATIC
VOID
ClearFrameBuffer (VOID)
{
  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;

  // Locate "Display Reserved" Memory Region
  LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);
  LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);

  // Clear Memory Region
  if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {
    ZeroMem ((VOID *)FrameBufferRegion.Address, FrameBufferRegion.Length);
  }
}

STATIC
VOID
PrintFirmwareVersion (VOID)
{
  // Clear Frame Buffer
```

- Return handling: both returns discarded. Guard (:33) requires
  `Address != 0 && Length != 0`; else silent fall-through — `void`
  function returns, caller `PrintFirmwareVersion` (:40-43) continues.
  No `EFI_ERROR`/`EFI_NOT_FOUND` branch, no debug print on miss.
- Base/size use: both used — `ZeroMem(Address, Length)` (:34) clears
  the full descriptor length. No size-floor check; trusts descriptor.
- Module class: **SEC** — `Sec.inf:13` `MODULE_TYPE = SEC`,
  `BASE_NAME = Sec` (:11). Whole helper is debug-only
  (`#ifndef MDEPKG_NDEBUG` :21), callee of `PrintFirmwareVersion`.

### Pair B — DXE GOP driver: `SimpleFb.c:97` space + `SimpleFb.c:98` underscore

`Silicon/Silicium/SiliciumPkg/Drivers/SimpleFbDxe/SimpleFb.c:85-110`:

```c
};

EFI_STATUS
GetFrameBufferInfos (
  OUT EFI_PHYSICAL_ADDRESS *BaseAddress,
  OUT UINT32               *Width,
  OUT UINT32               *Height,
  OUT UINT32               *ColorDepth)
{
  EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;

  // Locate "Display Reserved" Memory Region
  LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);
  LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);

  // Verify Frame Buffer Region
  if (!FrameBufferRegion.Address) {
    DEBUG ((EFI_D_ERROR, "Failed to Locate \"Display Reserved\" Memory Region!\n"));
    return EFI_NOT_FOUND;
  }

  // Get Frame Buffer Details
  *Width      = FixedPcdGet32 (PcdFrameBufferWidth);
  *Height     = FixedPcdGet32 (PcdFrameBufferHeight);
  *ColorDepth = FixedPcdGet32 (PcdFrameBufferColorDepth);

```

- Return handling: both returns discarded. Guard (:101) checks
  **Address only** (not Length): `DEBUG` (:102) + `return
  EFI_NOT_FOUND` (:103). Caller `RegisterFrameBuffer` (:269-272,
  live): `Status = GetFrameBufferInfos (...); if (EFI_ERROR (Status))
  { return Status; }` — entry-point failure, GOP install at :293
  (`InstallMultipleProtocolInterfaces ... &gEfiGraphicsOutputProtocolGuid`)
  unreachable. No fallback GOP/base.
- Base/size use: **base only**. `*BaseAddress =
  FrameBufferRegion.Address` (:120); `FrameBufferRegion.Length`
  occurs x0 in the whole file (harness-asserted). Downstream GOP
  programming: `FrameBufferBase = BaseAddress` (:168) but
  `FrameBufferSize = Width * Height * (ColorDepth / 8)` (:169) from
  PCDs, never compared vs descriptor `0x01800000`; only resolution
  floor (:112 `*Width < 640 || *Height < 475` → `EFI_UNSUPPORTED`).
- Module class: **DXE_DRIVER** — `SimpleFbDxe.inf:5`
  `MODULE_TYPE = DXE_DRIVER`, `ENTRY_POINT = RegisterFrameBuffer` (:7).

### Pair C — BASE SerialPortLib: `FrameBufferSerialPortLib.c:228` space + `:229` underscore

`Silicon/Silicium/SiliciumPkg/Library/FrameBufferSerialPortLib/FrameBufferSerialPortLib.c:216-241`:

```c
    if (CurrentPosition->XPos >= MaxPosition.XPos) {
      AdvanceNewLine (FbBase, FbLength, CurrentPosition, MaxPosition);
    }
  }

EFI_STATUS
GetFrameBufferMemory (
  OUT EFI_PHYSICAL_ADDRESS *Base,
  OUT UINT64               *Length)
{
  EFI_MEMORY_REGION_DESCRIPTOR FbRegion;

  // Locate "Display Reserved" Memory Region
  LocateMemoryRegionByName ("Display Reserved", &FbRegion);
  LocateMemoryRegionByName ("Display_Reserved", &FbRegion);
  if (!FbRegion.Address && !FbRegion.Length) {
    return EFI_NOT_FOUND;
  }

  // Pass Frame Buffer Memory
  *Base   = FbRegion.Address;
  *Length = FbRegion.Length;

  return EFI_SUCCESS;
}

UINTN
```

- Return handling: both returns discarded. Guard (:230) is
  **both-zero**: `if (!FbRegion.Address && !FbRegion.Length) { return
  EFI_NOT_FOUND; }` (:231) — a half-zero struct would pass. Caller
  `SerialPortWrite` (:252-255, live): `Status =
  GetFrameBufferMemory (&FbBase, &FbLength); if (EFI_ERROR (Status))
  { return 0; }` — zero bytes written, output silently dropped, no
  fallback console.
- Base/size use: both forwarded (:235-236). Length used only as
  cursor-storage offset `FbBase + FbLength - sizeof (...)` in
  `GetFbPositions` (:146); drawing uses `FbBase` pixels and
  compile-time `FB_WIDTH*FB_HEIGHT*FB_BPP` (:117). No minimum-size
  check vs required frame size.
- Module class: **BASE library, `LIBRARY_CLASS = SerialPortLib`**
  (`FrameBufferSerialPortLib.inf:5,7`) — phase-agnostic, linked
  wherever `SerialPortLib` resolves. DSC mapping is DEBUG-only:
  `SiliciumPkg.dsc.inc:161-162` `!if $(TARGET) == DEBUG` →
  `SerialPortLib|.../FrameBufferSerialPortLib.inf`; release uses
  `BaseSerialPortLibNull` (:165), so this consumer is compiled in
  DEBUG target only (static DSC evidence).

## Task 2 — name-variant split

| Literal searched | Sites | Descriptor match |
|---|---|---|
| `"Display Reserved"` (space, `0x20`) | 3: `Sec.c:29`, `SimpleFb.c:97`, `FrameBufferSerialPortLib.c:228` | exact = descriptor name |
| `"Display_Reserved"` (underscore, `0x5F`) | 3: `Sec.c:30`, `SimpleFb.c:98`, `FrameBufferSerialPortLib.c:229` | differs at char 7 |

Descriptor exact (live): `Platforms/Samsung/a71Pkg/Library/MemoryMapLib/MemoryMapLib.c:50`:
`{"Display Reserved", 0x9C000000, 0x01800000, AddMem, MEM_RES, SYS_MEM_CAP, Reserv, WRITE_THROUGH_XN},`
(FB1: same record in all FDs, idx12→30.)

Helper compare is exact-string (`AsciiStriCmp`, case-insensitive
only): mismatch → `continue`; exhaust → `return EFI_NOT_FOUND;`
(:33, out-param unwritten). **Underscore sites (3) are therefore
NOT_FOUND-by-construction against the space descriptor** — stated
from literal-vs-descriptor strings and helper lines only, no runtime
claim. Pair consequence (string logic): space call writes the
descriptor, underscore call then matches nothing and writes nothing,
so the first result survives both statements; the pair would hit
either spelling if a tree's descriptor used underscore (none does,
per FB1/source :50). No site searches underscore first.

Latent gap (all 3 pairs): out-struct locals are declared
uninitialized (`Sec.c:26`, `SimpleFb.c:94`,
`FrameBufferSerialPortLib.c:225`, harness-checked Sec) and the
helper writes only on match (:28) — if neither spelling matched,
each post-pair guard would read indeterminate fields. With the
current space descriptor the space call always populates it (static
evidence; not a runtime test).

## Task 3 — consumer module class summary

| Pair (files) | Class | On NOT_FOUND (both miss) | Boot/display priority |
|---|---|---|---|
| `Sec.c:29-30` | SEC (`Sec.inf:13`) | silent skip of FB clear; boot continues (debug-only helper) | cosmetic only |
| `SimpleFb.c:97-98` | DXE_DRIVER GOP (`SimpleFbDxe.inf:5`) | `EFI_NOT_FOUND` from `RegisterFrameBuffer`; no GOP protocol installed | **display priority: GOP absent** |
| `FrameBufferSerialPortLib.c:228-229` | BASE `SerialPortLib`, DEBUG-target only (`dsc.inc:161-162`) | `SerialPortWrite` returns 0; framebuffer console output dropped | debug-output only |

With descriptor present (FB1, all FDs): space call populates
base `0x9C000000`/size `0x01800000` at all 3 pairs; underscore call
is a no-op non-write. Size is validated nowhere: SEC trusts full
Length for `ZeroMem`, SimpleFb ignores Length (GOP size from PCDs),
FBSerial uses Length only for cursor offset — a shrunken descriptor
would pass all three guards if Address ≠ 0 (code evidence).

## Verdict

`FBLOCATE-SITES-NAMED` — basis: 6 sites (3 space + 3 underscore,
paired in `Sec.c:29-30`, `SimpleFb.c:97-98`,
`FrameBufferSerialPortLib.c:228-229`), returns discarded x6,
per-class NOT_FOUND handling above (SEC silent-skip / DXE entry
failure-no-GOP / BASE zero-byte-drop), underscore x3
NOT_FOUND-by-construction vs `MemoryMapLib.c:50` space descriptor,
classes SEC / DXE_DRIVER / BASE-SerialPortLib(DEBUG-only) from INF
+ DSC lines. Gaps: uninitialized-out-struct latent read if both
spellings miss; no descriptor-size validation at any site.

## Harness

`scripts/test-fblocatel1.py` (stdlib only, `nice -n 10`, ≤30 s):
live re-read asserts exact site/guard/use lines (actuals above),
return-discarded at x6, `SimpleFb.c` Length count x0 / Sec x2 /
FBSerial x2, helper :23/:28/:30/:33 tokens, descriptor :50 exact,
INF/DSC class tokens, pinned sha256 of 9 files stable before/after,
prior-audit + this-audit tokens. Seed `--seed`: copies `Sec.c` to
`tmp/phase-fblocatel1/seedtree/`, flips `"Display Reserved"` →
`"Display Reserveq"` (L29), same site checks → FAIL rc1 by design;
seed scratch removed in-run, prod hashes untouched.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-fblocatel1.py` | PASS rc0 (pre-cleanup) | `logs/phase-fblocatel1-harness.log` |
| `nice -n 10 python3 scripts/test-fblocatel1.py --seed` | FAIL as required rc1 | `logs/phase-fblocatel1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-fblocatel1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL as required rc1 | `logs/phase-fblocatel1-seed-postcleanup.log` |

Cleanup: `tmp/phase-fblocatel1/` deleted entirely at end, verified
absent (`logs/phase-fblocatel1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-fblocatel1.py`,
`logs/phase-fblocatel1-*.log`. No other files changed; no flash/
device test performed (static grep evidence only).
