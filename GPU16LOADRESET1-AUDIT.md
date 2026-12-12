# GPU16LOADRESET1-AUDIT — LoadAndReset windows in qcdxkm7150.sys

Lane GPU16LOADRESET1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (raw ASCII/UTF-16LE substring
counts + >=4-char runs), `nice -n 10`, ≤30s/run.
Prior: `GPU14LOADIMG1-AUDIT.md` (`LoadAndReset` x6 ASCII exact @0x2ad1e9,
0x2ad219, 0x2ad270, 0x2ad2b8, 0x2adef4, 0x2adf2c; `LoadImage`/
`AuthenticateImage`/`VerifyImage` x0; `SecureUcodeLoad` @0x2a3ec8 isolated
from `PIL_TZ_LOAD` @0x2ad4a0), `GPU15SIGN1-AUDIT.md` (window method ±128 B +
distance-table style; Sign/Certificate = `Signal*` + MS Root CA strings),
`GPU6VEDPIL1-AUDIT.md` (PIL load windows for contrast: `VedPilLoadAndReset`
runs @0x2ad1c8/0x2ad1f8/0x2ad238/0x2ad280, C3 @0x2adee8/0x2adf20,
`IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET` @0x2ad238).
Scratch only `tmp/phase-gpu16loadreset1/` (removed, verified absent).
Logs: `logs/phase-gpu16loadreset1-census.log` (+ harness logs §4).

Binary spot (live, read-only):
`vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`, 2875504 B,
sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH (GPU14LOADIMG1/GPU15SIGN1/GPU6VEDPIL1), no drift headline.

## Verdict: GPU16LOADRESET-NO-FW-ADJACENCY

The ±128 B windows (§2, named in union tables) name every `LoadAndReset`
hit: hits #1–#4 sit in the overlapping VedPil/PIL-TZ cluster
(`VedPilLoad`/`VedPilLoadAndReset` + `IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET`
FATAL runs; PIL/image/auth/reset classes present), hits #5–#6 sit in the
`VedPilLoadAndReset failed in VedInitVideoCore` pair (reset class only;
PIL/image/auth x0). No window contains a firmware-filename token (§3):
`.mbn`/`.img`/`.elf`/`7150`/`soc` (ci) are x0 in every window, ASCII and
UTF-16LE, so there is no firmware-filename adjacency to any hit. All hits
are 37665–41060 B after `SecureUcodeLoad` @0x2a3ec8 (exact §3).

## 1. Whole-file LoadAndReset census (live actuals vs GPU14)

Method: raw substring counts over the full 2875504 B file. `Exact` =
byte-for-byte as listed; `U` = UTF-16LE count of the same string.

| Token | Exact | Offsets (exact) | U |
|---|---|---|---|
| `LoadAndReset` | 6 | 0x2ad1e9, 0x2ad219, 0x2ad270, 0x2ad2b8, 0x2adef4, 0x2adf2c | 0 |
| `SecureUcodeLoad` (control) | 1 | 0x2a3ec8 | 0 |

Offsets MATCH GPU14LOADIMG1 §1 exactly (no drift). Every hit is the tail
of `VedPilLoadAndReset` inside a `FATAL:... failed in ...` run (§2); no
standalone `LoadAndReset` run exists. Control as GPU14: `LoadImage`/
`AuthenticateImage`/`VerifyImage` re-found x0 (census log).

## 2. Windows ±128 B per hit (dedupe overlaps stated)

Method (GPU15SIGN1/GPU6VEDPIL1): window `[hit-128, hit+128)` (256 B);
ASCII runs >=4 in the chunk + UTF-16LE runs >=4 at absolute-even offsets,
absolute offsets quoted. UTF-16LE runs x0 in every window (all runs ASCII).

Actual per-hit windows: W1 0x2ad169..0x2ad269 x6 runs; W2
0x2ad199..0x2ad299 x6; W3 0x2ad1f0..0x2ad2f0 x5; W4 0x2ad238..0x2ad338 x4;
W5 0x2ade74..0x2adf74 x6; W6 0x2adeac..0x2adfac x6 — 33 run instances
including clipped duplicates (harness asserts all 33 live, §4).

