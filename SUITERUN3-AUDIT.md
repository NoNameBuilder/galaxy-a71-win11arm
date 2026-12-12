# SUITERUN3-AUDIT — first real `--skip-snapshot` suite run @timeout60

Caps honored: LIGHT only (`nice -n 10`, runner sequential), no
emulation/QEMU ever, no builds, no edits to tests/runner/report tools
(measurement lane only; on-disk runner/classifier drift below is by a
concurrent lane, not this lane). Scratch only `tmp/phase-suiterun3/`.
Baselines `tmp/phase-runner1/full-report.json` and
`tmp/phase-suiterun2/full-report.json` never overwritten (shas below,
unchanged). Evidence: `logs/phase-suiterun3-*.log`.

## Prereq gate (actual)

- (a) `SUITERUN2-AUDIT.md`: ABSENT at lane start (2026-12-12T16:28+02:00,
  SUITERUN2 plain runner still in flight, since 16:13). Polled 60s x5
  (16:28:07-16:32:07 + trailing check): still absent. The SUITERUN2
  runner itself ended 16:32:23 (`WALL_S 1154.078`, RUNNER1-style log
  `logs/phase-suiterun2-full.log`) during that poll window and its audit
  landed 16:33; one extension poll (POLL6, 16:33:42) found it present
  (9658 bytes). Gate therefore met before launch, with the extension
  stated here rather than hidden. No other runner was running at launch
  (pgrep clean 16:33:49).
- (b) Runner `--skip-snapshot` probe rc0: `nice -n 10 python3
  scripts/run-host-tests.py --list --skip-snapshot` at 16:28:04 rc=0
  (then DISCOVERED 2835 / RUNNABLE-skip 1358 / SKIP-SNAPSHOT 1473;
  `logs/phase-suiterun3-probe.log`). Probe (b) PASS.

Sha at launch (actual, log head; both also verify as git HEAD versions):
`scripts/run-host-tests.py`
`e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538`
`scripts/suite-report.py`
`81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f`

Sha drift during run (concurrent SUITETRIAGE2 lane, mtimes 16:49:34 /
16:49:43): on-disk runner became
`728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`
(adds `test-testguide-push` to runner snapshot prefixes) and classifier
became `aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9`
(SUITETRIAGE2 clusters). The launched process had already loaded the
e405/81ce code, so the run itself is unaffected. Classification below
quotes the launch classifier (81ce, brief-specified; extracted from git
HEAD to scratch and run read-only) as primary signal, and also states
the on-disk postfix classification for apples-to-apples with the other
reports at delivery time.

## Run

Command: `nice -n 10 python3 scripts/run-host-tests.py --timeout 60 --skip-snapshot --report tmp/phase-suiterun3/full-report.json`

- Start: `2026-12-12T16:33:54+02:00` (epoch 1797086034)
- End: `2026-12-12T16:50:15+02:00` (epoch 1797087015)
- Wall: `WALL_S 980.558` (16m20.6s); runner rc=1 (expected: FAIL+TIMEOUT > 0)
- Log: `logs/phase-suiterun3-full.log`

Discovery counts at run start (plain `--list` vs skip `--list`, both rc0
at 16:33:49, scratch `list-plain.txt` / `list-skip.txt`):

| Mode | Value |
|---|---|
| DISCOVERED | 2839 |
| Plain RUNNABLE (discovered - EXCLUDED-4) | 2835 |
| Skip-mode RUNNABLE | 1361 |
| SKIPPED-SNAPSHOT (plain - skip) | 1474 |

Vs RUNNERSKIP1 token (plain 2824 -> skip 1353, snapshot 1471): plain
+11, snapshot +3, skip +8. Drift = harnesses minted by concurrent lanes
since RUNNERSKIP1 (tree moves; prefixes define the skip set, not the
frozen count). Report summary agrees exactly: RUN=1361
DISCOVERED=2839 SKIPPED-SNAPSHOT=1474.

## Signal (launch classifier 81ce, quoted verbatim)

`suite-report.py` (81ce copy) on `tmp/phase-suiterun3/full-report.json`,
rc0; full text `logs/phase-suiterun3-suite-report-81ce.log`:

