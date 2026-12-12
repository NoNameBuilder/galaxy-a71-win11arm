# SUITERUN4-AUDIT — fresh `--skip-snapshot` suite run post-SUITEFIX2 + SUITETRIAGE2

Caps honored: LIGHT only (`nice -n 10`, runner sequential), no
emulation/QEMU ever, no builds, no edits to tests/runner/report tools
(measurement lane only; on-disk tool drift below is by concurrent
lanes, not this lane). Python stdlib only. Scratch only
`tmp/phase-suiterun4/`. Retained baselines never overwritten (shas
below, unchanged): RUN1 `332ba235…`, RUN2 `7065af5b…`, RUN3
`ca62b1d3…`. Evidence: `logs/phase-suiterun4-*.log`.

## Prereq gate (actual, no polling needed)

- (a) `SUITEFIX2-AUDIT.md` present at gate (10533 bytes, mtime
  2026-12-12T16:59+02:00).
- (b) Runner `--skip-snapshot` probe rc0: `nice -n 10 python3
  scripts/run-host-tests.py --list --skip-snapshot` rc=0 at
  2026-12-12T17:02:59+02:00 (`logs/phase-suiterun4-probe.log`):
  DISCOVERED 2858 / RUNNABLE(skip) 1373 / SKIP-SNAPSHOT 1481 /
  SKIP-EXCLUDED 4. Plain `--list` rc0: DISCOVERED 2858 /
  RUNNABLE(plain) 2854. Gate PASS before launch.

Tool shas at launch (actual; match brief-expected classes):
`scripts/run-host-tests.py`
`728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`
`scripts/suite-report.py`
`aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9`

Tool shas at end / classification (actual, on-disk at classification):
`scripts/run-host-tests.py`
`32b7149c52f9a0093f170ed5e71c401e88c58cff9b68d8ca31ce24b9728569fc`
(mtime 17:19:41, FUZZFIX37-class `--report` guard; uncommitted vs
HEAD `df543c4` at audit check)
`scripts/suite-report.py`
`1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c`
(mtime 17:06:02, FUZZFIX32 lane; committed `df543c4` during run)

Concurrent-edit note: both tools drifted mid-run by concurrent lanes
(FUZZFIX32 suite-report 17:06, runner 17:19). Launched process had
already loaded start code, discovery frozen at launch, so run itself
unaffected. Per brief, classification at end uses on-disk
suite-report (`1d287e8f…` above). Parity check (this lane,
`logs/phase-suiterun4-baseline-*.log`): end classifier on retained
RUN1/RUN2/RUN3 reports gives fail_real/timeout_real 5/1, 3/0, 105/0 —
identical to aef9 post-triage counts — so RUN4 signal is not
classifier inflation. This lane edited neither tool.

## Run

Command: `nice -n 10 python3 scripts/run-host-tests.py --timeout 60 --skip-snapshot --report tmp/phase-suiterun4/full-report.json`

- Start: `2026-12-12T17:03:10+02:00` (epoch 1797087790)
- End: `2026-12-12T17:21:00+02:00` (epoch 1797088860)
- Wall: `WALL_S 1069.952` (17m49.952s); runner rc=1 (expected: FAIL+TIMEOUT > 0)
- Log: `logs/phase-suiterun4-full.log`
- Contention note: load average 19.08/22.09/21.38 at probe (17:02)
  and 16.34/14.19/15.84 just after run; concurrent lanes editing and
  committing (HAKIOSORIG1/FUZZFIX32/37 etc.) during window. Wall +9.1%
  vs RUN3 980.558s for +12 tests consistent with contention. No other
  lane stopped or killed.

Discovery counts at run start (plain `--list` vs skip `--list`, both rc0):

| Mode | RUN4 | RUN3 | Delta |
|---|---|---|---|
| DISCOVERED | 2858 | 2839 | +19 |
| Plain RUNNABLE (discovered - EXCLUDED-4) | 2854 | 2835 | +19 |
| Skip-mode RUNNABLE | 1373 | 1361 | +12 |
| SKIPPED-SNAPSHOT (plain - skip) | 1481 | 1474 | +7 |

