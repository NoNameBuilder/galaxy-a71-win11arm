# GPU3MBN1-AUDIT — every .mbn filename string in qcdxkm7150.sys

Lane GPU3MBN1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars,
aligned even offsets for UTF-16LE), `nice -n 10`, <=30s/run. Prior:
`GPU2SYS1-AUDIT.md` (.mbn ASCII x1 / UTF-16LE x18 claim, tables other-SoC
only, zero 7150 literals), `GPUFW1-AUDIT.md` (staged `qcvss7150.mbn`
`da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d`,
`qcdxkmsuc7150.mbn` `7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771`).
Scratch only `tmp/phase-gpu3mbn1/` (removed, verified absent).
Logs: `logs/phase-gpu3mbn1-census.log` (+ harness logs §5).

Binary spot (live): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— matches GPU2SYS1/GPUFW1. String totals >=4: ASCII 9947, UTF-16LE 298.

## Verdict: GPU3MBN-TABLE-NAMED

19 string hits contain `.mbn`: ASCII x1, UTF-16LE x18 (raw substring counts
also 1 / 18). 7150-FAMILY hits 0 (§1-§2): no hit contains `7150`, and neither
staged name (`qcvss7150.mbn`, `qcdxkmsuc7150.mbn`) occurs. Every other hit
carries an explicit different chip number or is the `sampleap` test name, so
no 7150 entry under another literal name. Hits cluster in two uniform-stride
UTF-16LE tables + one isolated sampleap pair (§4). Sibling `GFXSUC` x0,
`qcdxkmsuc` only the 4-entry other-SoC table (§3).

## 1. Exact .mbn string list (offset order; A=ASCII, U=UTF-16LE)

| Offset | Enc | Exact string | Class |
|---|---|---|---|
| 0x2a3e28 | U | qcdxkmsuc850.mbn | OTHER-SOC |
| 0x2a3e50 | U | qcdxkmsuc8180.mbn | OTHER-SOC |
| 0x2a3e78 | U | qcdxkmsuc7180.mbn | OTHER-SOC |
| 0x2a3ea0 | U | qcdxkmsuc8280.mbn | OTHER-SOC |
| 0x2a66b0 | A | sampleap.mbn | OTHER (test name) |
| 0x2a66c0 | U | C:\Data\Test\bin\sampleap.mbn | OTHER (test path) |
| 0x2b6090 | U | qcvss8974.mbn | OTHER-SOC |
| 0x2b60b0 | U | qcvss8626.mbn | OTHER-SOC |
| 0x2b60d0 | U | qcvss8916.mbn | OTHER-SOC |
| 0x2b60f0 | U | qcvss8994.mbn | OTHER-SOC |
| 0x2b6110 | U | qcvss8909.mbn | OTHER-SOC |
| 0x2b6130 | U | qcvss8996.mbn | OTHER-SOC |
| 0x2b6150 | U | qcvss8952.mbn | OTHER-SOC |
| 0x2b6170 | U | qcvss8953.mbn | OTHER-SOC |
| 0x2b6190 | U | qcvss8998.mbn | OTHER-SOC |
| 0x2b61b0 | U | qcvss850.mbn | OTHER-SOC |
| 0x2b61d0 | U | qcvss8180.mbn | OTHER-SOC |
| 0x2b61f0 | U | qcvss7180.mbn | OTHER-SOC |
| 0x2b6210 | U | qcvss8280.mbn | OTHER-SOC |

Counts: ASCII 1, UTF-16LE 18, total hits 19, distinct basenames 18
(`sampleap.mbn` x2 encodings). Classification rule: 7150-FAMILY iff string
contains `7150` (incl. `qcvss7150.mbn` / `qcdxkmsuc7150.mbn` pattern);
7150-FAMILY = 0, OTHER = 19. Raw `7150` also 0 ASCII / 0 UTF-16LE.

## 2. Context +-40 chars per hit (19 lines; `.` = non-printable in window)

