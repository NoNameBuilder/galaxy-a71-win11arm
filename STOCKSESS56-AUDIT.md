# STOCKSESS56-AUDIT — re-validation of STOCKSESS1 sequence at current HEAD (static only)

Lane STOCKSESS56. Static re-validation only: NO Odin execution, NO
heimdall execution, NO device execution, NO downloads, NO builds, NO
EMULATION/QEMU ever. Nothing here flashes, clicks, or boots anything.
Python reads only (`nice -n 10`, ≤60s): text reads, `stat`, listdir
names only. Scratch only `tmp/phase-stocksess56/` (seed copy, removed
at end, verified absent). Logs `logs/phase-stocksess56-*.log`. Harness
`scripts/test-stocksess56.py`. Git read-only only. No doc edits in
this lane.

READ: `STOCKSESS1-AUDIT.md` (§§0-5), `STOCKSESS55-AUDIT.md`
(`SPEC-CURRENT` @`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` / `e3a889c`),
`STOCKREADY57-AUDIT.md` (`RUNBOOK-CURRENT`),
`WEBSTOCK2-AUDIT.md` (`SUPPLY-SOURCE-FOUND`), `STOCKZIP1-AUDIT.md` (2/4).

## Verdict

SPEC-CURRENT

STALE: 0

SPEC-STALE list: none.

Re-validated at current HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`
(short `2dd786e`; prior
`62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` / `62d86e9`,
`51b5981fc18f32f29436e2dc46e14815040d69a4` / `51b5981`,
`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` / `e3a889c`,
`5a3fd42a9b6881da75b1e794daf1f53ade8be223` / `5a3fd42`,
`7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` / `7fe8a5e`,
`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` / `675777a`,
`084b8602c93b7afb3c05d294901737e15c15b150` / `084b860`,
`b05a20147283bc93b26ea093abdf3135f4655439` / `b05a201`,
`23b1aab30056216d645b9d2b0308b74334e4c622` / `23b1aab`,
`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` / `c9a00b1`,
`954e2cfba64019f82c70ec0ead31e60fdf25ffc0` / `954e2cf`,
`31625b10a5c3c1c4945df1c90d28f764ba30c9ce` / `31625b1`,
`22f5a8287764be60913a0e1199ef5286bfdf9cb9` / `22f5a82`,
`5a9f9a653b970576cb4b732a6039686bdcc1090d` / `5a9f9a6`,
`78804753edcc5090b748c4ad85ee2f88d1893a62` / `7880475`,
`1da7ca692e6807399931b205906b8fea4625cb73` / `1da7ca6`,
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
`a46b3071d168a57264537c157d3ee805ef354f69` / `a46b307`,
`8b5323cad066a27b19a7bdfde76b8de566e48cd6` / `8b5323c`,
`b87a07d649c86db12d5c660d68a6fdccafe02101` / `b87a07d`,
`665422da681519d4ce2d3dd39496efdf21e08213` / `665422d`,
`264f7b626ea32d810e3d61b95503499060a5b7e9` / `264f7b6`,
`046a34b9228f93cce79e75a876f78657bfd7aa2c` / `046a34b`,
`cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` / `cc7d3b7`,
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
`303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820`,
`6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88`,
`a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c` retained)
against live working-tree sources. Every STOCKSESS1 (§§0-5) token
checked below still matches live `STOCK-READY.md` (GUIDE43 L40,
42 lines) / WEBSTOCK1 / WEBSTOCK2 / STOCKZIP1 verbatim or by live
stat/listdir. Cross-checks read live this lane: `STOCKREADY57-AUDIT.md` verdict `RUNBOOK-CURRENT` at HEAD
`2dd786ee093cd00cbae83662243f9d1343ab0442` (short `2dd786e`, also
`STALE: 0` there), `STOCKSESS55-AUDIT.md` verdict `SPEC-CURRENT` at HEAD
`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (short `e3a889c`, also
`STALE: 0` there), `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`. No STALE token found
— nothing to quote verbatim as stale. Source-found is not
files-on-disk: `CP-PRESENT: NO` token form as found (`CP-PRESENT: NO` form as found, below) and
`slot readiness 2/4` are retained verbatim in live L40, so
STOCKSESS1 `STOP until supplied` (§0, §4) remains accurate.
Live `STOCK-READY.md` sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B, 42 lines), byte-identical to STOCKREADY57/STOCKSESS55 live
value. `git diff 2dd786e..HEAD`, `git diff 62d86e9..HEAD`, `git diff e3a889c..HEAD`, `git diff 675777a..HEAD`, `git diff 084b860..HEAD`, `git diff b05a201..HEAD`, `git diff 23b1aab..HEAD` on `STOCK-READY.md` /
`WEBSTOCK1-AUDIT.md` / `WEBSTOCK2-AUDIT.md` /
`STOCKZIP1-AUDIT.md` / `STOCKSESS1-AUDIT.md` are
empty (live log).

