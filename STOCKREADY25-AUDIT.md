# STOCKREADY25-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY25. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO builds, NO
EMULATION/QEMU ever. Python reads only (`nice -n 10`, ≤60s): text
reads, `stat`, listdir filenames only (no zip/tar reads, no hashing
of Downloads files).
Scratch only `tmp/phase-stockready25/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready25-*.log`. Harness
`scripts/test-stockready25.py`. Git read-only only.

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`), GUIDE43 L40 supply
fold intact. L40 supply tokens, slot map, `≤ BOOT` gates, and
CP/CSC-absent/2-of-4 claims all match live sources and live
`~/Downloads/` stat/listdir filenames only this lane. No STALE token
found — nothing to quote verbatim as stale. Cross-checks:
`STOCKREADY24-AUDIT.md` verdict `RUNBOOK-CURRENT`
@`8418d2bc6359b623c503d46559228c1565f6ea1f` (short `8418d2b`, also
`STALE: 0` there; prior `ae81de85c30e2a5265484745f43c100df4dfb82a` /
`ae81de8` retained there),
`STOCKSESS24-AUDIT.md` verdict `SPEC-CURRENT`
@`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (short `ee6509f`, also
`STALE: 0` there; prior `8418d2bc6359b623c503d46559228c1565f6ea1f` /
`8418d2b` retained there),
`PHONEREADY23-AUDIT.md` verdict `RUNBOOK-CURRENT`
@`8418d2bc6359b623c503d46559228c1565f6ea1f` (short `8418d2b`),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
Live HEAD measured this lane `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`
(short `ee6509f`); prior HEAD retained
`8418d2bc6359b623c503d46559228c1565f6ea1f` / `8418d2b`,
`ae81de85c30e2a5265484745f43c100df4dfb82a` / `ae81de8`,
`4481fe66e71a1f7cd4d0548ef80120da930c76ce` / `4481fe6`,
`5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` / `5fa9171`,
`7239865004e928306c729bdf495ce47e1eb37e12` / `7239865`.
`git diff ee6509f HEAD`, `git diff 8418d2b HEAD`,
`git diff ae81de8 HEAD`, `git diff 4481fe6 HEAD`,
`git diff 7239865 HEAD`, `git diff 96d31c0 HEAD`,
`git diff 5fa9171 HEAD`, `git diff 3a13fea HEAD`,
`git diff 329b31e HEAD`, `git diff 2833b38 HEAD`
on `STOCK-READY.md` are empty (live log).
Live `STOCK-READY.md` sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B, 42 lines), byte-identical to STOCKREADY24 live value.
Prior heads retained:
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` / `ee6509f`,
`8418d2bc6359b623c503d46559228c1565f6ea1f` / `8418d2b`,
`ae81de85c30e2a5265484745f43c100df4dfb82a` / `ae81de8`,
`4481fe66e71a1f7cd4d0548ef80120da930c76ce` / `4481fe6`,
`5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` / `5fa9171`,
`7239865004e928306c729bdf495ce47e1eb37e12` / `7239865`,
`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` / `96d31c0`,
`3a13fea440d8c50295ae8aafbf9112c0821d7a5f` / `3a13fea`,
`329b31ec857478b29510eb0e336f76d547dc5f0b` / `329b31e`,
`2833b38d51106d1894d5cb548f5fa50b9e0f9c24` / `2833b38`,
`afac6fd4f94dd2ead073879c58c213d6e3fff67b` / `afac6fd`,
`67566c6d297be3c4ddb700d1294692d533bcf411` / `67566c6`,
`4eb0bd0302050585f76168a26bdf5b7940336770` / `4eb0bd0`,
`977939417929662d845c80a97eacc12ce922d913` / `9779394`,
`010b8177d0ba24b3c1a23accaa5e1540a7774f51` / `010b817`,
`734e6ab1271e2e0bb0a49171027612666fdbaa8d` / `734e6ab`,
`d89975f1b3abdb7c7eabf63c33137f122be85991` / `d89975f`,
`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` / `6ba012e`,
`f126b665e9719c4106ae0d35727b0cf772b92724` / `f126b66`,
`81a61ef697866bde912abf4cabe3df993bfe2d26` / `81a61ef`,
`8f7c5182865b59b64c8642c014e6b6817e86bc23` / `8f7c518`,
`fd10e1ea54a120cda0bdddc00d653707e3d911b4` / `fd10e1e`,
`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` / `c10d4bc`.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply tokens live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`, form as found: `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` | CURRENT |
| R2 | Slot map BL/AP/CP/CSC live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`, and broader `DL_CP_CSC_ANY_COUNT=0`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS24-AUDIT.md` `SPEC-CURRENT` @`ee6509f` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines; sha256 live `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` recorded in log | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY24-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `8418d2bc6359b623c503d46559228c1565f6ea1f` + `8418d2b` + retained `ae81de85c30e2a5265484745f43c100df4dfb82a` + `ae81de8`; `STOCKSESS24-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` + `ee6509f`; `PHONEREADY23-AUDIT.md` `RUNBOOK-CURRENT` + `SUPPLY-SOURCE-FOUND` + `8418d2bc6359b623c503d46559228c1565f6ea1f` + `8418d2b` (PHONE-READY supply tokens live there, not a STOCK-READY claim); `STOCKZIP1-AUDIT.md` `CP-PRESENT: NO` + `DL_CP_CSC_DXB1_COUNT=0` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; live HEAD `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` short `ee6509f` (prior `8418d2b`, `ae81de8`, `4481fe6`, `5fa9171`, `7239865`, `96d31c0`, `3a13fea`, `329b31e`, `2833b38`, `afac6fd`, `67566c6`, `4eb0bd0`, `9779394`, `010b817`, `734e6ab`, `d89975f`, `6ba012e`, `f126b66`, `81a61ef`, `8f7c518`, `fd10e1e`, `c10d4bc` diffs on `STOCK-READY.md` empty for measured subset in live log) | CURRENT |

