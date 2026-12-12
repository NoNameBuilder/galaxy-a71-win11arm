# STOCKSESS3-AUDIT — re-validation of STOCKSESS1 sequence after GUIDE43 supply fold (static only)

Lane STOCKSESS3. Static re-validation only: NO Odin execution, NO
heimdall execution, NO device execution, NO downloads, NO builds, NO
EMULATION/QEMU. Nothing here flashes, clicks, or boots anything.
Python reads only (`nice -n 10`, ≤60s): text reads, `stat`, listdir
names only. Scratch only `tmp/phase-stocksess3/` (seed copy, removed
at end, verified absent). Logs `logs/phase-stocksess3-*.log`. Harness
`scripts/test-stocksess3.py`. No doc edits in this lane.

## Verdict

SPEC-CURRENT

STALE: 0

Every STOCKSESS1 (§§0-5) token checked below still matches live
`STOCK-READY.md` (GUIDE43 L40, 42 lines) / GUIDE43 / WEBSTOCK2
verbatim or by live stat/listdir. The GUIDE43 supply clause is an
addition to L40, not a contradiction: it names where same-package
CP/CSC files can be obtained, while `CP-PRESENT: NO` and
`slot readiness 2/4` are retained verbatim, so STOCKSESS1
`STOP until supplied` (§0, §4) remains accurate — source found is
not files on disk. No STOCKSESS1 `no supply source` wording exists
(searched verbatim this lane: absent); its `NO-EVIDENCE` tokens are
scoped to heimdall `.lz4`/temporal-order/Samsung-guide only, never
to supply. Verdict token `SPEC-CURRENT`, stale count `STALE: 0`.

