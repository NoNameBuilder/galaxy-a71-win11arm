# WEBSTOCK1-AUDIT — Odin stock-restore slot order for SM-A715F (web research only)

Lane WEBSTOCK1. Report only: no device ops, no flash, no downloads
over 10 MB, no emulation/QEMU, no builds. Method: `websearch` plus
`webfetch` of pages only. Scratch only `tmp/phase-webstock1/`
(cleaned at end, verified absent).

## Verdict

WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN

Scope of verdict, per lane definition: at least one exact-device
(`SM-A715F`) strong source gives a complete 4-slot assignment map.
"Slot order" here means slot assignment (which file goes in which
slot), not a temporal loading/click sequence. No source fetched in
this lane asserts a required temporal order for loading the slots,
and none is invented here. Presentation order differs between guides
(Samfrew lists BL/AP/CP; GetDroidTips lists AP first) while the
assignment map is identical.

Local context read (short, names only, no re-hash): `STOCK-READY.md`
and `APVERIFY-AUDIT.md` record two zips on disk in `~/Downloads/`:

- `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
- `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`

The AP tar entries recorded there include `boot.img.lz4` (plain
`boot.img` absent). `APVERIFY-AUDIT.md` §6 states CP/CSC packages were
out of scope / not verified on disk in that lane; no claim is made
here that CP or CSC/HOME_CSC files are present on disk.

## 1. Sources

Trust classes used below: `primary` = Samsung official or
device-generated; `strong-exact-secondary` = established firmware
database page for the exact model/build, fetched in full, not Samsung
primary; `secondary` = guide/blog page fetched in full;
`snippet-only` = search-result quote, fetch failed or not fetched;
`forum claim` = XDA post snippet. No Samsung-official Odin slot guide
was found in this lane (Samsung Community results are generic).

### S1 — Samfrew, exact model + exact build (fetched in full)

- URL: https://samfrew.com/download/Galaxy__A71__/ud3y/EUR/A715FXXSBDXB1/A715FOXMBDXB1
- Date: page states Built Feb 29, 2024; Upload date Mar 26, 2024.
- Device exactness: exact. Page model `SM-A715F`, firmware
  `A715FXXSBDXB1` (PDA token matches the on-disk BL/AP filenames
  above), CSC `A715FOXMBDXB1`, EUR/Greece example region.
- Slot assignment, verbatim: "Inside are files named BL, AP, CP,
  CSC and HOME_CSC." / "Load each file into its slot" /
  "BL, AP and CP go into the slots with the same names. For the CSC
  slot, pick one: CSC erases the phone, HOME_CSC keeps your data."
- Map: BL→BL slot; AP→AP slot; CP→CP slot; CSC or HOME_CSC→CSC slot.
  Data-wipe consequence: CSC erases the phone; HOME_CSC keeps data.
- Trust class: strong-exact-secondary (firmware mirror/database with
  build metadata read from the firmware; not a Samsung primary).

### S2 — Sammobile, SM-A715F firmware pages (search snippet; fetch 403)

- URL (representative of many indexed SM-A715F build pages):
  https://sammobile.com/samsung/galaxy-a71/firmware/SM-A715F/SMA/download/A715FXXU3ATK1/1034539
- Date: not stated in snippet (build-page date unverified).
- Device exactness: exact by URL/page title (`SM-A715F`); the same
  snippet text repeats across many SM-A715F build pages in search
  results (e.g. A715FXXU6BUH1, A715FXXS8BVC1, A715FXXS9DWD1).
- Slot assignment, verbatim from snippet: "It contains the AP (PDA),
  BL, CP and CSC files, plus a HOME_CSC file." /
  "Load the files in their slots: BL, AP, CP and CSC. Use HOME_CSC to keep your apps and
  data, CSC to wipe the device."
- Map: BL→BL; AP→AP; CP→CP; CSC/HOME_CSC→CSC slot. Data-wipe: CSC
  wipes; HOME_CSC keeps data.
- Trust class: strong-exact-secondary by reputation, but
  snippet-only in this lane (webfetch returned HTTP 403, recorded as
  failure, not relied on alone).

### S3 — GetDroidTips, Galaxy A71 Android 13 (fetched in full)

- URL: https://getdroidtips.com/samsung-galaxy-a71-4g-5g-android-13-update/
- Date: page states "Updated August 5, 2025".
- Device exactness: A71-series page, but its download table lists
  "Build Number: A715FXXSBDXB1 … Device: Samsung Galaxy A71 4G"
  (exact build; separate rows for 5G builds are excluded).
- Slot assignment, verbatim: "Click the AP button and select the
  firmware." / "Do the same for BL, CP, and CSC." / "Keep in mind
  that the regular CSC file will erase the entire data. In order to
  save the data, select the 'HOME_CSC' file."
- Map: AP→AP; BL→BL; CP→CP; CSC/HOME_CSC→CSC slot. Data-wipe:
  regular CSC erases entire data; HOME_CSC saves data.
- Trust class: secondary (guide/blog template applied to the exact
  build row; corroborating, weaker than S1/S2).

### S4 — Full Repair Firmware, SM-A715F page (fetched in full)

- URL: https://full-repair-firmware.com/p/a71-sm-a715f.html
- Date: no publication date stated on fetched page.
- Device exactness: exact by title ("Samsung Galaxy A71 SM-A715F");
  build list includes `A715FXXSBDXB1`.
- Slot assignment, verbatim: "You should get 5 files
  (BL-AP-CP-CSC-Home CSC)." / "Add the files to BL - AP - CP - CSC"
- Map: BL→BL; AP→AP; CP→CP; CSC→CSC slot (HOME_CSC named as the
  fifth file in the package; this page states no CSC/HOME_CSC
  data-wipe distinction).
- Trust class: weak secondary (commercial service blog page;
  corroborating assignment only).

### S5 — XDA SM-A715F/DS stock firmware thread (search snippet; fetch 403)

- URL: https://xdaforums.com/t/stock-rom-samsung-galaxy-a71-sm-a715f-ds-firmware-for-odin-flash-file.4046721/
- Date: not stated in snippet.
- Device exactness: exact models named in snippet: "Official full
  5 File service firmware AP, BL, CP, CSC, HOME for Samsung Galaxy
  A71 SM-A715F, SM-A715F/DS, SM-A715FD".
- Slot assignment: none quoted in snippet (file collection only, no
  slot map). Excluded from the verdict proof.
- Trust class: forum claim, snippet-only (webfetch HTTP 403).

### S6 — Generic Samsung guides (search snippets only)

- repair.wiki "How to use ODIN to flash firmware on Samsung devices",
  https://repair.wiki/w/How_to_use_ODIN_to_flash_firmware_on_Samsung_devices
  (webfetch HTTP 403): snippet states Odin slots BL/AP/CP/CSC and
  "Use HOME_CSC_ to keep data (no wipe); regular CSC_ wipes data".
  Device: generic Samsung, no model. Trust: snippet-only generic.
- Samsung Community (generic device, search snippet; one fetch
  attempt returned HTTP 404): "Add each file to its respective field
  in Odin." / "Click each of the parts listed as BL, AP, CP and CSC
  … select the relevant file for each one." Device: generic (S20-era
  thread in result). Trust: snippet-only generic, corroborating only.

## 2. Slot map and verdict reasoning

Complete assignment map, identical in S1, S2 and S3:

| File | Odin slot | Data-wipe consequence (source wording) |
|---|---|---|
| BL file | BL | — |
| AP file | AP | — |
| CP file | CP | — |
| CSC file | CSC | erases / wipes the device (S1, S2, S3) |
| HOME_CSC file | CSC (same slot, alternative file) | keeps data (S1, S2, S3) |

- S1 alone satisfies the lane threshold: exact `SM-A715F`, exact
  build token `A715FXXSBDXB1` matching the on-disk filenames, full
  page fetched, complete 4-slot map with CSC/HOME_CSC consequence.
- S2 (exact-device firmware database, snippet-only) and S3
  (exact-build guide row, fetched) independently give the same map.
- S4 corroborates the assignment for SM-A715F without the wipe
  distinction; S5/S6 are excluded from proof (forum/generic).
- No Samsung primary source was found; the verdict rests on
  strong-exact-secondary S1, corroborated by S2/S3, per the lane
  definition ("primary/strong"). No temporal loading order is
  claimed by any source and none is asserted here.
- Verdict token (once, at top): SLOT-ORDER-PROVEN in assignment-map
  sense only.

## 3. Heimdall relevance for .lz4 AP

NO-EVIDENCE that any source in this lane gives a Heimdall
Download-mode alternative for flashing the packaged `.lz4` AP tar
directly. Heimdall has no AP slot (repo record in `STOCK-READY.md`);
the only Heimdall evidence fetched here is upstream issue
https://github.com/Benjamin-Dobell/Heimdall/issues/502
("Question: Flash from compressed file", Dec 2021), where the
maintainer states verbatim:
"You can't send the compressed file to the device, but it could be automatically extracted on-the-fly by
heimdall" — i.e. direct `.lz4` sending unsupported, on-the-fly
extraction hypothetical. This matches prior local lane
`LZ4WEB-AUDIT.md` (external decompression first; full packaged-AP
restore is the Odin route). No new Heimdall AP/.lz4-capable workflow
is evidenced here.

## 4. Remaining action

- Source still needed for the slot map: none, under the lane
  definition (S1 exact-device strong source with complete map).
  A Samsung-official Odin guide for SM-A715F would upgrade trust to
  primary, but none was found; Odin's role is documented by firmware
  databases/guides above, not by an official Samsung Odin manual.
- File inventory gap (not a source gap): local docs verify only the
  BL and AP zips named at top. S1 states the firmware ZIP contains
  BL, AP, CP, CSC and HOME_CSC; CP and CSC/HOME_CSC packages matching
  the exact build/region are not verified on disk in the docs read.
  A 4-slot load per the map above therefore still needs those files
  from the same firmware package. No flash step is instructed here.

## 5. Queries, harness, cleanup

Websearch queries run verbatim: "SM-A715F Odin BL AP CP CSC stock
firmware flash order"; "Galaxy A71 firmware restore Odin slots CSC
HOME_CSC data wipe"; "Samsung official firmware update via Odin
slots guide BL AP CP CSC"; "XDA A715F stock restore thread Odin flash
stock firmware"; plus follow-ups on the exact DXB1 build, Sammobile
SM-A715F pages, `site:samsung.com` Odin slots, XDA HOME_CSC usage,
and Heimdall issue #502. Full record:
`logs/phase-webstock1-search.log`.

- Harness: `scripts/test-webstock1.py` (stdlib only, local reads).
  Asserts tokens: the verdict token at the top (exactly once),
  `SM-A715F`,
  S1 URL and verbatim slot quotes, S2 URL and quote, `boot.img.lz4`,
  `A715FXXSBDXB1`, Heimdall #502 URL and maintainer quote.
- Seed `--seed`: copies this audit to `tmp/phase-webstock1/`, flips
  the verdict token value in the copy, validates the copy → FAIL
  rc1 expected; scratch copy removed. Production audit untouched.
- Logs: `logs/phase-webstock1-search.log`,
  `logs/phase-webstock1-harness.log`, `logs/phase-webstock1-seed.log`,
  `logs/phase-webstock1-postclean.log`.
- Scratch `tmp/phase-webstock1/` cleaned at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`WEBSTOCK1-AUDIT.md`),
`scripts/test-webstock1.py`, `logs/phase-webstock1-*.log`.