```
PASS 1155
FAIL-REAL 118
- test-bootmgr.py : INFO  bootmgr harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img
- test-checkaml1.py : ok   live checker sha256=24ef4fed86c242600e64e5226c660f0f04ecaac6ce16476a748fed03c2c87433
- test-checkfix1.py : ok   live checker sha256=a432381482ed4528a1636e28de2881970fecd441af11dabe47c8d8a447dbcca3
- test-checkmoorea1.py : ok   live checker sha256=4c92f576878e59fc093ca6112c868408456327fb34d2f581c93a429639e34275
- test-checkreg1.py : ok   live checker sha256=b13bff226bf9c5dc010d94f3d7c83f786b49e8c0d6238599836047dc2c6c1334
- test-devsess26.py : PASS audit: token present: '67108864'
- test-devsess27.py : PASS audit: token present: '67108864'
- test-devsess28.py : PASS audit: token present: '67108864'
- test-devsess29.py : PASS audit: token present: '67108864'
- test-devsess30.py : PASS audit: token present: '67108864'
- test-devsess31.py : PASS audit: token present: '67108864'
- test-devsess32.py : PASS audit: token present: '67108864'
- test-devsess33.py : PASS audit: token present: '67108864'
- test-devsess34.py : PASS audit: token present: '67108864'
- test-devsess35.py : PASS audit: token present: '67108864'
- test-devsess36.py : PASS audit: token present: '67108864'
- test-devsess37.py : PASS audit: token present: '67108864'
- test-devsess38.py : PASS audit: token present: '67108864'
- test-devsess39.py : PASS audit: token present: '67108864'
- test-devsess40.py : PASS audit: token present: '67108864'
- test-devsess41.py : PASS audit: token present: '67108864'
- test-devsess42.py : PASS audit: token present: '67108864'
- test-devsess43.py : PASS audit: token present: '67108864'
- test-devsess44.py : PASS audit: token present: '67108864'
- test-devsess45.py : PASS audit: token present: '67108864'
- test-devsess46.py : PASS audit: token present: '67108864'
- test-devsess47.py : PASS audit: token present: '67108864'
- test-devsess48.py : PASS audit: token present: '67108864'
- test-devsess49.py : PASS audit: token present: '67108864'
- test-devsess50.py : PASS audit: token present: '67108864'
- test-devsess51.py : PASS audit: token present: '67108864'
- test-devsess52.py : PASS audit: token present: '67108864'
- test-devsess53.py : PASS audit: token present: '67108864'
- test-devsess54.py : PASS audit: token present: '67108864'
- test-devsess55.py : PASS audit: token present: '67108864'
- test-devsess56.py : PASS audit: token present: '67108864'
- test-devsess57.py : PASS audit: token present: '67108864'
- test-dsdtfix.py : PASS  candidate-merged8-present  acpi/merged8/a71-merged8.dsl
- test-espdest.py : INFO  espdest harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img
- test-fd13build.py : PASS  img sha256 pinned  704d003cf7fe
- test-fd14build.py : PASS  img sha256 pinned  f648208b3a8d
- test-fd15build.py : PASS  img sha256 pinned  d2966e8fb7bb
- test-fd16build.py : PASS  img sha256 pinned  daf48e92b02f
- test-fuzz9.py : ok   live checker sha256=c7033f547f950b272eccb1b36b7f212162e19aee07817ca74849b136bebd304f
- test-fuzzfix2.py : FAIL sha256 scripts/pack-bootimg.py: got a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91 want d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a
- test-fuzzfix3.py : ok   seed(internal): flipped violations_total=0->9 rejected
- test-fuzzfix4.py : FAIL scratch still present: /home/signalss/galaxy-a71-win11arm/tmp/phase-fuzzfix4 (cleanup pending)
- test-fuzzfix8.py : ok   seed(internal): flipped prodimg_cases=152->151 rejected
- test-guide26.py : FAIL flash census ==5 (n=7)
- test-guide29.py : PASS G1 no-reboot-command line
- test-guidecur1.py : PASS guide: out/Mu-a71-boot-bisect.img full sha in guide
- test-hostguide.py : mode=static seed=False
- test-phoneready2.py : PASS audit token: RUNBOOK-STALE
- test-pitgate10.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate11.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate12.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate13.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate14.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate15.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate16.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate17.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate18.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate19.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate2.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate20.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate21.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate22.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate23.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate24.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate25.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate26.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate27.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate28.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate29.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate3.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate30.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate31.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate32.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate33.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate34.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate35.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate36.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate37.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate38.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate39.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate4.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate40.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate41.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate42.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate43.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate44.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate45.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate46.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate47.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate48.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate49.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate5.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate50.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate51.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate52.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate53.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate54.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate6.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate7.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate8.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-pitgate9.py : PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'
- test-preflight.py : FAIL 1a script sha == expected ecb0eca0fb01dff766ec30494d3d30b3d902245025b3ceff953085daff1ea8f8
- test-preinjected-wim.py : INFO  preinj harness seed_only=False skip_regression=False work=/home/signalss/galaxy-a71-win11arm/tmp/phase-preinj/test
- test-prodimg-payload.py : PASS synthetic-iso-size 853c1abd3775
- test-production-e2e.py : INFO  e2e harness seed_only=False work=/home/signalss/galaxy-a71-win11arm/tmp/phase-prodimg2/test
- test-r09fd4.py : PASS  img sha256 pinned  10cd638f06e7
- test-r09resolve.py : FAIL (5 failures):
- test-r09spec.py : FAIL (6 failures):
- test-seamfix1.py : PASS synthetic-iso-size
- test-splitspec.py : FAIL (5 failures):
- test-stage9.py : FAIL stage sha drift: 55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd
- test-suitefix1.py : PASS live pin in test-muperfect.py: fd-build-windows11.sh
- test-testguide-push.py : PASS local HEAD exists 58280d7db0a3
TIMEOUT-REAL 0
EXCLUDED snapshot-scoped-by-design 0
EXCLUDED live-tmp-state 31
EXCLUDED race-concurrent-edit 4
EXCLUDED snapshot-sha 6
EXCLUDED missing-artifact 8
EXCLUDED other-singletons 34
EXCLUDED-TIMEOUT timeout-known-slow 5
EXCLUDED-TIMEOUT timeout-infra-git-stall 0
TOTALS PASS=1155 FAIL=201 TIMEOUT=5 RUN=1361 RECONCILED
```

