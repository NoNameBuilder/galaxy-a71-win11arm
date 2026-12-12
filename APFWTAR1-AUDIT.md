# APFWTAR1 audit — stock AP tar member-name census for wifi firmware (phase-apfwtar1)

Lane APFWTAR1. Member names+sizes only, no extraction, no member
decompression. No builds, no device, no network, no QEMU. Python
stdlib `zipfile`+`tarfile` streaming only (`zipfile.open` ->
`tarfile.open(mode="r|")`, member data skipped in-stream, never
written to disk, `.lz4` members never decompressed), `nice -n 10`,
≤45s wall HARD cap. Read first: `WIFI3-AUDIT.md` (loose-file census,
`bdwlan30.bin`/`regdb.bin` NOT-ON-DISK over 264393 files),
`BDWLANARCH1-AUDIT.md` (zip=6/tar=3 listed 0 hits; lz4=25
UNSEARCHED-CLASS loose class), `STOCKZIP1-AUDIT.md` + `APVERIFY-AUDIT.md`
(exact AP path/sizes/inner member, recorded AP tar 12 entries; AP
full re-stream previously exceeded 60s, entry 10 header at 16.13s).
Scratch only `tmp/phase-apfwtar1/` (census probe, removed, verified
absent). Harness: `scripts/test-apfwtar1.py`. Logs:
`logs/phase-apfwtar1-*.log`.

## Verdict (answer first)

**APFWTAR-ZERO-TOKENS.** All 12/12 AP tar member headers read live
within cap (12th header at 40.87s; final EOF skip of `fota.zip`
member data not consumed — see §2 cap note). Firmware-name grep CI
(`wlanmdsp`/`bdwlan`/`regdb`/`modem`/`wifi`/`wlan`) on the 12 member
names: FIRMWARE_HITS=0 — ZERO. No `bdwlan30.bin`/`regdb.bin`/
`wlanmdsp` member exists at AP-tar name level, so the WIFI3 gaps
gain no source here. `.lz4` members: LZ4_MEMBERS=10 (entries 1–10,
§3); their contents remain content-unsearched (names only).

## 1. AP identity (live, read-only)

| Item | Live actual | Recorded token | Match |
|---|---|---|---|
| AP zip path | `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` | same (APVERIFY §1, STOCKZIP1 §1) | MATCH |
| AP zip size | 5853721210 | 5853721210 (APVERIFY/STOCKZIP1) | MATCH |
| Inner tar member | `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5` | same (APVERIFY §2) | MATCH |
| Inner tar file_size | 7367731322 | 7367731322 | MATCH |
| Inner compress_size / type | 5853720324 / 8 (deflate) | 5853720324 / — | MATCH |

- `AP_ZIP_SIZE=5853721210`
- `INNER_TAR_SIZE=7367731322`
- Hash spot (size-only branch per ≤45s cap; full 5.8GB re-hash not
  done this lane): first-block sha256 over first 1048576 B of the AP
  zip file:
  `397f6d44995db9d364ca82c729c0961e3c29ff81bccbb76ff25f2d3b00ee12b0`.
  Full AP sha256 carried recorded-only from APVERIFY:
  `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`
  (not recomputed here; size+first-block+members match does not
  prove AP bytes unchanged).

## 2. Member census (live stream, headers only)

- `MEMBERS_SCANNED=12`
- Method: `zipfile.open` inner member -> `tarfile.open(mode="r|")`;
  per-member name+size from headers, data skipped in-stream. Probe
  under external `timeout 42s` (`logs/phase-apfwtar1-census.log`):
  headers 1–12 reached, entry 12 header at 40.87s, rc124 killed
  during the final in-stream skip of `meta-data/fota.zip` data to
  tar EOF (EOF not consumed; no 13th header exists per recorded
  census). Harness stops after the 12th header (signal cap 44s),
  same name+size actuals.
- `FIRMWARE_HITS=0` — ZERO (CI substring over full member names:
  `wlanmdsp`, `bdwlan`, `regdb`, `modem`, `wifi`, `wlan`; no member
  name contains any token). Hit table empty.

| # | Member name | Size B |
|---|---|---:|
| 1 | `boot.img.lz4` | 17972985 |
| 2 | `recovery.img.lz4` | 31707720 |
| 3 | `dtbo.img.lz4` | 870998 |
| 4 | `userdata.img.lz4` | 1568179110 |
| 5 | `persist.img.lz4` | 1651 |
| 6 | `misc.bin.lz4` | 2530 |
| 7 | `vbmeta.img.lz4` | 3339 |
| 8 | `vbmeta_samsung.img.lz4` | 2588 |
| 9 | `metadata.img.lz4` | 1287 |
| 10 | `super.img.lz4` | 4963065115 |
| 11 | `meta-data` | 0 |
| 12 | `meta-data/fota.zip` | 785908564 |

Entry tokens (name:size): `boot.img.lz4:17972985`,
`recovery.img.lz4:31707720`, `dtbo.img.lz4:870998`,
`userdata.img.lz4:1568179110`, `persist.img.lz4:1651`,
`misc.bin.lz4:2530`, `vbmeta.img.lz4:3339`,
`vbmeta_samsung.img.lz4:2588`, `metadata.img.lz4:1287`,
`super.img.lz4:4963065115`, `meta-data:0`,
`meta-data/fota.zip:785908564`.

All 12 live name+size pairs MATCH the recorded census
(APVERIFY §3 / STOCKZIP1 §3, incl. recorded entries 11–12, now
live-reached here).

## 3. `.lz4` members (compressed class, contents unsearched)

- `LZ4_MEMBERS=10` — entries 1–10, every scanned member except
  `meta-data` and `meta-data/fota.zip`:
  `boot.img.lz4`, `recovery.img.lz4`, `dtbo.img.lz4`,
  `userdata.img.lz4`, `persist.img.lz4`, `misc.bin.lz4`,
  `vbmeta.img.lz4`, `vbmeta_samsung.img.lz4`, `metadata.img.lz4`,
  `super.img.lz4`.
- These 10 members remain content-unsearched: names+sizes only, no
  `.lz4` decompression this lane (same unsearched class as
  BDWLANARCH1's loose lz4=25; here restricted to AP tar members).
  No claim is made about wifi-firmware bytes inside any `.lz4`
  member or inside `meta-data/fota.zip` (nested zip, not recursed).

## 4. Harness

`scripts/test-apfwtar1.py` (stdlib only, `nice -n 10`, ≤45s/run,
signal cap 44s on the stream): live stat + first-block sha pin,
live re-stream asserting all 12 member name+size actuals,
firmware hits 0, lz4 count 10 (stops after 12th header, EOF skip
not consumed), and this audit's tokens (verdict
`APFWTAR-ZERO-TOKENS`, `AP_ZIP_SIZE=5853721210`,
`INNER_TAR_SIZE=7367731322`, `MEMBERS_SCANNED=12`, `FIRMWARE_HITS=0`,
`LZ4_MEMBERS=10`, first-block sha, recorded AP sha, every
name:size token). `--seed` copies this audit into
`tmp/phase-apfwtar1/`, flips `super.img.lz4:4963065115` ->
`super.img.lz4:4963065116` in the copy, validates the copy ->
token check must FAIL rc1 (expected). Scratch removed on exit in
all modes; normal mode asserts scratch absent. Logs:
`logs/phase-apfwtar1-census.log`,
`logs/phase-apfwtar1-harness.log` (PASS rc0),
`logs/phase-apfwtar1-seed.log` (FAIL rc1, expected),
`logs/phase-apfwtar1-harness-postcleanup.log` (PASS rc0 after
cleanup, scratch absent).
