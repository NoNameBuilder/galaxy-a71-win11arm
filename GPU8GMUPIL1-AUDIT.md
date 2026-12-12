# GPU8GMUPIL1-AUDIT — deep C4 window in qcdxkm7150.sys

Lane GPU8GMUPIL1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU7GMUWIN1-AUDIT.md` (C4 x2 Gmu hits
@0x2a3d0f/0x2a3d1f, `PILRegistration`/`PILActivation` @0x2a3cc0/0x2a3cd0 with
`DisableGmuCG`/`DisableGmuACD`; `SecureUcode` x0 in +-128 B windows,
whole-file @0x2a3ec8, 0x139 past C4 window end 0x2a3d8f),
`GPU6VEDPIL1-AUDIT.md` (VedPilLoad window method: file-order run extraction,
raw+ci token counts per window, filename/format absence checks),
`GPU4SUC1-AUDIT.md` (suc window @0x2a3e28; `SecureUcodeLoad` @0x2a3ec8 /
`SecureUcodeAuthenticate` @0x2a3ed8 bracket suc table after
`GraphicsClientRegisterConfig` @0x2a3de8).
Scratch only `tmp/phase-gpu8gmupil1/` (removed, verified absent).
Logs: `logs/phase-gpu8gmupil1-census.log` (+ harness logs §4).

Binary spot (live, read-only): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— MATCH GPU7GMUWIN1/GPU6VEDPIL1/GPU4SUC1; no mismatch headline.

## Verdict: GPU8GMUPIL-REGISTRATION-NAMED

Deep capped window (§1) names a registration->activation->disable
config-key sequence in file order: `PILRegistration` @0x2a3cc0 ->
`PILActivation` @0x2a3cd0 -> `DisableGmuCG` @0x2a3d08 (Gmu hit @0x2a3d0f) ->
`DisableGmuACD` @0x2a3d18 (hit @0x2a3d1f), with `SleepMode`/`DisableICG`
intervening (§2), followed later in-window by
`GraphicsClientRegisterConfig` (UTF-16LE @0x2a3de8). This is
string/config-key adjacency only — no `load`/`auth`/`firmware`/`IOCTL`/
image/filename token joins the PIL runs to the Gmu runs (§2, unlike
GPU6VEDPIL1 VedPil windows), GX/VENUS name tokens are x0, and
`SecureUcode` x0 in-window is a cap consequence (missing interval §1).
No load-path claim.

## 1. Relocated hits, deep window, cap, full run table (x34 <=50)

Live re-location (actuals): `Gmu` whole-file x20 (GPU7GMUWIN1 offsets;
C4 = last x2 @0x2a3d0f, 0x2a3d1f, inside `DisableGmuCG`/`DisableGmuACD`);
`PILRegistration` x1 @0x2a3cc0; `PILActivation` x1 @0x2a3cd0;
`DisableGmuCG` x1 @0x2a3d08; `DisableGmuACD` x1 @0x2a3d18;
`SecureUcode` x2 whole-file @0x2a3ec8 (`SecureUcodeLoad`), 0x2a3ed8
(`SecureUcodeAuthenticate`), x0 in capped window.

Deep window definition: C4start = first C4 hit 0x2a3d0f, C4end = last C4
hit 0x2a3d1f (GPU7GMUWIN1 cluster range). Uncapped `[0x2a3d0f-512,
0x2a3d1f+512)` = `[0x2a3b0f,0x2a3f1f)`. **Cap stated:** right edge capped
at suc cluster/table start 0x2a3e28 (GPU4SUC1 suc table start; distance
C4first->suc start = 0x119, C4lastHit->suc start = 0x109). Capped window
`[0x2a3b0f,0x2a3e28)`, 793 B. **Missing interval** excluded by cap:
`[0x2a3e28,0x2a3f1f)`, 0xf7 B — contains suc UTF-16LE entries
`qcdxkmsuc850.mbn` @0x2a3e28 .. `qcdxkmsuc8280.mbn` @0x2a3ea0 and
`SecureUcodeLoad` @0x2a3ec8 / `SecureUcodeAuthenticate` @0x2a3ed8
(suc start -> SecureUcodeLoad = 0xa0). Left/right edges fall in 0x00
padding (first run starts 0x2a3b10, right run ends before 0x2a3e20);
no run is edge-truncated.

Method (GPU6VEDPIL1): ASCII runs >=4 in chunk + UTF-16LE runs >=4 at
absolute-even offsets, file order, absolute offsets quoted. x34 runs
(ASCII x31, UTF-16LE x3). Format column: `%s`/`%d` token in that run
(only `DCVS\%s` carries `%s`; `%d` x0 in every run).

| Offset | Enc | Run | Format |
|---|---|---|---|
| 0x2a3b10 | A | VertexFetchInterruptsActive | — |
| 0x2a3b30 | A | EnableTrash | — |
| 0x2a3b40 | A | FlushTLBOnEverySubmit | — |
| 0x2a3b68 | U | Offset | — |
| 0x2a3b78 | U | Address | — |
| 0x2a3b98 | A | DCVS\%s | %s |
| 0x2a3ba0 | A | AlgMaxClampPstate | — |
| 0x2a3bb8 | A | AlgMinClampPstate | — |
| 0x2a3bd0 | A | UseDefaultModel | — |
| 0x2a3be0 | A | IncreaseFilterBw | — |
| 0x2a3bf8 | A | IncreaseFilterBwOffscreen | — |
| 0x2a3c18 | A | DecreaseFilterBw | — |
| 0x2a3c30 | A | DecreaseFilterBwOffscreen | — |
| 0x2a3c50 | A | TargetBusyPct | — |
| 0x2a3c60 | A | TargetBusyPctOffscreen | — |
| 0x2a3c78 | A | SampleRate | — |
| 0x2a3c88 | A | SampleRateOffscreen | — |
| 0x2a3ca0 | A | GpuResetValue | — |
| 0x2a3cb0 | A | BusResetValue | — |
| 0x2a3cc0 | A | PILRegistration | — |
| 0x2a3cd0 | A | PILActivation | — |
| 0x2a3ce0 | A | SleepMode | — |
| 0x2a3cf8 | A | DisableICG | — |
| 0x2a3d08 | A | DisableGmuCG | — |
| 0x2a3d18 | A | DisableGmuACD | — |
| 0x2a3d28 | A | EnableFallbackToDisableSecureMode | — |
| 0x2a3d50 | A | DisableCPCrashDump | — |
| 0x2a3d68 | A | Preemption | — |
| 0x2a3d78 | A | PreemptionCounter | — |
| 0x2a3d90 | A | UcheClientId | — |
| 0x2a3da0 | A | ClearPageFaultOnReset | — |
| 0x2a3db8 | A | ICBID_MASTER_GFX3D | — |
| 0x2a3dd0 | A | ICBID_SLAVE_EBI1 | — |
| 0x2a3de8 | U | GraphicsClientRegisterConfig | — |

## 2. Registration evidence: name tokens, formats, sequence (actuals)

Subsystem/image name tokens in capped window (raw ASCII + UTF-16LE;
ci-in-runs where noted):

- `GMU` exact x0/x0; `Gmu` x2/x0 @0x2a3d0f, 0x2a3d1f (only inside
  `DisableGmuCG`/`DisableGmuACD`); `gmu` ci runs x2 (those two runs).
- `GX` x0/x0 and `Gx` x0/x0; `gx` ci runs x0. No GX subsystem name.
- `VENUS` x0/x0 and `Venus` x0/x0; `venus` ci runs x0. No VENUS name.
- Neighbours present: `Gpu` x1 @0x2a3ca0 (`GpuResetValue`, ci run x1),
  `GPU` exact x0; `PIL` x2 @0x2a3cc0, 0x2a3cd0 (`pil` ci runs x2);
  `Graphics`/`Register`/`Config` UTF-16LE x1 each in
  `GraphicsClientRegisterConfig` @0x2a3de8 (`register` ci runs x1).
- Image/load class x0 in every run (ci): `image`, `load`, `auth`,
  `firmware`, `ioctl`, `ucode` runs x0; raw `Image`/`IOCTL`/`.mbn` x0
  both encodings. `secure` ci runs x1 (`EnableFallbackToDisableSecureMode`
  @0x2a3d28 only); `SecureUcode` raw x0 in capped window (whole-file
  x2 in missing interval, §1).

Formats per run (§1 table): `%s` raw x1 @0x2a3b9d, only in
`DCVS\%s` @0x2a3b98 (ci-in-runs x1, that run only; 0x128 before
`PILRegistration`, not in any PIL/Gmu run); `%d` x0 raw both encodings
and x0 in every run. No filename/format token joins PIL/Gmu runs.

Ordered sequence in file (offsets ascending, separate runs — no run
contains both `PIL` and `Gmu`):

1. `PILRegistration` @0x2a3cc0 (`PIL` @0x2a3cc0)
2. `PILActivation` @0x2a3cd0 (+0x10; `PIL` @0x2a3cd0)
3. `SleepMode` @0x2a3ce0 (intervening)
4. `DisableICG` @0x2a3cf8 (intervening)
5. `DisableGmuCG` @0x2a3d08 (+0x38 from PILActivation run start;
   `Gmu` hit @0x2a3d0f)
6. `DisableGmuACD` @0x2a3d18 (`Gmu` hit @0x2a3d1f)
7. later: `GraphicsClientRegisterConfig` @0x2a3de8 (UTF-16LE;
   +0x128 from `PILRegistration`, +0xd0 from `DisableGmuACD` run start)

Role reading (strings only): left block is DCVS/perf/sample config keys
(`VertexFetchInterruptsActive` .. `SampleRateOffscreen`, plus isolated
UTF-16LE `Offset`/`Address` and `DCVS\%s`); centre block is
reset/PIL/sleep/disable config keys (`GpuResetValue`, `BusResetValue`,
`PILRegistration`, `PILActivation`, `SleepMode`, `DisableICG`,
`DisableGmuCG`, `DisableGmuACD`); right block continues config keys
(`EnableFallbackToDisableSecureMode`, `DisableCPCrashDump`,
`Preemption(Counter)`, `UcheClientId`, `ClearPageFaultOnReset`,
`ICBID_MASTER_GFX3D`, `ICBID_SLAVE_EBI1`) ending at the suc-bracket
`GraphicsClientRegisterConfig` (GPU4SUC1) just before the cap.
Registration is named at config-key adjacency level; a GMU PIL load
path, image name, or filename feed is not literal in-window.

## 3. Gaps

- Missing interval (cap): `[0x2a3e28,0x2a3f1f)` (§1) — suc entries +
  `SecureUcodeLoad`/`SecureUcodeAuthenticate` sit there, not in-window.
- Sequence gap: two intervening runs (`SleepMode`, `DisableICG`)
  between `PILActivation` and `DisableGmuCG`; no joined PIL+Gmu run.
- Token gaps: GX x0, VENUS x0, image/load/auth/firmware/IOCTL x0
  (ci runs), `.mbn` x0, `%d` x0; sole `%s` is `DCVS\%s` far left.

## 4. Harness

`scripts/test-gpu8gmupil1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot (2875504, `02b3e5ab...`, MATCH); live re-location
`Gmu` x20 offsets + C4 x2 @0x2a3d0f/0x2a3d1f, `PILRegistration` @0x2a3cc0,
`PILActivation` @0x2a3cd0, `DisableGmuCG`/`DisableGmuACD` runs,
`SecureUcode` x2 whole-file / x0 capped; deep-window live re-extraction
exact offset/enc/run/format asserts for all x34 runs (ASCII x31,
UTF-16LE x3, <=50); cap arithmetic (uncapped end 0x2a3f1f, suc start
0x2a3e28, missing 0xf7, distances 0x119/0x109/0xa0/0x139); name-token
counts (GMU/GX/VENUS/Gpu/PIL/Graphics exact list, ci runs); per-run
`%s`/`%d` asserts (only `DCVS\%s`); ordered sequence asserts
(registration->activation->[SleepMode, DisableICG]->disable->register-
config, no joined PIL+Gmu run); this audit's tokens (verdict, sha,
run names, key offsets). `--seed` flips `02b3e5ab` sha prefix in a tmp
copy of this audit under `tmp/phase-gpu8gmupil1/` -> FAIL rc1 (expected).
Scratch self-cleaned in all modes; post-cleanup default run PASS rc0 with
scratch absent. Logs: `logs/phase-gpu8gmupil1-census.log`,
`logs/phase-gpu8gmupil1-harness.log`,
`logs/phase-gpu8gmupil1-harness-seed.log`,
`logs/phase-gpu8gmupil1-harness-postcleanup.log`.
