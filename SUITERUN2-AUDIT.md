# SUITERUN2-AUDIT — full host suite rerun @timeout60, hardened runner

Caps honored: LIGHT only (`nice -n 10`, runner sequential), no emulation/QEMU,
no builds, no edits to tests/runner/report tools (measurement lane only).
Scratch only `tmp/phase-suiterun2/` for the new report; baseline
`tmp/phase-runner1/full-report.json` never overwritten (sha unchanged, below).
Evidence: `logs/phase-suiterun2-*.log`.

## Prereq gate (checked first, same run — no polling needed)

Both present at gate check:

- `SUITEFIX1-AUDIT.md` present (10592 bytes at end-of-run stat; its 5 named
  fixes + guide12 case are the cohort tracked below).
- `scripts/suite-report.py` present.

Runner sha at launch (actual, quoted from run log head):
`b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`
— matches the lane brief. Suite-report sha at launch:
`fed2a3cad5b00c5fc61c5761420b0a01adc5914420fe73bda8e3f0f1273cab74`.

Sha drift during run (concurrent RUNNERSKIP1 lane): on-disk
`scripts/run-host-tests.py` changed mid-run (mtime 2026-12-12T16:13:51+02:00,
during the run) to
`e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538`,
adding `--skip-snapshot` (grep: line 21/121/151). This run did not pass that
flag; the launched process had already loaded the `b8556b5a…` code.
`scripts/suite-report.py` also changed mid-run (mtime 16:16:31+02:00) to
`81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f`.
Classification below uses the on-disk classifier; re-running it on the
RUNNER1 baseline still yields FAIL-REAL 5 / TIMEOUT-REAL 1 (see
`logs/phase-suiterun2-baseline-rereport.txt`), so the delta is
apples-to-apples.

## Run

Command: `nice -n 10 python3 scripts/run-host-tests.py --timeout 60 --report tmp/phase-suiterun2/full-report.json`

- Start: `2026-12-12T16:13:09+02:00` (epoch 1797084789)
- End: `2026-12-12T16:32:23+02:00` (epoch 1797085943)
- Wall: `WALL_S 1154.078` (19m14s); runner rc=1 (expected: FAIL+TIMEOUT > 0)
- Discovery at run start (start-count governs; log head):
  `DISCOVERED 2823`, runnable 2819, `SKIP-EXCLUDED 4`. Pre-run `--list`
  agreed: DISCOVERED 2823 / RUNNABLE 2819 / SKIP-EXCLUDED 4. No test file
  minted by this lane during the run (harness below written after discovery).
- Log: `logs/phase-suiterun2-full.log`.

## Totals delta vs RUNNER1 baseline (@timeout30)

Baseline: 2797 discovered, PASS 1713, FAIL 1063, TIMEOUT 17 (RUN 2793).

| Metric | RUNNER1 @30s | SUITERUN2 @60s | Delta |
|---|---|---|---|
| DISCOVERED | 2797 | 2823 | +26 |
| RUN | 2793 | 2819 | +26 |
| PASS | 1713 | 1722 | +9 |
| FAIL | 1063 | 1094 | +31 |
| TIMEOUT | 17 | 3 | -14 |

New-discovered (+26, none removed): 19 PASS, 7 FAIL (incl. snapshot-push
test-push342/343). Timeout dropped 17→3 despite the larger suite, purely
from the 30s→60s cap (plus guide12 fix below).

## Suite-report signal (quoted verbatim)

`python3 scripts/suite-report.py tmp/phase-suiterun2/full-report.json`
(rc0; full text in `logs/phase-suiterun2-suite-report.txt`, `--json` parsed
from scratch copy):