Drift reconciled name-by-name: discovered +19 = 13 new runnable
(test-fdfix1, test-fuzzfix20, test-fuzzfix23..30 (23,24,25,26,27,28,29,30),
test-suitefix2, test-suiterun3, test-suitetriage2) + 6 new snapshot
(test-push348..353). Snapshot +7 = 6 new + test-testguide-push moved
runnable→snapshot (prefix landed mid-RUN3, present at RUN4 launch);
runnable +12 = 13 new − 1 moved. Report summary agrees exactly:
RUN=1373 DISCOVERED=2858 SKIPPED-SNAPSHOT=1481. On-disk glob after
run is 2868 (+10 minted after launch by concurrent lanes incl.
test-suiterun4, test-hakiosorig1, test-push354/355, fuzzfix31/32/34-37);
launch discovery governs this report.

## Signal (end classifier 1d287e8f, quoted verbatim)

`suite-report.py` (on-disk, sha above) on
`tmp/phase-suiterun4/full-report.json`, rc0; full text
`logs/phase-suiterun4-suite-report.log`:

```
PASS 1160
FAIL-REAL 112
- test-checkfix1.py : ok   live checker sha256=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000
- test-checkmoorea1.py : ok   live checker sha256=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000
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
- test-fd12build.py : PASS  img sha256 pinned  5b82dc204524
- test-fd12spec.py : FAIL (7 failures):
- test-fd13build.py : PASS  img sha256 pinned  704d003cf7fe
- test-fd14build.py : PASS  img sha256 pinned  f648208b3a8d
- test-fd14script.py : bash_n_rc=0
- test-fd14spec.py : patching file scripts/fd-build-windows11.sh
- test-fd15build.py : PASS  img sha256 pinned  d2966e8fb7bb
- test-fd16build.py : PASS  img sha256 pinned  daf48e92b02f
- test-fdscript1.py : PASS bash_n_rc0 rc=0
- test-fuzzfix11.py : PASS belowfloor-rc1-exact-numbers rc=1
- test-fuzzfix2.py : FAIL sha256 scripts/pack-bootimg.py: got a024c9fa1476e9c0047d72d6c3f6793104a37944252caa460a0733c5cdbabe91 want d57095fd35e75989a452451f036aea68aa5b577926cf1091f9fd08020533845a
- test-fuzzfix20.py : ok   live checker sha256=0212bd017288f29bfb947fe08f47247b1e9f41cb57bbf655d0668dbc05060000
- test-fuzzfix21.py : ok   sha256 scripts/make-gpt.py == 8bd7f07505481ae7...
- test-fuzzfix3.py : ok   seed(internal): flipped violations_total=0->9 rejected
- test-fuzzfix6.py : FAIL audit missing live script sha256 fbdc28e1b107e3cf23c458842d53acc97d3524b7a79b8de44afbabc805036316
- test-guidecur1.py : PASS guide: out/Mu-a71-boot-bisect.img full sha in guide
- test-hostguide.py : mode=static seed=False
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
- test-production-e2e.py : INFO  e2e harness seed_only=False work=/home/signalss/galaxy-a71-win11arm/tmp/phase-prodimg2/test
- test-r09fd4.py : PASS  img sha256 pinned  10cd638f06e7
- test-r09resolve.py : FAIL (5 failures):
- test-r09spec.py : FAIL (6 failures):
- test-splitspec.py : FAIL (5 failures):
- test-stage9.py : FAIL stage sha drift: 55643c6c55976decba919ed98839d9c5b076dfc19dbade7d339d89f59cefa7cd
- test-suiterun2.py : FAIL audit missing token SUITERUN2-FAIL-REAL=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py
TIMEOUT-REAL 3
- test-rtcsurya.py : timeout>60s
- test-suitefix1.py : timeout>60s
- test-suitefix2.py : + /usr/bin/python3 /home/signalss/galaxy-a71-win11arm/scripts/test-dsdtfix.py timeout=120s
EXCLUDED snapshot-scoped-by-design 0
EXCLUDED live-tmp-state 32
EXCLUDED race-concurrent-edit 8
EXCLUDED snapshot-sha 11
EXCLUDED missing-artifact 8
EXCLUDED other-singletons 34
EXCLUDED-TIMEOUT timeout-known-slow 5
EXCLUDED-TIMEOUT timeout-infra-git-stall 0
TOTALS PASS=1160 FAIL=205 TIMEOUT=8 RUN=1373 RECONCILED
```

