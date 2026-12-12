# SECFB1 audit — Sec.c FB locate + print + heap lookup, live deep read (lines 1-120)

Lane SECFB1 (LIGHT, read-only). Python stdlib read only, `nice -n 10`,
≤30 s/run. No builds, no device/flash, no QEMU/network. Scratch only
`tmp/phase-secfb1/` (seed copy there in `--seed` run, deleted in-run;
dir removed at end, verified absent). Logs: `logs/phase-secfb1-*.log`.
Trees read-only (Sec.c sha256 spot before/after in harness).

**VERDICT: `SECFB-SECC-NAMED`** — live Sec.c confirms FB pair :29-30,
print :40-49, heap pair :62-63, execution order in `SecMain`:
`PlatformInitialize` (:100) → [DEBUG gate :102] `SerialPortInitialize`
(:104) → `PrintFirmwareVersion` (:110: FB clear :43→:29-34, then DEBUG
newlines :46/:49; delay token NOT in Sec.c — external downstream, see
§2) → `InitializeMemory` (:118: heap :62-63). FB clear args are
**variables** (`FrameBufferRegion.Address`/`.Length`, :34), no
`0x9C000000` literal in Sec.c. Gaps in §4.

Live file: `/home/signalss/a71/uefi/Silicon/Silicium/SiliciumPkg/Sec/Sec.c`
sha256 `9977edb13aeb147e6215ddf335709c1313e26767cceed895b95aad87252d8754`
(matches FBLOCATE1/Q pin `9977edb1…8754`).

## Read-first sources (quoted)

- `FBLOCATE1-AUDIT.md` Pair A: `Sec.c:29` space + `:30` underscore,
  returns discarded, SEC silent-skip; out-struct uninitialised `:26`;
  guard `Address != 0 && Length != 0` (:33), `ZeroMem(Address, Length)`
  (:34); whole helper `#ifndef MDEPKG_NDEBUG` (:21).
- `SILICIUMBUG1-AUDIT.md` D1 row: `Sec.c:58-73` heap lookup pair,
  `UefiMemoryRegion` uninitialised, helper `EFI_NOT_FOUND` without
  writing out-param, `&&` guard (`== 0 && == 0` :70) passes on garbage
  if both lookups miss — latent MED, unreachable with FD16/FD17
  `"DXE Heap"` x1 present.
- `SECPRINT1-AUDIT.md`: `Sec.c:21` `#ifndef MDEPKG_NDEBUG`,
  `PrintFirmwareVersion (VOID)` :40, `ClearFrameBuffer ();` :43,
  `DEBUG ((EFI_D_WARN, "\n"));` :46 (+:49), call-site gate :102,
  `PrintFirmwareVersion ();` :110; delay downstream external at
  `FrameBufferSerialPortLib.c:108` `MicroSecondDelay (FB_DELAY_US);`.
- `LOCATEBYNAME1-AUDIT.md`: `DXE Heap` x1 `Sec.c:62`, `DXE_Heap` x1
  `Sec.c:63`; `Display Reserved` `Sec.c:29`, `Display_Reserved` :30.

## §1 Live quotes (Sec.c 1-120, re-read this lane)

### FB locate + clear — `ClearFrameBuffer` def :21-36 (±8 of :29-30)

```c
21: #ifndef MDEPKG_NDEBUG
22: STATIC
23: VOID
24: ClearFrameBuffer (VOID)
25: {
26:   EFI_MEMORY_REGION_DESCRIPTOR FrameBufferRegion;
27:
28:   // Locate "Display Reserved" Memory Region
29:   LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);
30:   LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);
31:
32:   // Clear Memory Region
33:   if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {
34:     ZeroMem ((VOID *)FrameBufferRegion.Address, FrameBufferRegion.Length);
35:   }
36: }
```

### Print — `PrintFirmwareVersion` def :38-51

```c
38: STATIC
39: VOID
40: PrintFirmwareVersion (VOID)
41: {
42:   // Clear Frame Buffer
43:   ClearFrameBuffer ();
44:
45:   // Print UEFI Version Message
46:   DEBUG ((EFI_D_WARN, "\n"));
47:   DEBUG ((EFI_D_WARN, "Project Silicium for %a %a\n",            FixedPcdGetPtr (PcdSmbiosSystemManufacturer), FixedPcdGetPtr (PcdSmbiosSystemModel)));
48:   DEBUG ((EFI_D_WARN, "Firmware Version %s Build at %a on %a\n", PcdGetPtr (PcdFirmwareVersionString), __TIME__, __DATE__));
49:   DEBUG ((EFI_D_WARN, "\n"));
50: }
51: #endif
```

### Heap locate — `InitializeMemory` def :53-89 (±10 of :62-63)

