# STOCKSESS2-AUDIT — re-validation of STOCKSESS1 stock-restore sequence (static only)

Lane STOCKSESS2. Static re-validation only: NO Odin execution, NO
heimdall execution, NO device execution, NO downloads, NO builds, NO
EMULATION/QEMU. Nothing here flashes, clicks, or boots anything.
Python reads only (`nice -n 10`, ≤60s): text reads, `stat`, listdir
names only. Scratch only `tmp/phase-stocksess2/` (seed copy, removed
at end, verified absent). Logs `logs/phase-stocksess2-*.log`. Harness
`scripts/test-stocksess2.py`. No doc edits in this lane.

## Verdict

SPEC-CURRENT

STALE: 0

Every STOCKSESS1 (§§0-5) token checked below still matches a live
source verbatim or by live stat/listdir. No token is flagged STALE.
Verdict token `SPEC-CURRENT`, stale count `STALE: 0`.

Sources re-read live this lane: `STOCKSESS1-AUDIT.md` (§§0-5),
`WEBSTOCK1-AUDIT.md` (slot map §2, Heimdall `.lz4` `NO-EVIDENCE` §3,
CP/CSC file gap §4), `STOCKZIP1-AUDIT.md` (BL 50958440B, AP
5853721210B, CP/CSC NO), `STOCK-READY.md` live (GUIDE42 L40, cap 42),
`RELEASE25-AUDIT.md` (G7 refined token) — plus supporting live reads
`GUIDE42-AUDIT.md` and `acpi/HANGSYNTH28-AUDIT.md` for the cap pin
and the `CP/CSC user-supply-needed` rollback token STOCKSESS1 cites.

## Re-validation table (per STOCKSESS1 token)