Machine tokens (harness-checked):

SUITERUN3-FAIL-REAL=118:test-bootmgr.py,test-checkaml1.py,test-checkfix1.py,test-checkmoorea1.py,test-checkreg1.py,test-devsess26.py,test-devsess27.py,test-devsess28.py,test-devsess29.py,test-devsess30.py,test-devsess31.py,test-devsess32.py,test-devsess33.py,test-devsess34.py,test-devsess35.py,test-devsess36.py,test-devsess37.py,test-devsess38.py,test-devsess39.py,test-devsess40.py,test-devsess41.py,test-devsess42.py,test-devsess43.py,test-devsess44.py,test-devsess45.py,test-devsess46.py,test-devsess47.py,test-devsess48.py,test-devsess49.py,test-devsess50.py,test-devsess51.py,test-devsess52.py,test-devsess53.py,test-devsess54.py,test-devsess55.py,test-devsess56.py,test-devsess57.py,test-dsdtfix.py,test-espdest.py,test-fd13build.py,test-fd14build.py,test-fd15build.py,test-fd16build.py,test-fuzz9.py,test-fuzzfix2.py,test-fuzzfix3.py,test-fuzzfix4.py,test-fuzzfix8.py,test-guide26.py,test-guide29.py,test-guidecur1.py,test-hostguide.py,test-phoneready2.py,test-pitgate10.py,test-pitgate11.py,test-pitgate12.py,test-pitgate13.py,test-pitgate14.py,test-pitgate15.py,test-pitgate16.py,test-pitgate17.py,test-pitgate18.py,test-pitgate19.py,test-pitgate2.py,test-pitgate20.py,test-pitgate21.py,test-pitgate22.py,test-pitgate23.py,test-pitgate24.py,test-pitgate25.py,test-pitgate26.py,test-pitgate27.py,test-pitgate28.py,test-pitgate29.py,test-pitgate3.py,test-pitgate30.py,test-pitgate31.py,test-pitgate32.py,test-pitgate33.py,test-pitgate34.py,test-pitgate35.py,test-pitgate36.py,test-pitgate37.py,test-pitgate38.py,test-pitgate39.py,test-pitgate4.py,test-pitgate40.py,test-pitgate41.py,test-pitgate42.py,test-pitgate43.py,test-pitgate44.py,test-pitgate45.py,test-pitgate46.py,test-pitgate47.py,test-pitgate48.py,test-pitgate49.py,test-pitgate5.py,test-pitgate50.py,test-pitgate51.py,test-pitgate52.py,test-pitgate53.py,test-pitgate54.py,test-pitgate6.py,test-pitgate7.py,test-pitgate8.py,test-pitgate9.py,test-preflight.py,test-preinjected-wim.py,test-prodimg-payload.py,test-production-e2e.py,test-r09fd4.py,test-r09resolve.py,test-r09spec.py,test-seamfix1.py,test-splitspec.py,test-stage9.py,test-suitefix1.py,test-testguide-push.py

