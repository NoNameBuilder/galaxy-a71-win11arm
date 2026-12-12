# STOCKREADY52-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY52. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO builds, NO
EMULATION/QEMU ever. Python reads only (`nice -n 10`, ≤60s): text
reads, `stat`, listdir filenames only (no zip/tar reads, no hashing
of Downloads files).
Scratch only `tmp/phase-stockready52/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready52-*.log`. Harness
`scripts/test-stockready52.py`. Git read-only only.

READ live: `STOCK-READY.md` (42 lines), `STOCKREADY51-AUDIT.md`
(`RUNBOOK-CURRENT`), `STOCKSESS50-AUDIT.md` (`SPEC-CURRENT`),
`PHONEREADY49-AUDIT.md` (`RUNBOOK-CURRENT`).

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`). L40 supply tokens,
slot map, `≤ BOOT` gates, and CP/CSC-absent/2-of-4 claims all match
live sources and live `~/Downloads/` stat/listdir filenames only
this lane. No STALE token found — nothing to quote verbatim as
stale. Cross-checks:
`STOCKREADY51-AUDIT.md` verdict `RUNBOOK-CURRENT`, `STALE: 0`
@`e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (short `e28abd0`),
`STOCKSESS50-AUDIT.md` verdict `SPEC-CURRENT`, `STALE: 0`
@`1da7ca692e6807399931b205906b8fea4625cb73` (short `1da7ca6`),
`PHONEREADY49-AUDIT.md` verdict `RUNBOOK-CURRENT`
@`5a9f9a653b970576cb4b732a6039686bdcc1090d` (short `5a9f9a6`),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
Live HEAD measured this lane `5a9f9a653b970576cb4b732a6039686bdcc1090d`
(short `5a9f9a6`); prior `1da7ca692e6807399931b205906b8fea4625cb73` /
`1da7ca6`, `78804753edcc5090b748c4ad85ee2f88d1893a62` / `7880475`,
`e28abd0a2b9e58a7cf0b262728c19a219999fe2e` / `e28abd0`,
`052739acc5e0033be362b0cd9f55ceedf240a307` / `052739a`,
`2651c077c5e64a976ab8f81b47167e13b2d0c94b` / `2651c07`,
`1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` / `1e2bc1a`,
`c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` / `c4c2eed`,
`efb36023bb45727d245b83479d39736c3a5250cd` / `efb3602`,
`90108f5aabf8acbd276bb27956e3c9510a58f085` / `90108f5`,
`168450908fcc009dd38e9354535186e448ae90c5` / `1684509`,
`cf409d2e149c0891a872f258aa3ba640863dab27` / `cf409d2`,
`e49d1e39c00f724de7ab3d487144a3ec11a6e409` / `e49d1e3`,
`5052183091236757247c70d546acdd4816f83e7a` / `5052183`,
`b8c0526d6b57ea861315a1d973c8a16d2bd278f4` / `b8c0526`,
`b87a07d649c86db12d5c660d68a6fdccafe02101` / `b87a07d`,
`a46b3071d168a57264537c157d3ee805ef354f69` / `a46b307`,
`8b5323cad066a27b19a7bdfde76b8de566e48cd6` / `8b5323c`,
`665422da681519d4ce2d3dd39496efdf21e08213` / `665422d`,
`264f7b626ea32d810e3d61b95503499060a5b7e9` / `264f7b6`,
`046a34b9228f93cce79e75a876f78657bfd7aa2c` / `046a34b`,
`303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820`,
`6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88`,
`5f90a4accbfacb0f80ce26c36d89a0763f912228` / `5f90a4a`,
`f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c`,
`a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c` retained.
`git diff 5a9f9a6..HEAD`, `git diff 1da7ca6..HEAD`,
`git diff e28abd0..HEAD`, `git diff 052739a..HEAD`,
`git diff 2651c07..HEAD` on `STOCK-READY.md` are empty (live log).
Live `STOCK-READY.md` sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B, 42 lines), byte-identical to STOCKREADY51/STOCKSESS50 live value.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`, form as found: `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`; `PHONEREADY49-AUDIT.md` `SUPPLY-SOURCE-FOUND` same form | CURRENT |
| R2 | Slot map live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`, and broader `DL_CP_CSC_ANY_COUNT=0`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS50-AUDIT.md` `SPEC-CURRENT` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines; sha256 live `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` recorded in log | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY51-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` + `e28abd0`; `STOCKSESS50-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `1da7ca692e6807399931b205906b8fea4625cb73` + `1da7ca6`; `PHONEREADY49-AUDIT.md` `RUNBOOK-CURRENT` + `SUPPLY-SOURCE-FOUND` + `5a9f9a653b970576cb4b732a6039686bdcc1090d` + `5a9f9a6`; `STOCKZIP1-AUDIT.md` `CP-PRESENT: NO` + `DL_CP_CSC_DXB1_COUNT=0` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; live HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d` short `5a9f9a6` (diffs on `STOCK-READY.md` empty in live log) | CURRENT |

