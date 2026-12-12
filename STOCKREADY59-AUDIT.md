# STOCKREADY59-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY59. Static only: NO doc edits to `STOCK-READY.md`,
NO device/download ops, NO builds, NO EMULATION/QEMU ever.
Python reads only (`nice -n 10`, ≤60s): text reads, `stat`, listdir
filenames only (no zip/tar reads, no hashing of Downloads files).
Scratch only `tmp/phase-stockready59/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready59-*.log`. Harness
`scripts/test-stockready59.py`. Git read-only only.

READ live: `STOCK-READY.md` (42 lines), `STOCKREADY58-AUDIT.md`
(`RUNBOOK-CURRENT`), `STOCKSESS57-AUDIT.md` (`SPEC-CURRENT`),
`PHONEREADY56-AUDIT.md` (`RUNBOOK-CURRENT`).

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`), sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B), byte-identical to STOCKREADY58/STOCKSESS57 live value.
Live HEAD this lane `48c32e66559a0783056b7e75e84bec406b473792`
(short `48c32e6`); prior
`7564aa7ec437ca04f751583c3fcf84a77c224c98` / `7564aa7` (STOCKREADY58/STOCKSESS57 probe),
`2dd786ee093cd00cbae83662243f9d1343ab0442` / `2dd786e` (STOCKREADY57/STOCKSESS56 probe),
`62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` / `62d86e9` (PHONEREADY54 probe),
`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` / `e3a889c` (earlier probe),
`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` / `675777a` (earlier probe),
`084b8602c93b7afb3c05d294901737e15c15b150` / `084b860` (earlier probe),
`b05a20147283bc93b26ea093abdf3135f4655439` / `b05a201` (earlier probe),
`23b1aab30056216d645b9d2b0308b74334e4c622` / `23b1aab` (earlier probe),
`897e79cd00d160359fec77611728cadb8a8714a5` / `897e79c` (PHONEREADY56 prior probe),
`451ba728982b6820e2fc14e4eb093ed23d8ac89c` / `451ba72` (earlier probe).
`git diff 48c32e6..HEAD`, `git diff 7564aa7..HEAD`, `git diff 2dd786e..HEAD`, `git diff 62d86e9..HEAD`, `git diff e3a889c..HEAD`, `git diff 675777a..HEAD`, `git diff 084b860..HEAD`,
`git diff b05a201..HEAD`, `git diff 23b1aab..HEAD`, `git diff 897e79c..HEAD`, `git diff 451ba72..HEAD` on
`STOCK-READY.md` all empty (live log). Cross-checks:
`STOCKREADY58-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `SPEC-CURRENT`,
`STOCKSESS57-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `RUNBOOK-CURRENT`,
`PHONEREADY56-AUDIT.md` `RUNBOOK-CURRENT` + `48c32e66559a0783056b7e75e84bec406b473792` / `48c32e6`,
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
`STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` + `CP-PRESENT: NO`.
No STALE token found — nothing to quote verbatim as stale.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` (SUPPLY-SOURCE-FOUND token form as found) + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` | CURRENT |
| R2 | Slot map live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` and broader `DL_CP_CSC_ANY_COUNT=0`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS57-AUDIT.md` `SPEC-CURRENT` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines; sha256 live `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` recorded in log | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY58-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `7564aa7ec437ca04f751583c3fcf84a77c224c98` / `7564aa7`; `STOCKSESS57-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `7564aa7`; `PHONEREADY56-AUDIT.md` `RUNBOOK-CURRENT` + `48c32e66559a0783056b7e75e84bec406b473792` / `48c32e6`; live HEAD `48c32e66559a0783056b7e75e84bec406b473792` short `48c32e6`; prior `7564aa7ec437ca04f751583c3fcf84a77c224c98` / `7564aa7`, `2dd786ee093cd00cbae83662243f9d1343ab0442` / `2dd786e`, `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` / `62d86e9`, `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` / `e3a889c`, `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` / `675777a`, `084b8602c93b7afb3c05d294901737e15c15b150` / `084b860`, `b05a20147283bc93b26ea093abdf3135f4655439` / `b05a201`, `23b1aab30056216d645b9d2b0308b74334e4c622` / `23b1aab`, `897e79cd00d160359fec77611728cadb8a8714a5` / `897e79c`, `451ba728982b6820e2fc14e4eb093ed23d8ac89c` / `451ba72` (diffs on `STOCK-READY.md` empty in live log) | CURRENT |

STALE list: none. `RUNBOOK-CURRENT`, not RUNBOOK-STALE.
`STALE: 0` — every checked token above is live verbatim or by
live stat/listdir; no contradictory live token found in
`STOCK-READY.md`, `STOCKREADY58-AUDIT.md`, `STOCKSESS57-AUDIT.md`,
or `PHONEREADY56-AUDIT.md`. No STALE verbatim token to quote.
SUPPLY-SOURCE-FOUND token form as found is the L40 form
`Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`.
SLOT-ORDER-PROVEN token forms as found: L40
`SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` and WEBSTOCK1 verdict
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.

## Harness, seed, logs, cleanup

- `scripts/test-stockready59.py` (stdlib only, `nice -n 10`):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `DL_CP_CSC_ANY_COUNT=0` /
  `slot readiness 2/4`, both `≤ BOOT` gates + heimdall `--BOOT`
  lines, `SPEC-CURRENT`, HEAD `48c32e66559a0783056b7e75e84bec406b473792` /
  `48c32e6`, `7564aa7ec437ca04f751583c3fcf84a77c224c98` /
  `7564aa7`, `2dd786ee093cd00cbae83662243f9d1343ab0442` /
  `2dd786e`, `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` / `62d86e9`,
  `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` /
  `e3a889c`, `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` /
  `675777a`, `084b8602c93b7afb3c05d294901737e15c15b150` /
  `084b860`, `b05a20147283bc93b26ea093abdf3135f4655439` / `b05a201`,
  `23b1aab30056216d645b9d2b0308b74334e4c622` / `23b1aab`,
  `897e79cd00d160359fec77611728cadb8a8714a5` / `897e79c`,
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c` / `451ba72`,
  `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
  `42 lines`, `tmp/phase-stockready59`, `logs/phase-stockready59-*.log`,
  BL/AP zip names + sizes 50958440 / 5853721210) plus
  live checks: `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4
  tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKREADY58/STOCKSESS57/PHONEREADY56
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC filename
  scans count 0 (DXB1 and any-prefix). Audit path override
  `STOCKREADY59_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready59/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready59-live.log`,
  `logs/phase-stockready59-git.log`,
  `logs/phase-stockready59-harness.log`,
  `logs/phase-stockready59-seed.log`,
  `logs/phase-stockready59-postclean.log`,
  `logs/phase-stockready59-cleanup.log`.
- Scratch `tmp/phase-stockready59/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY59-AUDIT.md`),
`scripts/test-stockready59.py`, `logs/phase-stockready59-*.log`.
No edits to `STOCK-READY.md` in this lane.
