# GPU15SIGN1-AUDIT — Sign/Certificate windows in qcdxkm7150.sys

Lane GPU15SIGN1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (raw ASCII/UTF-16LE substring
counts + >=4-char runs), `nice -n 10`, ≤30s/run.
Prior: `GPU14LOADIMG1-AUDIT.md` (CI `Certificate` x2 / `Sign` x8,
exact lowercase `certificate`/`sign` x0, `LoadAndReset` x6, `TZ_AUTH`
x2, `SecureUcodeLoad` @0x2a3ec8 isolated: `IOCTL_PIL` x0 ±512 B, first
`IOCTL_PIL_TZ_LOAD_IMAGE` @0x2ad4a0 dist 38360 B),
`GPU4SUC1-AUDIT.md` (suc window runs; `SecureUcodeLoad` @0x2a3ec8,
`GraphicsClientRegisterConfig` (U) @0x2a3de8, suc table @0x2a3e28).
Scratch only `tmp/phase-gpu15sign1/` (removed, verified absent).
Logs: `logs/phase-gpu15sign1-census.log` (+ harness logs §4).

Binary spot (live, read-only):
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (GPU14LOADIMG1/GPU4SUC1), no drift headline.

## Verdict: GPU15SIGN-WINDOWS-NAMED

The ±128 B window table (§2) names every windowed hit: both
`Certificate` hits sit in `)Microsoft Root Certificate Authority 20100`
Authenticode-blob runs (with `Washington1`/`Redmond1`/
`Microsoft Corporation1200` neighbours), `Sign` #1 is the head of
`SignalTimingInterface`, and `Sign` #2 is inside
`Enc CONFIG: SignalTypePresent NominalRange` (video-encoder config
runs). No window names a secure-ucode/image-load role. Spatially the
hits are far from the suc anchors (§3): nearest hit to
`SecureUcodeLoad` @0x2a3ec8 is `Sign` @0x2a9fd4 at +24844 B; all other
hits are ≥90 kB after it except `Sign` #1 at −977668 B. None is within
±128 B (or ±512 B) of `SecureUcodeLoad` @0x2a3ec8 / the given
PILRegistration table end 0x2a3de8.

## 1. Whole-file CI Sign/Certificate census (live actuals vs GPU14)

Method: raw substring counts over the full 2875504 B file. `Exact` =
byte-for-byte as listed (capitalized `Certificate`/`Sign` below);
`ci` = case-insensitive ASCII supplement; `U` = UTF-16LE.

| Token | Exact | Offsets (exact) | ci | U |
|---|---|---|---|---|
| `Certificate` | 2 | 0x2bc144, 0x2bd2b1 | 2 (same offsets) | 0 |
| `certificate` | 0 | — | 2 (`Certificate` above) | 0 |
| `Sign` | 8 | 0x1b53c4, 0x2a9fd4, 0x2b9fd6, 0x2baccc, 0x2bb0dc, 0x2bb131, 0x2bb207, 0x2bb4a1 | 8 (same offsets) | 0 |
| `sign` | 0 | — | 8 (`Sign` above) | 0 |
| `SecureUcodeLoad` (control) | 1 | 0x2a3ec8 | 1 | 0 |

Counts match GPU14LOADIMG1 exactly (CI `Certificate` x2 / `Sign` x8,
exact-case lowercase `certificate`/`sign` x0; capitalized exact counts
equal the CI counts because every CI hit is spelled `Certificate`/
`Sign`). All UTF-16LE forms (lowercase and capitalized) x0.

## 2. Windows ±128 B (first 2 Certificate + first 2 Sign hits)

Method (GPU4SUC1): window `[hit-128, hit+128)` (256 B); ASCII runs
>=4 in the chunk + UTF-16LE runs >=4 at absolute-even offsets, absolute
offsets quoted. Actual runs: Certificate windows x9+x9, Sign windows
x4+x6 = 28 total. Quoted below: 23 (≤25) — the 5 edge-truncated runs
are omitted from the tables (offsets only, §2 note) because they touch
a window edge and are incomplete fragments; the harness asserts all
28 live runs (§4). Windows are pairwise non-overlapping (no
overlapping duplicates to skip); each window contains exactly its own
hit and no other CI `Certificate`/`Sign` hit.

Certificate #1 hit 0x2bc144 (in `Certificate` run @0x2bc134),
window 0x2bc0c4..0x2bc1c4, x8 quoted (x9 actual):

| Offset | Enc | Run |
|---|---|---|
| 0x2bc0ee | A | Washington1 |
| 0x2bc103 | A | Redmond1 |
| 0x2bc115 | A | Microsoft Corporation1200 |
| 0x2bc134 | A | )Microsoft Root Certificate Authority 20100 |
| 0x2bc162 | A | 120418234838Z |
| 0x2bc171 | A | 270418235838Z0 |
| 0x2bc199 | A | Washington1 |
| 0x2bc1ae | A | Redmond1 |

Certificate #2 hit 0x2bd2b1 (in `Certificate` run @0x2bd2a1),
window 0x2bd231..0x2bd331, x8 quoted (x9 actual):

