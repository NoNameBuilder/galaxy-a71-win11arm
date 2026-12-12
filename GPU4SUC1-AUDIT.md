# GPU4SUC1-AUDIT — qcdxkmsuc cluster context in qcdxkm7150.sys

Lane GPU4SUC1. LIGHT, read-only binary, no builds/device/network/QEMU/
disassemblers. Python stdlib strings only (ASCII + UTF-16LE, >=4 chars),
`nice -n 10`, <=30s/run. Prior: `GPU3MBN1-AUDIT.md` (suc table
850/8180/7180/8280 stride 0x28 x4 @0x2a3e28, qcvss x13 @0x2b6090,
sampleap pair; no 7150 entry), `GPU2SYS1-AUDIT.md` (whole-file `Gmu` x20 /
`VedPil` x14 / `PIL` x9, no-filename verdict), `GPUFW1-AUDIT.md` (staged
`qcdxkmsuc7150.mbn` 14272 B
`7f0744e28c89aaaa27d02c5314ceb7555d080cdc5a3a1e9183f62285a4734771`, INF
CopyFiles `:61`+`:311`). Scratch only `tmp/phase-gpu4suc1/` (removed,
verified absent). Logs: `logs/phase-gpu4suc1-census.log` (+ harness logs §5).

Binary spot (live): `vendor/drivers/Drivers/Graphics/DXKM/qcdxkm7150.sys`,
2875504 B, sha256 `02b3e5ab121adadcbb94fc384e858642a77018f524bafc8fb714370f2a1c4a4c`
— matches GPU2SYS1/GPU3MBN1.

## Verdict: GPU4SUC-ROLE-NAMED

The suc table is bracketed in its +-256 B window by
`GraphicsClientRegisterConfig` (UTF-16LE @0x2a3de8, immediately before)
and `SecureUcodeLoad` @0x2a3ec8 / `SecureUcodeAuthenticate` @0x2a3ed8
(ASCII, immediately after the last entry): the suc role named by
adjacent strings is secure-ucode load/authenticate for the graphics
client (§2, adjacency only — no code proof per caps). Staged
`qcdxkmsuc7150.mbn` reachability from these windows is nevertheless
NO-EVIDENCED-PATH (§3): no `7150`/`0x7150`/`SM7150` token in any window,
no 7150 entry in the suc table, no SoC-selection or `%s`/`%d`
construction token in any window.

## 1. Window census (<=40 runs task 1; sampleap <=15)

Method: window `[center-256, center+256)` (512 B); ASCII runs >=4 in the
chunk + UTF-16LE runs >=4 at absolute-even offsets in the chunk, absolute
offsets quoted. `†` = run touches a window edge (edge-truncated as
extracted). Total: suc 16 + qcvss 10 = 26 runs.

Suc window `0x2a3d28..0x2a3f28` (center 0x2a3e28), x16:

| Offset | Enc | Run |
|---|---|---|
| 0x2a3d28 | A | EnableFallbackToDisableSecureMode |
| 0x2a3d50 | A | DisableCPCrashDump |
| 0x2a3d68 | A | Preemption |
| 0x2a3d78 | A | PreemptionCounter |
| 0x2a3d90 | A | UcheClientId |
| 0x2a3da0 | A | ClearPageFaultOnReset |
| 0x2a3db8 | A | ICBID_MASTER_GFX3D |
| 0x2a3dd0 | A | ICBID_SLAVE_EBI1 |
| 0x2a3de8 | U | GraphicsClientRegisterConfig |
| 0x2a3e28 | U | qcdxkmsuc850.mbn |
| 0x2a3e50 | U | qcdxkmsuc8180.mbn |
| 0x2a3e78 | U | qcdxkmsuc7180.mbn |
| 0x2a3ea0 | U | qcdxkmsuc8280.mbn |
| 0x2a3ec8 | A | SecureUcodeLoad |
| 0x2a3ed8 | A | SecureUcodeAuthenticate |
| 0x2a3eee | U | e\Callback\PEPLTVRGFXRestrict † (right edge) |

No table header/label: pre-table runs are config keys above ending in
`GraphicsClientRegisterConfig`; post-table runs are the two
SecureUcode tokens then the edge-truncated UTF-16LE run. First run
starts exactly at the window start with a 0x00 byte before it (not
left-truncated).

Qcvss window `0x2b5f90..0x2b6190` (center 0x2b6090), x10:

| Offset | Enc | Run |
|---|---|---|
| 0x2b5fb0 | A | VIDEO_AXI_PORT_BW |
| 0x2b6020 | A | VIDEO_LLC_AXI_PORT_BW |
| 0x2b6090 | U | qcvss8974.mbn |
| 0x2b60b0 | U | qcvss8626.mbn |
| 0x2b60d0 | U | qcvss8916.mbn |
| 0x2b60f0 | U | qcvss8994.mbn |
| 0x2b6110 | U | qcvss8909.mbn |
| 0x2b6130 | U | qcvss8996.mbn |
| 0x2b6150 | U | qcvss8952.mbn |
| 0x2b6170 | U | qcvss8953.mbn |

No header/label and no token before the table except the two `VIDEO_*`
bandwidth keys. Window ends before the 9th entry (table continues
0x2b6190..0x2b6210 per GPU3MBN1 §1, outside this window).

Sampleap pair window `0x2a65b0..0x2a67b0` (center 0x2a66b0), x10
(<=15, same method; §2 context):

