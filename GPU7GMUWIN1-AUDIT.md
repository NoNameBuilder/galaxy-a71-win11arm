# GPU7GMUWIN1-AUDIT — Gmu windows census in qcdxkm7150.sys

Lane GPU7GMUWIN1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU6VEDPIL1-AUDIT.md` (VedPilLoad/
VedPilLoadAndReset = Ved/Venus/VideoCore PIL-TZ path, `IOCTL_PIL_TZ_LOAD_IMAGE`,
`Venus image file`; Gmu tokens x0 in VedPil windows; method: +-128 B window,
gap>0x100 clusters), `GPU2SYS1-AUDIT.md` (whole-file `Gmu` x20 / `VedPil` x14 /
`PIL` x9; binary below), `GPU4SUC1-AUDIT.md` (`SecureUcodeLoad` @0x2a3ec8 /
`SecureUcodeAuthenticate` @0x2a3ed8 bracket suc table @0x2a3e28),
`GPU3MBN1-AUDIT.md` (suc table @0x2a3e28, qcvss table @0x2b6090, distance refs).
Scratch only `tmp/phase-gpu7gmuwin1/` (removed, verified absent).
Logs: `logs/phase-gpu7gmuwin1-census.log` (+ harness logs §4).

Binary spot (live, read-only): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— matches GPU2SYS1/GPU6VEDPIL1.

## Verdict: GPU7GMUWIN-NO-LITERAL

No +-128 B window around the first hit of any Gmu cluster (§1) contains a
literal GMU load mechanism: no `GmuLoad`/`Load`/`firmware`/`Authenticate`/
`IOCTL` token (ci in runs x0 every window), no `SecureUcode` x0, no `VedPil`
x0, no filename/format token (§2). The only loader-adjacent co-occurrence is
C4: `PILRegistration`/`PILActivation` config-name runs @0x2a3cc0/@0x2a3cd0 in
the same config-key neighbourhood as `DisableGmuCG`/`DisableGmuACD` (separate
runs, no `IOCTL_PIL...LOAD/AUTH` image token). Gmu names in-window classify
as power/dcache/mem-init/gate/page-table/disable-config names (§1, §3).
A non-string GMU load route is neither evidenced nor excluded — not claimed.

## 1. Gmu hits, clusters, windows (<=30 table runs)

Whole-file live re-count: `Gmu` ASCII x20, UTF-16LE x0 — MATCH GPU2SYS1 §2
(20/0); no mismatch headline. Offsets (20):

```
0x1490ca 0x149113 0x14911f 0x149134 0x14914c 0x14915b
0x16a99a 0x16a9cc 0x16a9da 0x16a9e6 0x16aab6 0x16aac2 0x16aad7 0x16aaef 0x16aafe
0x2a3148 0x2a3150 0x2a3160
0x2a3d0f 0x2a3d1f
```

Clusters (analyst-defined, GPU6VEDPIL1 method: new cluster when successive-hit
gap >0x100; within-cluster max gap 0xd0, between-cluster gaps
0x2183f/0x13864a/0xbaf): x4 clusters — C1 hits x6 (0x1490ca..0x14915b),
C2 hits x9 (0x16a99a..0x16aafe), C3 hits x3 (0x2a3148..0x2a3160),
C4 hits x2 (0x2a3d0f..0x2a3d1f). Distinct ASCII runs containing a `Gmu` hit:
x20 (harness asserts starts/texts; C3 first hit sits inside
`GraphicsGmuPT` @0x2a3140).

Method: window `[center-128, center+128)` (256 B) around first hit of each
cluster (x4 windows); ASCII runs >=4 in chunk + UTF-16LE runs >=4 at
absolute-even offsets, absolute offsets quoted; `†` = run touches a window
edge (edge-truncated as extracted). UTF-16LE runs x0 in every window.
Full extraction: x57 runs (C1 x13, C2 x17, C3 x14, C4 x13). Table below is
the token-bearing subset — runs containing ci `gmu|gpu|pil|secure` — x25
<=30; the other x32 runs contain none of those substrings and none contains
a load/auth/firmware/IOCTL/`%s`/`.mbn` token (harness asserts all x57).

C1 centre 0x1490ca `[0x14904a,0x14914a)`, Gmu raw x4 in-window (cluster hits
@0x14914c/@0x14915b fall just past right edge), x4 table runs:

| Offset | Enc | Run | Class |
|---|---|---|---|
| 0x1490ca | A | GmuDCacheOp | Gmu dispatch name; DCache op, no load word |
| 0x149113 | A | GmuPwrStart | Gmu power-start name |
| 0x14911f | A | GmuPwrRequestPowerOn | Gmu power-on request name |
| 0x149134 | A | GmuPwrQueryGxPowerStat † | Gmu power-query name; right-edge clip of full `GmuPwrQueryGxPowerState` |

C2 centre 0x16a99a `[0x16a91a,0x16aa1a)`, Gmu raw x4 in-window (remaining
cluster hits @0x16aab6..0x16aafe past right edge), x4 table runs:

| Offset | Enc | Run | Class |
|---|---|---|---|
| 0x16a99a | A | GmuDCacheOp | Gmu dispatch name (repeat of C1 name) |
| 0x16a9cc | A | GmuGetMemInit | Gmu mem-init name; no load-image/firmware word |
| 0x16a9da | A | GmuGateLock | Gmu gate-lock name |
| 0x16a9e6 | A | GmuGateUnlock | Gmu gate-unlock name |

C3 centre 0x2a3148 `[0x2a30c8,0x2a31c8)`, Gmu raw x3 in-window, x11 table runs:

| Offset | Enc | Run | Class |
|---|---|---|---|
| 0x2a30e0 | A | GpuInternal | Gpu internal name |
| 0x2a3118 | A | GraphicsSecurePT | secure-word PT name; not SecureUcode |
| 0x2a3130 | A | SecureGpu | secure-prefix Gpu name; no ucode/load/auth word |
| 0x2a3140 | A | GraphicsGmuPT | Gmu page-table name (holds first C3 Gmu hit @0x2a3148) |
| 0x2a3150 | A | GmuCached | Gmu cached name |
| 0x2a3160 | A | GmuInternal | Gmu internal name |
| 0x2a3170 | A | MdpNonSecurePT | other-peripheral secure/nonsecure PT name |
| 0x2a3180 | A | MdpNonSecure | other-peripheral secure/nonsecure name |
| 0x2a3190 | A | MdpSecurePT | other-peripheral secure PT name |
| 0x2a31a0 | A | MdpSecure | other-peripheral secure name |
| 0x2a31b0 | A | CryptoNonSecurePT | other-peripheral secure/nonsecure PT name |

C4 centre 0x2a3d0f `[0x2a3c8f,0x2a3d8f)`, Gmu raw x2 in-window, x6 table runs:

| Offset | Enc | Run | Class |
|---|---|---|---|
| 0x2a3ca0 | A | GpuResetValue | Gpu reset config-key name |
| 0x2a3cc0 | A | PILRegistration | PIL-prefix config-key name; no IOCTL/load/auth/image word |
| 0x2a3cd0 | A | PILActivation | PIL-prefix config-key name; no IOCTL/load/auth/image word |
| 0x2a3d08 | A | DisableGmuCG | DisableGmu config-key name (holds Gmu hit @0x2a3d0f) |
| 0x2a3d18 | A | DisableGmuACD | DisableGmu config-key name (holds Gmu hit @0x2a3d1f) |
| 0x2a3d28 | A | EnableFallbackToDisableSecureMode | secure-mode config-key name; same run starts GPU4SUC1 suc window |

Table rows total: C1 x4 + C2 x4 + C3 x11 + C4 x6 = 25 <= 30.

## 2. Co-occurrence + filename tokens per window (actuals)

Raw exact-case ASCII counts in the 256 B chunk (UTF-16LE counts for every
token below x0 in every window). `SecureUcode` whole-file x2 @0x2a3ec8/
0x2a3ed8 (GPU4SUC1); `GPUCC` whole-file x0 (also `GpuCC`/`gpucc` x0);
`GmuLoad` whole-file x0.

| Window | Gmu raw (offsets) | SecureUcode | VedPil | PIL exact | GPUCC | GmuLoad/firmware/Authenticate/IOCTL (raw A+U) |
|---|---|---|---|---|---|---|
| C1 `[0x14904a,0x14914a)` | x4 `0x1490ca,0x149113,0x14911f,0x149134` | x0 | x0 | x0 | x0 | x0/x0/x0/x0 |
| C2 `[0x16a91a,0x16aa1a)` | x4 `0x16a99a,0x16a9cc,0x16a9da,0x16a9e6` | x0 | x0 | x0 | x0 | x0/x0/x0/x0 |
| C3 `[0x2a30c8,0x2a31c8)` | x3 `0x2a3148,0x2a3150,0x2a3160` | x0 | x0 | x0 | x0 | x0/x0/x0/x0 |
| C4 `[0x2a3c8f,0x2a3d8f)` | x2 `0x2a3d0f,0x2a3d1f` | x0 | x0 | x2 `@0x2a3cc0,0x2a3cd0` | x0 | x0/x0/x0/x0 |

Run-level ci counts: `gmu` runs C1 x4 / C2 x4 / C3 x3 / C4 x2 (the Gmu runs
above, C3 first hit inside `GraphicsGmuPT`); `gpu` runs x0/x0/x2/x1;
`pil` runs x0/x0/x0/x2 (= the two PIL-prefix runs); `secure` runs
x0/x0/x7/x1 (C3 x7 are PT/secure-prefix names in §1, C4 x1 is
`EnableFallbackToDisableSecureMode`); `load`/`auth`/`firmware`/`ioctl`/
`secureucode`/`vedpil`/`gpucc` ci-run counts x0 in every window.

Filename/format tokens in Gmu windows (exact list): **`%s` x0 and `.mbn` x0
in every window** (raw ASCII and UTF-16LE, and ci in runs). Likewise x0 in
every window, both encodings: `%d`, `qcvss`, `qcdxkmsuc`, `7150`, `sampleap`,
`.elf`, `.mdt`, `.bin`. No filename or format token of any checked form is
present in any Gmu window — no filename feeds a Gmu load name in-window.

Distance refs (GPU3MBN1/GPU4SUC1 tables, for the "elsewhere" contrast):
suc table start @0x2a3e28 is 0x119 B past C4 first hit 0x2a3d0f (and
`SecureUcodeLoad` @0x2a3ec8 is 0x139 B past the C4 window end 0x2a3d8f);
C3 first hit to suc table = 0xce0 B; nearest Gmu hit to any VedPil hit is
C4 last hit 0x2a3d1f -> VedPil first hit 0x2ad1ce = 0x94af B; C4 first hit
to qcvss table @0x2b6090 = 0x12381 B.

## 3. Role class per window (stated evidence only)

- C1/C2 (repeat dispatch-name neighbourhoods): `GmuDCacheOp` in both, plus
  C1 power names (`GmuPwrStart`, `GmuPwrRequestPowerOn`,
  `GmuPwrQueryGxPowerState`) and C2 `GmuGetMemInit`/`GmuGateLock`/
  `GmuGateUnlock`, interleaved with identical generic neighbours in both
  windows (`RecordEvent`, `PopTaskQueue`, `InvalidateDCache`,
  `FlushWriteBuffer`, `InvalidateReadBuffer`, `LogEventL`, `HfiMsgToHost`).
  Class: function/dispatch-table names. No load/auth/firmware/IOCTL word.
- C3: page-table/internal neighbourhood (`GraphicsGmuPT`, `GmuCached`,
  `GmuInternal`, `GpuInternal`, `SecureGpu`, `*SecurePT`/`*NonSecure*`
  names for Graphics/Mdp/Crypto). `secure` ci x7 here is generic
  secure/nonsecure PT naming — `SecureUcode`/`Authenticate` x0. No load word.
- C4: config-key neighbourhood (`GpuResetValue`, `BusResetValue`,
  `PILRegistration`, `PILActivation`, `SleepMode`, `DisableICG`,
  `DisableGmuCG`, `DisableGmuACD`, `EnableFallbackToDisableSecureMode`,
  `DisableCPCrashDump`, `Preemption`, `PreemptionCounter`, left-clipped
  `ateOffscreen`). The two `PIL*` runs sit 0x38/0x48 B before the
  `DisableGmu*` runs in the same config-key list — adjacency of config
  names only, in separate runs, with no `IOCTL_PIL...`/`LOAD_IMAGE`/
  `AUTH_IMAGE` token and no Gmu token inside either PIL run.

Reading (strings only, adjacency — no call/selection claim per caps):
Gmu literals name power, cache-op, mem-init/gate, page-table/internal, and
disable-config functions/keys. They do not name a firmware load mechanism
in any window, unlike the VedPil windows (GPU6VEDPIL1) where
`IOCTL_PIL_TZ_LOAD_IMAGE`/`IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET` error runs
sit inside the loader-name runs themselves. C4 places `PILRegistration`/
`PILActivation` config names near `DisableGmu*` names, but that is not a
literal load path for Gmu: no image/auth/IOCTL/filename token joins them.

Exact basis for NO-LITERAL: (i) `load`/`auth`/`firmware`/`ioctl` ci-run
counts x0 in all four windows and `GmuLoad` raw x0 whole-file; (ii)
`SecureUcode` x0 and `VedPil` x0 in all four windows, `PIL` exact only
C4 x2 in `PILRegistration`/`PILActivation` runs with no IOCTL/load/auth
word in any window run; (iii) `GPUCC` x0 whole-file and in-window;
(iv) `%s`/`.mbn` x0 (plus other filename tokens) in all four windows.

## 4. Harness

`scripts/test-gpu7gmuwin1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot (2875504, `02b3e5ab...`); whole-file `Gmu` x20 offsets
exact + UTF-16LE x0 (MATCH GPU2SYS1), `SecureUcode` x2 / `VedPil` x14 /
`PIL` x9 / `GPUCC` x0 / `GmuLoad` x0 whole-file; cluster split x4
(gap >0x100, sizes 6/9/3/2, first hits exact); per-window live re-extraction
exact offset/enc/run asserts for all x57 full-window runs (C1 x13, C2 x17,
C3 x14, C4 x13, incl. edge-clipped variants; UTF-16LE runs x0) and the
x25 token-bearing table subset (<=30); per-window raw
Gmu/SecureUcode/VedPil/PIL/GPUCC counts+offsets (§2 table); load-class
absence (`load`/`auth`/`firmware`/`ioctl` ci-runs x0, `GmuLoad`/
`firmware`/`Authenticate`/`IOCTL` raw x0 both encodings, every window);
filename/format absence (`%s`/`.mbn`/`%d`/`qcvss`/`qcdxkmsuc`/`7150`/
`sampleap`/`.elf`/`.mdt`/`.bin` x0 both encodings, every window); role-class
checks (Gmu run texts/classes per cluster, C4 PIL runs in separate runs
from `DisableGmu*` runs, `secure`-ci runs are PT/config names only);
distance refs (§2); this audit's tokens (verdict, sha, table names, key
offsets). `--seed` flips the `02b3e5ab` sha prefix in a tmp copy of this
audit under `tmp/phase-gpu7gmuwin1/` -> FAIL rc1 (expected). Scratch
self-cleaned in all modes; post-cleanup default run PASS rc0 with scratch
absent. Logs: `logs/phase-gpu7gmuwin1-census.log`,
`logs/phase-gpu7gmuwin1-harness.log`,
`logs/phase-gpu7gmuwin1-harness-seed.log`,
`logs/phase-gpu7gmuwin1-harness-postcleanup.log`.
