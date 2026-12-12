# STOCKSESS24-AUDIT — re-validation of STOCKSESS1 sequence at current HEAD (static only)

Lane STOCKSESS24. Static re-validation only: NO Odin execution, NO
heimdall execution, NO device execution, NO downloads, NO builds, NO
EMULATION/QEMU. Nothing here flashes, clicks, or boots anything.
Python reads only (`nice -n 10`, ≤60s): text reads, `stat`, listdir
names only. Scratch only `tmp/phase-stocksess24/` (seed copy, removed
at end, verified absent). Logs `logs/phase-stocksess24-*.log`. Harness
`scripts/test-stocksess24.py`. Git read-only only. No doc edits in
this lane.

## Verdict

SPEC-CURRENT

STALE: 0

Re-validated at current HEAD `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`
(short `ee6509f`; prior `8418d2bc6359b623c503d46559228c1565f6ea1f` / `8418d2b` retained below)
against live working-tree sources. Every STOCKSESS1 (§§0-5) token
checked below still matches live `STOCK-READY.md` (GUIDE43 L40,
42 lines) / WEBSTOCK1 / WEBSTOCK2 / STOCKZIP1 verbatim or by live
stat/listdir. Cross-checks read live this lane: `STOCKSESS23-AUDIT.md`
verdict `SPEC-CURRENT` at HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a`
(short `ae81de8`, also `STALE: 0` there),
`STOCKREADY24-AUDIT.md` verdict `RUNBOOK-CURRENT` at HEAD
`8418d2bc6359b623c503d46559228c1565f6ea1f` (short `8418d2b`, also
`STALE: 0` there; prior `ae81de85c30e2a5265484745f43c100df4dfb82a` /
`ae81de8` retained there),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`. No STALE token found
— nothing to quote verbatim as stale. Source-found is not
files-on-disk: `CP-PRESENT: NO` (form as found, below) and
`slot readiness 2/4` are retained verbatim in live L40, so
STOCKSESS1 `STOP until supplied` (§0, §4) remains accurate.
Live `STOCK-READY.md` sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B, 42 lines), byte-identical to STOCKSESS23/STOCKREADY24 live
value. `git diff ae81de8 HEAD`, `git diff 8418d2b HEAD`, `git diff ee6509f HEAD`,
`git diff 455ac0a HEAD`, `git diff 4481fe6 HEAD`,
`git diff 7239865 HEAD`, `git diff 96d31c0 HEAD`,
`git diff 5fa9171 HEAD`, `git diff 3a13fea HEAD`,
`git diff 329b31e HEAD`, `git diff 2833b38 HEAD`
on `STOCK-READY.md` / `WEBSTOCK1-AUDIT.md` / `WEBSTOCK2-AUDIT.md` /
`STOCKZIP1-AUDIT.md` / `STOCKSESS1-AUDIT.md` / `STOCKSESS23-AUDIT.md` /
`STOCKREADY24-AUDIT.md` are empty (live log).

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
| T13 | `STOCK-READY.md` 42 lines, GUIDE42 L40 tokens retained (§6 preamble `GUIDE42 L40 current, 42 lines`) | Live 42 lines ≤42; `42 lines` cap OK; L40 GUIDE43 fold retained `need same-package CP+CSC files for 4-slot load` so `scripts/test-guide42.py` tokens retained per GUIDE43 (not edited here); cross-check `STOCKREADY24-AUDIT.md` `RUNBOOK-CURRENT` | CURRENT |
| T14 | §5 words-only post-restore + gaps (§3, §5): no Windows boot attempt in this stock session; temporal/Odin-`.lz4`/Samsung-guide `NO-EVIDENCE` | No live source contradicts §5; L38/L40 UNKNOWN + `No temporal slot order asserted` retained; WEBSTOCK2/GUIDE43 change supply only, not §5 | CURRENT |