```c
53: STATIC
54: EFI_STATUS
55: InitializeMemory (VOID)
56: {
57:   EFI_STATUS                    Status;
58:   EFI_MEMORY_REGION_DESCRIPTOR  UefiMemoryRegion;
59:   EFI_HOB_HANDOFF_INFO_TABLE   *HobList;
60:
61:   // Locate "DXE Heap" Memory Region
62:   LocateMemoryRegionByName ("DXE Heap", &UefiMemoryRegion);
63:   LocateMemoryRegionByName ("DXE_Heap", &UefiMemoryRegion);
64:
65:   // Save UEFI Memory Details
66:   UINTN UefiMemoryBase = UefiMemoryRegion.Address;
67:   UINTN UefiMemorySize = UefiMemoryRegion.Length;
68:
69:   // Verify UEFI Memory Base
70:   if (UefiMemoryBase == 0 && UefiMemorySize == 0) {
71:     DEBUG ((EFI_D_ERROR, "Failed to Locate \"DXE Heap\" Memory Region!\n"));
72:     return EFI_NOT_FOUND;
73:   }
...
76:   HobList = HobConstructor ((VOID *)UefiMemoryBase, UefiMemorySize, (VOID *)UefiMemoryBase, (VOID *)(UefiMemoryBase + UefiMemorySize));
80:   Status = MemoryPeim (UefiMemoryBase, UefiMemorySize);
```

### SecMain — call sites :91-120

```c
93: SecMain (
100:   PlatformInitialize ();
102: #ifndef MDEPKG_NDEBUG
104:   Status = SerialPortInitialize ();
105:   if (EFI_ERROR (Status)) {
106:     return;
107:   }
110:   PrintFirmwareVersion ();
113:   InitializeDebugAgent (DEBUG_AGENT_INIT_POSTMEM_SEC, NULL, NULL);
115: #endif
118:   Status = InitializeMemory ();
119:   if (EFI_ERROR (Status)) {
120:     return;
```

## §2 Order table (definition order ≠ execution order)

Definition order in file: `ClearFrameBuffer` (:24) → `PrintFirmwareVersion`
(:40) → `InitializeMemory` (:55) → `SecMain` (:93) → `SecEntry` (:159,
call `SecMain (EntryArg);` :183, outside 1-120 scope but live-read).

Execution order inside `SecMain` (the boot-relevant sequence):

| # | Step | Sec.c line | Gate / note |
|---|---|---|---|
| 1 | `PlatformInitialize ();` | :100 | unconditional, first in SecMain |
| 2 | `SerialPortInitialize ();` | :104 | `#ifndef MDEPKG_NDEBUG` :102; early `return` :106 on `EFI_ERROR` — heap never reached if serial init fails |
| 3a | `PrintFirmwareVersion ();` call | :110 | same DEBUG gate |
| 3b | ↳ `ClearFrameBuffer ();` | :43 (in def :40) | runs before any DEBUG print |
| 3c | ↳ FB locate space `"Display Reserved"` | :29 | return discarded |
| 3d | ↳ FB locate underscore `"Display_Reserved"` | :30 | return discarded |
| 3e | ↳ guard + `ZeroMem(…Address, …Length)` | :33-34 | silent skip if either field 0 |
| 3f | ↳ `DEBUG ((EFI_D_WARN, "\n"));` | :46 (again :49) | first visible print, after FB clear |
| 3g | ↳ delay? | **no token in Sec.c** (`MicroSecondDelay` x0, `NanoSecondDelay` x0 — harness-asserted) | external: DEBUG→SerialPortWrite→AdvanceNewLine→`MicroSecondDelay (FB_DELAY_US)` at `FrameBufferSerialPortLib.c:108` (SECPRINT1 chain) — i.e. delay occurs *inside* step 3f's downstream, before heap step 5, but is not a Sec.c call. In-Sec.c order token: UNKNOWN-by-absence, named external. |
| 4 | `InitializeDebugAgent (…)` | :113 | still inside DEBUG gate, after print |
| 5a | `InitializeMemory ();` call | :118 | unconditional (after `#endif` :115) |
| 5b | ↳ heap locate `"DXE Heap"` | :62 | return discarded |
| 5c | ↳ heap locate `"DXE_Heap"` | :63 | return discarded |
| 5d | ↳ copy to `UefiMemoryBase/Size` | :66-67 | — |
| 5e | ↳ `== 0 && == 0` guard → `EFI_NOT_FOUND` | :70-72 | D1 latent (§4) |

