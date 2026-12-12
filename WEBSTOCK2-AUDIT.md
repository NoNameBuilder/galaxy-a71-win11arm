# WEBSTOCK2-AUDIT — same-package CP+CSC supply for SM-A715F A715FXXSBDXB1 (web research only)

Lane WEBSTOCK2. Report only: no downloads over 10 MB (pages/headers
only via `websearch` + `webfetch`), no device/flash ops, no emulation,
no builds. Scratch only `tmp/phase-webstock2/` (removed at end,
verified absent). Logs `logs/phase-webstock2-*.log`.

Local context read (short): `STOCKZIP1-AUDIT.md` (BL ✓ AP ✓ on disk
for `A715FXXSBDXB1` in `~/Downloads/`, `CP-PRESENT: NO`,
`CSC-PRESENT: NO`, 2/4 slots; on-disk inner tars
`BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
and `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5`),
`STOCKSESS1-AUDIT.md` (STOP until CP/CSC supplied; slot map
BL→BL, AP→AP, CP→CP, CSC/HOME_CSC→CSC), `WEBSTOCK1-AUDIT.md`
(`SLOT-ORDER-PROVEN`, slot-map sources S1–S6).

## Verdict

WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND

At least one credible source (S1+S2, fetched in full) names
same-version (`A715FXXSBDXB1`) CP, CSC and HOME_CSC files for
`SM-A715F`, and its BL/AP names byte-match the on-disk inner tar
names in STOCKZIP1 §1 — i.e. the same firmware package whose BL/AP
zips are already on disk. S3 (snippet-only, fetch 403) corroborates
the `.zip` forms and sizes. No file was downloaded in this lane.

## 1. Sources

Trust classes (as WEBSTOCK1): `primary` = Samsung official;
`strong-exact-secondary` = established firmware database for exact
model/build fetched in full; `snippet-only` = search quote, fetch
failed (403 recorded); `forum claim` = XDA snippet.

### S1 — Samfrew, SM-A715F EUR, A715FXXSBDXB1 / A715FOXMBDXB1 (fetched in full)

- URL: https://samfrew.com/download/Galaxy__A71__/ud3y/EUR/A715FXXSBDXB1/A715FOXMBDXB1
- Date: Built Feb 29, 2024; Upload date Mar 26, 2024 (page-stated).
- Exactness: exact — model `SM-A715F`, region EUR (Greece), PDA
  `A715FXXSBDXB1`, CSC `A715FOXMBDXB1`, Modem `A715FXXSBDXB1`
  (page "Firmware identifiers" block).
- Package contents quoted: "Inside are files named BL, AP, CP, CSC
  and HOME_CSC." / "Load each file into its slot" / "BL, AP and CP
  go into the slots with the same names. For the CSC slot, pick
  one: CSC erases the phone, HOME_CSC keeps your data."
- Package file name: `SM-A715F_4_20240304180150_8mip6zo96n_fac.zip`,
  8.0 GB ZIP (page-stated; not downloaded).
- Trust class: strong-exact-secondary.
- Copies-policy note (source-stated only): Standard download is
  free with "A human check and a 60-second wait"; Fast download
  stated on page. No circumvention instructions are given here.

### S2 — Samfrew files-inside page for the same ZIP (fetched in full)

- URL: https://samfrew.com/files/z4d89aaee95c3/SM-A715F_4_20240304180150_8mip6zo96n_fac.zip
- Date: page lists this ZIP as the binary for 27 `A715FOXMBDXB1`
  firmware updates dated Mar 15–26, 2024 (EUR among them).
- Exactness: exact — header "SM-A715F_4_20240304180150_8mip6zo96n_fac.zip
  · ZIP archive · 8.0 GB · A715FXXSBDXB1".
- Package contents quoted (TAR files list, verbatim names):
  - `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` — 61.7 MB
  - `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5` — 6.9 GB
  - `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` — 43.9 MB
  - `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` — 546.3 MB
  - `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` — 546.3 MB
- Same-package check: the BL and AP names above are byte-identical
  to the on-disk inner tar names recorded in STOCKZIP1 §1/§2
  (same `MQB77793475` build token), so the CP/CSC/HOME_CSC names
  above belong to the same `A715FXXSBDXB1` package as the BL/AP
  already on disk.
- Trust class: strong-exact-secondary.
- Copies-policy note (source-stated only): "Individual TAR
  downloads use separate premium allowance or entitlement." The
  8.0 GB ZIP itself was not downloaded.

### S3 — Samfw, SM-A715F DXB1 child files (search snippet; fetch 403)

- URLs (representative): https://samfw.com/firmware/SM-A715F/AUT/A715FXXSBDXB1
  and https://samfw.com/firmware/SM-A715F/INS/A715FXXSBDXB1
  (`webfetch` returned HTTP 403 for the AUT page; recorded, not
  relied on alone).
- Date: ADD DATE 2024-03-26 (AUT/INS pages); BUILD DATE 20240304180150
  (AUT) / 20240305162700 (INS).
- Exactness: exact — model `SM-A715F`, "This product PDA version is
  A715FXXSBDXB1"; AUT page CSC VERSION `A715FOXMBDXB1`, INS page
  CSC VERSION `A715FODMBDXB1` (CSC file varies by region group;
  CP file identical across regions seen).
- Package contents quoted (AUT child-files table, verbatim):
  - `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` — 39.84 MB
  - `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` — 468.9 MB
  - `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` — 468.83 MB
  (INS variant: `CSC_ODM_A715FODMBDXB1_QB77826757_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  352.79 MB, `HOME_CSC_ODM_...` 352.78 MB; CP name/size unchanged.)
