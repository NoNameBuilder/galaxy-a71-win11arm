# WIFI14WLANPD1 audit — qcsubsys7150 wlan_pd path cluster deep window (phase-wifi14wlanpd1)

Lane WIFI14WLANPD1. Python stdlib strings only (ASCII `[\x20-\x7e]{4,}`
primary, UTF-16LE `(?:[\x20-\x7e]\x00){4,}` cross-check, WIFI13SUBSYS1
method), `nice -n 10`, ≤30s/run. No builds, no device, no network, no
QEMU, no disassemblers. Binary read-only (sha spot-checked live +
harness, identical). Scratch only `tmp/phase-wifi14wlanpd1/` (seed
copy, removed, verified absent). Evidence read first:
`WIFI13SUBSYS1-AUDIT.md` (binary path/sha below, Win A/B/C runs,
`WlanPathMapping` @0x36cd0 edge, INF :466 Remote line),
`WIFI12SHARE1-AUDIT.md` (qcpil share run
`'%s: Error: Request to share subsystem memory failed with status 0x%X  for image %s'`
— trailing image `%s` with no literal in its window),
`WIFI1-AUDIT.md` (§3/§4 qcsubsys binds AMSS `QCOM141E`, resolves
`WlanPathMapping`, drives load through qcpil PIL-TZ).
Harness: `scripts/test-wifi14wlanpd1.py`.
Logs: `logs/phase-wifi14wlanpd1-*.log`.

## Verdict (answer first)

**WIFI14WLANPD-PATHFRAGMENTS-NAMED** (32-run deep window §2, slash
list §3). Binary live sha **MATCH** WIFI13SUBSYS1 (§1). The wlan_pd
cluster is real but fragment-only in sys: one static ASCII
`msm/modem/wlan_pd` @0x36d58 (byte ×1 binary-wide), preceded 0x88 B
earlier by the UTF-16 registry-name cluster `Local` @0x36cc0 /
`WlanPathMapping` @0x36cd0 / `Remote` @0x36cf0. **Gap:** no assembled
full path is constructible from the sys window alone — no `%s`/`%d`
stitching format in-window (×0/×0; sole format is `0x%X` error text),
no filename/extension attached to the fragment (§3). The full image
path exists only as the INF `:466` Remote value (§3), not in sys.

## 1. Binary verify + relocation (live, exact)

