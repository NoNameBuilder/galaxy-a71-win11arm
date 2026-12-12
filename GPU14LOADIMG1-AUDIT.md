# GPU14LOADIMG1-AUDIT — whole-file image-load token census in qcdxkm7150.sys

Lane GPU14LOADIMG1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (raw ASCII substring counts,
UTF-16LE and case-insensitive supplements), `nice -n 10`, ≤30s/run.
Prior: `GPU13SUCALL1-AUDIT.md` (`SecureUcodeLoad` x1 @0x2a3ec8 /
`SecureUcodeAuthenticate` x1 @0x2a3ed8 only in DXKM among 27 GPU binaries,
7150 `.mbn` filenames x0 everywhere, `.mbn` A x1/U x18 DXKM only),
`GPU4SUC1-AUDIT.md` (suc window ±256 runs, same SecureUcode offsets),
`GPU6VEDPIL1-AUDIT.md` (VedPilLoad windows; `IOCTL_PIL_TZ_LOAD_IMAGE`
runs @0x2ad498/`Calling IOCTL_PIL_TZ_LOAD_IMAGE` and @0x2ad568
`FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad`,
`IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET` @0x2ad238).
Scratch only `tmp/phase-gpu14loadimg1/` (removed, verified absent).
Logs: `logs/phase-gpu14loadimg1-census.log` (+ harness logs §4).

Binary spot (live, read-only):
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (GPU4SUC1/GPU13SUCALL1/GPU6VEDPIL1), no drift headline.

## Verdict: GPU14LOADIMG-NO-IMAGE-TOKENS

Whole-file, the LoadImage-class concatenated function-name tokens
`LoadImage`/`AuthenticateImage`/`VerifyImage` are x0 ASCII exact,
x0 case-insensitive, and x0 UTF-16LE (§1–§2), so there is no first-hit
window to quote. The broader tokens that do occur are not image-load
function names of that class: `LoadAndReset` x6 and `TZ_AUTH` x2 occur
only as substrings of the VedPil/`IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET`
runs in the GPU6 cluster (§1, §3), `ECDSA` x0, and `certificate`/`sign`
are x0 exact-case — their case-insensitive hits are `Certificate` x2 in
Microsoft Root Certificate Authority strings and `Sign` x8 in
`Signal*`/DigiCert Code Signing strings (§1), none an image-load name.
Near `SecureUcodeLoad` (±512 B) there is no `IOCTL_PIL` token at all
(§3); the first `IOCTL_PIL_TZ_LOAD_IMAGE` is 38360 B (0x95d8) away.

## 1. Whole-file token census (live actuals, ASCII exact primary)

Method: raw substring count over the full 2875504 B file. `Exact` =
byte-for-byte as listed; `ci` = case-insensitive ASCII supplement;
`U` = UTF-16LE count of the listed string.

| Token | Exact | Offsets (exact) | ci | U |
|---|---|---|---|---|
| `LoadImage` | 0 | — | 0 | 0 |
| `AuthenticateImage` | 0 | — | 0 | 0 |
| `VerifyImage` | 0 | — | 0 | 0 |
| `SecureImage` | 0 | — | 0 | 0 |
| `LoadAndReset` | 6 | 0x2ad1e9, 0x2ad219, 0x2ad270, 0x2ad2b8, 0x2adef4, 0x2adf2c | 6 | 0 |
| `TZ_AUTH` | 2 | 0x2ad248, 0x2ad290 | 2 | 0 |
| `ECDSA` | 0 | — | 0 | 0 |
| `certificate` | 0 | — | 2 (`Certificate` @0x2bc144, 0x2bd2b1) | 0 |
| `sign` | 0 | — | 8 (`Sign` @0x1b53c4, 0x2a9fd4, 0x2b9fd6, 0x2baccc, 0x2bb0dc, 0x2bb131, 0x2bb207, 0x2bb4a1) | 0 |

Reading of the positives (strings only):

- `LoadAndReset` x6: every hit is the tail of `VedPilLoadAndReset`
  (GPU6 §1 runs @0x2ad1c8/@0x2ad1f8/@0x2ad238/@0x2ad280, C3
  @0x2adee8/@0x2adf20); no standalone `LoadAndReset` run.
- `TZ_AUTH` x2: every hit is inside `IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET`
  @0x2ad23e/@0x2ad286 (GPU6 U @0x2ad238 run).
- `certificate` ci x2: `Microsoft Root Certificate Authority 20100`
  runs @0x2bc134/@0x2bd2a1 (Authenticode certificate blob region);
  exact lowercase `certificate` x0.
- `sign` ci x8: `SignalTimingInterface` @0x1b53c4 (run start),
  `Enc CONFIG: SignalTypePresent NominalRange` @0x2a9fc8, and DigiCert
  `Code Signing`/`CodeSigning` strings @0x2b9fbc, 0x2bacb2, 0x2bb0ad,
  0x2bb102, 0x2bb1d5, 0x2bb487 (certificate blob); exact lowercase
  `sign` x0.
- Control: `SecureUcodeLoad` x1 @0x2a3ec8, `SecureUcodeAuthenticate`
  x1 @0x2a3ed8 (GPU13/GPU4 re-found live).