| # | STOCKSESS1 claim (§) | Live source quote (verbatim) | Status |
|---|---|---|---|
| T1 | Slot-map verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (§1, §3) | `WEBSTOCK1-AUDIT.md:10` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; `STOCKZIP1-AUDIT.md:9-10` `` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` `` | CURRENT |
| T2 | Slot assignment + wipe/keep (§1): BL→BL, AP→AP, CP→CP, CSC/HOME_CSC→CSC; `CSC erases the phone, HOME_CSC keeps your data` | `WEBSTOCK1-AUDIT.md:50-52` `"Load each file into its slot" / "BL, AP and CP go into the slots with the same names. For the CSC slot, pick one: CSC erases the phone, HOME_CSC keeps your data."`; map `WEBSTOCK1-AUDIT.md:53` `BL→BL slot; AP→AP slot; CP→CP slot; CSC or HOME_CSC→CSC slot.`; live fold `STOCK-READY.md:40` `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot` | CURRENT |
| T3 | Assignment map only, not temporal order (§1, §3) | `WEBSTOCK1-AUDIT.md:151-152` `No temporal loading order is claimed by any source and none is asserted here.`; exact phrase live at `STOCK-READY.md:40` `No temporal slot order asserted.` | CURRENT |
| T4 | Model + package identity (§0): `SM-A715F` only; `A715FXXSBDXB1 / A715FXXSBDXB1` | `STOCK-READY.md:4` `Model must be \`SM-A715F\` only. No other model.`; `STOCK-READY.md:42` `` `SM-A715F` only. Reject different PDA build, region, or revision token ``; repeated PDA token in live BL/AP zip names (T5/T6) | CURRENT |
| T5 | BL readiness (§0, §2): `BL-PRESENT: YES`, `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`, 50958440 B in `~/Downloads/` | `STOCKZIP1-AUDIT.md:13` `` `BL-PRESENT: YES` ``; `STOCKZIP1-AUDIT.md:51` size `50958440` for that exact zip; `STOCK-READY.md:30` `BL zip 50958440 bytes`; live stat this lane: `50958440` | CURRENT |
| T6 | AP readiness (§0, §2): `AP-PRESENT: YES`, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, 5853721210 B in `~/Downloads/` | `STOCKZIP1-AUDIT.md:14` `` `AP-PRESENT: YES` ``; `STOCKZIP1-AUDIT.md:52` size `5853721210`; `STOCK-READY.md:17-18` exact AP name + path; `STOCK-READY.md:30` `AP zip size on disk: 5853721210 bytes (fs stat)`; live stat this lane: `5853721210` | CURRENT |
| T7 | CP/CSC absent (§0, §2, §4): `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0` | `STOCKZIP1-AUDIT.md:15-17` `` `CP-PRESENT: NO` `` / `` `CSC-PRESENT: NO` `` / `` `HOME_CSC-PRESENT: NO` ``; `STOCKZIP1-AUDIT.md:86` `` `DL_CP_CSC_DXB1_COUNT=0` ``; `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads` DXB1 CP/CSC scan this lane: 0 hits | CURRENT |
| T8 | CP/CSC user-supply token (§0): `CP/CSC user-supply-needed`; `need same-package CP+CSC files for 4-slot load` | `acpi/HANGSYNTH28-AUDIT.md:14,33` `` `CP/CSC user-supply-needed` ``; `acpi/HANGSYNTH28-AUDIT.md:221-222` `map-proven-but-files-ABSENT — \`CP/CSC user-supply-needed\``; `STOCK-READY.md:40` `need same-package CP+CSC files for 4-slot load` | CURRENT |
| T9 | Slot readiness 2/4 + inner entries (§2): `slot readiness 2/4`; `SUPER-PRESENT: YES` `super.img.lz4:4963065115` (AP entry 10); `VBMETA-PRESENT: YES` `vbmeta.img.lz4:3339` (AP entry 7, BL entry 21) | `STOCK-READY.md:40` `slot readiness 2/4`; `STOCKZIP1-AUDIT.md:172` `` `SUPER-PRESENT: YES` — `super.img.lz4:4963065115`, AP entry 10 ``; `STOCKZIP1-AUDIT.md:174-175` `` `VBMETA-PRESENT: YES` — `vbmeta.img.lz4:3339` AP entry 7 and BL entry 21 `` | CURRENT |
| T10 | Odin on Windows only (§3): route token + packaged AP tar via Odin; Odin `.lz4` mechanics UNKNOWN | `STOCK-READY.md:40` `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1)`; `STOCK-READY.md:38` `full stock AP restore via Odin on Windows consuming the AP tar as packaged`; `STOCK-READY.md:38` `Odin's internal \`.lz4\` mechanics: UNKNOWN` | CURRENT |
| T11 | Heimdall #502, no heimdall AP step (§3): issue #502, maintainer quote, `NO-EVIDENCE`, no `--AP` token / AP slot | `STOCK-READY.md:38` `no \`--AP\` token / AP slot` + `https://github.com/Benjamin-Dobell/Heimdall/issues/502` + `"You can't send the compressed file to the device"`; `WEBSTOCK1-AUDIT.md:158` `NO-EVIDENCE` (packaged `.lz4` AP tar); `WEBSTOCK1-AUDIT.md:165` `"You can't send the compressed file to the device, but it could be automatically extracted on-the-fly by heimdall"` | CURRENT |
| T12 | STOP branches (§0, §4): CP/CSC absent → STOP; version/wrong-variant → STOP; CSC vs HOME_CSC undecided → STOP | `STOCK-READY.md:40` `need same-package CP+CSC files for 4-slot load` (no partial load until supplied); `STOCK-READY.md:42` `STOP: wrong-variant AP (5G/other model, e.g. \`SM-A716*\`) must not be used.`; `STOCK-READY.md:40` `CSC erases the phone, HOME_CSC keeps your data.` (pick-one consequence at `WEBSTOCK1-AUDIT.md:51-52`) | CURRENT |
| T13 | `≤ BOOT` gates preserved, not Odin steps (§0 preamble, §6) | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash`; `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash` | CURRENT |
| T14 | GUIDE42 L40 + cap 42 (`STOCK-READY.md` 42 lines, L40 current) | `GUIDE42-AUDIT.md:11-13` `` `scripts/test-stockready.py` asserts `<=42` lines `` / `42 lines post-edit, cap OK`; `GUIDE42-AUDIT.md:53` `42 lines ≤42`; live `STOCK-READY.md` this lane: 42 lines, L40 = `Odin fact (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1)` … `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load. No temporal slot order asserted.` | CURRENT |
| T15 | RELEASE25 G7 refined token (G7 `STILL-BLOCKED` carried, no new G7 census/refinement; STOCKSESS1 preamble) | `RELEASE25-AUDIT.md:142` G7 row `\| G7 \| \`STILL-BLOCKED\` \|`; `RELEASE25-AUDIT.md:222-225` `G7: not newly refined (SHAFIX49/HEALTH46/STATUS32 restate the RELEASE23-counted STOCKZIP1 census and RELEASE24-stated GUIDE42 fold in \`STOCK-READY.md\` L40 only` … `` `CP-PRESENT: NO` 0 unchanged) ``; summary `BLOCKER-REFINED: 1` is the G5 hangsynth25 sub-blocker, not G7 | CURRENT |
| T16 | §5 words-only post-restore + gaps (§3, §5): no Windows boot attempt in this stock session; temporal order / Odin `.lz4` mechanics / Samsung-official guide `NO-EVIDENCE` | `STOCK-READY.md:38` Odin `.lz4` mechanics `UNKNOWN — not claimed here`; `WEBSTOCK1-AUDIT.md:151-152` no temporal order claimed; `WEBSTOCK1-AUDIT.md:39-40` `No Samsung-official Odin slot guide was found in this lane`; §5 rule is STOCKSESS1's own sequencing (no live source contradicts it) | CURRENT |

