# GPU9DCVS1-AUDIT — DCVS property context in qcdxkm7150.sys

Lane GPU9DCVS1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU8GMUPIL1-AUDIT.md` (deep C4 window
`[0x2a3b0f,0x2a3e28)` x34 runs, sequence `PILRegistration` @0x2a3cc0 ->
`PILActivation` @0x2a3cd0 -> `SleepMode` -> `DisableICG` ->
`DisableGmuCG`/`DisableGmuACD`, sole `%s` = `DCVS\%s` @0x2a3b98,
`GraphicsClientRegisterConfig` UTF-16LE @0x2a3de8, cap at suc start
0x2a3e28), `GPU7GMUWIN1-AUDIT.md` (Gmu clusters C1-C4; C4 =
@0x2a3d0f/0x2a3d1f), `GPU4SUC1-AUDIT.md` (suc table @0x2a3e28 bracketed
by `GraphicsClientRegisterConfig` @0x2a3de8 and `SecureUcodeLoad`
@0x2a3ec8).
Scratch only `tmp/phase-gpu9dcvs1/` (removed, verified absent).
Logs: `logs/phase-gpu9dcvs1-census.log` (+ harness logs §5).

Binary spot (live, read-only): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH GPU8GMUPIL1/GPU7GMUWIN1/GPU4SUC1; no mismatch headline.

## Verdict: GPU9DCVS-TABLE-NAMED

Candidate ASCII property-name block (§2): start candidate `0x2a39c8`
(`InitSMMUDisplay`, last encoding/semantic break after UTF-16LE
`CryptoClient` @0x2a39a8), extent `[0x2a39c8,0x2a3de8)` (0x420 B, x52
runs = ASCII x50 + UTF-16LE x2 intrusions), ending at
`ICBID_SLAVE_EBI1` @0x2a3dd0 with next slot UTF-16LE
`GraphicsClientRegisterConfig` @0x2a3de8. Stride: 8-aligned slots,
delta-to-next = `align8(len+1)`; nominal 0x10 in the C4 PIL sequence
(§2). Block contains standalone `DCVS` @0x2a3a78 (pre-C4 tail) and
`DCVS\%s` @0x2a3b98 (in C4). Strings-only adjacency — no header/label
run at the start candidate, intrusions noted §4; no pointer-table
claim (caps: no disassembler).

## 1. Census: DCVS / dcvs / PILRegistration / PILActivation (actuals)

Whole-file raw counts per encoding (live):

| Token | ASCII | UTF-16LE |
|---|---|---|
| `DCVS` | x25 | x1 @0x13d666 (`DisableDCVS` @0x13d658) |
| `dcvs` | x0 | x0 |
| `PILRegistration` | x1 @0x2a3cc0 | x0 |
| `PILActivation` | x1 @0x2a3cd0 | x0 |
| `DCVS\%s` | x1 @0x2a3b98 | x0 |

`DCVS` ASCII x25 offsets: 0x12d8db, 0x130bdc, 0x131c5d, 0x131c9d,
0x132154, 0x132773, 0x1327fc, 0x13c9a0, 0x13c9b0, 0x2a3a78, 0x2a3b98,
0x2af214, 0x2af22c, 0x2af523, 0x2af53b, 0x2af57b, 0x2af593, 0x2af5d3,
0x2af5eb, 0x2af62b, 0x2af643, 0x2b1112, 0x2b115a, 0x2b11a8, 0x2b11bf.

10 nearest `DCVS` hits (both encodings) to C4 `[0x2a3b0f,0x2a3e28)`,
distance 0 if inside, else to nearest edge:

| Hit | Enc | Dist | Note |
|---|---|---|---|
| 0x2a3b98 | A | 0x0 | inside C4, `DCVS\%s` |
| 0x2a3a78 | A | 0x97 | standalone `DCVS` run (§2 tail) |
| 0x2af214 | A | 0xb3ec | `DisablePowerDCVS` @0x2af208 |
| 0x2af22c | A | 0xb404 | same run family, `...changed from registry...` |
| 0x2af523 | A | 0xb6fb | `DecDCVSFrameBuffering` @0x2af520 |
| 0x2af53b | A | 0xb713 | `DecDCVSFrameBuffering changed...` |
| 0x2af57b | A | 0xb753 | `DecDCVSFrameMargin` @0x2af578 |
| 0x2af593 | A | 0xb76b | `DecDCVSFrameMargin changed...` |
| 0x2af5d3 | A | 0xb7ab | `EncDCVSFrameBuffering` @0x2af5d0 |
| 0x2af5eb | A | 0xb7c3 | `EncDCVSFrameBuffering changed...` |

Next nearest are 0x2af62b/0x2af643 (`EncDCVSFrameMargin` pair), then
0x2b1112 family; before-side next is 0x13c9b0 (`DCVS Disabled`).
`dcvs` lowercase x0/x0 — no lowercase token anywhere.

## 2. Table extent: pre-C4 window, stride, start candidate

Pre window `[0x2a3b0f-2048, 0x2a3b0f)` = `[0x2a330f,0x2a3b0f)`:
x63 runs (ASCII x28, UTF-16LE x35), file order. Groups (breaks =
encoding and/or semantic switches; no header/label anywhere):

- x11 `0x2a3310..0x2a34e8`: UTF-16LE AVStream/UEFI/camera
  (`terString` † left-edge fragment, `InternalDAC`,
  `HardwareInformation.DacType`, `Version %2.2i.%2.2i`, ...) ending
  `Qualcomm Camera AVStream Mini Driver` @0x2a3498, then ASCII
  `SecureCarveoutSize` @0x2a34e8.
- x16 `0x2a3500..0x2a37b0`: ASCII `NumSecureStructMemPages`,
  `unknown_error` interleaved with UTF-16LE `sUEFIDisplayInfo`,
  `QCOM\OPM_PUB.PROVISION`/`QCOM\OPM_PRIV.PROVISION`, crypto
  (`ChainingModeCBC`, `SHA1`, `KeyDataBlob`...), QDSS registry path
  `\REGISTRY\MACHINE\SYSTEM\...\qcqdss\Parameters` @0x2a3720,
  ending `Miniport\QDSS` @0x2a37b0.
- x5 `0x2a37d0..0x2a3830` ASCII QDSS/ETR property names
  (`EtrBufferSize`, `EtrFileSinkSize`, `DisableCaptureOnPostmortem`,
  `RestartTraceAfterCapture`, `RestartTraceAfterPostmortem`); gap
  after last is the largest in the tail (delta 0x38 to `STMHW`).
- x12 `0x2a3868..0x2a39c0`: UTF-16LE `STMHW`/`STMSW`, ASCII registry
  path @0x2a3890, UTF-16LE `SinkType`/`ETRMemory`/`ETRFile`, then
  UTF-16LE `*Client` names (`GraphicsClient` @0x2a3918, `MdpBltClient`,
  `RotatorClient`, `VideoClient`, `JpegClient`, `CryptoClient`).
- x19 tail `0x2a39c8..0x2a3af8` (table §2a): ASCII graphics block,
  seamless into C4.

### Stride (computed from C4 adjacent run offsets)

C4 named sequence (GPU8GMUPIL1 runs): `PILRegistration` @0x2a3cc0 ->
`PILActivation` @0x2a3cd0 = 0x10; -> `SleepMode` @0x2a3ce0 = 0x10;
-> `DisableICG` @0x2a3cf8 = 0x18; -> `DisableGmuCG` @0x2a3d08 = 0x10;
-> `DisableGmuACD` @0x2a3d18 = 0x10. Nominal stride 0x10. General
rule over the whole candidate block: every run offset 8-aligned and
delta-to-next = `align8(len+1)` (observed 0x8..0x28), with exactly
two exceptions, both explained: `SleepMode` -> `DisableICG` delta
0x18 because a <4-char run `A6x` @0x2a3cf0 occupies the intervening
slot; `FlushTLBOnEverySubmit` @0x2a3b40 -> UTF-16LE `Offset`
@0x2a3b68 delta 0x28 because UTF-16LE fragments (` `, `,`, `\n`,
`,`, `%i`) fill 0x2a3b58..0x2a3b98 (§4). Every tail19 delta matches
`align8(len+1)` (0x10,0x18,0x10,0x10,0x10,0x10,0x8,0x10,0x10,0x18,
0x8,0x8,0x10,0x10,0x10,0x10,0x18,0x20), and the C4-boundary delta
`DisableUCodeBootstrap` @0x2a3af8 -> `VertexFetchInterruptsActive`
@0x2a3b10 = 0x18 = `align8(21+1)` — no break at C4start.

### §2a Tail19 table (x19 <=40) — run, delta to next

| Offset | Enc | Run | Delta next |
|---|---|---|---|
| 0x2a39c8 | A | InitSMMUDisplay | 0x10 |
| 0x2a39d8 | A | InitSMMUEngine%d | 0x18 |
| 0x2a39f0 | A | GFX_REGS | 0x10 |
| 0x2a3a00 | A | GFX_REG_CONT | 0x10 |
| 0x2a3a10 | A | GPU_PDC_SEQ_MEM | 0x10 |
| 0x2a3a20 | A | GPU_PDC_REGS | 0x10 |
| 0x2a3a30 | A | GPU_CC | 0x8 |
| 0x2a3a38 | A | GPU_RPMH_CPRF | 0x10 |
| 0x2a3a48 | A | GPU_RSCC | 0x10 |
| 0x2a3a58 | A | EnableSysCacheForGpuhtw | 0x18 |
| 0x2a3a70 | A | Enable | 0x8 |
| 0x2a3a78 | A | DCVS | 0x8 |
| 0x2a3a80 | A | GmemSize | 0x10 |
| 0x2a3a90 | A | GmemBaseAddr | 0x10 |
| 0x2a3aa0 | A | SMMUCount | 0x10 |
| 0x2a3ab0 | A | LoadMicrocode | 0x10 |
| 0x2a3ac0 | A | OverrideMicrocode | 0x18 |
| 0x2a3ad8 | A | ForceFullMicrocodeReload | 0x20 |
| 0x2a3af8 | A | DisableUCodeBootstrap | 0x18 (to C4 first run) |

Start candidate: `0x2a39c8` — first run after the last break
(UTF-16LE `CryptoClient` @0x2a39a8 raw ends 0x2a39c0, 8x0x00 pad to
0x2a39c8; encoding U->A and semantic `*Client` -> SMMU/GPU-register
names). No header/label run precedes it. End: `ICBID_SLAVE_EBI1`
@0x2a3dd0 (last ASCII run; delta 0x18 = `align8(16+1)` to next slot
0x2a3de8 UTF-16LE `GraphicsClientRegisterConfig`, the GPU4SUC1 suc
bracket). Extent `[0x2a39c8,0x2a3de8)`: tail19 x19 + C4 runs before
0x2a3de8 x33 (ASCII x31 + UTF-16LE `Offset`/`Address`) = x52
(ASCII x50, UTF-16LE x2). Same-stride property-name-like runs: YES
for tail19 + C4 ASCII runs (all `align8(len+1)` except the two
explained §2 exceptions); the earlier x44 pre runs fail the test
(encoding/semantic breaks every group).

Formats in tail19: `%d` x1 (`InitSMMUEngine%d` @0x2a39d8), `%s` x0
(standalone `DCVS` @0x2a3a78 carries no format; the `%s` form is
`DCVS\%s` @0x2a3b98 inside C4).

## 3. DCVS windows outside C4: first 2 file-order hits

Method: `[hit-128, hit+128)` (256 B), ASCII+UTF-16LE runs >=4 at
absolute offsets; `†` = edge-truncated as extracted. First two
`DCVS` hits outside C4 in file order: 0x12d8db and 0x130bdc. `%s`
raw x0 (ASCII+UTF-16LE) in both windows; `%.8x` x2 in both.

Hit 0x12d8db, window `[0x12d85b,0x12d95b)`, x6 runs (all ASCII;
verbatim `%s`-context: none — nearest format is `%.8x`):

| Offset | Enc | Run |
|---|---|---|
| 0x12d85b | A | nknown engine handle in VedProcessCommands † |
| 0x12d888 | A | NON_FATAL:Unknown engine handle in VedProcessCommands 0x%.8x 0x%.8x  |
| 0x12d8d0 | A | VED_POWER: DCVS ADJUST:  |
| 0x12d8f0 | A | VED_POWER: Voting for clock MHZ: |
| 0x12d918 | A | submit: fenceId UniqueSyncId |
| 0x12d938 | A | NON_FATAL:Failed to obtain pCmdEntr † |

Hit sits in `VED_POWER: DCVS ADJUST: ` @0x12d8d0 (hit at +0xb);
log-format family (`%.8x`), no `%s`, no property-name slot pattern.

Hit 0x130bdc, window `[0x130b5c,0x130c5c)`, x5 runs (all ASCII;
verbatim `%s`-context: none — nearest format is `%.8x`):

| Offset | Enc | Run |
|---|---|---|
| 0x130b5c | A | ion cmd in VedProcessCommands 0x%.8x 0x%.8x  † |
| 0x130b90 | A | Resetting adjust due to non UHD/4K frame |
| 0x130bc0 | A | Resetting adjust in VedPowerDCVSCheckPause or for the first command |
| 0x130c08 | A | VedProcessCommands VideoDomain, VideoHwCore |
| 0x130c38 | A | VedProcessCommands filling with pree † |

Hit sits inside `VedPowerDCVSCheckPause` run @0x130bc0 (hit at
+0x1c); VED log family again, no `%s` property construct.

Nearest-hit amendment (covers the other reading of "first"):
nearest before C4 is 0x2a3a78 — ±128 B window `[0x2a39f8,0x2a3af8)`
runs are exactly the tail19 block runs `GFX_REG_CONT`..
`ForceFullMicrocodeReload` incl. standalone `DCVS` @0x2a3a78 between
`Enable` @0x2a3a70 and `GmemSize` @0x2a3a80; `%s`/`%.8x` x0.
Nearest after C4 is 0x2af214 — window `[0x2af194,0x2af294)` runs:
`y new_value old_value` †, `EncBoostSVSToNominal`,
`EncBoostSVSToNominal changed from registry new_value old_value`,
`DisablePowerDCVS` @0x2af208 (hit at +0xc), `DisablePowerDCVS changed
from registry new_value old_value`, `DisableVideoDecoder`, ...†;
`%s` x0. Neither nearest hit carries a `%s` format; the only
`DCVS\%s` in the file is @0x2a3b98 (§1).

## 4. Gaps

- No header/label run at start candidate 0x2a39c8 (preceded only by
  UTF-16LE `CryptoClient` + 8x0x00 pad); start is a break-point
  candidate, not a labelled table head.
- Intrusions inside extent: UTF-16LE `Offset` @0x2a3b68 / `Address`
  @0x2a3b78 (with <4 UTF-16LE fragments in 0x2a3b58..0x2a3b98) break
  the ASCII-only reading between `FlushTLBOnEverySubmit` @0x2a3b40
  and `DCVS\%s` @0x2a3b98.
- `<4`-char run `A6x` @0x2a3cf0 between `SleepMode` and `DisableICG`
  (explains stride 0x18 there; invisible to >=4 extraction).
- Pre-window x44 earlier runs are heterogeneous (AVStream/OPM/
  crypto/QDSS/client groups, §2) — not part of the named block.
- First-2 file-order DCVS windows (§3) are VED log strings with
  `%.8x` only; no `%s` outside `DCVS\%s` @0x2a3b98 was found in any
  checked window. Strings-only: adjacency/slot pattern only, no
  call/pointer proof (caps).

## 5. Harness

`scripts/test-gpu9dcvs1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot (2875504, `02b3e5ab...` MATCH); census exact
(`DCVS` A x25 offsets + U x1 @0x13d666, `dcvs` A/U x0, `PILRegistration`/
`PILActivation` A x1 each @0x2a3cc0/0x2a3cd0 U x0, `DCVS\%s` A x1);
10-nearest list exact with distances; pre-window `[0x2a330f,0x2a3b0f)`
x63 (A x28/U x35) group boundaries + tail19 exact offsets/enc/runs/
deltas; stride asserts (PIL sequence 0x10/0x10/0x18/0x10/0x10, `A6x`
@0x2a3cf0, `align8(len+1)` over `[0x2a39c8,0x2a3de8)` x52 runs with
exactly the two explained exceptions, C4-boundary delta 0x18);
block start/end asserts (0x2a39c8/0x2a3de8, `CryptoClient` prev,
`GraphicsClientRegisterConfig` next); first-2 outside windows exact
runs + `%s` x0/`%.8x` x2 each (§3) + nearest before/after `%s` x0;
this audit's tokens (verdict, sha, offsets, run names). `--seed`
flips `02b3e5ab` sha prefix in a tmp copy of this audit under
`tmp/phase-gpu9dcvs1/` -> FAIL rc1 (expected). Scratch self-cleaned
in all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu9dcvs1-census.log`,
`logs/phase-gpu9dcvs1-harness.log`,
`logs/phase-gpu9dcvs1-harness-seed.log`,
`logs/phase-gpu9dcvs1-harness-postcleanup.log`.