| Offset | Enc | Run |
|---|---|---|
| 0x2a65b0 | A | SCMInterface in CryptoInitSCM 0x%.8x 0x%.8x † (left edge) |
| 0x2a65e0 | A | ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM |
| 0x2a6620 | A | ActivateInterfaceCb failed for hSCMInterface in CryptoInitSCM 0x%.8x 0x%.8x |
| 0x2a6670 | A | CryptoInitSCM Failed |
| 0x2a6688 | A | CryptoInitSCM Failed  0x%.8x 0x%.8x |
| 0x2a66b0 | A | sampleap.mbn |
| 0x2a66c0 | U | C:\Data\Test\bin\sampleap.mbn |
| 0x2a6700 | A | Sending IOCTL_SCM_SECURE_APP_START_COMMAND |
| 0x2a6730 | A | IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.status ntStatus |
| 0x2a6778 | A | IOCTL_SCM_SECURE_APP_START_COMMAND failed secLoadRes.sta † (right edge) |

(Token check in §5 uses trimmed cores; trailing spaces in the extracted
runs are preserved in the harness expected list.)

## 2. Suc-role tokens (in-window, quoted; whole-file refs GPU2SYS1)

Suc window, exact runs above:

- `suc` (ci): x4, only the table
  `qcdxkmsuc850.mbn` @0x2a3e28, `qcdxkmsuc8180.mbn` @0x2a3e50,
  `qcdxkmsuc7180.mbn` @0x2a3e78, `qcdxkmsuc8280.mbn` @0x2a3ea0 (UTF-16LE).
- Loader-role bracket: `GraphicsClientRegisterConfig` @0x2a3de8 (U,
  immediately before the table) and `SecureUcodeLoad` @0x2a3ec8 +
  `SecureUcodeAuthenticate` @0x2a3ed8 (A, immediately after the last
  entry). Each SecureUcode token occurs x1 whole-file (ASCII).
- `secure` (ci) x3: `EnableFallbackToDisableSecureMode` @0x2a3d28,
  `SecureUcodeLoad`, `SecureUcodeAuthenticate`.
- `auth` (ci) x1: `SecureUcodeAuthenticate` only. `signed`/`verify`/
  `trustzone` x0 in window runs.
- `Gmu` / `VedPil` / `PIL` (ci) x0 in suc window runs — the GPU2SYS1
  counts (20/14/9) live elsewhere in the file, not near this table.
- `GFXSUC` x0 in window (and whole file, GPU2SYS1/GPU3MBN1).

Reading (strings only): the only loader-class tokens adjacent to the
suc table name secure-ucode load/authenticate under a graphics-client
config string. That names the role at string-adjacency level; with no
disassemblers (caps) no call/selection relation is claimed.

Sampleap context: the pair `sampleap.mbn` @0x2a66b0 (A) +
`C:\Data\Test\bin\sampleap.mbn` @0x2a66c0 (U) sits 0x2810 B past the
last suc entry start, bracketed by `SCMInterface`/`CryptoInitSCM`
runs before (SCM in 8 of 10 window runs) and
`IOCTL_SCM_SECURE_APP_START_COMMAND` runs after (`secure` ci x3). It is
an isolated SCM secure-app test path, not a suc-table entry (no chip
suffix, no `suc`/`Gmu` token in its window).

## 3. Reachability of staged qcdxkmsuc7150.mbn (strings only)

7150-id tokens in all three windows: `7150`, `0x7150`, `SM7150`
(case-insensitive) raw ASCII x0 and raw UTF-16LE x0 in every window
chunk, and x0 in every window run string. (Whole-file raw `7150` also
0/0, GPU3MBN1 §1; harness re-checks.)

SoC-id selection tokens per window:

| Window | Suffix ids present (in filename runs) | Selection tokens absent (ci in runs) |
|---|---|---|
| suc | 850, 8180, 7180, 8280 (x1 each, UTF-16LE) | chipfamily/chipid/chip_id/platform/socid/SM7150/7150 x0; `%s`/`%d` x0 |
| qcvss | 8974, 8626, 8916, 8994, 8909, 8996, 8952, 8953 (first 8 in window) | same x0 |
| sampleap | none (no suffix; `0x%.8x` formats only) | same x0 |

Exact basis for NO-EVIDENCED-PATH: the staged file is on disk and INF
CopyFiles-named (GPUFW1 §1/§3: 14272 B, sha above; `qcdx7150.inf`
`:61`+`:311`), but in the .sys windows nearest the loader-role tokens
(§2) there is (a) no 7150 entry — the suc table holds only
850/8180/7180/8280, (b) no `7150`/`0x7150`/`SM7150` token of any form,
(c) no chip-selection token, and (d) no `%s`/`%d` filename-construction
token. YES-EVIDENCED would require at least one of (a)–(d) for 7150;
none is present. A non-string (numeric/TZ-side) selection route is
neither evidenced nor excluded by strings alone — not claimed.

## 4. Harness

`scripts/test-gpu4suc1.py` (stdlib only, `nice -n 10`, <=30s/run): live
sys size/sha spot; per-window live re-extraction with exact
offset/encoding/run asserts (16+10+10 actuals, §1); 7150-id x0 in all
windows (raw both encodings + runs, whole-file corroboration); suc
bracket + role-token counts (§2, incl. whole-file SecureUcode x1 each);
qcvss/sampleap role-token counts; selection-token absence + suffix
presence + `%s`/`%d` absence (§3); this audit's tokens (verdict,
NO-EVIDENCED-PATH, sha, bracket/table/sampleap names, key offsets).
`--seed` flips `02b3e5ab` sha prefix in a tmp copy under
`tmp/phase-gpu4suc1/` -> FAIL rc1 (expected). Scratch self-cleaned in
all modes; post-cleanup default run PASS rc0 with scratch absent.
Logs: `logs/phase-gpu4suc1-census.log`,
`logs/phase-gpu4suc1-harness.log`,
`logs/phase-gpu4suc1-harness-seed.log`,
`logs/phase-gpu4suc1-harness-postcleanup.log`.
