# STOCKREADY37-AUDIT — re-validation of STOCK-READY.md (static only)

Lane STOCKREADY37. Static re-validation only: NO doc edits to
`STOCK-READY.md`, NO device/download ops, NO builds, NO
EMULATION/QEMU ever. Python reads only (`nice -n 10`, ≤60s): text
reads, `stat`, listdir filenames only (no zip/tar reads, no hashing
of Downloads files).
Scratch only `tmp/phase-stockready37/` (seed copy, removed, verified
absent). Logs `logs/phase-stockready37-*.log`. Harness
`scripts/test-stockready37.py`. Git read-only only.

## Verdict

RUNBOOK-CURRENT

STALE: 0

Live `STOCK-READY.md` is 42 lines (`42 lines`). L40 supply tokens,
slot map, `≤ BOOT` gates, and CP/CSC-absent/2-of-4 claims all match
live sources and live `~/Downloads/` stat/listdir filenames only
this lane. No STALE token found — nothing to quote verbatim as
stale. Cross-checks:
`STOCKREADY36-AUDIT.md` verdict `RUNBOOK-CURRENT`, `STALE: 0`
@`49b2ba07352a89f295970abaac9808fe93c69c1d` (short `49b2ba0`),
`STOCKSESS34-AUDIT.md` verdict `SPEC-CURRENT`, `STALE: 0`
@`49b2ba07352a89f295970abaac9808fe93c69c1d` (short `49b2ba0`),
`PHONEREADY34-AUDIT.md` verdict `RUNBOOK-CURRENT`
@`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (short `eb4e9d3`),
`WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
`STOCKZIP1-AUDIT.md` 2/4 with `CP-PRESENT: NO`,
`WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
Live HEAD measured this lane `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
(short `eb4e9d3`); prior `49b2ba07352a89f295970abaac9808fe93c69c1d` /
`49b2ba0`, `43511cb63f493157bea60e95539d6c957073e8ad` / `43511cb`,
`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` / `1697f04`,
`d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` / `d9d4d04`,
`a3078cf82f89862211c657b8a780f5773d711774` / `a3078cf`,
`922e45fc4ac9995de5bff6fe60388457b6404590` / `922e45f`,
`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` / `7d53cd4`,
`9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` / `9f6aa7f` / `9f6aa7f4`,
`a2aa749d164da4df6faaab91f65fe6ef3becaf55` / `a2aa749`,
`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` / `2e7d736` / `2e7d736e`,
`40d57714f1b59f7132a9eba0db8d054095780421` / `40d5771`,
`67187280a58b5349dda8b4e67b6e7c73b024ab10` / `6718728`,
`9a483dfe1cec786fc26dc355e25907ff7e03d99b` / `9a483df`,
`178e77456dd6293acb52d7cb56d6aca2bd24464a` / `178e774`,
`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` / `ec580bf`,
`b0ba53a8e0443aa5300f2dc1bab5a1160bb5de0f` / `b0ba53a`,
`e4a84422b318396791844ca5145c050a64f6d06d` / `e4a8442`,
`ef72667ca6c1926331402b69b3ece30be2c56a0f` / `ef72667`,
`e276c21e949809d542cccb3b30e7c306f558fbc9` / `e276c21`,
`2a64f82874cc876a5285328833c4f2f6d7e3f73a` / `2a64f82`,
`15978e1ad645d28ea456b66d77dfd1746214739e` / `15978e1`,
`9f1a63bbc616fb0cc4f5dc882052480826226c56` / `9f1a63b`,
`437b933caa2ab39f2e68739c390f9240540a5a6b` / `437b933`,
`9b82943028066302ccad63b343d586807c9932da` / `9b82943`,
`253b0e49796818e2684e4449d04b18ab2a030281` / `253b0e4`,
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` / `ee6509f`,
`8418d2bc6359b623c503d46559228c1565f6ea1f` / `8418d2b`,
`21075aadaf61351bb5a35ae4a086986483411e1b` / `21075aa`,
`455ac0a32fe78e7f2d379f28f5c4575b286f9230` / `455ac0a`,
`ae81de85c30e2a5265484745f43c100df4dfb82a` / `ae81de8`,
`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` / `debe2b9`,
`abaa5edc9a314386a75e4422dfe3fca5ed8b737c` / `abaa5ed` / `abaa5edc`,
`106f87e2628c54c5cf884cc8444c5c431adb8d8d` / `106f87e`,
`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` / `ceb62d3`,
`80fde4b4462bc844b062c417a60634980ff70c55` / `80fde4b`,
`d7cae828732e1e0595b637fa171eeadd80a7375a` / `d7cae82` retained.
`git diff 49b2ba0 HEAD`, `git diff 43511cb HEAD`,
`git diff 1697f04 HEAD`, `git diff d9d4d04 HEAD`,
`git diff ceb62d3 HEAD`, `git diff 80fde4b HEAD`, `git diff eb4e9d3 HEAD` on
`STOCK-READY.md` are empty (live log).
Live `STOCK-READY.md` sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`
(4742 B, 42 lines), byte-identical to STOCKREADY36 live value.

