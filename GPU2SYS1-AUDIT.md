# GPU2SYS1-AUDIT — DXKM binary strings census, GMU fw load path

Lane GPU2SYS1. LIGHT, read-only, no builds/device/network/QEMU/disassemblers.
Python stdlib strings only (ASCII + UTF-16LE raw substrings + >=4-char strings
with offsets), `nice -n 10`, <=45s/run. Prior: `GPUFW1-AUDIT.md` (staged .mbn
byte-identical pristine, 7150 .mbn x0 in .sys, PIL unproven),
`GPU1-AUDIT.md` (DXKM .sys path, GMU/PIL chain). Scratch only
`tmp/phase-gpu2sys1/` (removed, verified absent). Logs:
`logs/phase-gpu2sys1-census.log` (+ harness logs below).

## Verdict: GPU2SYS-NO-FILENAME

No token in `qcdxkm7150.sys` (or either .mbn) names `qcvss7150.mbn`,
`qcdxkmsuc7150.mbn`, `7150`, or `GFXSUC` — ASCII x0 and UTF-16LE x0, all
bins (§2). The .sys instead holds literal UTF-16LE filename tables for
*other* SoCs only (qcvss x13, qcdxkmsuc x4; none 7150, §3) plus a generic
PIL-TZ/VedPil load path with `Chipfamily not supported` nearby. No
dynamic-construction format (`%s.mbn`, `qcvss%s`, `%d.mbn`) exists (§3).
7150 filename selection/load therefore unproven statically — load
elsewhere (TZ/firmware/alternate loader) or unsupported-chipfamily path,
exact counts §2. INF CopyFiles is the only on-disk 7150 naming (§4).

## 1. Binaries scanned (found/missing per path, hash spot vs GPUFW1)

| Path | Found | Size B | sha256 (live) |
|---|---|---|---|
| `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys` | yes | 2875504 | `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c` |
| `vendor/drivers/Drivers/Graphics/DXKM/qcvss7150.mbn` | yes | 1159200 | `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d` |
| `vendor/drivers/Drivers/Graphics/DXKM/qcdxkmsuc7150.mbn` | yes | 14272 | `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771` |
| `vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf` | yes | 77110 | (INF, §4) |
| `vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf` | yes | 4360 | (INF, §4) |

All 3 shas MATCH GPUFW1 §1. Filename walk `vendor/drivers/**` (live):
`*qcvss*` = only `qcvss7150.mbn`; `*gmu*`/`*GMU*` = 0 files; `*dxkm*` =
`qcdxkmsuc7150.mbn` + `qcdxkm7150.sys`. No other qcvss/GMU-named staged
binary exists to scan; no missing candidate among GPU1/GPUFW1-quoted paths.

## 2. Token census (raw substring counts, exact case; ASCII / UTF-16LE)

Method: `bytes.count(token)` and `bytes.count(token.encode('utf-16le'))`
over whole file. `TZ`/`PIL` raw hits in .mbn bins are binary-coincidence
substrings, not strings (no such strings extracted). `trustzone` incl.
case-insensitive = 0/0 everywhere.

| Token | qcdxkm7150.sys | qcvss7150.mbn | qcdxkmsuc7150.mbn |
|---|---|---|---|
| `qcvss` | 0 / 13 | 0 / 0 | 0 / 0 |
| `7150` (also `715`, `qcvss7150`, `qcdxkmsuc7150`) | 0 / 0 | 0 / 0 | 0 / 0 |
| `.mbn` | 1 / 18 | 0 / 0 | 0 / 0 |
| `Gmu` | 20 / 0 | 0 / 0 | 0 / 0 |
| `VedPil` | 14 / 0 | 0 / 0 | 0 / 0 |
| `PIL` (exact) | 9 / 0 | 0 / 0 | 0 / 0 |
| `TZ` (exact) | 38 / 0 | 8 / 0 | 3 / 0 |
| `trustzone` (ci 0) | 0 / 0 | 0 / 0 | 0 / 0 |
| `GFXSUC` (ci 0) | 0 / 0 | 0 / 0 | 0 / 0 |
| `.bin` | 0 / 1 | 0 / 0 | 0 / 0 |
| `\\` double-backslash | 2 / 0 | 20 / 1 | 0 / 0 |