Method: ASCII window +-40 B; UTF-16LE window +-40 chars (+-80 B), decoded
UTF-16LE, non-printable shown `.`.

```
0x2a3e28 U qcdxkmsuc850.mbn :: ........GraphicsClientRegisterConfig....qcdxkmsuc850.mbn....qcdxkmsuc8180.mbn...qcdxkmsuc7180.mb
0x2a3e50 U qcdxkmsuc8180.mbn :: ntRegisterConfig....qcdxkmsuc850.mbn....qcdxkmsuc8180.mbn...qcdxkmsuc7180.mbn...qcdxkmsuc8280.mbn
0x2a3e78 U qcdxkmsuc7180.mbn :: qcdxkmsuc850.mbn....qcdxkmsuc8180.mbn...qcdxkmsuc7180.mbn...qcdxkmsuc8280.mbn..........d.........
0x2a3ea0 U qcdxkmsuc8280.mbn :: qcdxkmsuc8180.mbn...qcdxkmsuc7180.mbn...qcdxkmsuc8280.mbn..........d...........e\Callback\PEPLTVR
0x2a66b0 A sampleap.mbn :: CryptoInitSCM Failed  0x%.8x 0x%.8x ....sampleap.mbn....C.:.\.D.a.t.a.\.T.e.s.t.\.b.i.n.\.s.
0x2a66c0 U C:\Data\Test\bin\sampleap.mbn :: .......... .............................C:\Data\Test\bin\sampleap.mbn........................................
0x2b6090 U qcvss8974.mbn :: ........................................qcvss8974.mbn...qcvss8626.mbn...qcvss8916.mbn...qcvss
0x2b60b0 U qcvss8626.mbn :: ........................qcvss8974.mbn...qcvss8626.mbn...qcvss8916.mbn...qcvss8994.mbn...qcvss
0x2b60d0 U qcvss8916.mbn :: ........qcvss8974.mbn...qcvss8626.mbn...qcvss8916.mbn...qcvss8994.mbn...qcvss8909.mbn...qcvss
0x2b60f0 U qcvss8994.mbn :: 4.mbn...qcvss8626.mbn...qcvss8916.mbn...qcvss8994.mbn...qcvss8909.mbn...qcvss8996.mbn...qcvss
0x2b6110 U qcvss8909.mbn :: 6.mbn...qcvss8916.mbn...qcvss8994.mbn...qcvss8909.mbn...qcvss8996.mbn...qcvss8952.mbn...qcvss
0x2b6130 U qcvss8996.mbn :: 6.mbn...qcvss8994.mbn...qcvss8909.mbn...qcvss8996.mbn...qcvss8952.mbn...qcvss8953.mbn...qcvss
0x2b6150 U qcvss8952.mbn :: 4.mbn...qcvss8909.mbn...qcvss8996.mbn...qcvss8952.mbn...qcvss8953.mbn...qcvss8998.mbn...qcvss
0x2b6170 U qcvss8953.mbn :: 9.mbn...qcvss8996.mbn...qcvss8952.mbn...qcvss8953.mbn...qcvss8998.mbn...qcvss850.mbn....qcvss
0x2b6190 U qcvss8998.mbn :: 6.mbn...qcvss8952.mbn...qcvss8953.mbn...qcvss8998.mbn...qcvss850.mbn....qcvss8180.mbn...qcvss
0x2b61b0 U qcvss850.mbn :: 2.mbn...qcvss8953.mbn...qcvss8998.mbn...qcvss850.mbn....qcvss8180.mbn...qcvss7180.mbn...qcvs
0x2b61d0 U qcvss8180.mbn :: 3.mbn...qcvss8998.mbn...qcvss850.mbn....qcvss8180.mbn...qcvss7180.mbn...qcvss8280.mbn........
0x2b61f0 U qcvss7180.mbn :: 8.mbn...qcvss850.mbn....qcvss8180.mbn...qcvss7180.mbn...qcvss8280.mbn........................
0x2b6210 U qcvss8280.mbn :: .mbn....qcvss8180.mbn...qcvss7180.mbn...qcvss8280.mbn........................................
```