| Offset | Enc | Run |
|---|---|---|
| 0x2bd25b | A | Washington1 |
| 0x2bd270 | A | Redmond1 |
| 0x2bd282 | A | Microsoft Corporation1200 |
| 0x2bd2a1 | A | )Microsoft Root Certificate Authority 20100 |
| 0x2bd2cf | A | 210930182225Z |
| 0x2bd2de | A | 300930183225Z0\|1 |
| 0x2bd305 | A | Washington1 |
| 0x2bd31a | A | Redmond1 |

Sign #1 hit 0x1b53c4 (run start), window 0x1b5344..0x1b5444,
x3 quoted (x4 actual):

| Offset | Enc | Run |
|---|---|---|
| 0x1b5382 | A | StandardTimings8 |
| 0x1b53c4 | A | SignalTimingInterface |
| 0x1b5406 | A | HorizontalScreenSizeMM |

Sign #2 hit 0x2a9fd4 (inside run @0x2a9fc8), window
0x2a9f54..0x2aa054, x4 quoted (x6 actual):

| Offset | Enc | Run |
|---|---|---|
| 0x2a9f70 | A | Enc CONFIG: PrefixSeqHdr FrameRateBasedRC |
| 0x2a9fa0 | A | Enc CONFIG: RotationType FlipType |
| 0x2a9fc8 | A | Enc CONFIG: SignalTypePresent NominalRange |
| 0x2a9ff8 | A | Enc CONFIG: ColourDescriptionPresent ColourPrimaries |

Edge-truncated runs omitted from tables (offsets only; harness asserts
strings live): 0x2bc1c0 (right edge, Certificate #1 window),
0x2bd32c (right edge, Certificate #2 window), 0x1b5344 (left edge,
Sign #1 window), 0x2a9f54 (left edge, Sign #2 window), 0x2aa030
(right edge, Sign #2 window).

Reading (strings only): Certificate windows are repeated
Microsoft Root Certificate Authority blob fragments (dates differ:
`120418234838Z`/`270418235838Z0` vs `210930182225Z`/`300930183225Z0|1`);
Sign #1 is a display-timings interface name; Sign #2 is video-encoder
`Enc CONFIG:` keys. None names secure-ucode load/authenticate or
image loading. (Remaining `Sign` hits @0x2b9fd6+ are `Signing…`/
DigiCert Code Signing strings per GPU14 §1, not windowed here.)

## 3. Distance table (all CI hits vs suc anchors)

Anchors: `SecureUcodeLoad` @0x2a3ec8 and PILRegistration table end
0x2a3de8 (given). SC−TE = 224 B, so every TE delta = SC delta + 224.
Delta = hit − anchor (signed, exact).

| Hit | Offset | vs 0x2a3ec8 | vs 0x2a3de8 |
|---|---|---|---|
| Certificate #1 | 0x2bc144 | +0x1827c (+98940) | +0x1835c (+99164) |
| Certificate #2 | 0x2bd2b1 | +0x193e9 (+103401) | +0x194c9 (+103625) |
| Sign #1 | 0x1b53c4 | -0xeeb04 (-977668) | -0xeea24 (-977444) |
| Sign #2 | 0x2a9fd4 | +0x610c (+24844) | +0x61ec (+25068) |
| Sign #3 | 0x2b9fd6 | +0x1610e (+90382) | +0x161ee (+90606) |
| Sign #4 | 0x2baccc | +0x16e04 (+93700) | +0x16ee4 (+93924) |
| Sign #5 | 0x2bb0dc | +0x17214 (+94740) | +0x172f4 (+94964) |
| Sign #6 | 0x2bb131 | +0x17269 (+94825) | +0x17349 (+95049) |
| Sign #7 | 0x2bb207 | +0x1733f (+95039) | +0x1741f (+95263) |
| Sign #8 | 0x2bb4a1 | +0x175d9 (+95705) | +0x176b9 (+95929) |

Nearest hit to either anchor is Sign #2 @0x2a9fd4 (+24844 B / +25068 B);
all others ≥90 kB away (Sign #1 is 977668 B before `SecureUcodeLoad`).
No hit is near the suc table in window terms — consistent with
GPU14LOADIMG1's isolated `SecureUcodeLoad` reading (adjacency only).

## 4. Harness

`scripts/test-gpu15sign1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live DXKM size/sha spot (2875504, `02b3e5ab...` MATCH); whole-file
exact/CI/UTF-16LE counts+offsets (§1: `Certificate` x2, `Sign` x8,
lowercase x0, `SecureUcodeLoad` x1 @0x2a3ec8); per-window live
re-extraction with exact offset/encoding/run asserts (x9/x9/x4/x6 =
28 actuals, 23 quoted non-edge; 5 edge-truncated runs asserted live,
listed by offset in §2); sole-CI-hit-per-window and pairwise
non-overlap checks; exact signed distance asserts for all 10 hits vs
0x2a3ec8 and 0x2a3de8 (§3) incl. nearest-hit +24844; this audit's
tokens (verdict, sha, hit offsets, anchor offsets, quoted runs, key
deltas). `--seed` flips `02b3e5ab` sha prefix in a tmp copy under
`tmp/phase-gpu15sign1/` -> FAIL rc1 (expected). Scratch self-cleaned
in all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu15sign1-census.log`,
`logs/phase-gpu15sign1-harness.log`,
`logs/phase-gpu15sign1-harness-seed.log`,
`logs/phase-gpu15sign1-harness-postcleanup.log`.