Mandated checks mapped: slot map live? YES (T1, T2). LZ4
unsupported #502 live? YES (T9). Odin-Windows-only live? YES (T8).
CP/CSC absent claim live? YES — `CP-PRESENT: NO` form as found in
live `STOCK-READY.md:40`, `STOCKZIP1-AUDIT.md`, and live Downloads
scan `DL_CP_CSC_DXB1_COUNT=0` (T5). Supply-source addition (T7,
token `SUPPLY-SOURCE-FOUND` form as found in L40) does not falsify
absence: files still NOT on disk, readiness still `slot readiness
2/4`. STALE tokens: none — no STOCKSESS1 token claims no supply
source; its proximate wording (`CP/CSC user-supply-needed`,
`map-proven-but-files-ABSENT`, `STOP until supplied`) describes
files-on-disk state, still true. `GUIDE42 L40 current` in the
STOCKSESS1 preamble is provenance for retained tokens (T13): line
count and retained token text unchanged — not a STALE operational
token.

Prior heads retained: `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`, `ee6509f`,
`8418d2bc6359b623c503d46559228c1565f6ea1f`, `8418d2b`,
`455ac0a32fe78e7f2d379f28f5c4575b286f9230`, `455ac0a`,
`ae81de85c30e2a5265484745f43c100df4dfb82a`, `ae81de8`,
`4481fe66e71a1f7cd4d0548ef80120da930c76ce`, `4481fe6`,
`5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e`, `5fa9171`,
`7239865004e928306c729bdf495ce47e1eb37e12`, `7239865`,
`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, `96d31c0`,
`3a13fea440d8c50295ae8aafbf9112c0821d7a5f`, `3a13fea`,
`329b31ec857478b29510eb0e336f76d547dc5f0b`, `329b31e`,
`2833b38d51106d1894d5cb548f5fa50b9e0f9c24`, `2833b38`,
`afac6fd4f94dd2ead073879c58c213d6e3fff67b`, `afac6fd`,
`67566c6d297be3c4ddb700d1294692d533bcf411`, `67566c6`,
`4eb0bd0302050585f76168a26bdf5b7940336770`, `4eb0bd0`,
`977939417929662d845c80a97eacc12ce922d913`, `9779394`,
`010b8177d0ba24b3c1a23accaa5e1540a7774f51`, `010b817`,
`734e6ab1271e2e0bb0a49171027612666fdbaa8d`, `734e6ab`,
`d89975f1b3abdb7c7eabf63c33137f122be85991`, `d89975f`,
`fd10e1ea54a120cda0bdddc00d653707e3d911b4`, `fd10e1e`,
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`, `6ba012e`,
`f126b665e9719c4106ae0d35727b0cf772b92724`, `f126b66`,
`81a61ef697866bde912abf4cabe3df993bfe2d26`, `81a61ef`,
`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`, `c10d4bc`,
`de3948362bd730439c2c831342b6714c22606d04`, `de39483`,
`8f7c5182865b59b64c8642c014e6b6817e86bc23`, `8f7c518`,
`a98e535f2469e7af21b3d5e37414e3c68392b586`, `a98e535`,
`32c1a8d8a76c0588da8f17704df887df88386cb4`, `32c1a8d`,
`43107844183c2db253e5dc80dbba13461bbedc7f`, `4310784`,
`d6082534691f6b80a3ef6f6f07087d28ff6b56cb`, `d608253`,
`833de04f4028ba68b1c5e0a9177dd7489f63cb5b`, `833de04`,
`cc38b5bb577b829aeac3ee33512d49beff0aa393`, `cc38b5b`,
`e2f0f378e48cb02227fdeff5a667e41b9a825358`, `e2f0f37`,
`d8f87e528cec20dd158bd5cbac672e2c0bd57567`, `d8f87e5`,
`88539c51d96bc075d0d8d3593b4fab2a32d5b63c`, `88539c5`,
`c0e2c639188cbcc371b5e4228f37469c50739356`, `c0e2c63`,
`8c766bfb89689084da9d1e55b34c3a530088ac76`, `8c766bf`,
`81c31db69e1547977e41dd4fb9ef935fbd3b32f3`, `81c31db`,
`a1ac6c99`, `1012d92`.

## Harness, seed, logs, cleanup

