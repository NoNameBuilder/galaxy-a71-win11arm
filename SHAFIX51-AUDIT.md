# SHAFIX51-AUDIT — fix scripts/test-phoneready2.py stale S1/S2 asserts post GUIDE44

Lane SHAFIX51. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix51/` (removed, verified absent below).
Edited ONLY: `scripts/test-phoneready2.py`.
Logs: `logs/phase-shafix51-*.log`.

HEAD: `7c05f151f2e9d278df7400ed230eb3ccae8faa78` at repro, post-fix,
seed, post-cleanup (`logs/phase-shafix51-prehash.log` /
`logs/phase-shafix51-cleanup.log` line 1). GUIDE44 fold measured live
in `PHONE-READY.md:48-52` (52 lines, sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
unchanged by this lane):

```text
7. **Stock restore needs AP tarball.** Exact file on disk now (`AP-PRESENT: YES`):
   `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
   It is present locally now (5853721210 B); until same-package CP+CSC arrive the phone may not boot Android after a `--BOOT` flash. Recovery and Download Mode remain reachable. CSC/OJM-only or BL-only files cannot restore the boot partition.
   Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates): `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source — user download same-package needed.
   Still absent on disk: `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, slot readiness 2/4. Do not invent restore steps — ask the agent.
```

(GUIDE44-AUDIT.md §Fix S1/S2 "After": step-7 lines replaced in place,
52-line cap kept; S1 supply-source-found + CP/CSC/HOME_CSC named with
still-absent `CP-PRESENT: NO` tokens, S2 AP-present meta name.)

## Repro (pre-fix, verbatim; `logs/phase-shafix51-repro.log`)

| harness | rc | fails (verbatim) |
|---|---|---|
| `scripts/test-phoneready2.py` | 1 | `FAIL live PHONE SUPPLY-SOURCE-FOUND count 0 (absent)`; `FAIL live PHONE CP_A715F count 0 (absent)`; `FAIL live PHONE token: AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_sh` (AP_NONMETA); `FAIL live PHONE token: It is not present locally yet`; `RESULT passes=85 fails=4 scratch_absent=True`, `OVERALL FAIL` |

Matches GUIDE44-AUDIT.md "Old harnesses" table verbatim (phoneready2
post rc1, 4 fails, exactly its stale live asserts; audit-token asserts
85 passes still pass) and PHONEREADY2-AUDIT.md §2 RUNBOOK-STALE S1/S2
list. Pre-fix sha256
`aa63868eb86f67b429ec1ab8bdd41bcada7300ce995c024830239b427902a75a`,
`PHONE-READY.md` sha256 `651c755c…` at 52 lines
(`logs/phase-shafix51-prehash.log`).

## Classification: LIVE-GUARD → FIXED; OBSOLETE-BY-DESIGN considered, rejected

Decision rule (TRIAGE2, via SHAFIX49/50-AUDIT.md §Classification):
"LIVE-GUARD (asserts current living-doc state, no census-date/catalog/
TOTAL pin): fix stale tokens minimal to measured live values → FIXED.
SNAPSHOT-CENSUS: NO edit → OBSOLETE-BY-DESIGN".

- `scripts/test-phoneready2.py` — LIVE-GUARD for the 4 S1/S2 fails.
  Docstring pre-fix: "Plus live checks on PHONE-READY / dump / parser
  sha / STOCK-READY L40 / TEST-GUIDE :522-530" — an explicit live
  section naming the living doc, with no census-date/catalog/TOTAL pin
  for the PHONE counts/tokens. Only `verify_live()` pins the living
  `PHONE-READY.md` state (`SUPPLY-SOURCE-FOUND count 0`, `CP_A715F
  count 0`, `AP_NONMETA` + `It is not present locally yet` tokens;
  the 52-line cap and ≤BOOT-gate live tokens PASS unchanged).
  Snapshot/audit-verdict language (`RUNBOOK-STALE`, S1/S2 absent-vs-
  present tokens, STATUS37 ABSENT) is asserted by `verify_audit()`
  against the static `PHONEREADY2-AUDIT.md` — all PASS in repro and
  preserved unchanged below. Hence updating the live pins does not
  rewrite phoneready2 audit assertions. Same pattern as SHAFIX49/50.