So: **FB-locate → print → (external delay inside print's DEBUG path) →
heap-locate**. FB clear executes *before* the first DEBUG newline, not
after it. In a release (`MDEPKG_NDEBUG`) build steps 2–4 vanish entirely:
no FB locate, no print, heap locate at :118 is the first of the three
consumers reached. Boot priority read: heap (step 5) is boot-blocking
(`SecMain` returns :120 on its error, no HOBs); FB clear is
cosmetic/debug-only; print+delay are debug-output only.

## §3 Silence semantics — FB clear argument kinds (per line)

| Line | Quiet-silence mechanism | Base arg kind | Size arg kind |
|---|---|---|---|
| :29 `LocateMemoryRegionByName ("Display Reserved", &FrameBufferRegion);` | return discarded (bare statement, no `Status =`) | out-param `&FrameBufferRegion` (variable) | — |
| :30 `LocateMemoryRegionByName ("Display_Reserved", &FrameBufferRegion);` | return discarded; underscore ≠ space descriptor ⇒ `EFI_NOT_FOUND`-by-construction, writes nothing (FBLOCATE1 string logic) | out-param (same variable) | — |
| :33 `if (FrameBufferRegion.Address != 0 && FrameBufferRegion.Length != 0) {` | either field 0 ⇒ fall through, `void` return, caller continues; no DEBUG, no error propagation | variable field | variable field |
| :34 `ZeroMem ((VOID *)FrameBufferRegion.Address, FrameBufferRegion.Length);` | — | **variable** `FrameBufferRegion.Address` | **variable** `FrameBufferRegion.Length` |

**No hardcoded `0x9C000000` in Sec.c** (harness: count x0). The clear
uses whatever the space-spelling locate wrote into the out-struct —
descriptor `{"Display Reserved", 0x9C000000, 0x01800000, …}` at
`MemoryMapLib.c:50` (FBLOCATE1 live quote) — i.e. literal lives in the
descriptor table, never in Sec.c. Full descriptor Length is trusted
(no size floor). Contrast heap (:62-63): also discarded returns, but
guard is inverted shape — `UefiMemoryBase == 0 && UefiMemorySize == 0`
(:70) fires only if *both* copies are 0; D1 (SILICIUMBUG1): both
lookups missing ⇒ `UefiMemoryRegion` (:58) uninitialised ⇒ garbage
passes guard ⇒ `HobConstructor(garbage,…)` :76. FB analogue is milder:
`!= 0 && != 0` (:33) fails closed on any zero, but both-miss still
reads uninitialised `:26` fields (latent, FBLOCATE1).

## §4 Gaps

- Delay has no Sec.c call site (x0 both names); its position between
  print and heap rests on SECPRINT1's external chain
  (`FrameBufferSerialPortLib.c:108`), not re-traced here beyond the
  token assert.
- Both-spellings-miss reads uninitialised out-structs at both sites
  (`:26` FB, `:58` heap); heap case is D1 MED-latent, FB case
  silent-skip-or-garbage-clear (static evidence only, no runtime claim).
- No descriptor-size validation at either site in Sec.c.
- Underscore spellings (`:30`, `:63`) are no-ops against the current
  space-spelling descriptors (string-vs-descriptor evidence, FBLOCATE1
  / LOCATEBYNAME1); harmless because space call runs first and its
  result survives the non-writing second call.

## Harness

`scripts/test-secfb1.py` (stdlib only, `nice -n 10`, ≤30 s): live
re-read asserts exact line tokens at :21/:24/:26/:29/:30/:33/:34/:40/
:43/:46/:49/:55/:58/:62/:63/:66/:67/:70/:93/:100/:102/:104/:110/:113/
:115/:118, return-discarded (bare `LocateMemoryRegionByName` statement
lines), FB-clear args variable (no `0x9C000000` in Sec.c), delay tokens
x0 in Sec.c + external `MicroSecondDelay (FB_DELAY_US);` x1 live,
execution-order asserts (:100 < :104 < :110 < :118; :43 < :46 inside
print def), Sec.c sha256 pinned before/after, prior-audit tokens,
this verdict token. `--seed`: copies Sec.c into `tmp/phase-secfb1/`,
flips `"Display Reserved"` → `"Display Reserveq"` (:29), same pinned
check on seed copy must FAIL rc1; seed deleted in-run.

| Run | Result | Log |
|---|---|---|
| `nice -n 10 python3 scripts/test-secfb1.py` | PASS rc0 | `logs/phase-secfb1-harness.log` |
| `nice -n 10 python3 scripts/test-secfb1.py --seed` | FAIL rc1 (by design) | `logs/phase-secfb1-seed.log` |
| post-cleanup rerun | PASS rc0 | `logs/phase-secfb1-harness-postcleanup.log` |
| post-cleanup `--seed` | FAIL rc1 (by design) | `logs/phase-secfb1-seed-postcleanup.log` |

Cleanup: `tmp/phase-secfb1/` deleted entirely at end, verified absent
(`logs/phase-secfb1-cleanup.log`, written after deletion).
Deliverables ONLY: this audit, `scripts/test-secfb1.py`,
`logs/phase-secfb1-*.log`. No other files changed.