| Binary (staged path) | Size B | sha256 (live) |
|---|---|---|
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys` | 784600 | `ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb` |

MATCH (784600 B / `ec282849…358ceb`, identical to WIFI13SUBSYS1 §1 —
no mismatch headline).

Relocation (byte finds + run searches, live):

- `msm/modem/wlan_pd` (ASCII bytes): **×1 @0x36d58** — sole run
  `0x36d58-0x36d69 A 'msm/modem/wlan_pd'`. (WIFI13's "×8 @0x36d58" was
  the 8-run Win A count, not 8 occurrences.)
- `WlanPathMapping` (UTF-16LE bytes): **×1 @0x36cd0** — sole run
  `0x36cd0-0x36cee U 'WlanPathMapping'`; ASCII bytes ×0.
- `wlan_pd` CI runs binary-wide ×2 (`0x36d58` fragment +
  `0x36e08 'WLAN_PD_CRASH'`); `wlanmdsp` ×0 runs/bytes.

## 2. Deep window `[0x36cd0-256, 0x36d58+1024]` = `[0x36bd0, 0x37158]` — 32 runs

Window rule (WIFI13/WIFI12 method): extracted runs (A+U combined,
sorted) whose **start** offset lies in the inclusive range. No
adjustment needed — prior hits `0x36cd0`/`0x36d58` reproduced exactly
(§1). 32 runs (≤50), file order. Classes (primary label, disjoint,
sum 32; cross-tags in notes): `path` = contains `/` or `\`;
`PD` = PD/crash/dump name (`*_PD_CRASH`, `pd_dump*`, `QCPD`);
`wlan-reg` = wlan registry name; `format` = contains `%` format;
`other` = remainder.

```
0x36c10-0x36c4c U          path     'C:\Windows\System32\qcdsp2.MBN'
0x36c50-0x36c64 U          other    'Parameters'
0x36c68-0x36ca0 U          other    'WaitForVolStartupAppComplete'
0x36ca8-0x36cbc U          other    'FirmwareID'
0x36cc0-0x36cca U          other    'Local'
0x36cd0-0x36cee U          wlan-reg 'WlanPathMapping'
0x36cf0-0x36cfc U          other    'Remote'
0x36d00-0x36d04 A          other    'NULL'
0x36d08-0x36d10 U          other    'VLMT'
0x36d18-0x36d32 U          other    'QMIDeviceName'
0x36d40-0x36d56 U          other    'NumChildren'
0x36d58-0x36d69 A          path     'msm/modem/wlan_pd'
0x36d70-0x36dbe A          other    '[HLOS] Failure in SendPDRestartRequestMsg with qmi error: QMI_ERR_DISABLED_V01'
0x36dc0-0x36e00 A          format   '[HLOS] Failure in SendPDRestartRequestMsg with qmi error: (0x%X)'
0x36e08-0x36e15 A          PD       'WLAN_PD_CRASH'
0x36e18-0x36e4c U          PD       'pd_dump_wlan_process.*.elf'
0x36e50-0x36eb0 U          path     '\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps\'
0x36eb8-0x36eec U          PD       'pd_dump_wlan_process.count'
0x36ef0-0x36efe A          PD       'Audio_PD_CRASH'
0x36f00-0x36f24 U          PD       'pd_dump*audio*.elf'
0x36f28-0x36f88 U          path     '\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps\'
0x36f90-0x36fc6 U          PD       'pd_dump_audio_process.count'
0x36fc8-0x36fd8 A          PD       'Charger_PD_CRASH'
0x36fe0-0x37008 U          PD       'pd_dump*charger*.elf'
0x37010-0x3704a U          PD       'pd_dump_charger_process.count'
0x37050-0x3705f A          PD       'Sensor_PD_CRASH'
0x3705e-0x37086 U          PD       'Hpd_dump*sensor*.elf'
0x37088-0x370c0 U          PD       'pd_dump_sensor_process.count'
0x370c8-0x370d0 U          PD       'QCPD'
0x370d8-0x370e0 U          other    '8998'
0x370e8-0x3713c U          PD       'pd_dump_M8998AAAAAAAAQ1234_AUDIO.pbn.count'
0x37140-0x37158 U          path     '\DosDevices\'
```

Class counts: path ×5, PD ×14, wlan-reg ×1, format ×1, other ×11
(=32). Cross-tags not double-counted: `msm/modem/wlan_pd` is also a
wlan token, `WLAN_PD_CRASH` @0x36e08 is also wlan, `Remote`/`Local`
are the pair flanking `WlanPathMapping`.

Window edges exact: preceding run `0x36bc8-0x36c08 U
'C:\Windows\System32\qcdsp1v2.MBN'` starts 8 B before window start
`0x36bd0` (extends 0x38 into range, excluded by start rule — edge
neighbour, quoted here); next run `0x37160 'SCSS: New Smp2pRead
returned Ack = '%s', …'` starts 8 B past window end `0x37158`.

Reading: registry-name cluster first (`Parameters`…`WlanPathMapping`/
`Remote`, plus `QMIDeviceName`/`NumChildren` U names), then the lone
forward-slash fragment, then QMI PD-restart error text, then a long
PD crash/dump cluster (WLAN/Audio/Charger/Sensor + ramdumps paths).
The dump half is crash-path machinery, not image-load path assembly.

## 3. Path assembly evidence

Slash fragments in window (exact, each `a/b` run quoted, §2): ×5

