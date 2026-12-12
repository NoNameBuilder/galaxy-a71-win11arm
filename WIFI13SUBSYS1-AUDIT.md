# WIFI13SUBSYS1 audit — qcsubsys7150 caller census (phase-wifi13subsys1)

Lane WIFI13SUBSYS1. Python stdlib strings/INF parse only (ASCII
`[\x20-\x7e]{4,}` primary, UTF-16LE `(?:[\x20-\x7e]\x00){4,}` cross-check,
WIFI12SHARE1/WIFI7PIL1 method), `nice -n 10`, ≤30s/run. No builds, no
device, no network, no QEMU, no disassemblers. Staged files read-only
(sha256 spot-checked in census + harness, identical). Scratch only
`tmp/phase-wifi13subsys1/` (seed copy, removed, verified absent).
Evidence read first: `WIFI12SHARE1-AUDIT.md` (qcpil share run
`0x1ace8-0x1ad3a` len82 `%s: Error: Request to share subsystem memory
failed with status 0x%X  for image %s`, image `%s` with no literal in
sys window, subsystem names ×0 there), `WIFI1-AUDIT.md` (§3/§4 qcsubsys
binds AMSS `QCOM141E`, resolves `WlanPathMapping`, drives load through
qcpil PIL-TZ; staged INF `Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`),
`WIFI6INF1-AUDIT.md` (§4 qcsubsys service lines `:440` TI / `:447`,
`:466` RFS registry line, `CopyFiles = Drivers_Dir` ×7),
`WIFI7PIL1-AUDIT.md` (§1 qcpil INF AddService pattern, §2 sys/exe token
method). Harness: `scripts/test-wifi13subsys1.py`. Logs:
`logs/phase-wifi13subsys1-*.log`.

## Verdict (answer first)

**WIFI13SUBSYS-CALLER-EVIDENCED** — at fragment/constructor level only
(windows §2 + INF table §3). qcsubsys7150 holds the WLAN image-path
constructor cluster: ASCII `msm/modem/wlan_pd` @`0x36d58` beside
UTF-16 `WlanPathMapping`/`Remote` registry names @`0x36cd0`/`0x36cf0`
(the names the §3 INF `:466` line populates), plus PIL-interface hits
(`DEVICE_STATE_CHECK_PIL_INTERFACE` A @`0x47580`, `\Device\PIL` U
@`0xb7538`). Qualifications, counts basis: **no** full filename literal
(`wlanmdsp` ×0/×0 A/U), **no** bare `WCNSS`/`MODEM`/`MPSS` name run
(×0 each), and **no** `share`/`for image` string at all (×0/×0) — so
qcsubsys is not shown supplying the exact `%s` of qcpil's share log
line; it is evidenced as the PIL-calling, path-mapping side, with the
filename itself living in the INF registry value (§3), mirroring
WIFI7PIL1's sys-side finding.

## 1. Binary + token census (live, exact)

Staged path per WIFI1 §3/§7 + WIFI6INF1 §4 (INF binds
`ServiceBinary = %13%\qcsubsys7150.sys`; binary staged beside its INF):