Dedupe: W1–W4 overlap in one chain (W1∩W2, W1∩W3, W1∩W4, W2∩W3, W2∩W4,
W3∩W4 all non-empty) forming union U14 `[0x2ad169,0x2ad338)`; W5∩W6
non-empty forming union U56 `[0x2ade74,0x2adfac)`; U14/U56 disjoint
(gap 0x2ade74−0x2ad338 = 2876 B). Union runs deduped: x9 + x7 = 16
distinct runs. Quoted below (non-edge only): x7 + x5 = 12 ≤30. The 4
edge-truncated union runs are omitted from the tables (offsets only,
§2 note); clipped per-hit variants of union runs are asserted live by
the harness, not re-tabled.

Union U14 `[0x2ad169,0x2ad338)`, x7 quoted (x9 actual):

| Offset | Enc | Run |
|---|---|---|
| 0x2ad178 | A | VedHfiSessionInit FW Version:%s 0x%.8x |
| 0x2ad1a0 | A | VedParseSysProperty type unknown |
| 0x2ad1c8 | A | FATAL:VedPilLoad failed in VedPilLoadAndReset |
| 0x2ad1f8 | A | FATAL:VedPilLoad failed in VedPilLoadAndReset 0x%.8x 0x%.8x |
| 0x2ad238 | A | FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset |
| 0x2ad280 | A | FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset 0x%.8x 0x%.8x |
| 0x2ad2d8 | A | FATAL:VedHfiInterfaceQueuesInit failed in VedHfiReset |

Union U56 `[0x2ade74,0x2adfac)`, x5 quoted (x7 actual):

| Offset | Enc | Run |
|---|---|---|
| 0x2ade80 | A | FATAL:VedTzWarmboot failed in VedInitVideoCore 0x%.8x 0x%.8x |
| 0x2adec0 | A | VedSmmuSetState NULL pVedTzWarmboot |
| 0x2adee8 | A | FATAL:VedPilLoadAndReset failed in VedInitVideoCore |
| 0x2adf20 | A | FATAL:VedPilLoadAndReset failed in VedInitVideoCore 0x%.8x 0x%.8x |
| 0x2adf68 | A | FATAL:VedTzSetCPAStart failed in VedVcmCreate |

(Trailing space in the `0x%.8x` format-variant runs is preserved in the
harness expected lists.)

Edge-truncated union runs omitted from tables (offsets only; harness
asserts strings live): 0x2ad169 (left edge, U14), 0x2ad310 (right edge,
U14), 0x2ade74 (left edge, U56), 0x2adf98 (right edge, U56).

Class per window (quoted tokens only; raw exact counts in the 256 B
chunk: `PIL`, `IMAGE`, `AUTH`, `RESET` uppercase inside the IOCTL runs,
`Reset` = `LoadAndReset` tail):

| Hit | Offset | Window | PIL | image (`IMAGE`) | auth (`AUTH`) | reset (`RESET`/`Reset`) | other filename (FW §3) |
|---|---|---|---|---|---|---|---|
| W1 #1 | 0x2ad1e9 | 0x2ad169..0x2ad269 | x1 @0x2ad244 | x1 @0x2ad250 | x1 @0x2ad24b | x1/x2 | x0 |
| W2 #2 | 0x2ad219 | 0x2ad199..0x2ad299 | x2 | x1 | x2 | x1/x3 | x0 |
| W3 #3 | 0x2ad270 | 0x2ad1f0..0x2ad2f0 | x2 | x2 | x2 | x2/x4 | x0 |
| W4 #4 | 0x2ad2b8 | 0x2ad238..0x2ad338 | x2 | x2 | x2 | x2/x3 | x0 |
| W5 #5 | 0x2adef4 | 0x2ade74..0x2adf74 | x0 | x0 | x0 | x0/x2 | x0 |
| W6 #6 | 0x2adf2c | 0x2adeac..0x2adfac | x0 | x0 | x0 | x0/x2 | x0 |

