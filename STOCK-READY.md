# Stock AP file — on disk now, agent checks it

Stock AP file is on disk now. Agent does the computer checks.
Model must be `SM-A715F` only. No other model.

## Why
1. **Stock restore needs the AP file.** Full stock restore
   needs that exact AP file (below). It is here now.
2. **Without it, recovery = our boot images only.**
   Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).
   Only: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (agent-run).
   Phone may not boot Android after a `--BOOT` flash
   without stock AP restore. Recovery / Download Mode remain reachable.

## Exact AP file on disk
Exact name on disk now (recorded as-is, `_meta_OS13` token included):
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
At: `/home/signalss/Downloads/AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
Zip members recorded: inner `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5` (7367731322 bytes), `_FirmwareInfo_Samfw.com.txt` (719 bytes, identical in both zips per APVERIFY).

## Filename pattern — inference, not proof
`AP_<PDA>_<CSC?>_<changelist>_REV00_user_low_ship_MULTI_CERT.tar.md5`
- `AP_` — INFERRED prefix, not in BL filename.
- `<PDA>` — INFERRED reuse of BL field 2, `A715FXXSBDXB1`.
- `<CSC?>` — INFERRED placeholder, UNKNOWN. CSC token is NOT derivable from the BL filename.
- `<changelist>` — INFERRED reuse of BL field 4, `MQB77793475` (label inferred, token verbatim in BL).
- `REV00` — INFERRED reuse of BL field 5. `user_low_ship_MULTI_CERT` — INFERRED reuse of BL suffix.
- `.tar.md5` — shared suffix observed on BL inner member; applied to AP by inference. Outer `.zip` — INFERRED wrapping.
Repo-recorded name repeats PDA in field 2 verbatim. Do not relabel it a proven CSC token. On-disk `_meta_OS13` token: recorded as-is, no meaning claimed.
AP zip size on disk: 5853721210 bytes (fs stat). AP sha256 prefix `e965bdc6…` (full sha in APVERIFY-AUDIT). BL sha256 prefix `a6d6fa4a…` matches APVERIFY. BL zip 50958440 bytes is BL only — do not judge AP by it.

## Where it is
Already in `~/Downloads/` at full path on line 17. You do not need to fetch or move it.

## What agent does next
Agent verifies name tokens only + records exact size/sha256 on check. No new flash instructions here.
Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).
Heimdall fact: no `--AP` token / AP slot; STOCKAP proven pattern is boot-only: `heimdall flash --BOOT out/stock-boot-DXB1.img`. AP tar itself is not heimdall-flashed. Boot in AP tar: previously pending APVERIFY — not claimed here; now verified `boot.img.lz4` (17972985 bytes) present, plain `boot.img` absent. Heimdall cannot send `.lz4` files directly — UNSUPPORTED direct (LZ4WEB-AUDIT.md; https://github.com/Benjamin-Dobell/Heimdall/issues/502; maintainer: "You can't send the compressed file to the device"): decompress `boot.img.lz4` externally first for the boot-only pattern above, or full stock AP restore via Odin on Windows consuming the AP tar as packaged (LZ4WEB-AUDIT §4-§5). Odin's internal `.lz4` mechanics: UNKNOWN — not claimed here (LZ4WEB-AUDIT §3-§4).
AP tar census (12/12) notables: `recovery.img.lz4`, `vbmeta.img.lz4`, `vbmeta_samsung.img.lz4`, `super.img.lz4`. Plain `boot.img`: ABSENT. No `system.img.lz4`-named entry. No `modem`-named entry.
Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1): load each file to slot matching its filename prefix — BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot — exact-variant files only, then use Odin's flash control. CSC erases the phone, HOME_CSC keeps your data. On disk now: BL-PRESENT: YES, AP-PRESENT: YES, CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO, slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates): same-package `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source — user download same-package needed. No temporal slot order asserted.
## STOP — wrong variant
STOP: wrong-variant AP (5G/other model, e.g. `SM-A716*`) must not be used. `SM-A715F` only. Reject different PDA build, region, or revision token; BL-only and CSC/OJM-only files cannot restore boot partition.