SUITERUN3-TIMEOUT-REAL=0:NONE

SUITERUN3-SKIP-RUNNABLE=1361

SUITERUN3-SKIPPED-SNAPSHOT=1474

Expectation check: brief expected fail_real ~0 (SUITEFIX1 fixed the
original 5). Actual is 118 launch-class / 105 postfix — NOT ~0. Every
name above is a REAL-REGRESSION-CANDIDATE in the brief's sense (named
with head line in the quoted signal); decomposition below adjudicates
which are carryover, which a cohort relapse, and which a mass
PASS-in-RUN2 -> FAIL-in-RUN3 family (live pin/census drift under
concurrent lanes, same pattern SUITETRIAGE2 triaged for RUN2). Root-cause
fixes are out of this measurement lane.

Postfix (on-disk classifier aef92f... at delivery, SUITETRIAGE2 edits):
`logs/phase-suiterun3-suite-report-postfix.log` rc0 gives FAIL-REAL 105 /
TIMEOUT-REAL 0 (identical totals PASS/FAIL/TIMEOUT/RUN; 13 names
reclassified out of fail_real: test-bootmgr, test-checkaml1,
test-checkreg1, test-espdest, test-fuzz9, test-fuzzfix4, test-fuzzfix8,
test-guide26, test-guide29, test-phoneready2, test-prodimg-payload,
test-seamfix1, test-testguide-push). RUN2 under the same postfix
classifier: 17 -> 3 (test-dsdtfix, test-preinjected-wim,
test-production-e2e). RUN1 unchanged: 5.

SUITERUN3-FAIL-REAL-POSTFIX=105:test-checkfix1.py,test-checkmoorea1.py,test-devsess26.py,test-devsess27.py,test-devsess28.py,test-devsess29.py,test-devsess30.py,test-devsess31.py,test-devsess32.py,test-devsess33.py,test-devsess34.py,test-devsess35.py,test-devsess36.py,test-devsess37.py,test-devsess38.py,test-devsess39.py,test-devsess40.py,test-devsess41.py,test-devsess42.py,test-devsess43.py,test-devsess44.py,test-devsess45.py,test-devsess46.py,test-devsess47.py,test-devsess48.py,test-devsess49.py,test-devsess50.py,test-devsess51.py,test-devsess52.py,test-devsess53.py,test-devsess54.py,test-devsess55.py,test-devsess56.py,test-devsess57.py,test-dsdtfix.py,test-fd13build.py,test-fd14build.py,test-fd15build.py,test-fd16build.py,test-fuzzfix2.py,test-fuzzfix3.py,test-guidecur1.py,test-hostguide.py,test-pitgate10.py,test-pitgate11.py,test-pitgate12.py,test-pitgate13.py,test-pitgate14.py,test-pitgate15.py,test-pitgate16.py,test-pitgate17.py,test-pitgate18.py,test-pitgate19.py,test-pitgate2.py,test-pitgate20.py,test-pitgate21.py,test-pitgate22.py,test-pitgate23.py,test-pitgate24.py,test-pitgate25.py,test-pitgate26.py,test-pitgate27.py,test-pitgate28.py,test-pitgate29.py,test-pitgate3.py,test-pitgate30.py,test-pitgate31.py,test-pitgate32.py,test-pitgate33.py,test-pitgate34.py,test-pitgate35.py,test-pitgate36.py,test-pitgate37.py,test-pitgate38.py,test-pitgate39.py,test-pitgate4.py,test-pitgate40.py,test-pitgate41.py,test-pitgate42.py,test-pitgate43.py,test-pitgate44.py,test-pitgate45.py,test-pitgate46.py,test-pitgate47.py,test-pitgate48.py,test-pitgate49.py,test-pitgate5.py,test-pitgate50.py,test-pitgate51.py,test-pitgate52.py,test-pitgate53.py,test-pitgate54.py,test-pitgate6.py,test-pitgate7.py,test-pitgate8.py,test-pitgate9.py,test-preflight.py,test-preinjected-wim.py,test-production-e2e.py,test-r09fd4.py,test-r09resolve.py,test-r09spec.py,test-splitspec.py,test-stage9.py,test-suitefix1.py