Reading (strings only): W1–W4 name the PIL-TZ auth-image-and-reset
failure path in `VedPilLoadAndReset` (GPU6 contrast); W5–W6 name only
`VedPilLoadAndReset failed in VedInitVideoCore` (VideoCore init context,
no IOCTL/PIL token in-window). No window names a GMU/GPU loader, and no
window names a file (§3).

## 3. Firmware-filename adjacency + distance to SecureUcodeLoad

FW token set: `.mbn`, `.img`, `.elf`, `7150`, `soc` (ci). Per hit, in its
±128 B window (quoted or x0 token):

| Hit | Offset | .mbn | .img | .elf | 7150 | soc (ci) | FW adjacency | vs SecureUcodeLoad @0x2a3ec8 |
|---|---|---|---|---|---|---|---|---|
| #1 | 0x2ad1e9 | x0 | x0 | x0 | x0 | x0 | N | +0x9321 (+37665) |
| #2 | 0x2ad219 | x0 | x0 | x0 | x0 | x0 | N | +0x9351 (+37713) |
| #3 | 0x2ad270 | x0 | x0 | x0 | x0 | x0 | N | +0x93a8 (+37800) |
| #4 | 0x2ad2b8 | x0 | x0 | x0 | x0 | x0 | N | +0x93f0 (+37872) |
| #5 | 0x2adef4 | x0 | x0 | x0 | x0 | x0 | N | +0xa02c (+41004) |
| #6 | 0x2adf2c | x0 | x0 | x0 | x0 | x0 | N | +0xa064 (+41060) |

All x0 above are exact ASCII and UTF-16LE in-window (harness asserts
both; UTF-16LE runs x0 per §2). Whole-file contrast (live): `.mbn` x1
@0x2a66b8 (27441 B before hit #1, outside every window), `.img` x0,
`.elf` x0, `7150` x0 exact, `soc` ci x8 @0x13360d, 0x13363d, 0x133db3,
0x133ddb, 0x2b1e43, 0x2b1e6b, 0x2b1f7d, 0x2b1fad (none in any window).
Nearest hit to `SecureUcodeLoad` is #1 @0x2ad1e9 at +37665 B; none is
within ±128 B (or ±512 B, GPU14) of the suc anchor — consistent with
GPU14's isolated-suc reading (adjacency only).

## 4. Harness

`scripts/test-gpu16loadreset1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live DXKM size/sha spot (2875504, `02b3e5ab...` MATCH); whole-file
`LoadAndReset` x6 offsets exact + UTF-16LE x0 + ci x6 == exact,
`SecureUcodeLoad` x1 @0x2a3ec8 control, FW whole-file counts (`.mbn` x1
@0x2a66b8, `.img`/`.elf`/`7150` x0, `soc` ci x8 listed); per-hit window
live re-extraction exact offset/encoding/run asserts (x6/x6/x5/x4/x6/x6
= 33 actuals incl. clipped variants; union x9+x7 = 16 distinct, 12
quoted non-edge ≤30, 4 edge-truncated asserted live by offset in §2);
W1–W4/U14 and W5–W6/U56 overlap + group-disjoint (2876 B gap) checks;
per-window class counts (`PIL`/`IMAGE`/`AUTH`/`RESET`/`Reset`, §2 table)
and FW x0 both encodings per window (§3 table); exact signed distance
asserts for all 6 hits vs 0x2a3ec8 (§3) incl. nearest +37665; this
audit's tokens (verdict, sha, hit offsets, quoted runs, key deltas).
`--seed` flips `02b3e5ab` sha prefix in a tmp copy under
`tmp/phase-gpu16loadreset1/` -> FAIL rc1 (expected). Scratch self-cleaned
in all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu16loadreset1-census.log`,
`logs/phase-gpu16loadreset1-harness.log`,
`logs/phase-gpu16loadreset1-harness-seed.log`,
`logs/phase-gpu16loadreset1-harness-postcleanup.log`.