Sources re-read live this lane: `STOCKSESS1-AUDIT.md` (§§0-5),
`STOCKSESS2-AUDIT.md` (SPEC-CURRENT pre-GUIDE43 baseline),
`GUIDE43-AUDIT.md` (L40 in-place supply token, guide42 still PASS),
`WEBSTOCK2-AUDIT.md` (`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, exact
CP token §1/S2), `STOCK-READY.md` live L40 (42 lines ≤42;
`GUIDE42` cap 42).

## Re-validation table (per STOCKSESS1 token)

| # | STOCKSESS1 claim (§) | Live source quote (verbatim) | Status |
|---|---|---|---|
| T1 | Slot-map verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (§1) | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1`; GUIDE43 retained `SLOT-ORDER-PROVEN` | CURRENT |
| T2 | Slot assignment + wipe/keep (§1): BL→BL, AP→AP, CP→CP, CSC/HOME_CSC→CSC; `CSC erases the phone, HOME_CSC keeps your data` | `STOCK-READY.md:40` `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data` | CURRENT |
| T3 | Assignment map only, not temporal order (§1, §3): `No temporal slot order asserted` | `STOCK-READY.md:40` `No temporal slot order asserted.` (retained verbatim by GUIDE43) | CURRENT |
| T4 | Model + package identity (§0): `SM-A715F` only; `A715FXXSBDXB1 / A715FXXSBDXB1`; `SM-A716*` reject | `STOCK-READY.md:4` `Model must be \`SM-A715F\` only`; `STOCK-READY.md:42` `` `SM-A716*` `` wrong-variant STOP; PDA token repeated in live BL/AP zip names (T5/T6) | CURRENT |
| T5 | BL readiness (§0, §2): `BL-PRESENT: YES`, `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`, 50958440 B | `STOCK-READY.md:40` `BL-PRESENT: YES`; `STOCK-READY.md:30` `BL zip 50958440 bytes`; live stat this lane: `50958440` | CURRENT |
| T6 | AP readiness (§0, §2): `AP-PRESENT: YES`, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, 5853721210 B | `STOCK-READY.md:17-18,30` exact AP name + `5853721210 bytes (fs stat)`; `STOCK-READY.md:40` `AP-PRESENT: YES`; live stat this lane: `5853721210` | CURRENT |
| T7 | CP/CSC absent (§0, §2, §4): `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0` | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO` (retained verbatim by GUIDE43, `files still NOT on disk`); live `~/Downloads` DXB1 CP/CSC scan this lane: 0 hits | CURRENT |
| T8 | CP/CSC user-supply token (§0): `CP/CSC user-supply-needed`; `need same-package CP+CSC files for 4-slot load` | `STOCK-READY.md:40` `need same-package CP+CSC files for 4-slot load` retained; GUIDE43 adds `user download same-package needed` — refines, does not replace, user-supply need | CURRENT |
| T9 | Slot readiness 2/4 + inner entries (§2): `slot readiness 2/4`; `SUPER-PRESENT: YES` `super.img.lz4:4963065115`; `VBMETA-PRESENT: YES` `vbmeta.img.lz4:3339` | `STOCK-READY.md:40` `slot readiness 2/4` unchanged by GUIDE43 (retained verbatim); STOCKZIP1 super/vbmeta tokens unchanged via STOCKSESS2 T9 | CURRENT |
| T10 | Odin on Windows only (§3): `Odin fact (Windows only`; Odin `.lz4` mechanics UNKNOWN | `STOCK-READY.md:40` `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1)`; `STOCK-READY.md:38` `Odin's internal \`.lz4\` mechanics: UNKNOWN` | CURRENT |
| T11 | Heimdall #502, no heimdall AP step (§3): `https://github.com/Benjamin-Dobell/Heimdall/issues/502`, `You can't send the compressed file to the device`, `NO-EVIDENCE` (heimdall `.lz4` only), no `--AP` token / AP slot | `STOCK-READY.md:38` `no \`--AP\` token / AP slot` + #502 URL + maintainer quote; `NO-EVIDENCE` scope is heimdall route, not supply source | CURRENT |
| T12 | STOP branches (§0, §4): CP/CSC absent → STOP `STOP until supplied`; version/wrong-variant → STOP; CSC vs HOME_CSC undecided → STOP | `STOCK-READY.md:40` still `need same-package CP+CSC files for 4-slot load` + `CP-PRESENT: NO`; WEBSTOCK2 §3 `STOP until a re-census lane confirms \`CP-PRESENT: YES\`` / `STOCKSESS1 §0 remains unsatisfied until then`; `STOCK-READY.md:42` `STOP: wrong-variant AP` | CURRENT |
| T13 | `≤ BOOT` gates preserved, not Odin steps (preamble, §6) | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP`; `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` | CURRENT |
| T14 | `STOCK-READY.md` 42 lines, GUIDE42 L40 tokens retained (§6, preamble `GUIDE42 L40 current, 42 lines`) | Live 42 lines ≤42; GUIDE43: L40 replaced 1→1, `42 lines post-edit, cap OK`, retained `need same-package CP+CSC files for 4-slot load` so `scripts/test-guide42.py` → rc0 PASS (GUIDE43 harness results, guide42 still PASS, NOT edited) | CURRENT |
| T15 | NEW GUIDE43 supply clause (no STOCKSESS1 counterpart — addition only): supply source now in L40 | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md:19` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, S2 exact CP token L63 | CURRENT (additive) |
| T16 | §5 words-only post-restore + gaps (§3, §5): no Windows boot attempt in this stock session; temporal/Odin-`.lz4`/Samsung-guide `NO-EVIDENCE` | No live source contradicts §5; L38/L40 UNKNOWN + `No temporal slot order asserted` retained; GUIDE43/WEBSTOCK2 change supply only, not §5 | CURRENT |

Checks mandated for this lane, mapped: supply-source now in L40?
YES (T15, exact form token above). STOP-until-supplied still
accurate given source-found-but-files-absent? YES (T7, T8, T12:
`CP-PRESENT: NO` + `slot readiness 2/4` retained, live Downloads
scan 0, WEBSTOCK2 §3 STOP-until-re-census). Readiness 2/4
unchanged? YES (T9). STALE tokens: none — no STOCKSESS1 token
claims `no supply source` / `SUPPLY-SOURCE-NOT-FOUND`; the only
proximate wording (`CP/CSC user-supply-needed`,
`map-proven-but-files-ABSENT`, `STOP until supplied`) describes
files-on-disk state, still true. `GUIDE42 L40 current` in the
STOCKSESS1 preamble is provenance for the retained tokens (T14):
line count and retained token text unchanged, guide42 harness
still PASS per GUIDE43 — not a STALE operational token.

## Harness, seed, logs, cleanup

- `scripts/test-stocksess3.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`SPEC-CURRENT` / `STALE: 0`,
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `SLOT-ORDER-PROVEN`,
  `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, exact CP/CSC/HOME_CSC
  `.tar.md5` tokens, full BL/AP zip names + sizes 50958440 /
  5853721210, `CP-PRESENT: NO` / `CSC-PRESENT: NO` /
  `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0`,
  `CP/CSC user-supply-needed`,
  `need same-package CP+CSC files for 4-slot load`,
  `user download same-package needed`, slot-map + wipe/keep
  tokens, `SUPER-PRESENT: YES` / `super.img.lz4:4963065115`,
  `VBMETA-PRESENT: YES` / `vbmeta.img.lz4:3339`,
  `Odin fact (Windows only` + #502 tokens, STOP branch tokens,
  `≤ BOOT` gates, GUIDE42/GUIDE43 + 42 lines) plus live checks:
  BL/AP zip stat sizes in `~/Downloads/`, Downloads CP/CSC DXB1
  scan count 0, `STOCK-READY.md` exactly 42 lines with L40
  `SUPPLY-SOURCE-FOUND` form + exact CP token + `SLOT-ORDER-PROVEN`
  + 2/4 tokens and L10/L37 `≤ BOOT` gates, WEBSTOCK1/WEBSTOCK2/
  GUIDE43 live tokens. Audit path override
  `STOCKSESS3_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stocksess3/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stocksess3-harness.log`,
  `logs/phase-stocksess3-seed.log`,
  `logs/phase-stocksess3-postclean.log`,
  `logs/phase-stocksess3-cleanup.log`.
- Scratch `tmp/phase-stocksess3/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKSESS3-AUDIT.md`),
`scripts/test-stocksess3.py`, `logs/phase-stocksess3-*.log`.
Execute NOTHING in this lane: no Odin, no heimdall, no device ops.
