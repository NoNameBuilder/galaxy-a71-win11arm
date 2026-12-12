# STOCKREADY53-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY53. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO builds, NO
EMULATION/QEMU ever. Python reads only (`nice -n 10`, ≤60s): text
reads, `stat`, listdir filenames only (no zip/tar reads, no hashing
of Downloads files).
Scratch only `tmp/phase-stockready53/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready53-*.log`. Harness
`scripts/test-stockready53.py`. Git read-only only.

READ live: `STOCK-READY.md` (42 lines), `STOCKREADY52-AUDIT.md`
(`RUNBOOK-CURRENT`), `STOCKSESS51-AUDIT.md` (`SPEC-CURRENT`),
`PHONEREADY50-AUDIT.md` (`RUNBOOK-CURRENT`).

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`). L40 supply tokens,
slot map, `≤ BOOT` gates, and CP/CSC-absent/2-of-4 claims all match
live sources and live `~/Downloads/` stat/listdir filenames only
this lane. No STALE token found — nothing to quote verbatim as
stale. Cross-checks:
`STOCKREADY52-AUDIT.md` verdict `RUNBOOK-CURRENT`, `STALE: 0`
@`5a9f9a653b970576cb4b732a6039686bdcc1090d` (short `5a9f9a6`),
`STOCKSESS51-AUDIT.md` verdict `SPEC-CURRENT`, `STALE: 0`
@`22f5a8287764be60913a0e1199ef5286bfdf9cb9` (short `22f5a82`),
`PHONEREADY50-AUDIT.md` verdict `RUNBOOK-CURRENT`
@`31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (short `31625b1`),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
Live HEAD measured this lane `954e2cfba64019f82c70ec0ead31e60fdf25ffc0`
(short `954e2cf`); prior `22f5a8287764be60913a0e1199ef5286bfdf9cb9` / `22f5a82`,
`31625b10a5c3c1c4945df1c90d28f764ba30c9ce` / `31625b1`,
`5a9f9a653b970576cb4b732a6039686bdcc1090d` / `5a9f9a6`,
`1da7ca692e6807399931b205906b8fea4625cb73` / `1da7ca6`,
`78804753edcc5090b748c4ad85ee2f88d1893a62` / `7880475`,
`e28abd0a2b9e58a7cf0b262728c19a219999fe2e` / `e28abd0`,
`052739acc5e0033be362b0cd9f55ceedf240a307` / `052739a`,
`2651c077c5e64a976ab8f81b47167e13b2d0c94b` / `2651c07`,
`1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` / `1e2bc1a`,
`c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` / `c4c2eed`,
`efb36023bb45727d245b83479d39736c3a5250cd` / `efb3602`,
`90108f5aabf8acbd276bb27956e3c9510a58f085` / `90108f5`,
`02b8b911b30f575552769d24127ce2cc0b00c618` / `02b8b91`,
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
`cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` / `cc7d3b7`,
`303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820`,
`6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88`,
`5f90a4accbfacb0f80ce26c36d89a0763f912228` / `5f90a4a`,
`feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` / `feb60d1`,
`8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` / `8aa079a`,
`f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c`,
`9e99e450a89a692f4df4c74cdd0f9071b978b7bf` / `9e99e45`,
`0a1a50d0490fe816f3232a587f84af70e4927d56` / `0a1a50d`,
`fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` / `fc7953c`,
`45cb09838371c3630578f654411dc52fe5c5a62e` / `45cb098`,
`15b63f7062dd51c688103bc94a31935d64574298` / `15b63f7`,
`284f6d29fdc953532a21600ef5806147f109bac4` / `284f6d2`,
`602e99cc7348bc19f929ecffda51e51e50c3ee0b` / `602e99c`,
`627871049c702d252f444767e810e6df7c1eb1ca` / `6278710`,
`8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` / `8cedc7c`,
`21bbaf8a2caf9f324c745787262741a194301691` / `21bbaf8`,
`36925baae5644921d928475fb7de253ab37776fd` / `36925ba`,
`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` / `eb4e9d3`,
`49b2ba07352a89f295970abaac9808fe93c69c1d` / `49b2ba0`,
`43511cb63f493157bea60e95539d6c957073e8ad` / `43511cb`,
`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` / `ceb62d3`,
`80fde4b4462bc844b062c417a60634980ff70c55` / `80fde4b`,
`f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` / `f5e76ef`,
`a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c` retained.
`git diff 954e2cf..HEAD`, `git diff 22f5a82..HEAD`,
`git diff 31625b1..HEAD`, `git diff 5a9f9a6..HEAD`,
`git diff 1da7ca6..HEAD` on `STOCK-READY.md` are empty (live log).
Live `STOCK-READY.md` sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B, 42 lines), byte-identical to STOCKREADY52/STOCKSESS51 live value.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`, form as found: `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`; `PHONEREADY50-AUDIT.md` `SUPPLY-SOURCE-FOUND` same form | CURRENT |
| R2 | Slot map live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`, and broader `DL_CP_CSC_ANY_COUNT=0`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS51-AUDIT.md` `SPEC-CURRENT` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines; sha256 live `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` recorded in log | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY52-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `5a9f9a653b970576cb4b732a6039686bdcc1090d` + `5a9f9a6`; `STOCKSESS51-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `22f5a8287764be60913a0e1199ef5286bfdf9cb9` + `22f5a82`; `PHONEREADY50-AUDIT.md` `RUNBOOK-CURRENT` + `SUPPLY-SOURCE-FOUND` + `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` + `31625b1`; `STOCKZIP1-AUDIT.md` `CP-PRESENT: NO` + `DL_CP_CSC_DXB1_COUNT=0` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; live HEAD `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` short `954e2cf` (diffs on `STOCK-READY.md` empty in live log) | CURRENT |

