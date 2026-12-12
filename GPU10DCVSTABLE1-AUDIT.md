# GPU10DCVSTABLE1-AUDIT — 52-entry DCVS property table in qcdxkm7150.sys

Lane GPU10DCVSTABLE1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU9DCVS1-AUDIT.md` (candidate extent
`[0x2a39c8,0x2a3de8)`, x52 runs = ASCII x50 + UTF-16LE x2, 8-aligned slots,
delta-to-next = `align8(len+1)` with two explained exceptions, tail19 table,
`PILRegistration` @0x2a3cc0 / `PILActivation` @0x2a3cd0, `DCVS` A x25/U x1
@0x13d666, `DCVS\%s` @0x2a3b98, next slot UTF-16LE
`GraphicsClientRegisterConfig` @0x2a3de8), `GPU8GMUPIL1-AUDIT.md` (deep C4
window `[0x2a3b0f,0x2a3e28)` x34 runs from `VertexFetchInterruptsActive`
@0x2a3b10 through `GraphicsClientRegisterConfig` @0x2a3de8 — overlap check
§3), `GPU4SUC1-AUDIT.md` (suc cluster starts @0x2a3e28).
Scratch only `tmp/phase-gpu10dcvstable1/` (removed, verified absent).
Logs: `logs/phase-gpu10dcvstable1-census.log` (+ harness logs §5).

Binary spot (live, read-only): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH GPU9DCVS1/GPU8GMUPIL1/GPU4SUC1; no mismatch headline.
Spot tokens (live): `DCVS` A x25, U x1 @0x13d666 (`DisableDCVS` @0x13d658 per
GPU9DCVS1 census); `PILRegistration`/`PILActivation` A x1 each (see §2).

## Verdict: GPU10DCVSTABLE-ENTRIES-NAMED

Extent `[0x2a39c8,0x2a3de8)` (0x420 B) yields exactly x52 >=4-char runs in
file order (§1): ASCII x50 + UTF-16LE x2 (`Offset`, `Address`). `PILRegistration`
is entry #39 @0x2a3cc0, `PILActivation` entry #40 @0x2a3cd0 (1-based, §2).
Boundary basis (§4): slot arithmetic is continuous — every slot start is
8-aligned and slot width = `align8(stored_len+1)` — but encoding/semantic
class breaks at both edges (UTF-16LE `CryptoClient` -> ASCII at start; ASCII
-> UTF-16LE `GraphicsClientRegisterConfig` at end), and two >=4-run gaps
inside are explained by intervening <4/fragment slots (§1 notes). Strings-only
adjacency — no pointer/header claim (caps: no disassembler).

## 1. All 52 entries in order (actuals, live re-extraction)

Method (GPU9DCVS1/GPU8GMUPIL1): ASCII runs >=4 + UTF-16LE runs >=4 at
absolute-even offsets, file order, absolute offsets. `len` = characters;
stored bytes = len (A) or 2*len (U), plus 1/2-byte NUL terminator before
`align8` slot padding. Delta = offset of next >=4 run minus this offset.

| # | Offset | Enc | len | Entry |
|---|---|---|---|---|
| 1 | 0x2a39c8 | A | 15 | `InitSMMUDisplay` |
| 2 | 0x2a39d8 | A | 16 | `InitSMMUEngine%d` |
| 3 | 0x2a39f0 | A | 8 | `GFX_REGS` |
| 4 | 0x2a3a00 | A | 12 | `GFX_REG_CONT` |
| 5 | 0x2a3a10 | A | 15 | `GPU_PDC_SEQ_MEM` |
| 6 | 0x2a3a20 | A | 12 | `GPU_PDC_REGS` |
| 7 | 0x2a3a30 | A | 6 | `GPU_CC` |
| 8 | 0x2a3a38 | A | 13 | `GPU_RPMH_CPRF` |
| 9 | 0x2a3a48 | A | 8 | `GPU_RSCC` |
| 10 | 0x2a3a58 | A | 23 | `EnableSysCacheForGpuhtw` |
| 11 | 0x2a3a70 | A | 6 | `Enable` |
| 12 | 0x2a3a78 | A | 4 | `DCVS` |
| 13 | 0x2a3a80 | A | 8 | `GmemSize` |
| 14 | 0x2a3a90 | A | 12 | `GmemBaseAddr` |
| 15 | 0x2a3aa0 | A | 9 | `SMMUCount` |
| 16 | 0x2a3ab0 | A | 13 | `LoadMicrocode` |
| 17 | 0x2a3ac0 | A | 17 | `OverrideMicrocode` |
| 18 | 0x2a3ad8 | A | 24 | `ForceFullMicrocodeReload` |
| 19 | 0x2a3af8 | A | 21 | `DisableUCodeBootstrap` |
| 20 | 0x2a3b10 | A | 27 | `VertexFetchInterruptsActive` |
| 21 | 0x2a3b30 | A | 11 | `EnableTrash` |
| 22 | 0x2a3b40 | A | 21 | `FlushTLBOnEverySubmit` |
| 23 | 0x2a3b68 | U | 6 | `Offset` |
| 24 | 0x2a3b78 | U | 7 | `Address` |
| 25 | 0x2a3b98 | A | 7 | `DCVS\%s` |
| 26 | 0x2a3ba0 | A | 17 | `AlgMaxClampPstate` |
| 27 | 0x2a3bb8 | A | 17 | `AlgMinClampPstate` |
| 28 | 0x2a3bd0 | A | 15 | `UseDefaultModel` |
| 29 | 0x2a3be0 | A | 16 | `IncreaseFilterBw` |
| 30 | 0x2a3bf8 | A | 25 | `IncreaseFilterBwOffscreen` |
| 31 | 0x2a3c18 | A | 16 | `DecreaseFilterBw` |
| 32 | 0x2a3c30 | A | 25 | `DecreaseFilterBwOffscreen` |
| 33 | 0x2a3c50 | A | 13 | `TargetBusyPct` |
| 34 | 0x2a3c60 | A | 22 | `TargetBusyPctOffscreen` |
| 35 | 0x2a3c78 | A | 10 | `SampleRate` |
| 36 | 0x2a3c88 | A | 19 | `SampleRateOffscreen` |
| 37 | 0x2a3ca0 | A | 13 | `GpuResetValue` |
| 38 | 0x2a3cb0 | A | 13 | `BusResetValue` |
| 39 | 0x2a3cc0 | A | 15 | `PILRegistration` |
| 40 | 0x2a3cd0 | A | 13 | `PILActivation` |
| 41 | 0x2a3ce0 | A | 9 | `SleepMode` |
| 42 | 0x2a3cf8 | A | 10 | `DisableICG` |
| 43 | 0x2a3d08 | A | 12 | `DisableGmuCG` |
| 44 | 0x2a3d18 | A | 13 | `DisableGmuACD` |
| 45 | 0x2a3d28 | A | 33 | `EnableFallbackToDisableSecureMode` |
| 46 | 0x2a3d50 | A | 18 | `DisableCPCrashDump` |
| 47 | 0x2a3d68 | A | 10 | `Preemption` |
| 48 | 0x2a3d78 | A | 17 | `PreemptionCounter` |
| 49 | 0x2a3d90 | A | 12 | `UcheClientId` |
| 50 | 0x2a3da0 | A | 21 | `ClearPageFaultOnReset` |
| 51 | 0x2a3db8 | A | 18 | `ICBID_MASTER_GFX3D` |
| 52 | 0x2a3dd0 | A | 16 | `ICBID_SLAVE_EBI1` |

Stride notes (actuals): all 52 offsets 8-aligned. ASCII delta =
`align8(len+1)` for every consecutive pair except #22->#23
(`FlushTLBOnEverySubmit`, delta 0x28 vs slot 0x18; UTF-16LE <4 fragments
in 0x2a3b58..0x2a3b68 slots intervene before `Offset`) and #41->#42
(`SleepMode`, delta 0x18 vs slot 0x10; <4 run `A6x` @0x2a3cf0 intervenes).
UTF-16LE `Offset` slot `align8(2*6+2)` = 0x10 = delta to `Address` exact;
`Address` -> `DCVS\%s` delta 0x20 vs slot 0x10 (UTF-16LE <4 fragments
`,`, `%i` fill 0x2a3b88..0x2a3b98). Last entry #52 slot `align8(16+1)` =
0x18 lands exactly on extent end 0x2a3de8. These are the GPU9DCVS1 §2/§4
exceptions — no other break inside the extent.

## 2. PIL indices (exact)

- `PILRegistration`: entry #39, offset 0x2a3cc0, A, len 15, delta 0x10 to #40.
- `PILActivation`: entry #40, offset 0x2a3cd0, A, len 13, delta 0x10 to #41.
Whole-file live counts: `PILRegistration` A x1 @0x2a3cc0 U x0;
`PILActivation` A x1 @0x2a3cd0 U x0 (GPU9DCVS1 census, re-verified §5).

## 3. Overlap check vs GPU8GMUPIL1 C4 runs

Entries #20-#52 (x33, @0x2a3b10..0x2a3dd0) match GPU8GMUPIL1 §1 x34 table
rows 1-33 exactly (offset/encoding/string), i.e. C4 runs
`VertexFetchInterruptsActive` .. `ICBID_SLAVE_EBI1`. GPU8 row 34
`GraphicsClientRegisterConfig` @0x2a3de8 is outside this extent (after-entry
A1, §4). Entries #1-#19 match GPU9DCVS1 tail19 exactly.

## 4. Boundary: 2 before, 2 after, break-point basis

Before 0x2a39c8 (immediately preceding >=4 runs, file order) —
UTF-16LE `*Client` names (GPU9DCVS1 pre-window x12 group):

| Before | Offset | Enc | len | Entry / slot |
|---|---|---|---|---|
| B-2 | 0x2a3990 | U | 10 | `JpegClient` (slot `align8(2*10+2)`=0x18 -> 0x2a39a8) |
| B-1 | 0x2a39a8 | U | 12 | `CryptoClient` (slot `align8(2*12+2)`=0x20 -> 0x2a39c8) |

After 0x2a3de8 (first >=4 runs at/after extent end, file order):

| After | Offset | Enc | len | Entry / slot |
|---|---|---|---|---|
| A1 | 0x2a3de8 | U | 28 | `GraphicsClientRegisterConfig` (slot `align8(2*28+2)`=0x40 -> 0x2a3e28) |
| A2 | 0x2a3e28 | U | 16 | `qcdxkmsuc850.mbn` (suc cluster start per GPU4SUC1; slot 0x28 -> 0x2a3e50) |

Distance extent-end -> suc start: 0x2a3e28 - 0x2a3de8 = 0x40 (exactly the
A1 UTF-16LE slot width — one slot between extent and suc cluster).

Break-point basis (bytes class, printable -> non-printable transitions):

- Start 0x2a39c8: `CryptoClient` last pair `t\x00` @0x2a39be, then UTF-16LE
  NUL terminator/pad `00`x8 @0x2a39c0..0x2a39c7 (transition offset 0x2a39c0,
  first `00` of terminator), next byte `I` (0x49) @0x2a39c8. Slot lands on
  `align8(len+1)` boundary, but encoding U->A and semantics `*Client` ->
  SMMU/GPU-register names break. No header/label run precedes entry #1.
- End 0x2a3de8: `ICBID_SLAVE_EBI1` last char `1` @0x2a3ddf, then `00`x8
  @0x2a3de0..0x2a3de7 (transition offset 0x2a3de0, ASCII terminator+pad),
  next slot UTF-16LE `G\x00` @0x2a3de8. Slot lands on `align8(16+1)`=0x18
  boundary, but encoding A->U and class property-name -> register-config
  name breaks. A1 slot then lands exactly on suc start 0x2a3e28.

## 5. Harness

`scripts/test-gpu10dcvstable1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot (2875504, `02b3e5ab...` MATCH, `DCVS` A x25/U x1 @0x13d666);
live re-extraction of `[0x2a39c8,0x2a3de8)` asserting x52 entries exact
(offset/enc/len/string, §1) with PIL indices #39/@0x2a3cc0 and #40/@0x2a3cd0;
8-aligned + `align8(len+1)` stride asserts with exactly the §1 exceptions
(`FlushTLBOnEverySubmit` 0x28, `SleepMode` 0x18/`A6x`, `Address` fragment
gap); GPU8 overlap assert (entries #20-#52 = GPU8 rows 1-33); boundary
asserts (B-2/B-1/A1/A2 exact, suc distance 0x40, terminator byte classes
@0x2a39c0/@0x2a3de0); this audit's tokens (verdict, sha, PIL indices, entry
names). `--seed` flips `02b3e5ab` sha prefix in a tmp copy of this audit
under `tmp/phase-gpu10dcvstable1/` -> FAIL rc1 (expected). Scratch
self-cleaned in all modes; post-cleanup default run PASS rc0 with scratch
absent. Logs: `logs/phase-gpu10dcvstable1-census.log`,
`logs/phase-gpu10dcvstable1-harness.log`,
`logs/phase-gpu10dcvstable1-harness-seed.log`,
`logs/phase-gpu10dcvstable1-harness-postcleanup.log`.