Machine tokens (harness-checked):

SUITERUN4-FAIL-REAL=112:test-checkfix1.py,test-checkmoorea1.py,test-devsess26.py,test-devsess27.py,test-devsess28.py,test-devsess29.py,test-devsess30.py,test-devsess31.py,test-devsess32.py,test-devsess33.py,test-devsess34.py,test-devsess35.py,test-devsess36.py,test-devsess37.py,test-devsess38.py,test-devsess39.py,test-devsess40.py,test-devsess41.py,test-devsess42.py,test-devsess43.py,test-devsess44.py,test-devsess45.py,test-devsess46.py,test-devsess47.py,test-devsess48.py,test-devsess49.py,test-devsess50.py,test-devsess51.py,test-devsess52.py,test-devsess53.py,test-devsess54.py,test-devsess55.py,test-devsess56.py,test-devsess57.py,test-fd12build.py,test-fd12spec.py,test-fd13build.py,test-fd14build.py,test-fd14script.py,test-fd14spec.py,test-fd15build.py,test-fd16build.py,test-fdscript1.py,test-fuzzfix11.py,test-fuzzfix2.py,test-fuzzfix20.py,test-fuzzfix21.py,test-fuzzfix3.py,test-fuzzfix6.py,test-guidecur1.py,test-hostguide.py,test-pitgate10.py,test-pitgate11.py,test-pitgate12.py,test-pitgate13.py,test-pitgate14.py,test-pitgate15.py,test-pitgate16.py,test-pitgate17.py,test-pitgate18.py,test-pitgate19.py,test-pitgate2.py,test-pitgate20.py,test-pitgate21.py,test-pitgate22.py,test-pitgate23.py,test-pitgate24.py,test-pitgate25.py,test-pitgate26.py,test-pitgate27.py,test-pitgate28.py,test-pitgate29.py,test-pitgate3.py,test-pitgate30.py,test-pitgate31.py,test-pitgate32.py,test-pitgate33.py,test-pitgate34.py,test-pitgate35.py,test-pitgate36.py,test-pitgate37.py,test-pitgate38.py,test-pitgate39.py,test-pitgate4.py,test-pitgate40.py,test-pitgate41.py,test-pitgate42.py,test-pitgate43.py,test-pitgate44.py,test-pitgate45.py,test-pitgate46.py,test-pitgate47.py,test-pitgate48.py,test-pitgate49.py,test-pitgate5.py,test-pitgate50.py,test-pitgate51.py,test-pitgate52.py,test-pitgate53.py,test-pitgate54.py,test-pitgate6.py,test-pitgate7.py,test-pitgate8.py,test-pitgate9.py,test-preflight.py,test-production-e2e.py,test-r09fd4.py,test-r09resolve.py,test-r09spec.py,test-splitspec.py,test-stage9.py,test-suiterun2.py

SUITERUN4-TIMEOUT-REAL=3:test-rtcsurya.py,test-suitefix1.py,test-suitefix2.py

SUITERUN4-SKIP-RUNNABLE=1373

SUITERUN4-SKIPPED-SNAPSHOT=1481

Expectation check: brief expected fresh fail_real == 0 post-SUITEFIX2
+ SUITETRIAGE2 patterns. Actual 112 — expectation NOT met. Every name
above is a named REAL candidate with head line in the quoted signal.
Root-cause fixes are out of this measurement lane.

## Decomposition (verified name-by-name vs RUN2/RUN3 reports)

RUN4 fail_real 112 = 102 carryover (RUN3∩RUN4) + 10 new vs RUN3.
RUN3 fail_real 105 (postfix/aef9 and end classifier agree) −
dsdtfix/preinjected PASS − suitefix1 FAIL→TIMEOUT-real = 102.

SUITEFIX2 fixed-3 cohort in RUN4:

| Test | RUN3 skip@60 | RUN4 skip@60 |
|---|---|---|
| test-dsdtfix.py | FAIL-real | PASS rc0 19.659s |
| test-preinjected-wim.py | FAIL-real | PASS rc0 44.794s |
| test-production-e2e.py | FAIL-real | FAIL-real rc1 11.285s |