7150-family zero confirmed separately: `715` 0/0, `7180` 4/4 (sys PDB
`qcdxkm7180.pdb` @0x18c370, `qcdxkm7180.sys` UTF-16 @0x2b7cb8/0x2b7dd4).
Contexts (+-40 chars, 18 quoted lines, offsets hex):

```
0x2b6090 utf16 .mbn : qcvss8974.mbn ... qcvss8626.mbn ... qcvss8916.mbn
0x2b61b0 utf16 .mbn : qcvss850.mbn .... qcvss8180.mbn ... qcvss7180.mbn
0x2b6210 utf16 .mbn : qcvss8280.mbn (last qcvss-table entry, x13 total)
0x2a3e28 utf16 .mbn : qcdxkmsuc850.mbn .... qcdxkmsuc8180.mbn ...
0x2a3e78 utf16 .mbn : qcdxkmsuc7180.mbn ... qcdxkmsuc8280.mbn (x4 total)
0x2a66b0 ascii .mbn : sampleap.mbn (SCM test; paired utf16 C:\Data\Test\bin\sampleap.mbn @0x2a66c0)
0x149113 ascii Gmu  : GmuPwrStart.GmuPwrRequestPowerOn.GmuPwrQueryGxPowerStat...
0x2a3140 ascii Gmu  : GraphicsGmuPT...GmuCached.......GmuInternal
0x2ad1c8 ascii VedPil: FATAL:VedPilLoad failed in VedPilLoadAndReset
0x2ad238 ascii PIL/TZ: FATAL:IOCTL_PIL_TZ_AUTH_IMAGE_AND_RESET failed in VedPilLoadAndReset
0x2ad498 ascii PIL  : Calling IOCTL_PIL_TZ_LOAD_IMAGE
0x2ad4b8 ascii      : FATAL:Chipfamily not supported (adjacent to above)
0x2ad508 ascii      : FATAL:Failed to open Venus image file
0x2ad568 ascii VedPil: FATAL:IOCTL_PIL_TZ_LOAD_IMAGE failed in VedPilLoad
0x2a36f8 utf16 .bin : C:\data\users\public\documents\QdssTrace.bin (QDSS trace, not fw)
0x12c1b8 ascii \\%s : \??\C:\Windows\%s
0x13da30 ascii \\%s : \SystemRoot\%s
0x13f8e8 ascii \\%s : \??\C:\Data\test\%s
```

Strings totals (.sys): ASCII >=4 = 9947, UTF-16LE >=4 = 298. Relevant
UTF-16 strings are exactly the .mbn tables above + `QdssTrace.bin` +
`sampleap.mbn` path; relevant ASCII are `Gmu*`/`VedPil*`/`IOCTL_PIL_*`
above. `.mbn` UTF-16 total 18 = 13 qcvss + 4 qcdxkmsuc + 1 sampleap path.

## 3. Dynamic-construction evidence (present vs absent, exact)

Present:
- Literal full-filename tables, UTF-16LE, selected presumably by
  chipfamily ID (inference from adjacency only): qcvss table @0x2b6090
  `qcvss8974,8626,8916,8994,8909,8996,8952,8953,8998,850,8180,7180,8280.mbn`
  (13 entries, 0x20 stride); qcdxkmsuc table @0x2a3e28
  `qcdxkmsuc850,8180,7180,8280.mbn` (4 entries). No 7150/8295 entry.
- Generic `%s` path formats (ASCII only; 0 UTF-16 `%s` strings):
  `\??\C:\Windows\%s` @0x12c1b8, `\SystemRoot\%s` @0x13da30,
  `\??\C:\Data\test\%s` @0x13f8e8, `%s\%s` @0x2a29a8, `DCVS\%s` @0x2a3b98.
  None contains `.mbn`/`qcvss`/`7150` in the same string.
- PIL-TZ load machinery strings (VedPil x14, `IOCTL_PIL` x7 ci,
  `Calling IOCTL_PIL_TZ_LOAD_IMAGE`, `Chipfamily not supported`,
  `Failed to open Venus image file`) — proves a load *path class*, not
  which filename feeds it.
- `sampleap.mbn` literal (ASCII @0x2a66b0 + UTF-16 path @0x2a66c0) —
  SCM secure-app test path, unrelated token to GMU (adjacent strings
  `CryptoInitSCM`, `IOCTL_SCM_SECURE_APP_START_COMMAND`).

