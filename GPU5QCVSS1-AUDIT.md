# GPU5QCVSS1-AUDIT — qcvss cluster context census in qcdxkm7150.sys

Lane GPU5QCVSS1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU3MBN1-AUDIT.md` (qcvss x13 stride 0x20
@0x2b6090: 8974/8626/8916/8994/8909/8996/8952/8953/8998/850/8180/7180/8280,
no 7150 entry; suc x4 @0x2a3e28; sampleap pair @0x2a66b0),
`GPU4SUC1-AUDIT.md` (same +-256B window method on suc: bracketed by
`GraphicsClientRegisterConfig`/`SecureUcodeLoad`/`SecureUcodeAuthenticate`,
zero 7150-id; its qcvss secondary window was first-entry-centred and cut the
table at the 8th entry), `GPU2SYS1-AUDIT.md` (whole-file `Gmu` x20 /
`VedPil` x14 / `PIL` exact x9, no-filename verdict), `GPUFW1-AUDIT.md`
(staged `qcvss7150.mbn` 1159200 B
`da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d`, INF
CopyFiles `:60`+`:310`). Scratch only `tmp/phase-gpu5qcvss1/` (removed,
verified absent). Logs: `logs/phase-gpu5qcvss1-census.log` (+ harness logs §4).

Binary spot (live): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— matches GPU2SYS1/GPU3MBN1/GPU4SUC1. Staged `qcvss7150.mbn` spot (live):
1159200 B, sha256 `da69392bbbb13acb6bb1cf339a449a04f23341cbdf841b3c681ee00adebcaf1d`
— matches GPUFW1/GPU2SYS1.

## Verdict: GPU5QCVSS-UNREACHABLE-EVIDENCED

Unlike the suc table (GPU4SUC1), the qcvss cluster has NO loader-role
bracket in its windows: the only pre-table runs are two `VIDEO_*` bandwidth
keys and there is no run at all after the last entry within +256 B (§1-§2).
Staged `qcvss7150.mbn` reachability from these windows is NO-EVIDENCED-PATH
(§3): the full 13-entry table (extended past the GPU4 window cut) holds no
7150 entry, no `7150`/`0x7150`/`SM7150` token, no SoC-selection or
`%s`/`%d` construction token, and no `sampleap`/other-name fallback token
appears in any qcvss window.

## 1. Window census (<=40 runs task 1)

Method: GPU4SUC1 method. PW = `[center-256, center+256)`, center = first
entry 0x2b6090 -> `0x2b5f90..0x2b6190` (512 B, GPU4-identical, x10).
CW = cluster-union `+-256B` around the cluster extent
`[first-256, last+256)` = `0x2b5f90..0x2b6310` (896 B; last entry start
0x2b6210), x15 distinct runs. Tail window `[0x2b6210-256, 0x2b6210+256)` =
`0x2b6110..0x2b6310`, x9 runs (entries 8909..8280), no post-table run.
ASCII runs >=4 in chunk + UTF-16LE runs >=4 at absolute-even offsets,
absolute offsets quoted. Total distinct: 15 <= 40.

| Offset | Enc | Run | In PW |
|---|---|---|---|
| 0x2b5fb0 | A | VIDEO_AXI_PORT_BW | yes |
| 0x2b6020 | A | VIDEO_LLC_AXI_PORT_BW | yes |
| 0x2b6090 | U | qcvss8974.mbn | yes |
| 0x2b60b0 | U | qcvss8626.mbn | yes |
| 0x2b60d0 | U | qcvss8916.mbn | yes |
| 0x2b60f0 | U | qcvss8994.mbn | yes |
| 0x2b6110 | U | qcvss8909.mbn | yes |
| 0x2b6130 | U | qcvss8996.mbn | yes |
| 0x2b6150 | U | qcvss8952.mbn | yes |
| 0x2b6170 | U | qcvss8953.mbn | yes |
| 0x2b6190 | U | qcvss8998.mbn | no (CW/tail only) |
| 0x2b61b0 | U | qcvss850.mbn | no (CW/tail only) |
| 0x2b61d0 | U | qcvss8180.mbn | no (CW/tail only) |
| 0x2b61f0 | U | qcvss7180.mbn | no (CW/tail only) |
| 0x2b6210 | U | qcvss8280.mbn | no (CW/tail only) |

Table label/header: NONE. No run precedes the table except the two `VIDEO_*`
bandwidth keys (0x2b5fb0, 0x2b6020; gap 0x2b6035..0x2b6090 has no run), and
no run follows the last entry in CW/tail (0x2b6210..0x2b6310 has no run
after `qcvss8280.mbn`). Stride 0x20 x12 gaps, span 0x2b6090..0x2b6210
(GPU3MBN1 §4, live re-asserted).

## 2. Loader tokens in window (task 2; counts + quoted <=15)

In CW runs (case-insensitive substring), exact counts x0 each:

| Token (ci in CW runs) | Count | Quoted in-window function-name strings |
|---|---|---|
| `PIL` | 0 | none (0 <= 15) |
| `VedPil` | 0 | none |
| `Gmu` | 0 | none |
| `load` | 0 | none |
| `authenticate` | 0 | none |
| `secure` | 0 | none |

No loader function-name string of any of these classes occurs in PW, CW or
tail runs. Contrast suc window (GPU4SUC1 §2): `SecureUcodeLoad` @0x2a3ec8 /
`SecureUcodeAuthenticate` @0x2a3ed8 sit immediately after the suc table;
no equivalent bracket exists at the qcvss table ends. Whole-file raw
corroboration (live): `VedPil` ASCII x14, `Gmu` ASCII x20, `PIL` exact
ASCII x9 (GPU2SYS1 §2) — the loader machinery lives elsewhere in the file,
not near this table. `SecureUcodeLoad`/`SecureUcodeAuthenticate` whole-file
ASCII x1 each (at the suc table, GPU4SUC1), x0 in qcvss windows.

Reading (strings only): adjacent strings name no loader role for qcvss —
only `VIDEO_*` bandwidth keys before, nothing after. Role is therefore
NOT named by window strings (contrast GPU4SUC-ROLE-NAMED for suc).

## 3. Reachability of staged qcvss7150.mbn (task 3, strings only)

7150-id tokens: `7150`, `0x7150`, `SM7150` (ci) raw ASCII x0 and raw
UTF-16LE x0 in PW, CW and tail chunks, and x0 in every window run string.
Whole-file raw `7150` also 0/0 (GPU3MBN1 §1; harness re-checks).

SoC-selection tokens in CW runs:

| Item | Present (actual) | Absent (ci in CW runs) |
|---|---|---|
| Filename suffix ids | 8974, 8626, 8916, 8994, 8909, 8996, 8952, 8953, 8998, 850, 8180, 7180, 8280 (x1 each, UTF-16LE) | `7150` x0 (no 7150 entry in the full x13 table) |
| Selection tokens | — | chipfamily/chipid/chip_id/platform/socid/SM7150 x0 |
| Format tokens | — | `%s` x0, `%d` x0 (no dynamic filename construction in window) |
| Fallback tokens | — | sampleap x0, suc x0, SCM x0 in CW runs |

Exact basis for NO-EVIDENCED-PATH: the staged file is on disk and INF
CopyFiles-named (GPUFW1 §1/§3: 1159200 B, sha above; `qcdx7150.inf`
`:60`+`:310`), but in the .sys windows nearest the table there is (a) no
7150 entry — CW list above is the complete 13-entry table, (b) no
`7150`/`0x7150`/`SM7150` token of any form, (c) no chip-selection token,
(d) no `%s`/`%d` filename-construction token, (e) no `sampleap`/other-name
fallback in-window (the `sampleap.mbn` pair @0x2a66b0/@0x2a66c0 is the
isolated SCM test path of GPU4SUC1 §1, far from this cluster), and (f) no
loader-role token adjacent to the table (§2). YES-EVIDENCED would require
at least one of (a)-(f) for 7150; none is present. A non-string
(numeric/TZ-side) selection route is neither evidenced nor excluded by
strings alone — not claimed.

## 4. Harness

`scripts/test-gpu5qcvss1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys + staged-mbn size/sha spots (§head); PW/CW/tail live re-extraction with
exact offset/encoding/run asserts (10+15+9 actuals, §1); 7150-id x0 in all
qcvss windows (raw both encodings + runs, whole-file corroboration);
loader-token x0 in CW runs + whole-file VedPil/Gmu/PIL raw counts (§2);
suffix-presence (13) + selection/format/fallback-token absence (§3);
stride/span; this audit's tokens (verdict, NO-EVIDENCED-PATH, shas,
VIDEO/table names, key offsets). `--seed` flips `02b3e5ab` sha prefix in a
tmp copy under `tmp/phase-gpu5qcvss1/` -> FAIL rc1 (expected). Scratch
self-cleaned in all modes; post-cleanup default run PASS rc0 with scratch
absent. Logs: `logs/phase-gpu5qcvss1-census.log`,
`logs/phase-gpu5qcvss1-harness.log`,
`logs/phase-gpu5qcvss1-harness-seed.log`,
`logs/phase-gpu5qcvss1-harness-postcleanup.log`.