- Sizes stated on page only (`.zip` compressed forms; S2 sizes are
  the uncompressed `.tar` forms — different forms, not a conflict).
  Full-package size stated: 6.51 GB (AUT) / 6.28 GB (INS).
- Trust class: snippet-only (fetch 403), corroborating S1/S2.
- Copies-policy note (source-stated only): "This firmware is
  official from Samsung Cloud Server." with a recommendation of
  Samsung Smart Switch / Kies. No circumvention instructions here.

### S4 — SamMobile, SM-A715F SIO DXB1 (search snippet; fetch 403)

- URL: https://www.sammobile.com/samsung/galaxy-a71/firmware/SM-A715F/SIO/download/A715FXXSBDXB1/1818679
  (`webfetch` HTTP 403, recorded).
- Date: built 29 February 2024; "SamMobile added this file to the
  firmware archive on 14 March 2024" (snippet).
- Exactness: exact model/version — "Samsung Galaxy A71 firmware
  A715FXXSBDXB1 … (model SM-A715F) … combines system build
  A715FXXSBDXB1 (AP/PDA) with CSC build A715FOXMBDXB1 for the SIO
  region code."
- Package contents: no CP_/CSC_/HOME_CSC filenames listed — version
  corroboration only. Size stated: 6.5 GB, MD5
  `3b12a176188a7e605456c7efd7cb378d` (snippet).
- Trust class: snippet-only.

### S5 — OdinRom, SM-A715F AUT DXB1 (fetched in full)

- URL: https://odinrom.com/download/SM-A715F-AUT-A715FXXSBDXB1-A715FOXMBDXB1.html
- Date: 2024-03-01 (page "Date" field).
- Exactness: exact — Model `SM-A715F`, AP Version `A715FXXSBDXB1`,
  CSC Version `A715FOXMBDXB1`, Region AUT, OS 13.
- Package contents: none listed (download control is script-driven;
  no CP_/CSC_ filenames, no size stated on fetched page).
- Trust class: weak secondary (version-token corroboration only).

### S6 — Samsung Mobile official update doc (fetched in full)

- URL: https://doc.samsungmobile.com/SM-A715F/010939200221/eng.html
- Date: Release Date 2024-03-26 for this build (page-stated).
- Exactness: exact build existence — "Build Number:
  A715FXXSBDXB1", Android T(Android 13), security patch 2024-02-01.
- Package contents: none listed (update notes only; no CP/CSC
  filenames, no sizes).
- Trust class: primary for build existence only; not a supply
  source naming CP/CSC files.

### S7 — XDA SM-A715F/DS stock firmware thread (search snippet; fetch 403)

- URL: https://xdaforums.com/t/stock-rom-samsung-galaxy-a71-sm-a715f-ds-firmware-for-odin-flash-file.4046721/
  (`webfetch` HTTP 403, recorded); thread start Feb 7, 2020.