test-production-e2e.py is sole RUN2∩RUN4 carryover and persists as
REAL candidate: head `INFO  e2e harness seed_only=False
work=/home/signalss/galaxy-a71-win11arm/tmp/phase-prodimg2/test`.
SUITEFIX2 solo proof was rc0 ALL PASS 9.1s and builder sha unchanged
pre/post (`24ad2d43…` SUITEFIX2-end, mtime 16:54). In-suite context
differs: preceding test-prodimg2 FAILs in same window (excluded
other-singletons, head `PASS  exists-scripts/test-production-e2e.py`)
sharing `tmp/phase-prodimg2` scratch family. No rerun in this lane
(no-builds cap); named for triage lane.

102 carryover families (heads verbatim in quoted signal):
test-devsess26-57 (32, head `PASS audit: token present: '67108864'`),
test-pitgate (53, head `PASS audit: token present:
'BOOT-SIZE-NOT-FOUND'`), plus 17: test-checkfix1, test-checkmoorea1,
test-fd13build, test-fd14build, test-fd15build, test-fd16build,
test-fuzzfix2, test-fuzzfix3, test-guidecur1, test-hostguide,
test-preflight, test-r09fd4, test-r09resolve, test-r09spec,
test-splitspec, test-stage9, test-production-e2e. Mass audit-pin
families (85/102) match RUN3 pattern: later checks fail on live
sha/census/token drift under concurrent lanes, not 85 independent
product breaks — named here for triage, not adjudicated here.

10 new fail_real vs RUN3 (heads verbatim in quoted signal):
test-fd12build.py, test-fd12spec.py, test-fd14script.py,
test-fd14spec.py, test-fdscript1.py, test-fuzzfix11.py,
test-fuzzfix20.py, test-fuzzfix21.py, test-fuzzfix6.py,
test-suiterun2.py. Note test-suiterun2.py: head `FAIL audit missing
token SUITERUN2-FAIL-REAL=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py`
— its harness computes token via current classifier on RUN2 report
(=3 set, verified above) but SUITERUN2-AUDIT.md contains only the
=17 launch token (grep-verified, no =3 token); PASS in RUN3
(0.103s), FAIL in RUN4. Structural audit-token drift candidate.

SUITEFIX1 cohort: test-muperfect/test-chksum2/test-dwc3-hunt/
test-uke-port2 PASS, test-guide12 PASS, test-hostguide FAIL-real
relapse persists (`mode=static seed=False`, same head RUN1/RUN3/RUN4).

## Timeout classes @60s

timeout-real 3 (quoted above): test-rtcsurya.py (`timeout>60s`,
60.108s; RUN3 FAIL 24.804s), test-suitefix1.py (`timeout>60s`,
60.101s; RUN3 FAIL 33.966s), test-suitefix2.py (60.007s, head
`+ /usr/bin/python3 .../test-dsdtfix.py timeout=120s` — structural:
suitefix2 harness live-reruns 3 harnesses under 120s caps, cannot
fit runner 60s cap; new in RUN4 pool).
timeout-known-slow 5 (all KNOWN_SLOW list): test-image-rehearsal.py
(60.024s), test-prodimg1.py (60.108s), test-prodreh.py (60.025s),
test-winpe-real1.py (60.063s), test-winpebuild.py (88.096s overshoot).
timeout-infra-git-stall 0 (snapshot names skip-excluded).

## Three-run compare (plus RUN1 context)

| Metric | RUNNER1 plain@30 | SUITERUN2 plain@60 | SUITERUN3 skip@60 | SUITERUN4 skip@60 |
|---|---|---|---|---|
| DISCOVERED | 2797 | 2823 | 2839 | 2858 |
| RUN | 2793 | 2819 | 1361 | 1373 |
| PASS | 1713 | 1722 | 1155 | 1160 |
| FAIL | 1063 | 1094 | 201 | 205 |
| TIMEOUT | 17 | 3 | 5 | 8 |
| SKIPPED-SNAPSHOT | n/a (flag off) | n/a | 1474 | 1481 |
| fail_real (end classifier 1d287) | 5 | 3 | 105 | 112 |
| timeout_real (end classifier 1d287) | 1 | 0 | 0 | 3 |