## Re-validation table (per STOCKSESS1 token)

| # | STOCKSESS1 claim (§) | Live source quote (verbatim) | Status |
|---|---|---|---|
| T1 | Slot-map verdict + assignment + wipe/keep (§1): `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; BL→BL, AP→AP, CP→CP, CSC/HOME_CSC→CSC; `CSC erases the phone, HOME_CSC keeps your data` | `WEBSTOCK1-AUDIT.md:10` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1`; `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data` | CURRENT |
| T2 | Assignment map only, not temporal order (§1, §3): `No temporal slot order asserted` | `STOCK-READY.md:40` `No temporal slot order asserted.`; `WEBSTOCK1-AUDIT.md` `SLOT-ORDER-PROVEN in assignment-map` / `sense only` | CURRENT |
| T3 | Model + package identity (§0): `SM-A715F` only; `A715FXXSBDXB1 / A715FXXSBDXB1`; `SM-A716*` reject | `STOCK-READY.md:4` `Model must be \`SM-A715F\` only`; `STOCK-READY.md:42` `` `SM-A716*` `` wrong-variant STOP; PDA token repeated in live BL/AP zip names (T4) | CURRENT |
| T4 | BL/AP readiness (§0, §2): `BL-PRESENT: YES`, `AP-PRESENT: YES`, `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; `STOCK-READY.md:30` `BL zip 50958440 bytes`, `5853721210 bytes (fs stat)`; live stat this lane: `50958440`, `5853721210` | CURRENT |
| T5 | CP/CSC absent claim (§0, §2, §4): `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`; readiness 2/4 | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`, `slot readiness 2/4`; `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0`; live `~/Downloads` DXB1 CP/CSC scan this lane: `DL_CP_CSC_DXB1_COUNT=0`, 0 hits; broader `DL_CP_CSC_ANY_COUNT=0` | CURRENT |
| T6 | CP/CSC user-supply (§0): `CP/CSC user-supply-needed`; `need same-package CP+CSC files for 4-slot load` | `STOCK-READY.md:40` `need same-package CP+CSC files for 4-slot load` retained; `user download same-package needed` appended by GUIDE43 — refines, does not replace, the user-supply need; `map-proven-but-files-ABSENT` | CURRENT |
| T7 | Supply source now named (§0 addition, WEBSTOCK2): exact same-package CP/CSC/HOME_CSC files at source | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`; `WEBSTOCK2-AUDIT.md:19` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` | CURRENT (additive) |
| T8 | Odin on Windows only (§3): `Odin fact (Windows only`; Odin `.lz4` mechanics UNKNOWN | `STOCK-READY.md:40` `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1)`; `STOCK-READY.md:38` `full stock AP restore via Odin on Windows consuming the AP tar as packaged`, `Odin's internal \`.lz4\` mechanics: UNKNOWN` | CURRENT |
| T9 | Heimdall `.lz4` unsupported #502, no heimdall AP step (§3): `https://github.com/Benjamin-Dobell/Heimdall/issues/502`, `You can't send the compressed file to the device`, `NO-EVIDENCE` (heimdall `.lz4` only), no `--AP` token / AP slot | `STOCK-READY.md:38` `no \`--AP\` token / AP slot` + #502 URL + `maintainer: "You can't send the compressed file to the device"`; `WEBSTOCK1-AUDIT.md` same URL + quote; `NO-EVIDENCE` scope is heimdall route only, never supply source | CURRENT |
| T10 | Inner entries + readiness (§2): `SUPER-PRESENT: YES` `super.img.lz4:4963065115`; `VBMETA-PRESENT: YES` `vbmeta.img.lz4:3339` | `STOCKZIP1-AUDIT.md` `SUPER-PRESENT: YES` (`super.img.lz4:4963065115`, AP entry 10), `VBMETA-PRESENT: YES` (`vbmeta.img.lz4:3339`, AP entry 7 and BL entry 21) — unchanged at HEAD | CURRENT |
| T11 | STOP branches (§0, §4): CP/CSC absent → STOP `STOP until supplied`; version/wrong-variant → STOP; CSC vs HOME_CSC undecided → STOP | `STOCK-READY.md:40` still `CP-PRESENT: NO` + `need same-package CP+CSC files for 4-slot load`; `STOCK-READY.md:42` `STOP: wrong-variant AP`; `WEBSTOCK2-AUDIT.md` §3 `STOP until a re-census lane confirms \`CP-PRESENT: YES\`` — `STOCKSESS1 §0 remains unsatisfied until then` | CURRENT |
| T12 | `≤ BOOT` gates preserved, not Odin steps (preamble, §6) | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP`; `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` | CURRENT |
| T13 | `STOCK-READY.md` 42 lines, GUIDE42 L40 tokens retained (§6 preamble `GUIDE42 L40 current, 42 lines`) | Live 42 lines ≤42; `42 lines` cap OK; L40 GUIDE43 fold retained `need same-package CP+CSC files for 4-slot load` so `scripts/test-guide42.py` tokens retained per GUIDE43 (not edited here); cross-check `STOCKREADY57-AUDIT.md` `RUNBOOK-CURRENT` @`2dd786e` + `STOCKSESS55-AUDIT.md` `SPEC-CURRENT` @`e3a889c` | CURRENT |
| T14 | §5 words-only post-restore + gaps (§3, §5): no Windows boot attempt in this stock session; temporal/Odin-`.lz4`/Samsung-guide `NO-EVIDENCE` | No live source contradicts §5; L38/L40 UNKNOWN + `No temporal slot order asserted` retained; WEBSTOCK2/GUIDE43 change supply only, not §5 | CURRENT |

Mandated checks mapped: slot map live? YES (T1, T2). LZ4
unsupported #502 live? YES (T9). Odin-Windows-only live? YES (T8).
CP/CSC absent claim live? YES — `CP-PRESENT: NO` form as found in
live `STOCK-READY.md:40`, `STOCKZIP1-AUDIT.md`, and live Downloads
scan `DL_CP_CSC_DXB1_COUNT=0` (T5). Supply-source addition (T7,
token `SUPPLY-SOURCE-FOUND` form as found in L40:
`Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`)
does not falsify absence: files still NOT on disk, readiness still
`slot readiness 2/4`. STALE tokens: none — no STOCKSESS1 token claims
no supply source; its proximate wording (`CP/CSC user-supply-needed`,
`map-proven-but-files-ABSENT`, `STOP until supplied`) describes
files-on-disk state, still true. `GUIDE42 L40 current` in the
STOCKSESS1 preamble is provenance for retained tokens (T13): line
count and retained token text unchanged — not a STALE operational
token.

STALE list: none. Verdict `SPEC-CURRENT`, not SPEC-STALE.

## Harness, seed, logs, cleanup

- `scripts/test-stocksess56.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`SPEC-CURRENT` / `STALE: 0`,
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `SLOT-ORDER-PROVEN`,
  SUPPLY-SOURCE-FOUND token form as found:
  `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, exact CP/CSC/HOME_CSC
  `.tar.md5` tokens, full BL/AP zip names + sizes 50958440 /
  5853721210, `CP-PRESENT: NO` token form as found,
  `CSC-PRESENT: NO` /
  `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0` /
  `DL_CP_CSC_ANY_COUNT=0`,
  `CP/CSC user-supply-needed`,
  `need same-package CP+CSC files for 4-slot load`,
  `user download same-package needed`, slot-map + wipe/keep
  tokens, `SUPER-PRESENT: YES` / `super.img.lz4:4963065115`,
  `VBMETA-PRESENT: YES` / `vbmeta.img.lz4:3339`,
  `Odin fact (Windows only` + `Odin on Windows` + #502 tokens,
  STOP branch tokens, `≤ BOOT` gates, GUIDE42/GUIDE43 + 42 lines,
  `RUNBOOK-CURRENT`, `STOCKREADY57-AUDIT.md`, `STOCKSESS55-AUDIT.md`,
  `2dd786ee093cd00cbae83662243f9d1343ab0442` / `2dd786e` /
  `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` / `62d86e9` /
  `51b5981fc18f32f29436e2dc46e14815040d69a4` / `51b5981` /
  `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` / `e3a889c` /
  `5a3fd42a9b6881da75b1e794daf1f53ade8be223` / `5a3fd42` /
  `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` / `7fe8a5e` /
  `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` / `675777a` /
  `084b8602c93b7afb3c05d294901737e15c15b150` / `084b860` /
  `b05a20147283bc93b26ea093abdf3135f4655439` / `b05a201` /
  `23b1aab30056216d645b9d2b0308b74334e4c622` / `23b1aab` /
  `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` / `c9a00b1` /
  `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` / `954e2cf` /
  `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` / `31625b1` /
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9` / `22f5a82` /
  `5a9f9a653b970576cb4b732a6039686bdcc1090d` / `5a9f9a6` /
  `78804753edcc5090b748c4ad85ee2f88d1893a62` / `7880475` /
  `1da7ca692e6807399931b205906b8fea4625cb73` / `1da7ca6` /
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
  `a46b3071d168a57264537c157d3ee805ef354f69` / `a46b307` /
  `8b5323cad066a27b19a7bdfde76b8de566e48cd6` / `8b5323c` /
  `b87a07d649c86db12d5c660d68a6fdccafe02101` / `b87a07d` /
  `665422da681519d4ce2d3dd39496efdf21e08213` / `665422d` /
  `264f7b626ea32d810e3d61b95503499060a5b7e9` / `264f7b6` /
  `046a34b9228f93cce79e75a876f78657bfd7aa2c` / `046a34b` /
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` / `cc7d3b7` /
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
  `303e82028936ecff8c1f0aa0588822cfece1d4ce` / `303e820` /
  `6fcbe888d16a76a77953317f0918697dbc47a608` / `6fcbe88` /
  `a054e7cbd894af1e6326720647ec171a6dc00c55` / `a054e7c`,
  `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`)
  plus live checks: BL/AP zip stat sizes in `~/Downloads/`, Downloads CP/CSC
  DXB1 scan count 0, `STOCK-READY.md` exactly 42 lines with L40
  `SUPPLY-SOURCE-FOUND` form + exact CP token + `SLOT-ORDER-PROVEN`
  + `CP-PRESENT: NO` token form as found + 2/4 tokens and L10/L37
  `≤ BOOT` gates, WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS55/STOCKREADY57
  live tokens. Audit path override
  `STOCKSESS56_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stocksess56/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stocksess56-live.log`,
  `logs/phase-stocksess56-git.log`,
  `logs/phase-stocksess56-harness.log`,
  `logs/phase-stocksess56-seed.log`,
  `logs/phase-stocksess56-postclean.log`,
  `logs/phase-stocksess56-cleanup.log`.
- Scratch `tmp/phase-stocksess56/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKSESS56-AUDIT.md`),
`scripts/test-stocksess56.py`, `logs/phase-stocksess56-*.log`.
Execute NOTHING in this lane: no Odin, no heimdall, no device ops.