## Fix (minimal, measured-live GUIDE44 `:48-52` only)

`scripts/test-phoneready2.py` (232 → 244 lines):

- Docstring: `supply-source tokens absent-in-PHONE vs present-in-
  STOCK-READY, AP name tokens` → `tokens present-in-PHONE post-
  GUIDE44 (live-guard updated; audit-verdict tokens vs
  PHONEREADY2-AUDIT.md preserved), AP meta-present tokens`.
- `verify_live()` counts: `SUPPLY-SOURCE-FOUND count 0` →
  `count >=1 (GUIDE44 present)`; `CP_A715F count 0` →
  `count >=1 (GUIDE44 present)`; added stale-absent guards
  `AP_NONMETA not in phone` and `"It is not present locally yet" not
  in phone`.
- `verify_live()` token list: `AP_NONMETA` + `It is not present
  locally yet` → `AP_META`, `AP-PRESENT: YES`,
  `It is present locally now (5853721210 B)`, `SUPPLY` full form,
  exact `CP_TOK`/`CSC_TOK`/`HOME_TOK`, `CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4`
  (all quoted GUIDE44 live lines above).

Preserved unchanged: `AUDIT_TOKENS` / `verify_audit()` vs
`PHONEREADY2-AUDIT.md` (incl. `RUNBOOK-STALE`, `AP_NONMETA`,
`It is not present locally yet`, `STATUS37-AUDIT.md` ABSENT), 52-line
cap checks, dump-389/parser-rc2/sha live checks, STOCK-READY L40 and
TEST-GUIDE `:522-530` checks, Downloads meta/non-meta checks, and
harness `--seed` (audit `67108864` flip) path.

## Verification

| run | result | log |
|---|---|---|
| phoneready2 repro (pre-fix) | 4 FAILs above, `RESULT passes=85 fails=4`, rc1 | `logs/phase-shafix51-repro.log` |
| phoneready2 post-fix | `RESULT passes=100 fails=0 scratch_absent=True`, `OVERALL PASS`, rc0 | `logs/phase-shafix51-postfix.log` |
| S1 seed (tmp copy of PHONE-READY.md in `tmp/phase-shafix51/`, `SUPPLY-SOURCE-FOUND`→`SUPPLY-SOURCE-LOST`, `verify_live()` redirected at copy) | `FAIL live PHONE SUPPLY-SOURCE-FOUND count >=1 (GUIDE44 present)` + `FAIL live PHONE token: Supply source found (SUPPLY-SOURCE-FOUND, …`, `RESULT passes=52 fails=2`, `RESULT FAIL (seed expected)`, rc1, production sha unchanged `651c755c…` | `logs/phase-shafix51-seed.log` |
| built-in audit seed (`--seed`, `67108864`→`67108865` in tmp audit copy) | `FAIL seed audit token: 67108864`, `RESULT passes=99 fails=1`, rc1 expected | `logs/phase-shafix51-seed-audit.log` |
| post-cleanup phoneready2 | `RESULT passes=100 fails=0 scratch_absent=True`, `OVERALL PASS`, rc0 | `logs/phase-shafix51-postclean.log` |

## Cleanup

Scratch `tmp/phase-shafix51/` removed, verified absent
(`logs/phase-shafix51-cleanup.log` `SCRATCH_ABSENT_OK` +
`tmp_phase_shafix51_absent=yes`, re-verified in post-cleanup log
`scratch_absent=True`); `tmp/phase-phoneready2/` absent.
Post-fix harness sha256
`7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`.
Deliverables only: edited `scripts/test-phoneready2.py`,
`SHAFIX51-AUDIT.md`, `logs/phase-shafix51-*.log`.
