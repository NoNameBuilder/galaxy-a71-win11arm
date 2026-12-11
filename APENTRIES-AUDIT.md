# APENTRIES-AUDIT — AP tar entry census (lane APENTRIES)

## Verdict

Complete census: `ENTRIES_REACHED=12/12`, `COUNT=12`. Elapsed
`75.707` seconds, one bounded streaming pass, rc0. APVERIFY entries
1–6: MATCH (names and sizes). No mismatch; no STOP triggered.

- `ENTRIES_REACHED=12/12`
- `COUNT=12`
- `ELAPSED_SECONDS=75.707`

## Method and caps

- Python stdlib only, `nice -n 10`, `timeout 300` hard; finished
  in 75.707s, no timeout.
- AP zip: `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
- Zip tar member streamed: `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5`
- `zipfile.open` -> `tarfile.open(fileobj=..., mode="r|")`; all
  entries iterated, member data discarded in-stream. No extraction
  to disk. No emulation/QEMU, no builds, no git ops.
- Probe log: `logs/phase-apentries-probe.log`
- Scratch only `tmp/phase-apentries/` (cleaned at end, verified absent).

## APVERIFY listed entries (recorded exactly)

`APVERIFY-AUDIT.md` §3 table lists entries 1–12, names and sizes:
1 `boot.img.lz4` 17972985; 2 `recovery.img.lz4` 31707720;
3 `dtbo.img.lz4` 870998; 4 `userdata.img.lz4` 1568179110;
5 `persist.img.lz4` 1651; 6 `misc.bin.lz4` 2530;
7 `vbmeta.img.lz4` 3339; 8 `vbmeta_samsung.img.lz4` 2588;
9 `metadata.img.lz4` 1287; 10 `super.img.lz4` 4963065115;
11 `meta-data` 0; 12 `meta-data/fota.zip` 785908564.
Entry 1 is also detailed in APVERIFY verdict (`BOOT_IMG_LZ4=boot.img.lz4:17972985`).

## Census — all 12 entries streamed

| # | Tar entry name | Size bytes | Typeflag |
|---:|---|---:|---|
| 1 | `boot.img.lz4` | 17972985 | 0 |
| 2 | `recovery.img.lz4` | 31707720 | 0 |
| 3 | `dtbo.img.lz4` | 870998 | 0 |
| 4 | `userdata.img.lz4` | 1568179110 | 0 |
| 5 | `persist.img.lz4` | 1651 | 0 |
| 6 | `misc.bin.lz4` | 2530 | 0 |
| 7 | `vbmeta.img.lz4` | 3339 | 0 |
| 8 | `vbmeta_samsung.img.lz4` | 2588 | 0 |
| 9 | `metadata.img.lz4` | 1287 | 0 |
| 10 | `super.img.lz4` | 4963065115 | 0 |
| 11 | `meta-data` | 0 | 5 |
| 12 | `meta-data/fota.zip` | 785908564 | 0 |

Entry tokens (name:size):

```text
boot.img.lz4:17972985
recovery.img.lz4:31707720
dtbo.img.lz4:870998
userdata.img.lz4:1568179110
persist.img.lz4:1651
misc.bin.lz4:2530
vbmeta.img.lz4:3339
vbmeta_samsung.img.lz4:2588
metadata.img.lz4:1287
super.img.lz4:4963065115
meta-data:0
meta-data/fota.zip:785908564
```

## APVERIFY match, entries 1–6

Entry 1 `boot.img.lz4:17972985` MATCH. Entry 2
`recovery.img.lz4:31707720` MATCH. Entry 3 `dtbo.img.lz4:870998`
MATCH. Entry 4 `userdata.img.lz4:1568179110` MATCH. Entry 5
`persist.img.lz4:1651` MATCH. Entry 6 `misc.bin.lz4:2530` MATCH.

Verdict: entries 1–6 APVERIFY-match = YES. Mismatch: NONE.
STOP-section: not triggered. (Entries 7–12 also match the
APVERIFY §3 table listed above.)

## Exact-name presence (names only, no interpretation)

- `boot.img.lz4`: PRESENT, entry 1. Plain `boot.img`: ABSENT (no exact name streamed).
- `recovery.img.lz4`: PRESENT, entry 2.
- `vbmeta.img.lz4`: PRESENT, entry 7. `vbmeta_samsung.img.lz4`: PRESENT, entry 8.
- `super.img.lz4`: PRESENT, entry 10. No streamed entry named `system.img.lz4`.
- Modem-ish: no streamed entry name contains `modem`.
- Other exact names streamed: `dtbo.img.lz4`, `userdata.img.lz4`,
  `persist.img.lz4`, `misc.bin.lz4`, `metadata.img.lz4`,
  `meta-data`, `meta-data/fota.zip`.

## Stock-inventory implication lines (names only)

- AP tar census names present: `boot.img.lz4`, `recovery.img.lz4`, `vbmeta.img.lz4`, `vbmeta_samsung.img.lz4`, `super.img.lz4`.
- No `modem`-named entry in the AP tar census above (names only).
- No `system.img.lz4`-named entry in the AP tar census above (names only).

## Harness, tradeoff, seed, cleanup

- `scripts/test-apentries.py` is FAST and does NOT re-stream the tar
  (no zip/tar re-read); it asserts this audit's recorded census
  tokens (each entry name, each `name:size` token, count token).
- Tradeoff, explicit: harness asserts recorded census, not live re-stream.
  PASS proves audit tokens intact, not that the live AP
  tar is unchanged since this census.
- Seed: tmp audit copy with entry-size token flipped
  (`boot.img.lz4:17972985` -> `boot.img.lz4:17972986`), harness run
  against it must FAIL rc1 (see `logs/phase-apentries-seed.log`).
- Logs: `logs/phase-apentries-probe.log`,
  `logs/phase-apentries-harness.log`, `logs/phase-apentries-seed.log`,
  `logs/phase-apentries-postclean.log`.
- Scratch `tmp/phase-apentries/` cleaned at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).