STALE list: none. `RUNBOOK-CURRENT`, not RUNBOOK-STALE.
`STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKREADY52-AUDIT.md`, `STOCKSESS51-AUDIT.md`,
`PHONEREADY50-AUDIT.md`, `WEBSTOCK2-AUDIT.md`, `STOCKZIP1-AUDIT.md`,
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

- `scripts/test-stockready53.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `DL_CP_CSC_ANY_COUNT=0` /
  `slot readiness 2/4`, both `≤ BOOT` gates + heimdall `--BOOT`
  lines, `SPEC-CURRENT`,
  `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` / `954e2cf` /
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9` / `22f5a82` /
  `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` / `31625b1` /
  `5a9f9a653b970576cb4b732a6039686bdcc1090d` / `5a9f9a6` /
  `1da7ca692e6807399931b205906b8fea4625cb73` / `1da7ca6` /
  `78804753edcc5090b748c4ad85ee2f88d1893a62` / `7880475` /
  `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` / `e28abd0` /
  `052739acc5e0033be362b0cd9f55ceedf240a307` / `052739a` /
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b` / `2651c07` /
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` / `1e2bc1a` /
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` / `c4c2eed` /
  `efb36023bb45727d245b83479d39736c3a5250cd` / `efb3602` /
  `90108f5aabf8acbd276bb27956e3c9510a58f085` / `90108f5` /
  `02b8b911b30f575552769d24127ce2cc0b00c618` / `02b8b91` /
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
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` / `cc7d3b7` /
  `303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820` /
  `6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88` /
  `5f90a4accbfacb0f80ce26c36d89a0763f912228` / `5f90a4a` /
  `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` / `feb60d1` /
  `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` / `8aa079a` /
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c` /
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` / `9e99e45` /
  `0a1a50d0490fe816f3232a587f84af70e4927d56` / `0a1a50d` /
  `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` / `fc7953c` /
  `45cb09838371c3630578f654411dc52fe5c5a62e` / `45cb098` /
  `15b63f7062dd51c688103bc94a31935d64574298` / `15b63f7` /
  `284f6d29fdc953532a21600ef5806147f109bac4` / `284f6d2` /
  `602e99cc7348bc19f929ecffda51e51e50c3ee0b` / `602e99c` /
  `627871049c702d252f444767e810e6df7c1eb1ca` / `6278710` /
  `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` / `8cedc7c` /
  `21bbaf8a2caf9f324c745787262741a194301691` / `21bbaf8` /
  `36925baae5644921d928475fb7de253ab37776fd` / `36925ba` /
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` / `eb4e9d3` /
  `49b2ba07352a89f295970abaac9808fe93c69c1d` / `49b2ba0` /
  `43511cb63f493157bea60e95539d6c957073e8ad` / `43511cb` /
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` / `ceb62d3` /
  `80fde4b4462bc844b062c417a60634980ff70c55` / `80fde4b` /
  `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` / `f5e76ef` /
  `a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c`,
  `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
  `42 lines`, BL/AP zip names + sizes 50958440 / 5853721210) plus
  live checks: `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4
  tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKREADY52/STOCKSESS51/PHONEREADY50
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC filename
  scans count 0 (DXB1 and any-prefix). Audit path override
  `STOCKREADY53_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready53/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready53-live.log`,
  `logs/phase-stockready53-git.log`,
  `logs/phase-stockready53-harness.log`,
  `logs/phase-stockready53-seed.log`,
  `logs/phase-stockready53-postclean.log`,
  `logs/phase-stockready53-cleanup.log`.
- Scratch `tmp/phase-stockready53/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY53-AUDIT.md`),
`scripts/test-stockready53.py`, `logs/phase-stockready53-*.log`.
No edits to `STOCK-READY.md` in this lane.