- Exactness: model exact (`SM-A715F/DS`) but version mismatch —
  quoted package is `A715FXXU1ATA7` / modem `A715FXXU1ATA1`:
  `CP_A715FXXU1ATA1_CP14854561_CL17626329_QB28480475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `CSC_OMC_OLM_A715FOLM1ATA7_...`, `HOME_CSC_OMC_OLM_A715FOLM1ATA7_...`.
- Token: `VERSION-MISMATCH` — other-version A715F package with
  CP/CSC listed; excluded from the verdict proof and must not be
  substituted for DXB1 (STOCKSESS1 §4 version-mismatch STOP).
- Trust class: forum claim, snippet-only.

## 2. Verdict reasoning

- S2 alone satisfies SUPPLY-SOURCE-FOUND: fetched in full, exact
  `SM-A715F` + `A715FXXSBDXB1`, names same-version
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_...`,
  `CSC_OXM_A715FOXMBDXB1_MQB77793475_...` and
  `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_...` files, with BL/AP
  names matching the on-disk STOCKZIP1 package byte-for-byte.
- S1 corroborates (same ZIP, generic BL/AP/CP/CSC/HOME_CSC contents
  quote, CSC `A715FOXMBDXB1`); S3 corroborates the `.zip` child
  forms actually carried as separate files (CP 39.84 MB in every
  region seen; CSC/HOME_CSC names vary by region group — OXM for
  AUT/EUR-class regions, ODM for INS, etc.).
- Region caveat: the OXM CSC/HOME_CSC pair in S2/S3 serves the 27
  `A715FOXMBDXB1` regions listed on S2 (incl. AUT, EUR). A device
  whose region group differs needs that group's CSC/HOME_CSC file
  from the same DXB1 build (S3 INS row is the pattern); the CP file
  name is region-independent in all rows seen.
- S4/S5 corroborate the exact build tokens only; S6 proves the
  build officially exists; S7 is VERSION-MISMATCH evidence only.
- Nothing was downloaded; sizes above are page-stated only.

## 3. Remaining user action (words only, per verdict branch)

- SUPPLY-SOURCE-FOUND branch (actual verdict): obtain, under each
  source's own stated terms, the DXB1 CP file
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  plus the CSC or HOME_CSC file for the device's own region group
  (OXM pair quoted in S2/S3 if the device is in that group), verify
  the filenames match the quoted names exactly, and place them in
  `~/Downloads/`; then STOP until a re-census lane confirms
  `CP-PRESENT: YES` / `CSC-PRESENT: YES` — STOCKSESS1 §0 remains
  unsatisfied until then, and the CSC-vs-HOME_CSC choice (wipe vs
  keep data) remains the user's to make.
- PARTIAL branch (not this lane's outcome): had only other-version
  A715F packages been found, the user action would be the same —
  supply exact-build `A715FXXSBDXB1` CP+CSC files; other-version
  files (VERSION-MISMATCH, e.g. S7) must not be substituted.
- NO-EVIDENCE branch (not this lane's outcome): had no source
  named same-version CP+CSC files, the user action would be to
  supply CP+CSC files from a package the user obtains by their own
  means, with exact `A715FXXSBDXB1` filenames, before any restore
  session starts.

## 4. Queries, harness, cleanup

Websearch queries run verbatim: "A715FXXSBDXB1 firmware CP CSC
download"; "SM-A715F stock firmware CP CSC files Odin"; "Samsung
firmware sites listing A715FXXSBDXB1 package contents BL AP CP CSC";
"XDA A715F firmware thread". Webfetch attempts: Samfrew S1 (OK),
Samfrew files S2 (OK), OdinRom S5 (OK), SamsungMobile S6 (OK),
Samfw AUT (403), SamMobile S4 (403), XDA S7 (403). Full record:
`logs/phase-webstock2-search.log`.

- Harness: `scripts/test-webstock2.py` (stdlib only, local reads).
  Asserts tokens: verdict-as-found token (exactly once, at top),
  `A715FXXSBDXB1`, `SM-A715F`, S1/S2/S3 URLs, exact
  CP/CSC/HOME_CSC filenames (`.tar.md5` forms from S2 and `.zip`
  form from S3), `A715FOXMBDXB1`, `VERSION-MISMATCH`.
- Seed `--seed`: copies this audit to `tmp/phase-webstock2/`, flips
  the verdict token in the copy, validates the copy → FAIL rc1
  expected; scratch copy removed. Production audit untouched.
- Logs: `logs/phase-webstock2-search.log`,
  `logs/phase-webstock2-harness.log`, `logs/phase-webstock2-seed.log`,
  `logs/phase-webstock2-postclean.log`.
- Scratch `tmp/phase-webstock2/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`WEBSTOCK2-AUDIT.md`),
`scripts/test-webstock2.py`, `logs/phase-webstock2-*.log`.