STALE list: none. `RUNBOOK-CURRENT`, not RUNBOOK-STALE.
`STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKREADY24-AUDIT.md`, `STOCKSESS24-AUDIT.md`,
`PHONEREADY23-AUDIT.md`, `WEBSTOCK2-AUDIT.md`, `STOCKZIP1-AUDIT.md`,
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

- `scripts/test-stockready25.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `DL_CP_CSC_ANY_COUNT=0` /
  `slot readiness 2/4`, both `≤ BOOT` gates + heimdall `--BOOT`
  lines, `SPEC-CURRENT`,
  `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` / `ee6509f`,
  `8418d2bc6359b623c503d46559228c1565f6ea1f` / `8418d2b`,
  `ae81de85c30e2a5265484745f43c100df4dfb82a` / `ae81de8`,
  `4481fe66e71a1f7cd4d0548ef80120da930c76ce` / `4481fe6`,
  `5fa9171aa4d9dcf7eb2c8fa500d73356ee19979e` / `5fa9171`,
  `7239865004e928306c729bdf495ce47e1eb37e12` / `7239865`,
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` / `96d31c0`,
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` / `3a13fea`,
  `329b31ec857478b29510eb0e336f76d547dc5f0b` / `329b31e`,
  `2833b38d51106d1894d5cb548f5fa50b9e0f9c24` / `2833b38`,
  `afac6fd4f94dd2ead073879c58c213d6e3fff67b` / `afac6fd`,
  `67566c6d297be3c4ddb700d1294692d533bcf411` / `67566c6`,
  `4eb0bd0302050585f76168a26bdf5b7940336770` / `4eb0bd0`,
  `977939417929662d845c80a97eacc12ce922d913` / `9779394`,
  `010b8177d0ba24b3c1a23accaa5e1540a7774f51` / `010b817`,
  `734e6ab1271e2e0bb0a49171027612666fdbaa8d` / `734e6ab`,
  `d89975f1b3abdb7c7eabf63c33137f122be85991` / `d89975f`,
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` / `6ba012e`,
  `f126b665e9719c4106ae0d35727b0cf772b92724` / `f126b66`,
  `81a61ef697866bde912abf4cabe3df993bfe2d26` / `81a61ef`,
  `8f7c5182865b59b64c8642c014e6b6817e86bc23` / `8f7c518`,
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` / `fd10e1e`,
  `c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` / `c10d4bc`,
  `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
  `42 lines`, BL/AP zip names + sizes 50958440 / 5853721210) plus
  live checks: `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4
  tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS24/STOCKREADY24/PHONEREADY23
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC filename
  scans count 0 (DXB1 and any-prefix). Audit path override
  `STOCKREADY25_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready25/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready25-live.log`,
  `logs/phase-stockready25-harness.log`,
  `logs/phase-stockready25-seed.log`,
  `logs/phase-stockready25-postclean.log`,
  `logs/phase-stockready25-cleanup.log`.
- Scratch `tmp/phase-stockready25/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY25-AUDIT.md`),
`scripts/test-stockready25.py`, `logs/phase-stockready25-*.log`.
No edits to `STOCK-READY.md` in this lane.