```
PASS 1722
FAIL-REAL 17
- test-bootmgr.py : INFO  bootmgr harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img
- test-checkaml1.py : ok   live checker sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
- test-checkreg1.py : ok   live checker sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
- test-dsdtfix.py : PASS  candidate-merged8-present  acpi/merged8/a71-merged8.dsl
- test-espdest.py : INFO  espdest harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img
- test-fuzz9.py : ok   live checker sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
- test-fuzzfix4.py : FAIL scratch still present: /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzzfix4 (cleanup pending)
- test-fuzzfix8.py : ok   seed(internal): flipped prodimg_cases=152->151 rejected
- test-guide26.py : FAIL flash census ==5 (n=7)
- test-guide29.py : PASS G1 no-reboot-command line
- test-image-rehearsal.py : INFO  image=/home/signalss/galaxy-a71-win11arm/out/a71-esp-rehearsal.img seed=False
- test-phoneready2.py : PASS audit token: RUNBOOK-STALE
- test-preinjected-wim.py : INFO  preinj harness seed_only=False skip_regression=False work=/home/signalss/galaxy-a71-win11arm/tmp/phase-preinj/test
- test-prodimg-payload.py : PASS synthetic-iso-size 853c1abd3775
- test-production-e2e.py : INFO  e2e harness seed_only=False work=/home/signalss/galaxy-a71-win11arm/tmp/phase-prodimg2/test
- test-seamfix1.py : PASS synthetic-iso-size
- test-testguide-push.py : PASS local HEAD exists 589ed45890aa
TIMEOUT-REAL 0
EXCLUDED snapshot-scoped-by-design 994
EXCLUDED live-tmp-state 31
EXCLUDED race-concurrent-edit 4
EXCLUDED snapshot-sha 6
EXCLUDED missing-artifact 8
EXCLUDED other-singletons 34
EXCLUDED-TIMEOUT timeout-known-slow 3
EXCLUDED-TIMEOUT timeout-infra-git-stall 0
TOTALS PASS=1722 FAIL=1094 TIMEOUT=3 RUN=2819 RECONCILED
```

Machine tokens (harness-checked):

SUITERUN2-FAIL-REAL=17:test-bootmgr.py,test-checkaml1.py,test-checkreg1.py,test-dsdtfix.py,test-espdest.py,test-fuzz9.py,test-fuzzfix4.py,test-fuzzfix8.py,test-guide26.py,test-guide29.py,test-image-rehearsal.py,test-phoneready2.py,test-preinjected-wim.py,test-prodimg-payload.py,test-production-e2e.py,test-seamfix1.py,test-testguide-push.py

SUITERUN2-TIMEOUT-REAL=0:NONE

### fail_real 5 → 17 decomposition (not a SUITEFIX1 regression)

The original 5 are all gone (next section). The 17 are status transitions
and new tests, verifiable name-by-name against the baseline report:

- 8 former TIMEOUT@30 now complete as FAIL@60 (classifier excludes
  KNOWN_SLOW/GIT_STALL only on the TIMEOUT path, so completed FAILs surface
  as real): test-bootmgr.py, test-dsdtfix.py, test-espdest.py,
  test-fuzzfix4.py, test-image-rehearsal.py, test-preinjected-wim.py,
  test-production-e2e.py (7 known-slow) + test-testguide-push.py (git-stall).
- 4 former PASS@baseline now FAIL: test-checkaml1.py, test-guide26.py,
  test-guide29.py, test-phoneready2.py.
- 5 newly discovered tests FAIL-real: test-checkreg1.py, test-fuzz9.py,
  test-fuzzfix8.py, test-prodimg-payload.py, test-seamfix1.py.

Head lines are first-output lines only; root-cause adjudication of the 17
is out of this measurement lane.

## Per-named verdicts (SUITEFIX1 cohort)

| Test | RUNNER1 @30s | SUITERUN2 @60s |
|---|---|---|
| test-muperfect.py | FAIL | PASS |
| test-chksum2.py | FAIL | PASS |
| test-dwc3-hunt.py | FAIL | PASS |
| test-hostguide.py | FAIL | PASS |
| test-uke-port2.py | FAIL | PASS |
| test-guide12.py | TIMEOUT | PASS (2.064s) |