- `scripts/test-stocksess24.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`SPEC-CURRENT` / `STALE: 0`,
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `SLOT-ORDER-PROVEN`,
  `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, exact CP/CSC/HOME_CSC
  `.tar.md5` tokens, full BL/AP zip names + sizes 50958440 /
  5853721210, `CP-PRESENT: NO` / `CSC-PRESENT: NO` /
  `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0` /
  `DL_CP_CSC_ANY_COUNT=0`,
  `CP/CSC user-supply-needed`,
  `need same-package CP+CSC files for 4-slot load`,
  `user download same-package needed`, slot-map + wipe/keep
  tokens, `SUPER-PRESENT: YES` / `super.img.lz4:4963065115`,
  `VBMETA-PRESENT: YES` / `vbmeta.img.lz4:3339`,
  `Odin fact (Windows only` + `Odin on Windows` + #502 tokens,
  STOP branch tokens, `≤ BOOT` gates, GUIDE42/GUIDE43 + 42 lines,
  `RUNBOOK-CURRENT`,
  `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` / `ee6509f` /
  `8418d2bc6359b623c503d46559228c1565f6ea1f` / `8418d2b` /
  `455ac0a32fe78e7f2d379f28f5c4575b286f9230` / `455ac0a` /
  `ae81de85c30e2a5265484745f43c100df4dfb82a` / `ae81de8` /
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce` / `4481fe6` /
  `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` / `5fa9171` /
  `7239865004e928306c729bdf495ce47e1eb37e12` / `7239865` /
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` / `96d31c0` /
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` / `3a13fea` /
  `329b31ec857478b29510eb0e336f76d547dc5f0b` / `329b31e` /
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` / `2833b38` /
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` / `afac6fd` /
  `67566c6d297be3c4ddb700d1294692d533bcf411` / `67566c6` /
  `4eb0bd0302050585f76168a26bdf5b7940336770` / `4eb0bd0` /
  `977939417929662d845c80a97eacc12ce922d913` / `9779394` /
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` / `010b817` /
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d` / `734e6ab` /
  `d89975f1b3abdb7c7eabf63c33137f122be85991` / `d89975f` /
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` / `fd10e1e` /
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` / `6ba012e` /
  `f126b665e9719c4106ae0d35727b0cf772b92724` / `f126b66` /
  `81a61ef697866bde912abf4cabe3df993bfe2d26` / `81a61ef` /
  `8f7c5182865b59b64c8642c014e6b6817e86bc23` / `8f7c518` /
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` / `fd10e1e` /
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` / `c10d4bc` /
  `de3948362bd730439c2c831342b6714c22606d04` / `de39483` /
  `8f7c5182865b59b64c8642c014e6b6817e86bc23` / `8f7c518` /
  `a98e535f2469e7af21b3d5e37414e3c68392b586` /
  `a98e535` / `32c1a8d8a76c0588da8f17704df887df88386cb4` /
  `32c1a8d` / `43107844183c2db253e5dc80dbba13461bbedc7f` /
  `4310784` / `d6082534691f6b80a3ef6f6f07087d28ff6b56cb` /
  `d608253` / `833de04f4028ba68b1c5e0a9177dd7489f63cb5b` /
  `833de04` / `cc38b5bb577b829aeac3ee33512d49beff0aa393` /
  `cc38b5b` / `e2f0f378e48cb02227fdeff5a667e41b9a825358` / `e2f0f37` /
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` / `d8f87e5` /
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` /
  `88539c5` / `c0e2c639188cbcc371b5e4228f37469c50739356` /
  `c0e2c63` / `8c766bfb89689084da9d1e55b34c3a530088ac76` / `8c766bf` /
  `81c31db` / `81c31db69e1547977e41dd4fb9ef935fbd3b32f3`) plus live
  checks: BL/AP zip stat sizes in `~/Downloads/`, Downloads CP/CSC
  DXB1 scan count 0, `STOCK-READY.md` exactly 42 lines with L40
  `SUPPLY-SOURCE-FOUND` form + exact CP token + `SLOT-ORDER-PROVEN`
  + `CP-PRESENT: NO` form as found + 2/4 tokens and L10/L37
  `≤ BOOT` gates, WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS22/STOCKREADY22
  /STOCKSESS23/STOCKREADY24 live tokens. Audit path override
  `STOCKSESS24_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stocksess24/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stocksess24-live.log`,
  `logs/phase-stocksess24-harness.log`,
  `logs/phase-stocksess24-seed.log`,
  `logs/phase-stocksess24-postclean.log`,
  `logs/phase-stocksess24-cleanup.log`.
- Scratch `tmp/phase-stocksess24/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKSESS24-AUDIT.md`),
`scripts/test-stocksess24.py`, `logs/phase-stocksess24-*.log`.
Execute NOTHING in this lane: no Odin, no heimdall, no device ops.
