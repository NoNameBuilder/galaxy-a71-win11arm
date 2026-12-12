# WIFI18STAGE1 audit — consolidated wifi firmware staging map, spec only (phase-wifi18stage1)

Lane WIFI18STAGE1. Spec only, no file moves. Python stdlib read/sha only,
`nice -n 10`, ≤45s. No builds, no device, no network, no QEMU. Staged
files read-only (live sha spot-checked). Scratch only
`tmp/phase-wifi18stage1/` (seed copy, removed, verified absent).
Evidence read first: `WIFI17HASHBLOCK1-AUDIT.md` (qcsubsys INF
`[WLAN_Hashmapping]` 465-473, `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` :466,
`Local` ×0), `WIFI14WLANPD1-AUDIT.md` (sys fragment `msm/modem/wlan_pd`
@0x36d58 ×1, no assembled full path in sys), `WIFI6INF1-AUDIT.md`
(DIRID13 table, `%13%` = `Windows\System32\drivers`),
`WIFI5CTX1-AUDIT.md` (bdwlan30 literal `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
@`0x1f7908`), `WIFI2-AUDIT.md` + `WIFI3-AUDIT.md` (staged paths/shas +
NOT-ON-DISK scopes), `WIFI4SYS1-AUDIT.md` (bdwlan30 hardcode-no-fallback).
Harness: `scripts/test-wifi18stage1.py`. Logs:
`logs/phase-wifi18stage1-*.log`.

Counting basis: live staged tree `vendor/drivers/Drivers/WLAN/` at audit
time; INF lines UTF-16LE decoded, 1-based. `data.msc` row included
because WIFI6INF1 §2/§3 lists it; actual on-disk name `Data.msc` governs.

## Verdict (answer first)

**WIFI18STAGE-MAP-NAMED** — table complete (5 rows). Live sha MATCH on
all 3 present files. Dests: DIRID13/`%13%` directory for every INF-installed
file; sys literal `\SystemRoot\System32\DRIVERS\bdwlan30.bin` for the
missing variant; Remote `\rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn`
for WLANMDSP only. Gaps per row in table, cited audits only.

## 1. Consolidated staging map (live spot-verified)

| # | Firmware file | Staged source (live path, size B, sha256) | Windows dest (INF DIRID13/%13% resolution, verbatim) | Sys literal dest (verbatim) | Remote / PD path (verbatim) | Status | Gaps (cited audits only) |
|---|---|---|---|---|---|---|---|
| 1 | `WLANMDSP.MBN` | `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN`, 3983056, `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` MATCH (WIFI2 §1 / WIFI3 row 1 / WIFI6 §3) | DIRID `13` via `WlanFWFiles      = 13` (qcwlan7150.inf :138); CopyFiles entry `wlanmdsp.mbn` :145 via `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles` :47/:72; registered local copy `HKR,, Local,, %13%\WLANMDSP.MBN` :97, i.e. `%13%\WLANMDSP.MBN` with `%13%` = `Windows\System32\drivers` (WIFI6 §3, WIFI5CTX1 §3) | — (`wlanmdsp` token ×0 in `qcwlan7150.sys`, WIFI5CTX1 §3 / WIFI6 §3) | Remote `HKR, WlanPathMapping, Remote, %REG_SZ%, \rfs\msm\mpss\readonly\firmware\image\wlanmdsp.mbn` (qcsubsys7150.inf :466, WIFI17HASHBLOCK1 §1-2, `Local` ×0 in that INF); PD fragment `msm/modem/wlan_pd` @0x36d58 ×1 in `qcsubsys7150.sys` (WIFI14WLANPD1 §1-3, no filename/extension attached) | PRESENT, MATCH | DIVERGE (remote RFS path vs local dir, by design, WIFI6 §3); UNPROVEN-PIL (no assembled full path in sys window, runtime Local/Remote join unproven strings-only, WIFI14 §3); UNPROVEN-VARIANT beyond pack pairing (WIFI3 §3) |
| 2 | `bdwlan.bin` (generic staged) | `vendor/drivers/Drivers/WLAN/bdwlan.bin`, 26328, `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` MATCH (WIFI2 §1 / WIFI3 row 4 / WIFI6 §3) | DIRID `13` via `bdwlanFiles      = 13` (qcwlan7150.inf :137); CopyFiles entry `bdwlan.bin` :151 via `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles` :47/:72; `%13%` = `Windows\System32\drivers` (WIFI6 §3) | — (`bdwlan.bin` ×0 in sys; sys requests `bdwlan30.bin`, row 3, WIFI6 §3) | — (no Remote/RFS token, no PD fragment for this file in cited audits) | PRESENT, MATCH | DIVERGE (directory MATCH, filename DIVERGE vs sys `bdwlan30.bin`, WIFI6 §3); UNPROVEN-PIL (`%sbdwlan.b%s` pattern fallback to generic `bdwlan.bin` on A71 unproven, WIFI4SYS1 §3/§5, WIFI5CTX1 §3 note); UNPROVEN-VARIANT (WIFI3 §3) |
| 3 | `bdwlan30.bin` | NOT-ON-DISK — `vendor/drivers/Drivers/WLAN/bdwlan30.bin` absent live; WIFI3 §1 scope: `Total scoped files: 264393` (`/home/signalss/galaxy-a71-win11arm` 31335, `/home/signalss/a71-mainline` 176666, `/home/signalss/a71/uefi` 18800, `/home/signalss/a71/hakios` 1799, `/home/signalss/a71/hakios-devices` 1723, `/home/signalss/a71/artifacts` 5, `/home/signalss/a71/UniXNU` 13835, `/home/signalss/a71/UniXNU-sweet` 59, `/home/signalss/a71/xnu-12377-hakios` 11455, `/home/signalss/a71/xnu-12377-hakios-deps` 8716; not in scope `/home/signalss/a71/tmp`), `bdwlan30.bin`: 0 hits | ABSENT — `bdwlan30` ×0 in all 4 INFs, no CopyFiles/SourceDisks entry, no DIRID13 dest (WIFI6 §2-3) | `\SystemRoot\System32\DRIVERS\bdwlan30.bin` ×1 @`0x1f7908` in `qcwlan7150.sys` (2604808 B, sha256 `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`, WIFI5CTX1 §1/§3) | — | NOT-ON-DISK, MISSING | MISSING (INF + disk, WIFI6 §3); HARDCODED-ONLY no-fallback ±40 chars for exact-name path (WIFI4SYS1 §3/§5); UNPROVEN-PIL (pattern path exists but A71 resolution to generic `bdwlan.bin` unproven strings-only, WIFI4SYS1 §5) |
| 4 | `regdb.bin` | NOT-ON-DISK — `vendor/drivers/Drivers/WLAN/regdb.bin` absent live; same WIFI3 §1 scope `Total scoped files: 264393` as row 3, `regdb.bin`: 0 hits | ABSENT — `regdb` ×0 in all 4 INFs, no CopyFiles entry (WIFI6 §2-3) | — (`regdb` ×0 in sys, WIFI5CTX1/WIFI6 §3; ×0 in 6/6 binaries, WIFI4SYS1 §2/§5) | — | NOT-ON-DISK, MISSING | MISSING (INF, disk, sys, WIFI6 §3); NO-TOKEN — not hardfail evidence from Windows binaries, Windows demand unproven (WIFI4SYS1 §5, WIFI2 §4) |
| 5 | `data.msc` (INF name) / `Data.msc` (actual on-disk name) | `vendor/drivers/Drivers/WLAN/Data.msc`, 648168, `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b` MATCH (WIFI6 §3); live `data.msc` (lowercase) path absent, actuals govern | DIRID `13` via `bdwlanFiles      = 13` (qcwlan7150.inf :137); CopyFiles entry `data.msc` :150 via `CopyFiles          = QcWlan.CopyFiles, bdwlanFiles,   WlanFWFiles` :47/:72; `%13%` = `Windows\System32\drivers` (WIFI6 §3) | — (no DRIVERS path literal quoted for this file; `data.msc` token ×2 ASCII / ×1 UTF-16LE in sys, count only, WIFI6 §3) | — | PRESENT (as `Data.msc`), MATCH | Case differs INF/disk (`data.msc` vs `Data.msc`, WIFI6 §3); otherwise MATCH (dir + token present). No DIVERGE/MISSING/UNPROVEN-PIL cited for this row beyond case note |

Row count: 5. Present+MATCH: 3 (rows 1, 2, 5). NOT-ON-DISK: 2 (rows 3, 4).

Anchor shas live (read spot-checks, MATCH cited audits):
`vendor/drivers/Drivers/WLAN/qcwlan7150.inf` 28484 B
`2749edfca75f481fd2851aaf9249c0cf703fb02efe4d1fc2e16b0040fdc591fe`;
`vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf`
41340 B `e1f7c4035c8b4cf99abf53dee4f94765f2d99b93be6053b4ef232863827c26ab`;
`vendor/drivers/Drivers/WLAN/qcwlan7150.sys` 2604808 B
`d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16`;
`vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys`
784600 B `ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb`.

## 2. Staging spec (consequence, no moves this lane)

Rows 1/2/5 already staged at the INF DIRID13 source paths above; a
future staging lane must keep those exact names/shas. Row 3 needs a
real `bdwlan30.bin` placed at `\SystemRoot\System32\DRIVERS\bdwlan30.bin`
(or on-device proof the `%sbdwlan.b%s` pattern resolves to the staged
generic — UNPROVEN-PIL above); INF CopyFiles alone never creates that
name (WIFI6 verdict). Row 4 has no source to stage from and no Windows
token demanding it; do not invent contents (WIFI2 §4 / WIFI3 §2).

## 3. Harness

`scripts/test-wifi18stage1.py` (stdlib only, `nice -n 10`, ≤30s/run):
live sha/size pins for rows 1/2/5 + 4 anchor files; live absence of
`bdwlan30.bin`/`regdb.bin`/lowercase `data.msc` in staged WLAN dir;
live INF verbatim lines (`WlanFWFiles      = 13`, `bdwlanFiles      = 13`,
`HKR,, Local,, %13%\WLANMDSP.MBN`, qcsubsys :466 Remote, `Local` ×0
tokens in qcsubsys INF); live sys byte checks (`\SystemRoot\System32\DRIVERS\bdwlan30.bin`
×1 @0x1f7908 in qcwlan7150.sys, `msm/modem/wlan_pd` ×1 @0x36d58 in
qcsubsys7150.sys); this audit's tokens (verdict
`WIFI18STAGE-MAP-NAMED`, all row shas, NOT-ON-DISK + 264393 scope,
dest literals). `--seed` copies this audit into
`tmp/phase-wifi18stage1/`, flips `bdwlan30.bin` → `bdwlan30.zzz` in the
copy → token check must FAIL rc1 (expected). Scratch removed on exit
in all modes; normal mode asserts scratch absent. Logs:
`logs/phase-wifi18stage1-census.log` (pre-parse sha, read-only),
`logs/phase-wifi18stage1-harness.log` (PASS rc0),
`logs/phase-wifi18stage1-seed.log` (FAIL rc1, expected),
`logs/phase-wifi18stage1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