Notes on T3 wording: STOCKSESS1 §1 quotes `No temporal slot order asserted.`
That exact phrase is live verbatim at `STOCK-READY.md:40` (which folds
the WEBSTOCK1 map); WEBSTOCK1's own twin wording is at L151-152 above.
Both live, same meaning — not stale.

Checks mandated for this lane, mapped: slot map live source (T1-T3);
readiness sizes/names (T5, T6, T9); CP/CSC absent + user-supply token
(T7, T8); Odin-Windows-only (T10); heimdall #502 token (T11); STOP
branches (T12, T13). All CURRENT.

## Harness, seed, logs, cleanup

- `scripts/test-stocksess2.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`
  SLOT-ORDER-PROVEN token, full BL/AP zip names + sizes 50958440 /
  5853721210, `CP-PRESENT: NO` / `CSC-PRESENT: NO` /
  `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0`,
  `CP/CSC user-supply-needed`, `need same-package CP+CSC files for 4-slot load`,
  slot-map + wipe/keep tokens, `SUPER-PRESENT: YES` /
  `super.img.lz4:4963065115`, `VBMETA-PRESENT: YES` /
  `vbmeta.img.lz4:3339`, Odin-on-Windows + #502 tokens, STOP branch
  tokens, GUIDE42 cap-42 tokens, RELEASE25 G7 tokens, verdict
  `SPEC-CURRENT` / `STALE: 0`) plus live checks: BL/AP zip stat
  sizes in `~/Downloads/`, Downloads CP/CSC DXB1 scan count 0,
  `STOCK-READY.md` exactly 42 lines with L40 tokens and L10/L37
  `≤ BOOT` gates, WEBSTOCK1 verdict token, STOCKZIP1 size/CP tokens,
  RELEASE25 G7 `STILL-BLOCKED` token. Audit path override
  `STOCKSESS2_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stocksess2/`, flips
  token `50958440` → `50958441` (all occurrences) in the tmp copy,
  validates the copy → FAIL rc1 expected; scratch copy removed by
  the harness. Production audit untouched.
- Logs: `logs/phase-stocksess2-harness.log`,
  `logs/phase-stocksess2-seed.log`,
  `logs/phase-stocksess2-postclean.log`.
- Scratch `tmp/phase-stocksess2/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKSESS2-AUDIT.md`),
`scripts/test-stocksess2.py`, `logs/phase-stocksess2-*.log`.
Execute NOTHING in this lane: no Odin, no heimdall, no device ops.
