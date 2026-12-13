# WIFI258 spec — WiFi staging / catalog re-sign refresh (phase-wifi-258)

Verdict token: `WIFI258-STAGE258-DEM12-FUZZ12-0VIOL`
Harness: `scripts/test-wifi258.py` (stdlib only).
Prior spec superseded: `scripts/test-wifilane203.py` (.cat re-sign input SPEC
after lane196 qcwlan SECA7150 fix and lane198 qcsubsys SECA7150 NM fix).
This refresh re-censuses current vendor INFs on disk; no INF edit made
(no concrete typo proven — see §2). No signing, no compiling, no device.

## 1. Files pinned (live sha256)

| File | Size B | sha256 |
|---|---:|---|
| `vendor/drivers/Drivers/WLAN/qcwlan7150.inf` | 28484 | `3cda3eaaa63376734e3b6edb907c5705f4b2537748b8ddcf2ea4ade5955bfbdc` |
| `vendor/drivers/Drivers/WLAN/qcwlan7150.cat` | 14287 | `85458889db2c1013bc9246995f081a5166960462ed0b99b8d73bc367156cdfa1` |
| `vendor/drivers/Drivers/WLAN/qcwlan7150.sys` | 2604808 | `d0633f09a647274126d325a5b3d71d1ec248baa9f20fcf23c78f248a43cc3c16` |
| `vendor/drivers/Drivers/WLAN/WLANMDSP.MBN` | 3983056 | `74a3040c1399b99abeed4b60e87af72682c3395f29fb1c2155e930d655bfcd8e` |
| `vendor/drivers/Drivers/WLAN/Data.msc` | 648168 | `cb869f99c7fac713d4b271c4ca656f32338347e18c2668714523bf8a97578e5b` |
| `vendor/drivers/Drivers/WLAN/bdwlan.bin` | 26328 | `902d380c3a59f5af480d5e4f748a5b577dadcb99b602d27a54ddc88724fe8fd9` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf` | 41698 | `b3e74b96f0c8f683315df87a03715386d4a56ffe86033315eb10a499cfffe68a` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.cat` | 10743 | `26289039b4e54a21b199094777cf2ca79f9e0fdc482778afc7dd0633cb4d974a` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.sys` | 784600 | `ec282849a4fced122f8ec006db1871e88d2ce9b9ac763602a65be2efcd358ceb` |
| `vendor/drivers/Drivers/Subsystems/CombinedSubsystem/qcsubsysti7150.sys` | 783752 | `6ba87dd59ee8dc8738870b150633c9dbb41b8822c055d944a463a6d14d302047` |

## 2. INF census (UTF-16LE, BOM FFFE, 1-based lines)

`qcwlan7150.inf` (lane196 fix present):
- :16 `DriverVer   = 06/22/2025, 1.0.2160.0000`
- :18 `CatalogFile = qcwlan7150.cat`
- :35 `%WLAN.DeviceDesc% = QcWlan.NMODEM.ndi.NTARM64, QCMS\VEN_QCOM&DEV_142B&SUBSYS_SECA7150`
- Token lines: IDP07150 [:31], SEC07150 [:32], QRD07150 [:33],
  IDPA7150 [:34], SECA7150 [:35], QRDA7150 [:36]. SECA7150 x1 line.

`qcsubsys7150.inf` (lane198 fix present, NM x2):
- :18 `DriverVer   = 11/19/2024, 1.0.1030.0000`
- :19 `CatalogFile = qcsubsys7150.cat`
- :59 `%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A, ACPI\VEN_QCOM&DEV_141E&SUBSYS_SECA7150`
- :79 `%AMSS_NM.DeviceDesc% = SUBSYS_Device_AMSS_APQ_A,    ACPI\VEN_QCOM&DEV_141E&SUBSYS_SECA7150`
- Token lines: IDP07150 [:55,:75], SEC07150 [:56,:76], QRD07150 [:57,:77],
  IDPA7150 [:58,:78], SECA7150 [:59,:79], QRDA7150 [:60,:80]. SECA7150 x2 lines.
- TI staged refs: `qcsubsysti7150.sys` at :30, :187, :442 — TI .sys is a
  staged cover file (lane203 left this undecided; now in cover set §4).

Pairing verdict: IDP/SEC/QRD x {07150,A7150} symmetric in both INFs
(qcwlan x1 each, qcsubsys x2 each). No concrete typo remains; no INF edit.
Unknown (lane196, unchanged): whether SEC hardware emits `SECA7150` is
NOT-EVIDENCED host-side; dead entry harmless if never emitted.

## 3. Catalog staleness (per-INF, exact mismatch list)

Method: raw sha256/sha1 digest byte-search in `.cat` bytes (lane203 method)
+ UTF-16LE member-name strings in `.cat` (`[ -~]{4,}` runs with a driver /
firmware extension, deduped). Raw-encoding beyond this is NOT-EVIDENCED
(no PKCS#7 parse claimed).

`qcwlan7150.cat` members (x5): `bdwlan.bin`, `data.msc`, `qcwlan8150.inf`,
`qcwlan8150.sys`, `wlanmdsp.mbn`.
Cover-7150 raw-digest hits: `bdwlan.bin` sha256 x2 + sha1 x1 (the sole
raw-covered file); `qcwlan7150.inf` x0/x0, `qcwlan7150.sys` x0/x0,
`WLANMDSP.MBN` x0/x0, `Data.msc` x0/x0. Mismatch count: 4 of 5 cover files
digest-absent; 2 of 5 member names wrong generation (`8150` inf/sys vs
`7150`); firmware names match x3. `qcwlan8150.*` files absent vendor-wide.

`qcsubsys7150.cat` members (x3): `qcsubsys7180.inf`, `qcsubsys7180.sys`,
`qcsubsysti7180.sys`.
Cover-7150 raw-digest hits: `qcsubsys7150.inf` x0/x0, `qcsubsys7150.sys`
x0/x0, `qcsubsysti7150.sys` x0/x0. Mismatch count: 3 of 3 cover files
digest-absent; 3 of 3 member names wrong generation (`7180` vs `7150`).
`qcsubsys7180.*` / `qcsubsysti7180.sys` files absent vendor-wide.

Stale claim: both catalogs are stale-input catalogs for the current 7150
INFs (edited INF digest absent raw in its .cat, and member stems are the
8150 / 7180 generation). Re-signing the existing catalog bytes cannot fix
this; catalogs must be regenerated over the §4 sets.

## 4. Re-sign staging spec (inputs a regeneration MUST embed)

Regenerate on a Windows host (Inf2Cat + signtool; not executed here):
`qcwlan7150.cat` over x5, `qcsubsys7150.cat` over x3, names exactly as the
`CatalogFile` refs in §2, member stems `7150`:

- qcwlan x5: `qcwlan7150.inf` (28484, `3cda3eaa…`), `qcwlan7150.sys`
  (2604808, `d0633f09…`), `WLANMDSP.MBN` (3983056, `74a3040c…`),
  `Data.msc` (648168, `cb869f99…`), `bdwlan.bin` (26328, `902d380c…`).
- qcsubsys x3: `qcsubsys7150.inf` (41698, `b3e74b96…`), `qcsubsys7150.sys`
  (784600, `ec282849…`), `qcsubsysti7150.sys` (783752, `6ba87dd5…`).

Full sha256 values in §1. Any INF byte change after regeneration
re-stales the catalog by construction.

## 5. Demanded-12 firmware absence (vendor tree, re-confirmed)

Demanded by `qcwlan7150.sys` (lane189 DEM12, re-pinned in harness):
`bdwlctl.bin`, `codeswap.bin`, `otp.bin`, `otp_AR9888v1.bin`,
`otp_AR9888v2.bin`, `otp_AR6320.bin`, `utf_4100016c.bin`, `utf.bin`,
`qca61x4.bin`, `fakeBoardData_AR6320.bin`, `qwlan30.bin`, `bdwlan30.bin`.
Case-insensitive filename census over all of `vendor/` (803 files):
absent 12 of 12, present 0 of 12. Count accurate: still 12 absence.
(`bdwlan.bin` present in WLAN dir is a different name, not demanded-12.)

## 6. Harness

`scripts/test-wifi258.py`: baseline PASS rc0 re-proves §1–§5 plus this
file's tokens; internal fuzz (12 cases, scratch INF copies in
`tmp/phase-wifi-258/`, <=2s/case) mutations must be rejected;
`--seed N` mutates a scratch INF copy and must FAIL rc1.