SUITERUN2-NAMED test-muperfect.py=PASS
SUITERUN2-NAMED test-chksum2.py=PASS
SUITERUN2-NAMED test-dwc3-hunt.py=PASS
SUITERUN2-NAMED test-hostguide.py=PASS
SUITERUN2-NAMED test-uke-port2.py=PASS
SUITERUN2-NAMED test-guide12.py=PASS

Expected `fail_real 5→0` for this cohort: **met** (5/5 PASS, none
still-snapshot). Overall fail_real is 17 for the decomposition reasons above.

## Timeout classes @60s

| Class | @30s baseline | @60s now | Detail |
|---|---|---|---|
| timeout-real | 1 (test-guide12.py) | 0 | guide12 PASS in 2.064s |
| timeout-known-slow (legit-heavy) | 11 | 3 | still TIMEOUT: test-prodreh.py, test-winpe-real1.py, test-winpebuild.py (72.4s — runner-kill overshoot past 60s cap, same as baseline behavior); test-prodimg1.py TIMEOUT→PASS; other 7 →FAIL-real above |
| timeout-infra-git-stall | 5 | 0 | do not persist @60s: test-push328/329/44/45.py →FAIL but snapshot-push-excluded; test-testguide-push.py →FAIL-real |

Legit-heavy timeouts fewer (11→3) as expected at 60s; the 3 survivors are
genuinely >60s img-hash/rehearsal harnesses, unchanged in kind.

## Report evidence (retained deliverable)

- New report: `tmp/phase-suiterun2/full-report.json`, 458656 bytes,
  sha256 `7065af5be3d365f68b02ea519a70f897db7b153a6d7a144da1076f39beca8b22`
  (≤1MB as expected). Meta: complete=true, timeout_s=60, wall_s=1154.078,
  discovered=2823.
- Baseline preserved untouched: `tmp/phase-runner1/full-report.json`,
  453991 bytes, sha256
  `332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`
  (identical before and after this lane).
- **Retained-file exception:** `tmp/phase-suiterun2/full-report.json` is
  deliberately retained in scratch as deliverable evidence and is the one
  file NOT cleaned. All other scratch (`suite-report.json`,
  `baseline-suite-report.json`, `start-epoch.txt`, harness seed flip copy)
  removed; scratch otherwise clean (verified after harness run).

## Harness

`scripts/test-suiterun2.py` (stdlib only; does NOT rerun the suite):
live mode parses the retained report, reconciles totals
(PASS+FAIL+TIMEOUT=RUN, summary vs counted, discovered=RUN+SKIP-EXCLUDED),
reclassifies via on-disk `suite-report.py`, and asserts the
`SUITERUN2-FAIL-REAL=…` / `SUITERUN2-TIMEOUT-REAL=…` tokens and all six
`SUITERUN2-NAMED …=` lines above appear verbatim in this audit.
`--seed` flips the fail_real token in a tmp copy under
`tmp/phase-suiterun2/` → validation FAIL rc1 (expected), copy removed.
Run proof: `logs/phase-suiterun2-harness.log` (live PASS) and
`logs/phase-suiterun2-seed.log` (seed rc1 expected).

## Files delivered

- SUITERUN2-AUDIT.md (this file)
- scripts/test-suiterun2.py
- logs/phase-suiterun2-full.log
- logs/phase-suiterun2-suite-report.txt
- logs/phase-suiterun2-baseline-rereport.txt
- logs/phase-suiterun2-harness.log
- logs/phase-suiterun2-seed.log
- tmp/phase-suiterun2/full-report.json (retained exception, above)

Not changed: scripts/run-host-tests.py, scripts/suite-report.py, any
test-*.py (other than new test-suiterun2.py), tmp/phase-runner1/*.