Absent (all bins, ASCII+UTF-16LE):
- `qcvss7150.mbn` 0/0, `qcdxkmsuc7150.mbn` 0/0, `7150` 0/0, `715` 0/0,
  `GFXSUC` 0/0.
- Bare fragments without extension as strings: no standalone `qcvss`
  (0 ASCII strings; all 13 UTF-16 hits are full `qcvss<chip>.mbn`), no
  standalone `qcdxkmsuc` (all 4 hits full filenames), no `suc7150`.
- Format constructions joining name to suffix: no `%s.mbn`, no
  `qcvss%s`/`qcvss%d`, no `%d.mbn`, no string containing both `%s` and
  `.mbn` (all 32 ASCII `%s` strings enumerated in census log; check is
  `"%s" in s and ".mbn" in s` = empty).
- Firmware path for GMU: no `\...qcvss...` / `\...7150...` / `drivers\...mbn`
  string (backslash strings are registry/device/QDSS/sampleap/PDB paths).

Conclusion on construction: tables are literal-per-SoC, not built from
fragments/formats; 7150 simply has no literal entry and no format route
visible in strings. Whether chipfamily 7150 hits the `Chipfamily not
supported` branch or a non-string (TZ-side) name lookup is unproven —
no speculation beyond tokens.

## 4. INF CopyFiles + service/load tokens (live re-quote, UTF-16LE INFs)

`vendor/drivers/Drivers/Graphics/DXKM/qcdx7150.inf` (369 lines):

```
:23  [DestinationDirs]          ; :25 11 = system32 ; :27 13 = system32\FileRepository\DriverStore
:29  QCDX.Files.NTarm_13   = 13
:30  QCDX.Files.NTarm_11   = 11
:60  qcvss7150.mbn              = 0,,
:61  qcdxkmsuc7150.mbn          = 0,,
:112 CopyFiles = QCDX.Files.NTarm_13, QCDX.Files.NTarm_11, QCDX.Files.NTarm_10, QCDX.Files.NTarm_10_2, QCDX.Files.NTarm_10_3 (x5: :112,118,124,130,136)
:243/:246/:249/:252/:255 AddService = QCDX, 0x00000002, QCDX_Service,
:262 ServiceBinary = %13%\qcdxkm7150.sys
:292 [QCDX.Files.NTarm_13]  -> :293 qcdxkm7150.sys (+ DLLs; NO .mbn)
:307 [QCDX.Files.NTarm_11]  -> :310 qcvss7150.mbn,,, 0x00004000
                               :311 qcdxkmsuc7150.mbn,,, 0x00004000
```

So .mbn files install to DIRID 11, .sys loads from DIRID 13
(`%13%\qcdxkm7150.sys`). Each .mbn name occurs x2 in INF (:60/:310, :61/:311).

`vendor/drivers/Extensions/HexagonLoader/qcpilEXT7150.inf`:
`:47 HKR, SubsystemLoad\GFXSUC, MemoryAlignment, %REG_DWORD%, 0x00001000`
and `:57 HKR, SubsystemLoad\GFXSUC, MemoryReservation, %REG_DWORD%, 0x00005000`
— PIL-side reservation only; `GFXSUC` string itself is x0 in all 3 bins (§2),
so no bin-side token maps the staged names to that subsystem.

## 5. Harness

`scripts/test-gpu2sys1.py` (stdlib only, `nice -n 10`, <=30s/run): live
hash spot (3 bins, exact size/sha §1), INF live lines (§4 tokens/counts),
raw token counts per bin per token (§2 table, exact actuals), strings
checks (qcvss x13 list, qcdxkmsuc x4 list, sampleap, VedPil/PIL-TZ/
Chipfamily adjacency tokens, %s-formats present + no `%s`+`.mbn` string,
7150-family x0), this audit's tokens. `--seed` flips `da69392b` sha
prefix in a tmp copy under `tmp/phase-gpu2sys1/` -> FAIL rc1 (expected).
Scratch self-cleaned in all modes; post-cleanup default run PASS rc0
with scratch absent. Logs: `logs/phase-gpu2sys1-census.log`,
`logs/phase-gpu2sys1-harness.log`, `logs/phase-gpu2sys1-harness-seed.log`,
`logs/phase-gpu2sys1-harness-postcleanup.log`.