Historical note: RUN2 plain post-triage fail_real=3 and RUN3 skip
fail_real=105 are retained-report classifications (immutable
reports, aef9); end-classifier parity verified above. RUN4 fresh
fail_real=112 under end classifier — the 3-name RUN2 set is now
1/3 PASS-fixed (dsdtfix, preinjected PASS), 1/3 persisting
(production-e2e), while the RUN3 mass-pin families persist and
10 new names enter. Plain vs skip PASS/FAIL totals not comparable
(snapshot pool excluded in RUN3/RUN4).

Excluded clusters RUN4 (end classifier): snapshot-scoped-by-design 0
(skip mode), live-tmp-state 32, race-concurrent-edit 8, snapshot-sha
11, missing-artifact 8, other-singletons 34, timeout-known-slow 5,
timeout-infra-git-stall 0. FAIL 205 = 112 fail_real + 93 excluded;
TIMEOUT 8 = 3 timeout_real + 5 known-slow.

## Report evidence (retained deliverable)

- New report: `tmp/phase-suiterun4/full-report.json`, 243360 bytes,
  sha256 `5bd21b0031fce3642dc69d3654b37750c20be5c634d444f832d95dab5873239d`. Meta: complete=true, timeout_s=60, wall_s=1069.952,
  discovered=2858, skip_snapshot=true, skipped_snapshot=1481 names,
  summary PASS=1160 FAIL=205 TIMEOUT=8 RUN=1373.
- Baselines preserved untouched:
  `tmp/phase-runner1/full-report.json` 453991 bytes sha256
  `332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`;
  `tmp/phase-suiterun2/full-report.json` 458656 bytes sha256
  `7065af5be3d365f68b02ea519a70f897db7b153a6d7a144da1076f39beca8b22`;
  `tmp/phase-suiterun3/full-report.json` 241314 bytes sha256
  `ca62b1d301020802419f0b43faa8d7b23cb15ece4987acee89ea8cdd69286f28`
  (identical before and after this lane).
- **Retained-file exception:** `tmp/phase-suiterun4/full-report.json`
  is deliberately retained in scratch as deliverable evidence and is
  the one file NOT cleaned. All other scratch (list files, seed flip
  copy, audit builder) removed; scratch otherwise clean except the
  retained report (verified after harness run).

## Harness

`scripts/test-suiterun4.py` (stdlib only; does NOT rerun the suite):
live mode parses the retained report, reconciles totals
(PASS+FAIL+TIMEOUT=RUN, summary vs counted,
DISCOVERED=RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT, skip_snapshot=true,
timeout_s=60), reclassifies via on-disk `scripts/suite-report.py`,
and asserts the fail_real/timeout_real/skip-runnable/
skipped-snapshot tokens above appear verbatim in this audit, plus
the zero-token iff fail_real==0. `--seed` flips the fail_real token
in a tmp copy under `tmp/phase-suiterun4/` -> validation FAIL rc1
(expected), copy removed.
Run proof: `logs/phase-suiterun4-harness.log` (live PASS),
`logs/phase-suiterun4-seed.log` (seed rc1 expected), post-cleanup
PASS rerun appended in the same harness log.

## Files delivered

- SUITERUN4-AUDIT.md (this file)
- scripts/test-suiterun4.py
- logs/phase-suiterun4-full.log
- logs/phase-suiterun4-probe.log
- logs/phase-suiterun4-suite-report.log
- logs/phase-suiterun4-baseline-runner1.log
- logs/phase-suiterun4-baseline-suiterun2.log
- logs/phase-suiterun4-baseline-suiterun3.log
- logs/phase-suiterun4-harness.log
- logs/phase-suiterun4-seed.log
- tmp/phase-suiterun4/full-report.json (retained exception, above)

Not changed by this lane: scripts/run-host-tests.py,
scripts/suite-report.py, any test-*.py other than new
test-suiterun4.py (minted after launch, not in RUN4 pool),
tmp/phase-runner1/*, tmp/phase-suiterun2/*, tmp/phase-suiterun3/*.