Underscore forms are a different token shape and are not counted as
`LoadImage`-class above: `LOAD_IMAGE` x5 @0x2ad4ad, 0x2ad57b, 0x2ad5b3,
0x2ad5fa, 0x2ad632; `AUTH_IMAGE_AND_RESET` x2 @0x2ad24b, 0x2ad293;
`_IMAGE` x9 (those x7 plus @0x2affa7, 0x2affe7). All live in/near the
GPU6 VedPil/PIL cluster, not near the suc table (§3).

## 2. First LoadImage-class window (±128 B, task 2)

None applicable: `LoadImage` x0, `AuthenticateImage` x0, `VerifyImage`
x0 (exact, ci, and UTF-16LE each; harness asserts all three), so there
is no first-by-offset hit and no ±128 B window/runs to quote (≤15-runs
allowance unused). ZERO token per class:

| Class | Exact | ci | U |
|---|---|---|---|
| `LoadImage` | 0 | 0 | 0 |
| `AuthenticateImage` | 0 | 0 | 0 |
| `VerifyImage` | 0 | 0 | 0 |

## 3. IOCTL_PIL tokens near SecureUcodeLoad (±512 B, task 3)

Window `[0x2a3ec8-512, 0x2a3ec8+512)` = `[0x2a3cc8, 0x2a40c8)`, 1024 B.
Live raw counts in that chunk:

| Token | In-window | Whole-file (contrast) |
|---|---|---|
| `IOCTL_PIL` | 0 | 7 @0x2ad23e, 0x2ad286, 0x2ad4a0, 0x2ad56e, 0x2ad5a6, 0x2ad5ee, 0x2ad626 |
| `PIL_TZ` | 0 | 5 @0x2ad244, 0x2ad28c, 0x2ad4a6, 0x2ad574, 0x2ad5ac |
| `IOCTL_PIL_TZ_LOAD_IMAGE` | 0 | 3 @0x2ad4a0, 0x2ad56e, 0x2ad5a6 |
| `IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET` | 0 | 2 @0x2ad23e, 0x2ad286 |
| `IOCTL` (any) | 0 | — (not tallied whole-file) |
| `LOAD_IMAGE` / `AUTH_IMAGE` | 0 / 0 | 5 / 2 (§1) |
| `PIL` (exact) | 1 @0x2a3cd0 | 9 (GPU6 §2 list) |

The single in-window `PIL` is the head of the `PILActivation` run
@0x2a3cd0 (GPU4 suc-window predecessor config keys); it is not an
`IOCTL_PIL` token. Edge note: the other nearby `PIL` hit,
`PILRegistration` @0x2a3cc0, sits 8 B before the window start
0x2a3cc8 and is therefore excluded from the in-window count (whole-file
`PIL` x9 includes both).

VedPil contrast (GPU6 quoted offsets, distances computed live from
`SecureUcodeLoad` @0x2a3ec8):

- First `IOCTL_PIL_TZ_LOAD_IMAGE` token @0x2ad4a0 (GPU6 `Calling
  IOCTL_PIL_TZ_LOAD_IMAGE` run @0x2ad498): distance 0x95d8 B = 38360 B.
  Its `PIL_TZ_LOAD_IMAGE` subtoken @0x2ad4a6: distance 0x95de = 38366 B.
- GPU6 `FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad` run
  @0x2ad568 (token @0x2ad56e): distance 0x96a0 = 38560 B from
  0x2a3ec8 (token distance 0x96a6 = 38566 B).
- Nearest `IOCTL_PIL` of any kind @0x2ad23e
  (`IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET`, GPU6 @0x2ad238 run):
  distance 0x9376 = 37750 B.

All are ≫512 B outside the SecureUcodeLoad window: no IOCTL-class
token re-verifies near the suc table; the PIL-TZ load/auth image
tokens live only in the VedPil cluster ~37–39 kB later (GPU6 reading:
Venus/VideoCore peripheral, string-adjacency only).

## 4. Harness

`scripts/test-gpu14loadimg1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live DXKM size/sha spot (2875504, `02b3e5ab...` MATCH); whole-file exact
counts+offsets for all 9 §1 tokens + UTF-16LE x0 each + ci counts/offsets
(`certificate` ci x2, `sign` ci x8, LoadImage-class ci x0); LoadImage-class
first-hit absence (§2); ±512 B window counts incl. `PIL` x1 @0x2a3cd0
`PILActivation` and the 8 B-before-window `PILRegistration` @0x2a3cc0 edge;
VedPil distance asserts (0x95d8/38360 to 0x2ad4a0, 0x95de to 0x2ad4a6,
0x9376 to 0x2ad23e); this audit's tokens (verdict, sha, key offsets).
`--seed` flips `02b3e5ab` sha prefix in a tmp copy under
`tmp/phase-gpu14loadimg1/` -> FAIL rc1 (expected). Scratch self-cleaned in
all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu14loadimg1-census.log`,
`logs/phase-gpu14loadimg1-harness.log`,
`logs/phase-gpu14loadimg1-harness-seed.log`,
`logs/phase-gpu14loadimg1-harness-postcleanup.log`.
