# GPU6VEDPIL1-AUDIT — VedPil/PIL load context in qcdxkm7150.sys

Lane GPU6VEDPIL1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU5QCVSS1-AUDIT.md` (qcvss table windows
hold NO loader token — `VedPil`/`Gmu`/`PIL` ci x0 in CW runs; whole-file
`VedPil` x14 / `Gmu` x20 / `PIL` x9 live elsewhere), `GPU4SUC1-AUDIT.md`
(suc window method; `SecureUcodeLoad`/`SecureUcodeAuthenticate` bracket the
suc table), `GPU2SYS1-AUDIT.md` (whole-file counts live, no-filename
verdict; contexts @0x2ad1c8 `FATAL:VedPilLoad failed in VedPilLoadAndReset`,
@0x2ad238 `FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET ...`, @0x2ad498
`Calling IOCTL_PIL_TZ_LOAD_IMAGE`, @0x2ad508 `Failed to open Venus image
file`). Scratch only `tmp/phase-gpu6vedpil1/` (removed, verified absent).
Logs: `logs/phase-gpu6vedpil1-census.log` (+ harness logs §4).

Binary spot (live, read-only): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— matches GPU2SYS1/GPU4SUC1/GPU5QCVSS1.

## Verdict: GPU6VEDPIL-LOADPATH-EVIDENCED

The first-3-hit windows (union table §1) contain, in-window, the loader
pair `FATAL:VedPilLoad failed in VedPilLoadAndReset` (x2 runs
@0x2ad1c8/@0x2ad1f8) immediately followed by
`FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset`
@0x2ad238, with exact `PIL` raw x1 @0x2ad244 inside *each* of W1/W2/W3
(§2) — VedPil is evidenced, at string-adjacency level only (no code proof
per caps), as a PIL-TZ load/auth/reset path. Supplementary cluster-first
windows C2–C4 (§1) extend this to `IOCTL_PIL_TZ_LOAD_IMAGE failed in
VedPilLoad` and `VedPilUnload`, in Venus/VideoCore context
(`Failed to open Venus image file`, `VedPilLoadAndReset failed in
VedInitVideoCore`). GMU/GPU-specific and filename attribution is
NO-LITERAL per-window (§2): `Gmu`/`Gpu`/`GPU` raw x0 and `.mbn`/`qcvss`/
`7150` filename tokens x0 (ASCII+UTF-16LE) in every VedPil window —
whole-file `Gmu` x20 / `Gpu` x4 / `GPU` x10 live far from all VedPil hits.
So: evidenced PIL load path for the Ved/Venus/VideoCore peripheral; not
evidenced as the GMU firmware loader, and no filename feeds it in-window.

## 1. VedPil hits, clusters, windows (<=30 table runs)

Whole-file live re-count: `VedPil` ASCII x14, UTF-16LE x0 — MATCH
GPU2SYS1 §2 (14/0). Offsets (14):

```
0x2ad1ce 0x2ad1e3 0x2ad1fe 0x2ad213 0x2ad26a 0x2ad2b2
0x2ad590 0x2ad5c8 0x2ad60f 0x2ad647
0x2adeee 0x2adf26
0x2ae70e 0x2ae73e
```

Clusters (analyst-defined: new cluster when successive-hit gap >0x100;
within-cluster max gap 0x57, between-cluster gaps 0x2de/0x8a7/0x7e8):
x4 clusters — C1 hits x6 (0x2ad1ce..0x2ad2b2), C2 hits x4
(0x2ad590..0x2ad647), C3 hits x2 (0x2adeee..0x2adf26), C4 hits x2
(0x2ae70e..0x2ae73e). Distinct ASCII runs containing a `VedPil` hit:
x12, starts @0x2ad1c8, 0x2ad1f8, 0x2ad238, 0x2ad280, 0x2ad568, 0x2ad5a0,
0x2ad5e8, 0x2ad620, 0x2adee8, 0x2adf20, 0x2ae708, 0x2ae738.

Method (GPU4SUC1/GPU5QCVSS1): window `[center-128, center+128)` (256 B);
ASCII runs >=4 in chunk + UTF-16LE runs >=4 at absolute-even offsets,
absolute offsets quoted; `†` = run touches a window edge (edge-truncated
as extracted). UTF-16LE runs x0 in every window below (all runs ASCII).

Primary windows = ±128 B around first 3 VedPil hits (all in C1):
W1 centre 0x2ad1ce `[0x2ad14e,0x2ad24e)` x7 runs; W2 centre 0x2ad1e3
`[0x2ad163,0x2ad263)` x6; W3 centre 0x2ad1fe `[0x2ad17e,0x2ad27e)` x5.
W1 truncates the @0x2ad238 run to `FATAL:IOCTL_PIL_TZ_AUT`, W2 to
`...AND_RESET fai` (+ left-clips `Property type`), W3 left-clips
`SessionInit FW Version:%s 0x%.8x` (harness asserts these clipped actuals).
Union U = `[0x2ad14e,0x2ad27e)` (304 B), x7 runs, tabled below — the
W1/W2/W3 clips are the same runs window-clipped, not extra table rows.

Supplementary windows = ±128 B around first hit of clusters C2–C4
(C1 = W1): C2 centre 0x2ad590 `[0x2ad510,0x2ad610)` x5; C3 centre
0x2adeee `[0x2ade6e,0x2adf6e)` x6; C4 centre 0x2ae70e
`[0x2ae68e,0x2ae78e)` x5. Audit table rows total: U x7 + C2 x5 + C3 x6 +
C4 x5 = 23 <= 30.

Union U (W1–W3), x7:

| Offset | Enc | Run |
|---|---|---|
| 0x2ad14e | A | %.8x † (left edge; tail of full run @0x2ad108) |
| 0x2ad158 | A | VedParseSysProperty type |
| 0x2ad178 | A | VedHfiSessionInit FW Version:%s 0x%.8x |
| 0x2ad1a0 | A | VedParseSysProperty type unknown |
| 0x2ad1c8 | A | FATAL:VedPilLoad failed in VedPilLoadAndReset |
| 0x2ad1f8 | A | FATAL:VedPilLoad failed in VedPilLoadAndReset 0x%.8x 0x%.8x |
| 0x2ad238 | A | FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset |

(Trailing space in the `0x%.8x` format-variant runs is preserved in the
harness expected lists.)

C2 `[0x2ad510,0x2ad610)`, x5:

| Offset | Enc | Run |
|---|---|---|
| 0x2ad510 | A | iled to open Venus image file † (left; full @0x2ad508) |
| 0x2ad530 | A | FATAL:Failed to open Venus image file 0x%.8x 0x%.8x |
| 0x2ad568 | A | FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad |
| 0x2ad5a0 | A | FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad 0x%.8x 0x%.8x |
| 0x2ad5e8 | A | FATAL:IOCTL_PIL_UNLOAD_IMAGE failed in V † (right edge) |

C3 `[0x2ade6e,0x2adf6e)`, x6:

| Offset | Enc | Run |
|---|---|---|
| 0x2ade6e | A | VedInitVideoCore † (left; tail of full @0x2ade50) |
| 0x2ade80 | A | FATAL:VedTzWarmboot failed in VedInitVideoCore 0x%.8x 0x%.8x |
| 0x2adec0 | A | VedSmmuSetState NULL pVedTzWarmboot |
| 0x2adee8 | A | FATAL:VedPilLoadAndReset failed in VedInitVideoCore |
| 0x2adf20 | A | FATAL:VedPilLoadAndReset failed in VedInitVideoCore 0x%.8x 0x%.8x |
| 0x2adf68 | A | FATAL: † (right edge) |

C4 `[0x2ae68e,0x2ae78e)`, x5:

| Offset | Enc | Run |
|---|---|---|
| 0x2ae698 | A | FATAL:Venus not idle in VedDeInitVideoCore |
| 0x2ae6c8 | A | FATAL:Venus not idle in VedDeInitVideoCore 0x%.8x 0x%.8x |
| 0x2ae708 | A | FATAL:VedPilUnload failed in VedDeInitVideoCore |
| 0x2ae738 | A | FATAL:VedPilUnload failed in VedDeInitVideoCore 0x%.8x 0x%.8x |
| 0x2ae778 | A | FATAL:VedOcmemDeactiva † (right edge) |

## 2. PIL/Gmu co-occurrence + filename tokens per window (actuals)

Raw exact-case ASCII counts in the 256 B chunk (UTF-16LE counts for
`VedPil`/`PIL`/`Gmu`/`.mbn`/`qcvss`/`7150` are x0 in every window and
whole-file for VedPil/PIL/Gmu). `pil` ci in runs counts the `Pil` inside
`VedPil` itself, so it is NOT independent co-occurrence — exact `PIL`
raw is the independent token.

| Window | VedPil raw (offsets) | PIL raw exact | Gmu/Gpu/GPU raw | vedpil-ci runs | pil-ci runs |
|---|---|---|---|---|---|
| W1 | x4 `0x2ad1ce,0x2ad1e3,0x2ad1fe,0x2ad213` | x1 @0x2ad244 | x0/x0/x0 | x2 | x3 |
| W2 | x4 (same offsets) | x1 @0x2ad244 | x0/x0/x0 | x2 | x3 |
| W3 | x5 (+0x2ad26a) | x1 @0x2ad244 | x0/x0/x0 | x3 | x3 |
| U | x5 (W3 list) | x1 @0x2ad244 | x0/x0/x0 | x3 | x3 |
| C2 | x2 `0x2ad590,0x2ad5c8` | x3 @0x2ad574,0x2ad5ac,0x2ad5f4 | x0/x0/x0 | x2 | x3 |
| C3 | x2 `0x2adeee,0x2adf26` | x0 | x0/x0/x0 | x2 | x2 (=VedPil runs only) |
| C4 | x2 `0x2ae70e,0x2ae73e` | x0 | x0/x0/x0 | x2 | x2 (=VedPil runs only) |

Whole-file offsets (live, for the "elsewhere" contrast): `PIL` exact x9
@0x2a3cc0, 0x2a3cd0, 0x2ad244, 0x2ad28c, 0x2ad4a6, 0x2ad574, 0x2ad5ac,
0x2ad5f4, 0x2ad62c — x4 of 9 fall in VedPil windows (W1–W3 x1 shared
@0x2ad244; C2 x3; the other x5 sit outside: 0x2ad28c in the VedPil run
@0x2ad280 just past the W3 edge, 0x2ad4a6 in `Calling
IOCTL_PIL_TZ_LOAD_IMAGE` @0x2ad498 (no VedPil token), 0x2ad62c in the
VedPil run @0x2ad620 just past the C2 edge, 0x2a3cc0/0x2a3cd0 far away). `Gmu` x20 @0x1490ca, 0x149113, 0x14911f,
0x149134, 0x14914c, 0x14915b, 0x16a99a, 0x16a9cc, 0x16a9da, 0x16a9e6,
0x16aab6, 0x16aac2, 0x16aad7, 0x16aaef, 0x16aafe, 0x2a3148, 0x2a3150,
0x2a3160, 0x2a3d0f, 0x2a3d1f — nearest to any VedPil hit is 0x2a3d1f,
>0xF000 B before C1; `Gpu` x4 / `GPU` x10 whole-file likewise ×0 in all
VedPil windows. Counts MATCH GPU2SYS1 §2 (`Gmu` 20/0, `VedPil` 14/0,
`PIL` 9/0).

Filename/format tokens in VedPil windows (exact list, per window set):

- Present: `%s` x1 raw in W1/W2/W3/U @0x2ad195 (inside `VedHfiSessionInit
  FW Version:%s 0x%.8x` @0x2ad178 — a version-log format, no filename);
  `%.8x` log-format fragments in the paired format-variant runs (§1);
  generic noun phrase `Venus image file` x2 runs in C2 (no path, no
  extension — `FATAL:Failed to open Venus image file` @0x2ad530).
- Absent x0 in *every* window (W1,W2,W3,U,C2,C3,C4), raw ASCII and
  UTF-16LE: `.mbn`, `.elf`, `.mdt`, `.bin`, `qcvss`, `qcdxkmsuc`, `7150`,
  `sampleap`, `%d`. No `.mbn`/filename token of any form in any VedPil
  window — filename selection for this load path is not literal here.

## 3. Role class per window (stated evidence only)

- (a) Loader-function-name fragments — only *inside* error strings,
  never a standalone run in any window (harness asserts no run equals a
  loader name): `VedPilLoad` (U x2 runs, C2 x2), `VedPilLoadAndReset`
  (U x3 runs incl. @0x2ad238, C3 x2), `VedPilUnload` (C4 x2, C2 clipped),
  `IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET` (U @0x2ad238), `IOCTL_PIL_TZ_LOAD_IMAGE`
  (C2 x2), `IOCTL_PIL_UNLOAD_IMAGE` (C2 clipped @0x2ad5e8). Standalone
  function-name runs in-window (`VedParseSysProperty`, `VedHfiSessionInit`,
  `VedInitVideoCore`, `VedSmmuSetState`) name Ved/HFI/VideoCore handling,
  not loading.
- (b) Peripheral-name fragments: `Ved*` prefix on every VedPil-window
  run of class (a); explicit `Venus` (C2 `Venus image file` x2 runs,
  C4 `Venus not idle` x2), `VideoCore` (C3/C4 `VedInitVideoCore`/
  `VedDeInitVideoCore`), `VedHfi` FW-session (U @0x2ad178). `Gmu`/`Gpu`/
  `GPU`/`Graphics` peripheral names x0 in all windows.
- (c) Error strings: every one of the x12 distinct whole-file runs
  containing `VedPil` is a `FATAL:... failed in ...` string, each paired
  with a `0x%.8x 0x%.8x` format variant (§1 tables show the pairs).

Reading (strings only, adjacency — no call/selection claim per caps):
VedPilLoad/VedPilLoadAndReset/VedPilUnload are the failure-side names of
a PIL-TZ auth/load/unload-and-reset sequence for the Ved (Venus/
VideoCore, HFI-session) peripheral. That evidences VedPil as *a* firmware
load path (§Verdict), but the peripheral named in-window is Venus/
VideoCore, not GMU/GPU, and no filename token (§2) connects it to any
staged .mbn. GMU-specific load attribution from these windows: ×0 basis.

Exact basis for LOADPATH-EVIDENCED + NO-LITERAL qualifier: (i) U holds
`VedPilLoadAndReset` runs @0x2ad1c8/0x2ad1f8 and the
`IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset` run
@0x2ad238 with exact `PIL` @0x2ad244 inside W1, W2 and W3 each;
(ii) C2 holds `IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad` @0x2ad568
with `Venus image file` @0x2ad530 in-window; (iii) `Gmu`/`Gpu`/`GPU`
x0 and `.mbn`/`qcvss`/`7150`/`sampleap` x0 (both encodings) in all
seven windows. A non-string (numeric/TZ-side) GMU selection route is
neither evidenced nor excluded by strings alone — not claimed.

## 4. Harness

`scripts/test-gpu6vedpil1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot (2875504, `02b3e5ab...`); whole-file `VedPil` x14
offsets exact + `PIL` x9 / `Gmu` x20 / `Gpu` x4 / `GPU` x10 offsets/counts
(MATCH GPU2SYS1); cluster split x4 (gap >0x100, sizes 6/4/2/2); per-window
live re-extraction exact offset/enc/run asserts (W1 x7, W2 x6, W3 x5,
U x7, C2 x5, C3 x6, C4 x5 actuals, incl. edge-clipped variants; table
rows 23 <=30; UTF-16LE runs x0); per-window raw VedPil/PIL/Gmu/Gpu/GPU
counts+offsets (§2 table); filename/format token absence
(`.mbn`/`.elf`/`.mdt`/`.bin`/`qcvss`/`qcdxkmsuc`/`7150`/`sampleap`/`%d`
x0 both encodings, `%s` x1 W/U only); role-class checks (all x12 VedPil
runs are `FATAL:... failed in ...`, no standalone loader-name run,
Venus/VideoCore runs in C2–C4, `Gmu`/`gpu` ci x0 in window runs); this
audit's tokens (verdict, sha, table names, key offsets). `--seed` flips
the `02b3e5ab` sha prefix in a tmp copy of this audit under
`tmp/phase-gpu6vedpil1/` -> FAIL rc1 (expected). Scratch self-cleaned in
all modes; post-cleanup default run PASS rc0 with scratch absent. Logs:
`logs/phase-gpu6vedpil1-census.log`,
`logs/phase-gpu6vedpil1-harness.log`,
`logs/phase-gpu6vedpil1-harness-seed.log`,
`logs/phase-gpu6vedpil1-harness-postcleanup.log`.