SUITERUN3-TIMEOUT-REAL-POSTFIX=0:NONE

### fail_real decomposition (verified name-by-name vs RUN2 report)

Launch-class 118 = postfix 105 + the 13 reclassified above.

Postfix 105 = 3 carryover + 102 PASS-in-RUN2 -> FAIL-in-RUN3:

- 3 carryover REAL (TIMEOUT@RUNNER1 -> FAIL-real@RUN2 -> FAIL-real@RUN3;
  SUITETRIAGE2 REAL-HARNESS-BUG cascade): test-dsdtfix.py,
  test-preinjected-wim.py, test-production-e2e.py.
- 102 PASS in RUN2, FAIL-real in RUN3: test-devsess26-57 family (32,
  head `PASS audit: token present: '67108864'`), test-pitgate2-54
  family (53, head `PASS audit: token present: 'BOOT-SIZE-NOT-FOUND'`),
  and 17 others: test-checkfix1.py, test-checkmoorea1.py,
  test-fd13build.py, test-fd14build.py, test-fd15build.py,
  test-fd16build.py, test-fuzzfix2.py, test-fuzzfix3.py,
  test-guidecur1.py, test-hostguide.py, test-preflight.py,
  test-r09fd4.py, test-r09resolve.py, test-r09spec.py,
  test-splitspec.py, test-stage9.py, test-suitefix1.py.
  Heads are first-output lines (later checks fail); the mass pattern
  (82/102 in two audit-pin families whose pinned audits/files were
  being edited by concurrent lanes during this window; SUITETRIAGE2
  spot-reruns also ran under SUITERUN3 load) matches live
  sha/census/token drift, not 102 independent product breaks. Named
  here for a future triage lane; SUITETRIAGE2 independently classified
  this same report (105 postfix, same 3-name intersection with RUN2).

SUITEFIX1 cohort in RUN3 (the fixed-5 expectation):

| Test | RUNNER1@30 | SUITERUN2@60 | SUITERUN3 skip@60 |
|---|---|---|---|
| test-muperfect.py | FAIL | PASS | PASS |
| test-chksum2.py | FAIL | PASS | PASS |
| test-dwc3-hunt.py | FAIL | PASS | PASS |
| test-hostguide.py | FAIL | PASS | FAIL (relapse) |
| test-uke-port2.py | FAIL | PASS | PASS |
| test-guide12.py | TIMEOUT | PASS | PASS |

test-hostguide.py is the sole cohort relapse:
`mode=static seed=False` (same head as RUN1). All other cohort names
stay PASS in skip mode. test-suitefix1.py itself FAILs in RUN3
(`PASS live pin in test-muperfect.py: fd-build-windows11.sh` first line).

## Timeout classes @60s

timeout-real 0 on both classifiers. timeout-known-slow 5 (all on the
KNOWN_SLOW list): test-image-rehearsal.py (66.121s, FAIL@RUN2 ->
TIMEOUT@RUN3 under load), test-prodimg1.py (60.072s), test-prodreh.py
(60.068s), test-winpe-real1.py (60.066s), test-winpebuild.py (90.739s —
runner-kill overshoot past cap, same behavior as baselines).
timeout-infra-git-stall 0: snapshot git-stall names are skip-excluded;
test-testguide-push.py FAILs (not timeouts) and, at launch prefixes,
was still in the runnable pool (its snapshot prefix landed mid-run).

## Three-way compare

