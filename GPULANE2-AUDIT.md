# GPULANE2-AUDIT — DCVS string-table deep census + MBN firmware identity

Lane GPULANE2. LIGHT host-only, read-only binaries (hash-spot), no builds/device/QEMU/network/disassemblers.
Python stdlib only, `nice -n 10`. Scratch only `tmp/phase-gpulane2/` (self-cleaned by harness, verified absent post-cleanup).
Logs: `logs/phase-gpulane2-census.log`, `logs/phase-gpulane2-harness.log`,
`logs/phase-gpulane2-harness-seed.log`, `logs/phase-gpulane2-harness-postcleanup.log`.
Read-first: `GPULANE1-AUDIT.md` (INF tables; DXKM `7150` literals ×0; PIL-GMU NOT-EVIDENCED),
`GPU11DCVSSPOTS1-AUDIT.md` (DCVS `[0x2a39c8,0x2a3de8)` 52 entries, `PILRegistration`#39@0x2a3cc0/`PILActivation`#40@0x2a3cd0, fragment slots #22/#24/#41),
`GPU10DCVSTABLE1-AUDIT.md` (slot rule `align8(len+1)` A / `align8(2*len+2)` U), `GPUFW1-AUDIT.md` (mbn sizes/shas/paths),
`GPU12INFFW1-AUDIT.md` (INF DestinationDirs/CopyFiles mbn dests), `GPU13SUCALL1-AUDIT.md` (`SecureUcodeLoad` @0x2a3ec8).

## Verdict: GPULANE2-DC52-PIL520-MBNELF-COPIES29-NODRIFT

All four live re-checks MATCH prior audits, no drift headline: DXKM sys sha MATCH GPULANE1 (§0);
DCVS re-walk = 52 entries, #39 `PILRegistration`@0x2a3cc0 / #40 `PILActivation`@0x2a3cd0 MATCH (§1);
PIL↔`SecureUcodeLoad` centres 520 B apart in one contiguous string-table cluster, ±512 B windows overlap 504 B (§2, strings-only, no loader claim);
both `.mbn` are ELF-headed payloads with ×0 SoC-text tokens in first 4 KiB (§3);
INF CopyFiles file-lines = 29 MATCH GPULANE1 29 (§4).

## 0. Identity spot (live, read-only)

| Subject | Path | Size | sha256 | vs prior |
|---|---|---|---|---|
| DXKM sys | `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys` | 2875504 | `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c` | MATCH GPULANE1 |
| INF staged | `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf` | 77110 | `f8c319e4dead69aa015257cf3c17576ddb7834c0c2eb630de45730c241b3e15b` | MATCH GPULANE1/GPU12 (UTF-16LE BOM `ff fe`, 369 lines) |
| qcvss mbn | `vendor/drivers/Drivers/Graphics/DXKM/qcvss7150.mbn` | 1159200 | `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d` | MATCH GPUFW1 |
| suc mbn | `vendor/drivers/Drivers/Graphics/DXKM/qcdxkmsuc7150.mbn` | 14272 | `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771` | MATCH GPUFW1 |

## 1. DCVS table re-walk — 52 entries from 0x2a39c8

Method: ≥4-char runs (A: bytes 32–126; U: even-offset `char,NUL` pairs) in extent `[0x2a39c8,0x2a3de8)`, file order.
Slot = `align8(len+1)` (A) / `align8(2*len+2)` (U); `Δ` = next entry offset − this offset (#52: extent end − offset).
Pure stride walk resyncs at exactly three fragment slots (#22→#23, #24→#25, #41→#42, †F1/F2/F3 below); all other Δ = slot.

| # | Offset | Enc | len | Entry | Δ→next (slot) |
|---|---|---|---|---|---|
| 1 | 0x2a39c8 | A | 15 | `InitSMMUDisplay` | 0x10 (0x10) |
| 2 | 0x2a39d8 | A | 16 | `InitSMMUEngine%d` | 0x18 (0x18) |
| 3 | 0x2a39f0 | A | 8 | `GFX_REGS` | 0x10 (0x10) |
| 4 | 0x2a3a00 | A | 12 | `GFX_REG_CONT` | 0x10 (0x10) |
| 5 | 0x2a3a10 | A | 15 | `GPU_PDC_SEQ_MEM` | 0x10 (0x10) |
| 6 | 0x2a3a20 | A | 12 | `GPU_PDC_REGS` | 0x10 (0x10) |
| 7 | 0x2a3a30 | A | 6 | `GPU_CC` | 0x8 (0x8) |
| 8 | 0x2a3a38 | A | 13 | `GPU_RPMH_CPRF` | 0x10 (0x10) |
| 9 | 0x2a3a48 | A | 8 | `GPU_RSCC` | 0x10 (0x10) |
| 10 | 0x2a3a58 | A | 23 | `EnableSysCacheForGpuhtw` | 0x18 (0x18) |
| 11 | 0x2a3a70 | A | 6 | `Enable` | 0x8 (0x8) |
| 12 | 0x2a3a78 | A | 4 | `DCVS` | 0x8 (0x8) |
| 13 | 0x2a3a80 | A | 8 | `GmemSize` | 0x10 (0x10) |
| 14 | 0x2a3a90 | A | 12 | `GmemBaseAddr` | 0x10 (0x10) |
| 15 | 0x2a3aa0 | A | 9 | `SMMUCount` | 0x10 (0x10) |
| 16 | 0x2a3ab0 | A | 13 | `LoadMicrocode` | 0x10 (0x10) |
| 17 | 0x2a3ac0 | A | 17 | `OverrideMicrocode` | 0x18 (0x18) |
| 18 | 0x2a3ad8 | A | 24 | `ForceFullMicrocodeReload` | 0x20 (0x20) |
| 19 | 0x2a3af8 | A | 21 | `DisableUCodeBootstrap` | 0x18 (0x18) |
| 20 | 0x2a3b10 | A | 27 | `VertexFetchInterruptsActive` | 0x20 (0x20) |
| 21 | 0x2a3b30 | A | 11 | `EnableTrash` | 0x10 (0x10) |
| 22 | 0x2a3b40 | A | 21 | `FlushTLBOnEverySubmit` | 0x28 (0x18) †F1 |
| 23 | 0x2a3b68 | U | 6 | `Offset` | 0x10 (0x10) |
| 24 | 0x2a3b78 | U | 7 | `Address` | 0x20 (0x10) †F2 |
| 25 | 0x2a3b98 | A | 7 | `DCVS\%s` | 0x8 (0x8) |
| 26 | 0x2a3ba0 | A | 17 | `AlgMaxClampPstate` | 0x18 (0x18) |
| 27 | 0x2a3bb8 | A | 17 | `AlgMinClampPstate` | 0x18 (0x18) |
| 28 | 0x2a3bd0 | A | 15 | `UseDefaultModel` | 0x10 (0x10) |
| 29 | 0x2a3be0 | A | 16 | `IncreaseFilterBw` | 0x18 (0x18) |
| 30 | 0x2a3bf8 | A | 25 | `IncreaseFilterBwOffscreen` | 0x20 (0x20) |
| 31 | 0x2a3c18 | A | 16 | `DecreaseFilterBw` | 0x18 (0x18) |
| 32 | 0x2a3c30 | A | 25 | `DecreaseFilterBwOffscreen` | 0x20 (0x20) |
| 33 | 0x2a3c50 | A | 13 | `TargetBusyPct` | 0x10 (0x10) |
| 34 | 0x2a3c60 | A | 22 | `TargetBusyPctOffscreen` | 0x18 (0x18) |
| 35 | 0x2a3c78 | A | 10 | `SampleRate` | 0x10 (0x10) |
| 36 | 0x2a3c88 | A | 19 | `SampleRateOffscreen` | 0x18 (0x18) |
| 37 | 0x2a3ca0 | A | 13 | `GpuResetValue` | 0x10 (0x10) |
| 38 | 0x2a3cb0 | A | 13 | `BusResetValue` | 0x10 (0x10) |
| 39 | 0x2a3cc0 | A | 15 | `PILRegistration` | 0x10 (0x10) |
| 40 | 0x2a3cd0 | A | 13 | `PILActivation` | 0x10 (0x10) |
| 41 | 0x2a3ce0 | A | 9 | `SleepMode` | 0x18 (0x10) †F3 |
| 42 | 0x2a3cf8 | A | 10 | `DisableICG` | 0x10 (0x10) |
| 43 | 0x2a3d08 | A | 12 | `DisableGmuCG` | 0x10 (0x10) |
| 44 | 0x2a3d18 | A | 13 | `DisableGmuACD` | 0x10 (0x10) |
| 45 | 0x2a3d28 | A | 33 | `EnableFallbackToDisableSecureMode` | 0x28 (0x28) |
| 46 | 0x2a3d50 | A | 18 | `DisableCPCrashDump` | 0x18 (0x18) |
| 47 | 0x2a3d68 | A | 10 | `Preemption` | 0x10 (0x10) |
| 48 | 0x2a3d78 | A | 17 | `PreemptionCounter` | 0x18 (0x18) |
| 49 | 0x2a3d90 | A | 12 | `UcheClientId` | 0x10 (0x10) |
| 50 | 0x2a3da0 | A | 21 | `ClearPageFaultOnReset` | 0x18 (0x18) |
| 51 | 0x2a3db8 | A | 18 | `ICBID_MASTER_GFX3D` | 0x18 (0x18) |
| 52 | 0x2a3dd0 | A | 16 | `ICBID_SLAVE_EBI1` | 0x18 (0x18, →0x2a3de8) |

#39/#40 re-verify: `PILRegistration` #39 @0x2a3cc0 A len15 Δ0x10, `PILActivation` #40 @0x2a3cd0 A len13 Δ0x10 — **MATCH** GPU10/GPU11/GPULANE1, no drift.
Counts: 52 = A×50 + U×2 (`Offset`, `Address`); all offsets 8-aligned; #52 slot ends exactly 0x2a3de8.

Fragment slots (verbatim bytes, between anomaly slotEnd and next ≥4 entry):

| Frag | Slot range | Bytes (repr) | Hex | Decomposition | Gap arithmetic |
|---|---|---|---|---|---|
| †F1 (#22→#23) | `[0x2a3b58,0x2a3b68)` 16 B | `b'\n\x00\x00\x00\x00\x00\x00\x00 \x00,\x00\n\x00\x00\x00'` | `0a0000000000000020002c000a000000` | U `\n` (2 B) + `00`×6 + U ` ,\n` (6 B) + `00`×2 | anomEnd 0x2a3b55→#23 0x2a3b68 = 19 B = 3 B zeros to own slotEnd 0x2a3b58 + 16 B |
| †F2 (#24→#25) | `[0x2a3b88,0x2a3b98)` 16 B | `b',\x00\x00\x00\x00\x00\x00\x00%\x00i\x00\x00\x00\x00\x00'` | `2c000000000000002500690000000000` | U `,` (2 B) + `00`×6 + U `%i` (4 B) + `00`×4 | anomEnd 0x2a3b86→#25 0x2a3b98 = 18 B = 2 B zeros to own slotEnd 0x2a3b88 + 16 B |
| †F3 (#41→#42) | `[0x2a3cf0,0x2a3cf8)` 8 B | `b'A6x\x00\x00\x00\x00\x00'` | `4136780000000000` | A `A6x` (3 B, <4) + `00`×5 | anomEnd 0x2a3ce9→#42 0x2a3cf8 = 15 B = 7 B zeros to own slotEnd 0x2a3cf0 + 8 B |

## 2. Cluster windows ±512 B — PILRegistration ↔ SecureUcodeLoad

Windows (half-open): PIL `[0x2a3cc0-512,0x2a3cc0+512)` = `[0x2a3ac0,0x2a3ec0)`;
Secure `[0x2a3ec8-512,0x2a3ec8+512)` = `[0x2a3cc8,0x2a40c8)`.
Runs ≥4 (A + U even-absolute), window-truncated runs flagged †. Totals live: PIL window 41 runs (A×34+U×7);
Secure window 41 runs (A×29+U×12). Quoted ≤25/window: PIL = final 25 runs in window order (toward Secure);
Secure = first 25 runs (toward PIL, through Secure pair). Distal omitted runs (16/window) remain counted above and in census log.

PIL window quoted (25):

| Offset | Enc | Run |
|---|---|---|
| 0x2a3c50 | A | `TargetBusyPct` |
| 0x2a3c60 | A | `TargetBusyPctOffscreen` |
| 0x2a3c78 | A | `SampleRate` |
| 0x2a3c88 | A | `SampleRateOffscreen` |
| 0x2a3ca0 | A | `GpuResetValue` |
| 0x2a3cb0 | A | `BusResetValue` |
| 0x2a3cc0 | A | `PILRegistration` (centre) |
| 0x2a3cd0 | A | `PILActivation` |
| 0x2a3ce0 | A | `SleepMode` |
| 0x2a3cf8 | A | `DisableICG` |
| 0x2a3d08 | A | `DisableGmuCG` |
| 0x2a3d18 | A | `DisableGmuACD` |
| 0x2a3d28 | A | `EnableFallbackToDisableSecureMode` |
| 0x2a3d50 | A | `DisableCPCrashDump` |
| 0x2a3d68 | A | `Preemption` |
| 0x2a3d78 | A | `PreemptionCounter` |
| 0x2a3d90 | A | `UcheClientId` |
| 0x2a3da0 | A | `ClearPageFaultOnReset` |
| 0x2a3db8 | A | `ICBID_MASTER_GFX3D` |
| 0x2a3dd0 | A | `ICBID_SLAVE_EBI1` |
| 0x2a3de8 | U | `GraphicsClientRegisterConfig` |
| 0x2a3e28 | U | `qcdxkmsuc850.mbn` |
| 0x2a3e50 | U | `qcdxkmsuc8180.mbn` |
| 0x2a3e78 | U | `qcdxkmsuc7180.mbn` |
| 0x2a3ea0 | U | `qcdxkmsuc8280.mb` †truncated at window end (full run `...mbn`; final `n\x00` at 0x2a3ec0 outside) |

Secure window quoted (25):

| Offset | Enc | Run |
|---|---|---|
| 0x2a3cc8 | A | `tration` †window-start truncated (tail of `PILRegistration` @0x2a3cc0) |
| 0x2a3cd0 | A | `PILActivation` |
| 0x2a3ce0 | A | `SleepMode` |
| 0x2a3cf8 | A | `DisableICG` |
| 0x2a3d08 | A | `DisableGmuCG` |
| 0x2a3d18 | A | `DisableGmuACD` |
| 0x2a3d28 | A | `EnableFallbackToDisableSecureMode` |
| 0x2a3d50 | A | `DisableCPCrashDump` |
| 0x2a3d68 | A | `Preemption` |
| 0x2a3d78 | A | `PreemptionCounter` |
| 0x2a3d90 | A | `UcheClientId` |
| 0x2a3da0 | A | `ClearPageFaultOnReset` |
| 0x2a3db8 | A | `ICBID_MASTER_GFX3D` |
| 0x2a3dd0 | A | `ICBID_SLAVE_EBI1` |
| 0x2a3de8 | U | `GraphicsClientRegisterConfig` |
| 0x2a3e28 | U | `qcdxkmsuc850.mbn` |
| 0x2a3e50 | U | `qcdxkmsuc8180.mbn` |
| 0x2a3e78 | U | `qcdxkmsuc7180.mbn` |
| 0x2a3ea0 | U | `qcdxkmsuc8280.mbn` |
| 0x2a3ec8 | A | `SecureUcodeLoad` (centre) |
| 0x2a3ed8 | A | `SecureUcodeAuthenticate` |
| 0x2a3eee | U | `e\Callback\PEPLTVRGFXRestrictionCB` ‡U-extract first `e` at 0x2a3eee is last char of ASCII `SecureUcodeAuthenticate` (byte shared by pairing); proper U run from 0x2a3ef0 |
| 0x2a3f38 | U | `\Device\QCOM_PEPDriver` |
| 0x2a3f68 | A | `gfx.lvl` |
| 0x2a3f70 | A | `mx.lvl` |

Proximity arithmetic (measured):
centre distance `0x2a3ec8 - 0x2a3cc0 = 0x208 = 520` B.
`SecureUcodeLoad` is 8 B past PIL-window end (`0x2a3ec8-0x2a3ec0=8`); `PILRegistration` start is 8 B before Secure-window start (`0x2a3cc8-0x2a3cc0=8`).
Window overlap `[0x2a3cc8,0x2a3ec0)` = 504 B (=1024−520).
Bridge tail slot chain: #52 slot ends 0x2a3de8; U `GraphicsClientRegisterConfig` (len28) slot `align8(58)=0x40` ends 0x2a3e28;
suc entries each slot 0x28 (`850`@0x2a3e28, `8180`@0x2a3e50, `7180`@0x2a3e78, `8280`@0x2a3ea0); `8280` U slot ends `0x2a3ea0+0x28=0x2a3ec8` = exactly `SecureUcodeLoad` start.
18 full runs start strictly between the centres (`PILActivation`@0x2a3cd0 … `qcdxkmsuc8280.mbn`@0x2a3ea0), plus †F3 `A6x` fragment slot.

**Proximity verdict: same contiguous string-table cluster, 520 B centre distance, windows overlap 504 B.**
Both quoted excerpts share the bridge runs `PILActivation`…`qcdxkmsuc8280.mbn` (incl. `DisableGmuCG`/`DisableGmuACD`).
Strings-only adjacency: no shared PIL+GMU run is claimed here, and no loader/path link is proven (GPULANE1 PIL-GMU NOT-EVIDENCED stands on run content).

## 3. MBN identity — first 128 B + header tokens (first 4 KiB)

Sizes/shas MATCH GPUFW1 (§0 table).

`qcvss7150.mbn` first 128 B (16 B/row):

```text
00000000  7f 45 4c 46 01 01 01 00 00 00 00 00 00 00 00 00  |.ELF............|
00000010  02 00 28 00 01 00 00 00 00 00 50 0f 34 00 00 00  |..(.......P.4...|
00000020  00 00 00 00 00 00 00 05 34 00 20 00 05 00 28 00  |........4. ...(.|
00000030  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  |................|
00000040  00 00 00 00 d4 00 00 00 00 00 00 00 00 00 00 07  |................|
00000050  00 00 00 00 00 00 00 00 00 10 00 00 00 00 a0 0f  |................|
00000060  00 00 a0 0f 98 1a 00 00 00 20 00 00 00 00 20 02  |......... .... .|
00000070  00 10 00 00 01 00 00 00 00 40 00 00 00 00 00 00  |.........@......|
```

`qcdxkmsuc7150.mbn` first 128 B (16 B/row):

```text
00000000  7f 45 4c 46 01 01 01 00 00 00 00 00 00 00 00 00  |.ELF............|
00000010  02 00 a4 00 01 00 00 00 00 50 00 00 34 00 00 00  |.........P..4...|
00000020  00 00 00 00 03 00 00 00 34 00 20 00 03 00 00 00  |........4. .....|
00000030  00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00  |................|
00000040  00 00 00 00 94 00 00 00 00 00 00 00 00 00 00 07  |................|
00000050  00 00 00 00 00 00 00 00 00 10 00 00 00 60 00 00  |.............`..|
00000060  00 60 00 00 38 1a 00 00 00 20 00 00 00 00 20 02  |.`..8.... .... .|
00000070  00 10 00 00 01 00 00 00 00 30 00 00 00 50 00 00  |.........0...P..|
```

Header-class decode (ELF32 fields at fixed offsets, from bytes above; census log):

| Field | qcvss7150.mbn | qcdxkmsuc7150.mbn |
|---|---|---|
| ident[0:4] | `7f 45 4c 46` (`\x7fELF`) | `7f 45 4c 46` (`\x7fELF`) |
| ident class/data/ver (bytes 4–6) | `01 01 01` | `01 01 01` |
| e_type (@0x10) | 2 | 2 |
| e_machine (@0x12) | 40 (0x28) | 164 (0xa4) |
| e_entry (@0x18) | 0x0f500000 | 0x00005000 |
| e_phoff (@0x1c) | 0x34 | 0x34 |
| e_shoff (@0x20) | 0x0 | 0x0 |
| e_flags (@0x24) | 0x05000000 | 0x00000003 |
| e_ehsize / e_phentsize (@0x28/0x2a) | 52 / 32 | 52 / 32 |
| e_phnum (@0x2c) | 5 | 3 |
| e_shentsize / e_shnum / e_shstrndx | 40 / 0 / 0 | 0 / 0 / 0 |

String runs ≥6 in first 4 KiB: A×0 and U×0 in **both** files (quoted ≤15 allowance unused; nothing to quote).
(`ELF` at offset 1 is a 3-char run inside the ident magic, below the ≥6 threshold.)

Target-SoC evidence tokens in first 4 KiB — ×0 list (both files, A and U each ×0 unless noted):

`7150`, `qcvss`, `qcdxkmsuc`, `GFXSUC`, `QCOM`, `Qualcomm`, `SM7150`, `SDM7150`, `sm7150`, `sdm7150`,
`850`, `8180`, `7180`, `8280`, `8974`, `SDCC`, `Adreno`, `adreno`, `Hexagon`, `hexagon` — all ×0/×0 in both files.
Only positive header token: `ELF` ×1 @offset 1 (ident magic) in both; `7150` identity rests on filename + INF (§4) + sha (§0), not on a header/textual SoC token.
Header numeric fields differ (`e_machine` 40 vs 164, `e_phnum` 5 vs 3, `e_entry`/`e_flags`) — recorded as bytes only, no architecture/SoC name claimed from strings.

## 4. INF CopyFiles full table — 29 file-lines

INF staged (§0): UTF-16LE, 369 lines. `[DestinationDirs]` resolution (GPU12INFFW1 quotes, live :29–:33):

```inf
:29 QCDX.Files.NTarm_13   = 13
:30 QCDX.Files.NTarm_11   = 11
:31 QCDX.Files.NTarm_10   = 10, SysWow64
:32 QCDX.Files.NTarm_10_2 = 10, SysArm32
:33 QCDX.Files.NTarm_10_3 = 10, SyChpe32
```

`CopyFiles` directives ×5 (:112/:118/:124/:130/:136) each reference all five sections below.
Per file-line, source→dest name follows INF CopyFiles syntax `dest[,source]` (single-field lines: source=dest=field1).

`[QCDX.Files.NTarm_13]` (:292) → DIRID 13 (13 lines):

| Line | Source → dest name | Dest-section → DIRID | Verbatim |
|---|---|---|---|
| :293 | `qcdxkm7150.sys` → `qcdxkm7150.sys` | `QCDX.Files.NTarm_13` → 13 | `qcdxkm7150.sys` |
| :294 | `qcdx11arm32um7150.dll` → `qcdx11arm32um7150.dll` | `QCDX.Files.NTarm_13` → 13 | `qcdx11arm32um7150.dll` |
| :295 | `qcdxarm32compiler7150.DLL` → `qcdxarm32compiler7150.DLL` | `QCDX.Files.NTarm_13` → 13 | `qcdxarm32compiler7150.DLL` |
| :296 | `qcdx12arm32um7150.dll` → `qcdx12arm32um7150.dll` | `QCDX.Files.NTarm_13` → 13 | `qcdx12arm32um7150.dll` |
| :297 | `qcdx11arm64xum7150.dll` → `qcdx11arm64xum7150.dll` | `QCDX.Files.NTarm_13` → 13 | `qcdx11arm64xum7150.dll` |
| :298 | `qcdx12arm64xum7150.dll` → `qcdx12arm64xum7150.dll` | `QCDX.Files.NTarm_13` → 13 | `qcdx12arm64xum7150.dll` |
| :299 | `qcdxarm64xcompiler7150.DLL` → `qcdxarm64xcompiler7150.DLL` | `QCDX.Files.NTarm_13` → 13 | `qcdxarm64xcompiler7150.DLL` |
| :300 | `qcvidencarm64xmfth2647150.DLL` → `qcvidencarm64xmfth2647150.DLL` | `QCDX.Files.NTarm_13` → 13 | `qcvidencarm64xmfth2647150.DLL` |
| :301 | `qcvidencarm64xmfthevc7150.DLL` → `qcvidencarm64xmfthevc7150.DLL` | `QCDX.Files.NTarm_13` → 13 | `qcvidencarm64xmfthevc7150.DLL` |
| :302 | `qcvidencmfth2647150.DLL` → `qcvidencmfth2647150.DLL` | `QCDX.Files.NTarm_13` → 13 | `qcvidencmfth2647150.DLL` |
| :303 | `qcvidencmfthevc7150.DLL` → `qcvidencmfthevc7150.DLL` | `QCDX.Files.NTarm_13` → 13 | `qcvidencmfthevc7150.DLL` |
| :304 | `qcdxsdarm32.dll` → `qcdxsdarm32.dll` | `QCDX.Files.NTarm_13` → 13 | `qcdxsdarm32.dll` |
| :305 | `qcdxsdarm64x.dll` → `qcdxsdarm64x.dll` | `QCDX.Files.NTarm_13` → 13 | `qcdxsdarm64x.dll` |

`[QCDX.Files.NTarm_11]` (:307) → DIRID 11 (4 lines; firmware dests here):

| Line | Source → dest name | Dest-section → DIRID | Verbatim |
|---|---|---|---|
| :308 | `qcvidencarm64xum7150.DLL` → `qcvidencarm64xum7150.DLL` | `QCDX.Files.NTarm_11` → 11 | `qcvidencarm64xum7150.DLL,,, 0x00004000` |
| :309 | `qchdcpumd7150.dll` → `qchdcpumd7150.dll` | `QCDX.Files.NTarm_11` → 11 | `qchdcpumd7150.dll,,,        0x00004000` |
| :310 | `qcvss7150.mbn` → `qcvss7150.mbn` | `QCDX.Files.NTarm_11` → 11 | `qcvss7150.mbn,,,            0x00004000` |
| :311 | `qcdxkmsuc7150.mbn` → `qcdxkmsuc7150.mbn` | `QCDX.Files.NTarm_11` → 11 | `qcdxkmsuc7150.mbn,,,        0x00004000` |

`[QCDX.Files.NTarm_10]` (:313) → DIRID 10, SysWow64 (7 lines):

| Line | Source → dest name | Dest-section → DIRID | Verbatim |
|---|---|---|---|
| :314 | `qcdx11x86um7150.dll` → `qcdx11x86um7150.dll` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcdx11x86um7150.dll,,,                                0x00004000` |
| :315 | `qcdxx86compiler7150.DLL` → `qcdxx86compiler7150.DLL` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcdxx86compiler7150.DLL,,,                            0x00004000` |
| :316 | `qcdx12x86um7150.dll` → `qcdx12x86um7150.dll` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcdx12x86um7150.dll,,,                                0x00004000` |
| :317 | `qcvidencx86um7150.DLL` → `qcvidencum7150.DLL` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcvidencum7150.DLL,      qcvidencx86um7150.DLL,,      0x00004000` |
| :318 | `qcvidencx86mfth2647150.DLL` → `qcvidencmfth2647150.DLL` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcvidencmfth2647150.DLL, qcvidencx86mfth2647150.DLL,, 0x00004000` |
| :319 | `qcvidencx86mfthevc7150.DLL` → `qcvidencmfthevc7150.DLL` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcvidencmfthevc7150.DLL, qcvidencx86mfthevc7150.DLL,, 0x00004000` |
| :320 | `qcdxsdx86.dll` → `qcdxsdx86.dll` | `QCDX.Files.NTarm_10` → 10, SysWow64 | `qcdxsdx86.dll,,,                                      0x00004000` |

`[QCDX.Files.NTarm_10_2]` (:323) → DIRID 10, SysArm32 (1 line):

| Line | Source → dest name | Dest-section → DIRID | Verbatim |
|---|---|---|---|
| :324 | `qcvidencum7150.DLL` → `qcvidencum7150.DLL` | `QCDX.Files.NTarm_10_2` → 10, SysArm32 | `qcvidencum7150.DLL,,, 0x00004000` |

`[QCDX.Files.NTarm_10_3]` (:326) → DIRID 10, SyChpe32 (4 lines):

| Line | Source → dest name | Dest-section → DIRID | Verbatim |
|---|---|---|---|
| :327 | `qcdx11chpeum7150.dll` → `qcdx11x86um7150.dll` | `QCDX.Files.NTarm_10_3` → 10, SyChpe32 | `qcdx11x86um7150.dll,     qcdx11chpeum7150.dll` |
| :328 | `qcdxchpecompiler7150.dll` → `qcdxx86compiler7150.DLL` | `QCDX.Files.NTarm_10_3` → 10, SyChpe32 | `qcdxx86compiler7150.DLL, qcdxchpecompiler7150.dll` |
| :329 | `qcdx12chpeum7150.dll` → `qcdx12x86um7150.dll` | `QCDX.Files.NTarm_10_3` → 10, SyChpe32 | `qcdx12x86um7150.dll,     qcdx12chpeum7150.dll` |
| :330 | `qcdxsdchpe.dll` → `qcdxsdx86.dll` | `QCDX.Files.NTarm_10_3` → 10, SyChpe32 | `qcdxsdx86.dll,           qcdxsdchpe.dll` |

Total CopyFiles file-lines: 13+4+7+1+4 = **29 — MATCH GPULANE1 29, no drift.**
`.mbn` in CopyFiles sections: only NTarm_11 :310/:311 → DIRID 11 (GPU12INFFW1, re-verified).

## 5. Gaps / limits

- Strings/INF/header bytes only: PIL↔Secure 520 B co-location (§2) is string-table adjacency, not a loader link; load execution stays unproven (GPULANE1).
- DCVS fragment semantics (F1/F2/F3 bytes) quoted raw only; no format-string/pointer claim (no disassembler in caps).
- MBN SoC identity in first 4 KiB: textual tokens ×0 (§3); ELF numeric fields/hashes above are the only header evidence quoted.
- INF dest resolution is declaration text; on-device copy/start not tested in scope.

## 6. Harness

`scripts/test-gpulane2.py` (stdlib only, `nice -n 10`, ≤60 s/run): live DXKM/INF/mbn size+sha spot (all §0 MATCH);
DCVS re-walk asserting exact 52-entry table (offset/enc/len/string), 8-alignment, slot-vs-Δ with exactly
exceptions #22/#24/#41, fragment slot bytes verbatim, #39/#40;
±512 B windows asserting totals 41/41 with A/U splits, quoted 25+25 run lists exact, truncation flags, distances 520/8/8/504 and bridge slot chain ending at 0x2a3ec8;
mbn first-128 B sha256 + ELF field asserts, first-4 KiB ≥6 string runs ×0 and SoC-token ×0 list (A/U);
INF asserting 29 CopyFiles file-lines (line/source/dest/section/DIRID/flag per §4), DestinationDirs :29–:33, `CopyFiles` directives ×5;
this audit's tokens (verdict, sys/INF/mbn shas, fragment hex). `--seed` flips `02b3e5ab` sys sha prefix in a tmp copy of
this audit under `tmp/phase-gpulane2/` → FAIL rc1 (expected). Scratch self-cleaned in all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpulane2-census.log`, `logs/phase-gpulane2-harness.log`,
`logs/phase-gpulane2-harness-seed.log`, `logs/phase-gpulane2-harness-postcleanup.log`.