## Re-validation table

| # | Check | Live quote / evidence (verbatim) | Status |
|---|---|---|---|
| R1 | L40 supply live? | `STOCK-READY.md:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)`, form as found: `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` + `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` `named at source — user download same-package needed`; `WEBSTOCK2-AUDIT.md` `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`; `PHONEREADY34-AUDIT.md` `SUPPLY-SOURCE-FOUND` same form | CURRENT |
| R2 | Slot map live? | `STOCK-READY.md:40` `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` (SLOT-ORDER-PROVEN token form as found); `WEBSTOCK1-AUDIT.md` `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; map `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot`; `CSC erases the phone, HOME_CSC keeps your data`; `No temporal slot order asserted`; head `Odin fact (Windows only` | CURRENT |
| R3 | `≤ BOOT` gates intact? | `STOCK-READY.md:10` `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/Mu-a71-boot-bisect.img` (L11); `STOCK-READY.md:37` `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).` above `heimdall flash --BOOT out/stock-boot-DXB1.img` (L38) | CURRENT |
| R4 | CP/CSC still absent vs live Downloads? | `STOCK-READY.md:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO`; live `~/Downloads/` listdir filenames only this lane: `DL_CP_CSC_DXB1_COUNT=0` hits for `CP_*`/`CSC_*`/`HOME_CSC_*` containing `A715FXXSBDXB1`, and broader `DL_CP_CSC_ANY_COUNT=0`; matches `STOCKZIP1-AUDIT.md` `DL_CP_CSC_DXB1_COUNT=0` | CURRENT |
| R5 | BL/AP present claim vs live stat? | `STOCK-READY.md:40` `BL-PRESENT: YES, AP-PRESENT: YES`; live stat this lane: `BL_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` 50958440 B, `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` 5853721210 B (filenames+stat only, no zip reads) | CURRENT |
| R6 | Readiness + supply need retained? | `STOCK-READY.md:40` `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load` + `user download same-package needed`; source-found ≠ files-on-disk, consistent with `STOCKSESS34-AUDIT.md` `SPEC-CURRENT` @`49b2ba0` | CURRENT |
| R7 | Line cap / GUIDE43 fold shape? | Live 42 lines ≤42 (`42 lines`); L40 is in-place GUIDE43 fold (supply clause appended, retained tokens verbatim), no extra lines; sha256 live `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` recorded in log | CURRENT |
| R8 | Cross-checks live? | `STOCKREADY36-AUDIT.md` `RUNBOOK-CURRENT` + `STALE: 0` + `49b2ba07352a89f295970abaac9808fe93c69c1d` + `49b2ba0`; `STOCKSESS34-AUDIT.md` `SPEC-CURRENT` + `STALE: 0` + `49b2ba07352a89f295970abaac9808fe93c69c1d` + `49b2ba0`; `PHONEREADY34-AUDIT.md` `RUNBOOK-CURRENT` + `SUPPLY-SOURCE-FOUND` + `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` + `eb4e9d3` + `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` + `ceb62d3` + `80fde4b4462bc844b062c417a60634980ff70c55` + `80fde4b`; `STOCKZIP1-AUDIT.md` `CP-PRESENT: NO` + `DL_CP_CSC_DXB1_COUNT=0` + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`; live HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` short `eb4e9d3` (diffs on `STOCK-READY.md` empty in live log) | CURRENT |

STALE list: none. `RUNBOOK-CURRENT`, not RUNBOOK-STALE.
`STALE: 0` — every checked token above is live
verbatim or by live stat/listdir; no contradictory live token found
in `STOCK-READY.md`, `STOCKREADY36-AUDIT.md`, `STOCKSESS34-AUDIT.md`,
`PHONEREADY34-AUDIT.md`, `WEBSTOCK2-AUDIT.md`, `STOCKZIP1-AUDIT.md`,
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

- `scripts/test-stockready37.py` (stdlib only, `nice -n 10`, fast):
  asserts audit tokens (`RUNBOOK-CURRENT` / `STALE: 0`,
  `SUPPLY-SOURCE-FOUND` form + `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`,
  exact CP/CSC/HOME_CSC `.tar.md5` tokens, SLOT-ORDER-PROVEN forms
  above, slot-map + wipe/keep + `No temporal slot order asserted`,
  `BL-PRESENT: YES` / `AP-PRESENT: YES` / `CP-PRESENT: NO` /
  `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
  `DL_CP_CSC_DXB1_COUNT=0` / `DL_CP_CSC_ANY_COUNT=0` /
  `slot readiness 2/4`, both `≤ BOOT` gates + heimdall `--BOOT`
  lines, `SPEC-CURRENT`,
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` / `eb4e9d3` /
  `49b2ba07352a89f295970abaac9808fe93c69c1d` / `49b2ba0` /
  `43511cb63f493157bea60e95539d6c957073e8ad` / `43511cb` /
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` / `1697f04` /
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` / `d9d4d04` /
  `a3078cf82f89862211c657b8a780f5773d711774` / `a3078cf` /
  `922e45fc4ac9995de5bff6fe60388457b6404590` / `922e45f` /
  `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` / `7d53cd4` /
  `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` / `9f6aa7f` / `9f6aa7f4` /
  `a2aa749d164da4df6faaab91f65fe6ef3becaf55` / `a2aa749` /
  `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` / `2e7d736` / `2e7d736e` /
  `abaa5edc9a314386a75e4422dfe3fca5ed8b737c` / `abaa5ed` / `abaa5edc` /
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d` / `106f87e` /
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` / `ceb62d3` /
  `80fde4b4462bc844b062c417a60634980ff70c55` / `80fde4b`,
  `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
  `42 lines`, BL/AP zip names + sizes 50958440 / 5853721210) plus
  live checks: `STOCK-READY.md` 42 lines with L40 supply/slot/2-of-4
  tokens and L10/L37 `≤ BOOT` gates,
  WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS34/STOCKREADY36/PHONEREADY34
  live tokens, `~/Downloads/` BL/AP stat sizes + CP/CSC filename
  scans count 0 (DXB1 and any-prefix). Audit path override
  `STOCKREADY37_AUDIT=<path>` for the seed test.
- Seed `--seed`: copies this audit to `tmp/phase-stockready37/`, flips
  token `SUPPLY-SOURCE-FOUND` → `SUPPLY-SOURCE-NOT-FOUND` (all
  occurrences) in the tmp copy, validates the copy → FAIL rc1
  expected; scratch copy removed by the harness. Production audit
  untouched.
- Logs: `logs/phase-stockready37-live.log`,
  `logs/phase-stockready37-git.log`,
  `logs/phase-stockready37-harness.log`,
  `logs/phase-stockready37-seed.log`,
  `logs/phase-stockready37-postclean.log`,
  `logs/phase-stockready37-cleanup.log`.
- Scratch `tmp/phase-stockready37/` removed at end, verified absent;
  harness re-run post-cleanup must PASS (postclean log).

Deliverables only: this audit (`STOCKREADY37-AUDIT.md`),
`scripts/test-stockready37.py`, `logs/phase-stockready37-*.log`.
No edits to `STOCK-READY.md` in this lane.