| Metric | RUNNER1 plain@30 | SUITERUN2 plain@60 | SUITERUN3 skip@60 |
|---|---|---|---|
| DISCOVERED | 2797 | 2823 | 2839 |
| RUN | 2793 | 2819 | 1361 |
| PASS | 1713 | 1722 | 1155 |
| FAIL | 1063 | 1094 | 201 |
| TIMEOUT | 17 | 3 | 5 |
| SKIPPED-SNAPSHOT | n/a (flag off) | n/a | 1474 |
| fail_real (81ce launch class) | 5 | 17 | 118 |
| fail_real (aef9 postfix class) | 5 | 3 | 105 |
| timeout_real | 1 | 0 | 0 |

FAIL/PASS totals plain vs skip are not comparable (1474 snapshot tests
excluded by design in RUN3; RUN2 had 994 snapshot-scoped FAILs).
Wall: RUN3 980.558s for 1361 tests vs RUN2 1154.078s for 2819 — skip
mode roughly halves wall despite the non-snapshot subset skewing heavier.

Excluded clusters RUN3 (81ce): snapshot-scoped-by-design 0 (by design;
1 under postfix = test-testguide-push), live-tmp-state 31,
race-concurrent-edit 4, snapshot-sha 6, missing-artifact 8,
other-singletons 34, timeout-known-slow 5, timeout-infra-git-stall 0.

## Report evidence (retained deliverable)

- New report: `tmp/phase-suiterun3/full-report.json`, 241314 bytes,
  sha256 `ca62b1d301020802419f0b43faa8d7b23cb15ece4987acee89ea8cdd69286f28`. Meta: complete=true, timeout_s=60, wall_s=980.558,
  discovered=2839, skip_snapshot=true, skipped_snapshot=1474 names,
  summary PASS=1155 FAIL=201 TIMEOUT=5 RUN=1361.
- Baselines preserved untouched:
  `tmp/phase-runner1/full-report.json` 453991 bytes sha256
  `332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`;
  `tmp/phase-suiterun2/full-report.json` 458656 bytes sha256
  `7065af5be3d365f68b02ea519a70f897db7b153a6d7a144da1076f39beca8b22`
  (identical before and after this lane).
- **Retained-file exception:** `tmp/phase-suiterun3/full-report.json`
  is deliberately retained in scratch as deliverable evidence and is
  the one file NOT cleaned. All other scratch (list files, probe list,
  suite-report jsons, 81ce classifier copy, this builder, harness seed
  flip copy) removed; scratch otherwise clean except the retained
  report (verified after harness run).

## Harness

`scripts/test-suiterun3.py` (stdlib only; does NOT rerun the suite):
live mode parses the retained report, reconciles totals
(PASS+FAIL+TIMEOUT=RUN, summary vs counted,
DISCOVERED=RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT, skip_snapshot=true),
reclassifies via on-disk `scripts/suite-report.py`, and asserts the
`SUITERUN3-SKIP-RUNNABLE=1361`, `SUITERUN3-SKIPPED-SNAPSHOT=1474`,
`SUITERUN3-FAIL-REAL-POSTFIX=...`, `SUITERUN3-TIMEOUT-REAL-POSTFIX=0:NONE`
tokens above appear verbatim in this audit, plus the launch-class
`SUITERUN3-FAIL-REAL=118:...` token verbatim. `--seed` flips the
postfix fail_real token in a tmp copy under `tmp/phase-suiterun3/` ->
validation FAIL rc1 (expected), copy removed.
Run proof: `logs/phase-suiterun3-harness.log` (live PASS) and
`logs/phase-suiterun3-seed.log` (seed rc1 expected), post-cleanup PASS
rerun in the same harness log sequence.

## Files delivered

- SUITERUN3-AUDIT.md (this file)
- scripts/test-suiterun3.py
- logs/phase-suiterun3-full.log
- logs/phase-suiterun3-probe.log
- logs/phase-suiterun3-suite-report-81ce.log
- logs/phase-suiterun3-suite-report-postfix.log
- logs/phase-suiterun3-baseline-runner1.log
- logs/phase-suiterun3-baseline-suiterun2.log
- logs/phase-suiterun3-harness.log
- logs/phase-suiterun3-seed.log
- tmp/phase-suiterun3/full-report.json (retained exception, above)

Not changed by this lane: scripts/run-host-tests.py,
scripts/suite-report.py, any test-*.py (other than new
test-suiterun3.py), tmp/phase-runner1/*, tmp/phase-suiterun2/*.