```
0x36c10 U 'C:\Windows\System32\qcdsp2.MBN'
0x36d58 A 'msm/modem/wlan_pd'
0x36e50 U '\DriverData\QUALCOMM\TFTP\rfs\msm\mpss\ramdumps\'
0x36f28 U '\DriverData\QUALCOMM\TFTP\rfs\msm\adsp\ramdumps\'
0x37140 U '\DosDevices\'
```

Format neighbours: `%s` ×0 runs, `%d` ×0 runs in-window (run-text
basis); sole format run is `0x36dc0 '[HLOS] Failure in
SendPDRestartRequestMsg with qmi error: (0x%X)'` (`%X` ×1, error
status, not a path splice). Nearest `%s` run is the post-window edge
@0x37160 (`SCSS: New Smp2pRead … '%s' …`), 0x8 past window end and
not path-shaped. So no `%s`/`%d` neighbour stitches a PD/image name
onto `msm/modem/wlan_pd` — contrast WIFI12's qcpil share line where
the image enters as trailing `%s` param; here that param shape has
no in-window counterpart tying it to the fragment.

Extension tokens in window (run-text CI occurrences, start-rule
runs): `.mbn` ×1 (`qcdsp2.MBN` @0x36c10 only; the edge-overlap
`qcdsp1v2.MBN` @0x36bc8 is excluded by start rule), `.elf` ×4
(`pd_dump_wlan_process.*.elf`, `pd_dump*audio*.elf`,
`pd_dump*charger*.elf`, `Hpd_dump*sensor*.elf`), `.img` ×0, `.so` ×0.
None attaches to `wlan_pd` — the .mbn run is a DSP image under
`C:\Windows\System32\`, the .elf runs are dump patterns.

**Assembled full path constructible from sys window? No.** Basis
quoted: the only wlan path text is the bare fragment
`'msm/modem/wlan_pd'` @0x36d58 — no leading root, no trailing
filename, no extension, no `%s`/`%d` stitch. Joining it to the
ramdumps (`\rfs\msm\mpss\ramdumps\`), `\DosDevices\`, or DSP `.MBN`
fragments would invent concatenation across different subsystems
(dump paths / device namespace / DSP image). The full WLAN image
path is supplied outside sys, as the INF value the sys registry
names point at (WIFI13 §3, live line):

```
HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn
```

i.e. sys holds the *names* (`Local` @0x36cc0, `WlanPathMapping`
@0x36cd0, `Remote` @0x36cf0) and one PD-name fragment
(`msm/modem/wlan_pd`), while the INF holds the value. Strings-only
cannot prove the runtime join or that qcsubsys supplies qcpil's
share-line image `%s` (WIFI12) — no adjacency evidence in-window.

## 4. Harness

`scripts/test-wifi14wlanpd1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live sys size+sha pin (MATCH, 784600 B /
`ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb`);
byte relocation (`msm/modem/wlan_pd` ×1 @0x36d58,
`WlanPathMapping` U ×1 @0x36cd0, ASCII ×0, `wlanmdsp` ×0);
deep-window exact 32-run equality `[0x36bd0,0x37158]` with
start/end/kind/text, class counts (path 5 / PD 14 / wlan-reg 1 /
format 1 / other 11), edge neighbours @0x36bc8/@0x37160; §3 asserts
(5 slash runs exact, `%s`/`%d` ×0 in-window, sole `%X` @0x36dc0,
extension counts .mbn 1 / .elf 4 / .img 0 / .so 0, INF :466 line
present live); this audit's tokens (verdict
**WIFI14WLANPD-PATHFRAGMENTS-NAMED**, sha, `msm/modem/wlan_pd`).
`--seed` copies this audit into `tmp/phase-wifi14wlanpd1/`, flips
`msm/modem/wlan_pd` → `msm/modem/wlan_zz` in the copy → token check
must FAIL rc1 (expected). Scratch removed on exit in all modes;
normal mode asserts scratch absent. Logs:
`logs/phase-wifi14wlanpd1-census.log` (pre-parse sha + window,
read-only), `logs/phase-wifi14wlanpd1-harness.log` (PASS rc0),
`logs/phase-wifi14wlanpd1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi14wlanpd1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