STALE list: none. `RUNBOOK-CURRENT`, not RUNBOOK-STALE.
`STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKREADY51-AUDIT.md`, `STOCKSESS50-AUDIT.md`,
`PHONEREADY49-AUDIT.md`, `WEBSTOCK2-AUDIT.md`, `STOCKZIP1-AUDIT.md`,
or `WEBSTOCK1-AUDIT.md`. No STALE verbatim token to quote.
SUPPLY-SOURCE-FOUND token form as found is the L40 form
`Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`.
SLOT-ORDER-PROVEN token forms as found are recorded in R2 in both
forms: L40 `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` and
WEBSTOCK1 verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.

Scope note: inner zip-member sizes and AP-tar census tokens in
`STOCK-READY.md` (L19, L39) were not re-read this lane (filenames/stat
only per caps); they are carried via `STOCKZIP1-AUDIT.md` tokens in
R4/R8, not live-proven here.

## Harness, seed, logs, cleanup

- `scripts/test-stockready52.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `DL_CP_CSC_ANY_COUNT=0` /
  `slot readiness 2/4`, both `≤ BOOT` gates + heimdall `--BOOT`
  lines, `SPEC-CURRENT`,
  `5a9f9a653b970576cb4b732a6039686bdcc1090d` / `5a9f9a6` /
  `1da7ca692e6807399931b205906b8fea4625cb73` / `1da7ca6` /
  `78804753edcc5090b748c4ad85ee2f88d1893a62` / `7880475` /
  `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` / `e28abd0` /
  `052739acc5e0033be362b0cd9f55ceedf240a307` / `052739a`,
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b` / `2651c07` /
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` / `1e2bc1a` /
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` / `c4c2eed` /
  `efb36023bb45727d245b83479d39736c3a5250cd` / `efb3602` /
  `90108f5aabf8acbd276bb27956e3c9510a58f085` / `90108f5` /
  `168450908fcc009dd38e9354535186e448ae90c5` / `1684509` /
  `cf409d2e149c0891a872f258aa3ba640863dab27` / `cf409d2` /
  `e49d1e39c00f724de7ab3d487144a3ec11a6e409` / `e49d1e3` /
  `5052183091236757247c70d546acdd4816f83e7a` / `5052183` /
  `b8c0526d6b57ea861315a1d973c8a16d2bd278f4` / `b8c0526` /
  `b87a07d649c86db12d5c660d68a6fdccafe02101` / `b87a07d` /
  `a46b3071d168a57264537c157d3ee805ef354f69` / `a46b307` /
  `8b5323cad066a27b19a7bdfde76b8de566e48cd6` / `8b5323c` /
  `665422da681519d4ce2d3dd39496efdf21e08213` / `665422d` /
  `264f7b626ea32d810e3d61b95503499060a5b7e9` / `264f7b6` /
  `046a34b9228f93cce79e75a876f78657bfd7aa2c` / `046a34b` /
  `303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820` /
  `6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88` /
  `5f90a4accbfacb0f80ce26c36d89a0763f912228` / `5f90a4a` /
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c` /
  `a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c`,
  `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
  `42 lines`, BL/AP zip names + sizes 50958440 / 5853721210) plus
  live checks: `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4
  tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKREADY51/STOCKSESS50/PHONEREADY49
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC filename
  scans count 0 (DXB1 and any-prefix). Audit path override
  `STOCKREADY52_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready52/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready52-live.log`,
  `logs/phase-stockready52-git.log`,
  `logs/phase-stockready52-harness.log`,
  `logs/phase-stockready52-seed.log`,
  `logs/phase-stockready52-postclean.log`,
  `logs/phase-stockready52-cleanup.log`.
- Scratch `tmp/phase-stockready52/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY52-AUDIT.md`),
`scripts/test-stockready52.py`, `logs/phase-stockready52-*.log`.
No edits to `STOCK-READY.md` in this lane.