| Binary (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys` | 784600 | `ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb` |

Extracted runs: ASCII ×4317, UTF-16LE ×201. Token counts = case-
insensitive substring hits over extracted runs (A = ASCII runs,
U = UTF-16LE runs; `wcnss`/`WCNSS` and `MPSS`/`mpss` are the same CI
token; `%s` CI includes `%S` — exact `%s` runs ×65, exact bytes ×114,
`%S` bytes ×6):

| Token (CI) | A runs | U runs | First A hit | First U hit |
|---|---:|---:|---|---|
| `wcnss` | 3 | 0 | `0x481d0` | — |
| `modem` | 10 | 3 | `0x36d58` | `0x36aa8` |
| `mpss` | 3 | 1 | `0x47388` | `0x36e50` |
| `adsp` | 9 | 7 | `0x41bd8` | `0x36f28` |
| `image` | 17 | 4 | `0x36558` | `0x369b0` |
| `%s` (CI) | 70 | 0 | — | — |
| `share` | 0 | 0 | — | — |
| `subsystem` | 12 | 8 | `0x374e8` | `0x46d50` |
| `PIL` | 1 | 1 | `0x47580` | `0xb7538` |
| `wlanmdsp` (extra) | 0 | 0 | — | — |
| `for image` (extra) | 0 | 0 | — | — |
| `wlan` (extra) | 10 | 3 | `0x36d58` | `0x36cd0` |
| `wlan_pd` (extra) | 2 | 0 | `0x36d58` | — |
| `.mbn` (extra) | 0 | 4 | — | `0x36bc8` |

Notes: the ×4 `.mbn` UTF-16 hits are DSP images only
(`qcdsp1v2.MBN` @`0x36bc8`, `qcdsp2.MBN`, `qcadsp.mbn`, `qccdsp.mbn`) —
no `wlanmdsp.mbn`. No run is exactly `WCNSS`, `MODEM`, or `MPSS`
(bare-name ×0 each, cf. qcpil sys name table WIFI12SHARE1 §3); the
wcnss hits live inside longer enum names (§2 Win B). `PIL` hits are
exactly the two quoted in the verdict (`DEVICE_STATE_CHECK_PIL_INTERFACE`
A @`0x47580` beside `DEVICE_STATE_LOAD_IMAGE`/`FTD_LOAD_PATH_MAPPINGS`
state names; `\Device\PIL` U @`0xb7538`).

## 2. Windows ±128B (18 runs total, quoted offsets)

Window rule (WIFI7PIL1 method): extracted runs (A+U combined, sorted)
whose **start** offset lies in `[center-128, center+128]`. Win A =
first ASCII `modem` hit, Win B = first `wcnss` hit (the first-2
requested), Win C = first `mpss` hit overall (UTF-16, supplementary).
`for image`/`share` hits ×0 (§1) → no window (nothing to center on).
U-run ends are byte offsets (chars ×2). Total quoted below: 8+6+4 =
18 runs (+1 edge run, Win A).

```
Win A @0x36d58 (first ASCII modem; range 0x36cd8-0x36dd8) — 8 runs
0x36cf0-0x36cfc U 'Remote'
0x36d00-0x36d04 A 'NULL'
0x36d08-0x36d10 U 'VLMT'
0x36d18-0x36d32 U 'QMIDeviceName'
0x36d40-0x36d56 U 'NumChildren'
0x36d58-0x36d69 A 'msm/modem/wlan_pd'
0x36d70-0x36dbe A '[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01'
0x36dc0-0x36e00 A '[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)'

Win B @0x481d0 (first wcnss; range 0x48150-0x48250) — 6 runs
0x48170-0x4819a A 'DEVICE_STATE_CLEANUP_SUPERVISION_TIMER_ERR'
0x481a0-0x481c8 A 'DEVICE_STATE_CLEANUP_POST_INIT_TIMER_ERR'
0x481d0-0x481e8 A 'DEVICE_STATE_WCNSS_VOTES'
0x481f0-0x4820b A 'DEVICE_STATE_WCNSS_VOTES_P0'
0x48210-0x48233 A 'DEVICE_STATE_WAIT_FOR_SMP2P_PWR_RDY'
0x48238-0x4825b A 'DEVICE_STATE_WAIT_FOR_SMP2P_ERR_RDY'

Win C @0x36e50 (first mpss overall, UTF-16; range 0x36dd0-0x36ed0) — 4 runs
0x36e08-0x36e15 A 'WLAN_PD_CRASH'
0x36e18-0x36e4c U 'pd_dump_wlan_process.*.elf'
0x36e50-0x36eb0 U '\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps\'
0x36eb8-0x36eec U 'pd_dump_wlan_process.count'
```

Reading: Win A is the constructor cluster — the path fragment
`msm/modem/wlan_pd` sits 0x28 after `NumChildren` and just after the
`WlanPathMapping`/`Remote` registry-name pair (edge run `0x36cd0`
`WlanPathMapping` U starts 8 B **before** Win A start `0x36cd8`,
excluded by the start rule, quoted here as the edge neighbour).
Win B shows wcnss only as `DEVICE_STATE_*` enum fragments (power-
voting states), never a bare image name. Win C shows the `mpss`
string is the TFTP ramdumps path, adjacent to `WLAN_PD_CRASH` and
`pd_dump_wlan_process.*` dump names — crash-path fragments, not an
image filename. First ASCII `mpss` hit @`0x47388`
(`DEVICE_STATE_CLEANING_MPSS`) is likewise an enum fragment. No
window contains `wlanmdsp`, `.mbn` (A), `share`, or `for image`.

## 3. INF cross-check (live, UTF-16LE)

| INF (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41340 | `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab` |
| `vendor/drivers/Drivers/SOC/HexagonLoader/qcpil7150.inf` | 12706 | `e4bcfe880e71adaf6d1b76f69cf2a8eb26ef035ffc9ea6ee684d9fd5615ea8bc` |

`qcsubsys7150.inf` service lines (exact, line numbers live):

```
:117 AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_TI_Service_Inst   (x4 TI variant: :117/:123/:166/:175)
:120 AddService = qcsubsys, %SPSVCINST_ASSOCSERVICE%, SUBSYS_Service_Inst     (x5 plain: :120/:126/:169/:172/:178)
:438 StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)
:440 ServiceBinary = %13%\qcsubsysti7150.sys
:445 StartType     = 3               ; SERVICE_DEMAND_START (3) SERVICE_SYSTEM_START (1)
:447 ServiceBinary = %13%\qcsubsys7150.sys
:466 HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn
```

`qcpil7150.inf` service lines (WIFI7PIL1 §1 pattern, re-quoted live):

```
:119 AddService = qcPILC, %SPSVCINST_ASSOCSERVICE%, PIL_Service_Inst
:125 StartType      = 3               ; SERVICE_DEMAND_START(3)
:127 LoadOrderGroup = Base            ; First of all driver groups to load
:128 Tag            = 1               ; First to load within the "Base" driver group
:129 ServiceBinary  = %13%\qcpil7150.sys
```

Bind answer: **no INF-level qcsubsys→qcpil bind.** `Dependencies`
token ×0 in both INFs; `qcPILC` ×0 in qcsubsys INF (its ×9
`AddService` lines name only its own `qcsubsys` service); qcpil
ordering is `LoadOrderGroup = Base` + `Tag = 1` only. The link is
runtime/registry: qcsubsys INF `:466` sets the `WlanPathMapping`
Remote value its binary names (§2 Win A edge), and the binary opens
`\Device\PIL` (§1) — interface use by string evidence, not a service
dependency.

## 4. Harness

`scripts/test-wifi13subsys1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live sys+INF size/sha pins (sys 784600 B / `ec282849…358ceb`, qcsubsys
INF 41340 B / `e1f7c403…c26ab`, qcpil INF 12706 B / `e4bcfe88…5ea8bc`);
string counts (4317 A / 201 U) + full token-count table (§1, incl.
`share`/`for image`/`wlanmdsp` ×0, `%s` CI ×70 runs); first-hit offsets
(modem A `0x36d58`, wcnss A `0x481d0`, mpss A `0x47388` / U `0x36e50`);
exact 18-run windows (§2 Wins A/B/C) + Win A edge run `WlanPathMapping`
@`0x36cd0`; bare-name ×0 (`WCNSS`/`MODEM`/`MPSS`) + exact PIL hits
(@`0x47580` A, @`0xb7538` U); INF service-line asserts (§3 exact lines,
`AddService` ×9 qcsubsys / ×1 qcpil, `Dependencies` ×0 both, `qcPILC`
×0 in qcsubsys INF, `:466` Remote line); this audit's tokens (verdict
**WIFI13SUBSYS-CALLER-EVIDENCED**, all 3 sha256s, `msm/modem/wlan_pd`).
`--seed` copies this audit into `tmp/phase-wifi13subsys1/`, flips
`msm/modem/wlan_pd` → `msm/modem/wlan_zz` in the copy → token check
must FAIL rc1 (expected). Scratch removed on exit in all modes; normal
mode asserts scratch absent. Logs: `logs/phase-wifi13subsys1-census.log`
(pre-parse hashes + counts + first hits, read-only),
`logs/phase-wifi13subsys1-harness.log` (PASS rc0),
`logs/phase-wifi13subsys1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi13subsys1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