All 19 other-class: qcvss/qcdxkmsuc entries carry explicit suffixes
850, 7180, 8180, 8280, 8626, 8909, 8916, 8952, 8953, 8974, 8994, 8996, 8998;
sampleap is a test/SCM name. None is a renamed `7150` literal.

## 3. Sibling tokens: qcdxkmsuc / GFXSUC / suc census

Raw counts (ASCII exact / UTF-16LE exact; case-insensitive in brackets):

- `qcdxkmsuc`: 0 / 4 [ci 0 / 4]. Strings = only the 4 UTF-16LE table entries
  in §1 (850, 8180, 7180, 8280). No ASCII string, no `qcdxkmsuc7150`.
- `GFXSUC`: 0 / 0 [ci 0 / 0]. No string either encoding. No reservation /
  load-sequence token for GFXSUC inside the .sys (reservation lives only in
  `qcpilEXT7150.inf` per GPUFW1/GPU2SYS1, not this binary).
- `suc`: exact `suc` 1 / 4; exact `SUC` 3 / 0; case-insensitive 4 / 4.
  ASCII ci strings x4 are SUCCESS words, not a SUC subsystem (4 lines):

```
0x12d9c8 A VedSubmitCommands overriding status with SUCCESS
0x12dd28 A VedSubmitCommandsVirtual overriding status with SUCCESS
0x130c70 A VedProcessCommands overriding status with STATUS_SUCCESS!!
0x2b0ce8 A worker thread terminated successfully
```

UTF-16LE ci `suc` strings x4 = the qcdxkmsuc table entries (§1) only.
`7150` / `qcvss7150` / `qcdxkmsuc7150` / `suc7150`: 0 / 0 throughout.

## 4. Table structure (clustered vs scattered)

Clustered, table-like — not scattered:

- qcdxkmsuc table (UTF-16LE): 0x2a3e28, 0x2a3e50, 0x2a3e78, 0x2a3ea0 —
  uniform stride 0x28 (40 B) x3 gaps, start span 0x78.
- sampleap pair (isolated): ASCII 0x2a66b0 + UTF-16LE 0x2a66c0 (delta 0x10),
  0x2810 B past qcdxkmsuc table start-of-last, well before qcvss table.
  Only ASCII `.mbn` hit in file.
- qcvss table (UTF-16LE): 0x2b6090..0x2b6210 (13 entries) — uniform stride
  0x20 (32 B) x12 gaps, start span 0x180.

UTF-16LE overall range 0x2a3e28..0x2b6210 in exactly those 3 clusters.
Strings prove literal table layout/stride only; chip-ID-to-entry selection
code is out of scope (no disassemblers per caps) and not claimed. A numeric
ID could in principle map to a listed other-number entry, but no literal
7150-family name, fragment, or suffix exists to support that here.

## 5. Harness

`scripts/test-gpu3mbn1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot, raw `.mbn` 1/18, exact extracted ASCII x1 + UTF-16LE x18
lists with offsets (§1), 7150-FAMILY x0 / OTHER x19 + `7150` raw x0, sibling
counts (`qcdxkmsuc` 0/4, `GFXSUC` 0/0 ci 0/0, `suc` exact/ci + 4 ASCII SUCCESS
strings), cluster strides/ranges (§4), this audit's tokens (verdict, sha,
all 19 names). `--seed` flips `02b3e5ab` sha prefix in a tmp copy under
`tmp/phase-gpu3mbn1/` -> FAIL rc1 (expected). Scratch self-cleaned in all
modes; post-cleanup default run PASS rc0 with scratch absent. Logs:
`logs/phase-gpu3mbn1-census.log`, `logs/phase-gpu3mbn1-harness.log`,
`logs/phase-gpu3mbn1-harness-seed.log`,
`logs/phase-gpu3mbn1-harness-postcleanup.log`.
