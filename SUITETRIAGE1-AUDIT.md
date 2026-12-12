# SUITETRIAGE1-AUDIT — RUNNER1 full-suite triage (diagnosis only)

Caps honored: LIGHT only, no QEMU/emulation, no builds, no suite rerun,
no edits to `scripts/run-host-tests.py` or failing tests. Report read
only: `tmp/phase-runner1/full-report.json` (453991B, untouched).
Evidence logs: `logs/phase-suitetriage1-{analyze,inspect,timeoutcheck,spotcheck,taxonomy}.log`.

Verdict line: PASS=1713 FAIL=1063 TIMEOUT=17 RUN=2793 DISCOVERED=2797,
wall 1431.225s at `--timeout 30`. Counts sum token: 1713+1063+17=2793.
Discovery verdict token: NO-DISCOVERY-BUG.

## 1. Discovery reconciliation

Runner mechanism (`scripts/run-host-tests.py`, quoted verbatim):

- L28: `SCRIPTS = ROOT / "scripts"`
- L97: `discovered = sorted(p.name for p in SCRIPTS.glob("test-*.py"))`
- L29-31 EXCLUDED: `("test-guide35.py", "test-outcome4.py", "test-specx2.py", "test-guide33.py")`

`Path.glob` is non-recursive and rooted only at `scripts/`. No recursion
into `tmp/`, `vendor/`, or `out/` is possible through this line.

| Point in time | scripts/test-*.py count | Source |
|---|---|---|
| RUNNER1 lane start | 2794 | RUNNER1-AUDIT.md:33 |
| Full-run start (discovered) | 2797 (runnable 2793 + excluded 4) | full-report.json summary |
| RUNNER1 post-run check | 2805 | RUNNER1-AUDIT.md:83-85 |
| This lane, analysis snapshot | 2812 | live `SCRIPTS.glob("test-*.py")` |

Delta run→now: +15 gained, 0 lost. Gained since run (in report run-set +
excluded neither): test-checkfix1.py, test-checkreg1.py,
test-fd16build.py, test-flashplan1.py, test-flashrehearse1.py,
test-fuzz7.py, test-fuzz9.py, test-fuzzfix10.py, test-fuzzfix8.py,
test-guidecur1.py, test-photoval1.py, test-prod-rehearse2.py,
test-prodimg-payload.py, test-push342.py, test-seamfix1.py.
(Count 2812 predates this lane's own `scripts/test-suitetriage1.py`,
which adds one more on delivery.) Explanation: concurrent lanes added
test files during and after the 24-minute run (2794→2797→2805→2812);
discovery is a snapshot at runner start, exactly as designed.

Recursive scope check (live walk of whole repo):
test-*.py outside `scripts/`: 0 hits in every top-level dir
(tmp/vendor/out included). test-*.py in `scripts/` subdirs: 0.
Excluded 4 all still present live and absent from report run set
(asserted from JSON: `excluded ∩ run-set = ∅`, results unique 2793).

Discovery-fix SPEC: none. NO-DISCOVERY-BUG — line 97 quoted above is
the correct non-recursive mechanism; no fix lines proposed, nothing
applied (RUNNERFUZZ1 lane owns any runner changes).

## 2. FAIL taxonomy (1063 = 973+31+5+6+9+4+35)

Clusters grouped by filename family + first-fail-line signature, with
exemplar harness code inspected for the big families. Head line is the
first captured line (often an early PASS/ok), quoted verbatim.

| Cluster | n | Exemplars | Head line (verbatim) | Cause |
|---|---|---|---|---|
| SNAPSHOT-SCOPED-BY-DESIGN push | 325 | test-push100.py … test-push339.py (+push43prep, push51prep2) | `PASS commit-exists 4957a0e296c01e4cf7a63f2428174331b262ce6c` (322 of 325) | Each asserts HEAD==its own commit + `ls-remote origin HEAD == HEAD` (push100 docstring L14/L22). True only at its landing instant; HEAD moved on (push51prep2 head: `FAIL head-eq-cfeacfc8 b3659f83b404`). |
| SNAPSHOT-SCOPED-BY-DESIGN assets | 316 | test-assets10.py, test-assets158.py, test-assets172.py | `PASS ASSETS10-AUDIT.md present` (156); `DF_FREE_LIVE 46718038016` (146); `IMG_COUNT_LIVE 18` (14) | Asserts audit-embedded DF_FREE/HEAD/img-count tokens frozen at authoring (assets10 L7-10, assets172 tokens L6/L19); live df (~46G at run) and img count (18 vs token 15) have moved. |
| SNAPSHOT-SCOPED-BY-DESIGN release | 289 | test-release100.py, test-release12.py, test-release2.py | `ok    gate rows sequential ['G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7']` (258+30 variant) | Asserts RELEASE(N)-audit token sets (gate counts, sha/HEAD tokens, RUNBOOK-CURRENT wording, release100 L13-37); upstream audits/runbook drifted since. |
| SNAPSHOT-SCOPED-BY-DESIGN status | 14 | test-status222.py … test-status233.py, status1, status43 | `DISK_GATE_LIVE free=45383041024 gate=7441920000 margin=37941121024 verdict=PASS (snapshot-only, not asserted; gate watch)` | Token sets pinned to predecessor audits + live feeds/GenFw sizes (status222 L121-125); predecessors superseded. |
| SNAPSHOT-SCOPED-BY-DESIGN shafix | 12 | test-shafix84.py … shafix103 | `file /home/signalss/galaxy-a71-win11arm/SHAFIX103-AUDIT.md lines=39` | Asserts verbatim prior-harness FAIL lines/tokens (shafix84 L19-21) in upstream audits; chain moved. |
| SNAPSHOT-SCOPED-BY-DESIGN hangsynth | 11 | test-hangsynth10.py, hangsynth96/97 | `ok    audit: DELTA-ROWS token present` | Board-sha/HEAD/audit-token snapshot at authoring (hangsynth10 header); later audits exist (hangsynth96/97 heads state this themselves). |
| SNAPSHOT-SCOPED-BY-DESIGN feed | 6 | test-feedrestore{,2,3,4,5}.py, test-feedhash.py | `FAIL: live feed dir present (audit says FEED_ABSENT; update audit+harness); live feed GenFw present+exec (audit says absent; update audit+harness)` | Audit recorded feed ABSENT; feed was restored live afterwards — state flipped post-authoring, harness itself says update audit+harness. |
| LIVE-TMP-STATE | 31 | test-tmpimage315.py…339, test-tmpimage{,2,4}.py, test-tmprm{1,2,3}.py | `FAIL fails=['tmp/phase-drivers2 unexpectedly present (TRIO_ABSENT)']` (25) | Asserts tmp/phase-* trio absent / phase counts at authoring instant; concurrent lanes legitimately had those dirs during the 24-min run (still present now). |
| RACE-CONCURRENT-EDIT (guide) | 5 | test-guide7.py, test-guide8.py, test-safety1.py, test-runner1.py, test-runbook.py | `PASS live severity blocks-user=5 exp=5` (guide7) | TEST-GUIDE.md census edited mid-run 204→238 by concurrent lane (RUNNER1-AUDIT L46-49); guide7 asserts TEST-GUIDE sha, safety1 asserts census total, runner1 nested-failed on safety1 (RUNNER1-AUDIT L65-68). |
| SNAPSHOT-SHA script edited | 6 | test-audint.py, test-mcfgint.py, test-manifest.py, test-verify4.py, test-fuzzfix1.py, test-fdmemmap.py | `FAIL  stage-drivers-sha-eq-expected  9d873d38645b… expected=7b45ef9cee6b…` (verify4) | `scripts/stage-drivers.py` sha changed after these harnesses pinned it (live 9d873d38… vs pinned 7b45ef9c…/b66dba1d…). |
| MISSING-ARTIFACT | 9 | test-gpu-imm.py (rc=2, the only rc2 FAIL), test-audio-acpi.py, test-sdslot-acpi.py, test-touchwin.py, test-merged6.py, test-sensors-acpi.py, test-r09fd2.py, test-r09fd3.py, test-muperfect.py | `FAIL missing-input /home/signalss/galaxy-a71-win11arm/acpi/merged5/a71-merged5.dsl` (gpu-imm) | Inputs absent at run and mostly still absent now (`acpi/merged5/`, `acpi/perfect3/` verified absent); r09rev img was absent at run, present now (built later). muperfect crashes on missing `scripts/fd-build-windows8.sh` (only windows9/10/11 exist now) — unhandled FileNotFoundError traceback. |
| REAL-REGRESSION-CANDIDATE | 4 | test-chksum2.py, test-dwc3-hunt.py, test-hostguide.py, test-uke-port2.py | see §3 spot-rechecks | Did not fit snapshot families on head line alone; spot-rechecked live (§3). |
| OTHER-SINGLETONS (named) | 35 | listed below | mixed PASS/INFO heads, fail on later internal live checks | Each named individually; no shared signature. Not proven regressions — INFO-workspace harnesses (own tmp work dirs) and single-harness pins (own audit/HEAD/sha tokens). |

OTHER-SINGLETONS (35, from JSON minus clusters above):
test-audstack.py, test-audwin.py, test-cleanup.py
(`FAIL deleted-tracked==0: deleted-tracked=['EL3CNT1-AUDIT.md', 'scripts/test-el3cnt1.py']` — live git-state snapshot),
test-diskguard.py, test-docpush.py (`PASS local HEAD exists b3659f83b404` — stale HEAD pin),
test-dxepost.py, test-efirt.py (FD11 sha256=b6444567… pin, 21.1s),
test-fd11prep.py, test-flashcmd.py, test-flashdry.py, test-fuzz8.py,
test-genfwdiag.py, test-heap2int.py, test-mcfg.py
(`FAIL vendor mcfg: vendor snapshot SEC07150 must be 0 (residual)`),
test-mcfgstack.py, test-merge8.py, test-pilwin.py, test-pit.py,
test-prodimg.py, test-prodimg2.py, test-production-image.py,
test-relrc1.py, test-rtcsurya.py, test-scmdiag.py, test-specx.py,
test-taswimint.py, test-testguide.py (external `~/Downloads/…tar.md5.zip` path check),
test-touchint.py, test-ukeint.py, test-verify2.py, test-verify3.py,
test-wim-stage.py, test-winimg.py, test-winpeint.py, test-winpesynth.py.

Slowest FAILs corroborate heavy-harness snapshot checks, not hangs:
test-uke-port2.py 21.966s, test-efirt.py 21.134s, test-push43prep.py 10.258s.

## 3. TIMEOUT list (17, all killed at suite --timeout 30s)

| Test | Dur | Head line | Legit >30s? |
|---|---|---|---|
| test-bootmgr.py | 30.017 | `INFO  bootmgr harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img` | Plausible: hashes/copies 1.6GB winpe image |
| test-dsdtfix.py | 30.105 | `PASS  candidate-merged8-present  acpi/merged8/a71-merged8.dsl` | Plausible: merged8 compile chain |
| test-espdest.py | 30.122 | `INFO  espdest harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img` | Plausible: 1.6GB image work |
| test-fuzzfix4.py | 30.095 | `timeout>30s` | Plausible: meta-harness spawns subprocess harnesses (nice python3 …) |
| test-guide12.py | 30.288 | `timeout>30s` | Unexplained: no output captured before kill; no subprocess/ls-remote in code |
| test-image-rehearsal.py | 30.042 | `INFO  image=/home/signalss/galaxy-a71-win11arm/out/a71-esp-rehearsal.img seed=False` | Plausible: ESP image rehearsal |
| test-preinjected-wim.py | 30.108 | `INFO  preinj harness seed_only=False skip_regression=False work=…/tmp/phase-preinj/test` | Plausible: WIM injection pipeline |
| test-prodimg1.py | 30.096 | `PASS  audit-tokens-present  missing=[]` | Plausible: production-image pipeline |
| test-prodreh.py | 30.003 | `INFO  prodreh harness seed_only=False work=…/tmp/phase-prodreh/test` | Plausible: production rehearsal |
| test-production-e2e.py | 30.097 | `INFO  e2e harness seed_only=False work=…/tmp/phase-prodimg2/test` | Plausible: e2e WIM pipeline |
| test-push328.py | 30.041 | `timeout>30s` | No: `git ls-remote origin HEAD` stall (siblings ~1s; own git timeout none/60 > runner 30) |
| test-push329.py | 30.102 | `timeout>30s` | No: same ls-remote pattern |
| test-push44.py | 30.084 | `timeout>30s` | No: `git("ls-remote", "origin", "HEAD", timeout=60)` — own 60s budget exceeds runner 30s |
| test-push45.py | 30.102 | `timeout>30s` | No: same ls-remote pattern |
| test-testguide-push.py | 30.104 | `timeout>30s` | No: `git ls-remote origin ref` in code |
| test-winpe-real1.py | 30.025 | `SRC size=1677721600 win_off=838878208 …` | Plausible: 1.6GB source image parsing |
| test-winpebuild.py | 30.023 | `INFO  winpebuild harness seed_only=False img=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img` | Plausible: winpe build/image work |

Summary: 11 plausibly legit heavy image/WIM/compile/meta harnesses a
30s cap cuts (runner default is 60s); 5 ls-remote network stalls
(push328/329/44/45, testguide-push — no output because first checks
passed silently or output buffered before remote step); 1 unexplained
no-output kill (guide12). None are evidence of product deadlock.

## 4. Spot-rechecks (≤5 REAL candidates, run once each, nice, ≤60s)

Log: `logs/phase-suitetriage1-spotcheck.log`. Result: 0 NOW-PASS,
5 STILL-FAIL rc=1 — but every root cause is stale pin / patch drift /
missing file, none proven product-code regression:

| Test | Now | Root cause observed live |
|---|---|---|
| test-muperfect.py | STILL-FAIL | Unhandled FileNotFoundError: `scripts/fd-build-windows8.sh` absent (moved to MISSING-ARTIFACT above; harness also lacks the missing-input guard gpu-imm has) |
| test-chksum2.py | STILL-FAIL | `FAIL windows11 sha256 pinned b6444567515dec19…` — out/ FD rebuilt since pin (same b644… sha as test-efirt head) |
| test-dwc3-hunt.py | STILL-FAIL | `FAIL a71pkg-xhci-input.patch applies rc0` (exit=1) — patch context drifted vs target tree |
| test-hostguide.py | STILL-FAIL | `failures: 1` after all guide-token PASS lines — single stale guide-token check, consistent with TEST-GUIDE drift cluster |
| test-uke-port2.py | STILL-FAIL | `port1-defines mismatches=['UFS_QCOM_REG_UFS_CFG1=None!=0xdc', …]` — port1 source defines absent under expected names (file renamed/moved), 19 pass / 4 fail |

## 5. Verdict counts

- Report JSON parses; summary PASS=1713 FAIL=1063 TIMEOUT=17
  SKIP-EXCLUDED=4 RUN=2793 DISCOVERED=2797; 1713+1063+17=2793 ✓
- FAIL taxonomy: 973 snapshot-scoped + 31 live-tmp-state + 5 race-guide
  + 6 snapshot-sha + 9 missing-artifact + 4 real-candidate + 35 other
  singletons = 1063 ✓ (973+31+5+6+9+4+35=1063)
- TIMEOUT: 17 (11 legit-heavy, 5 ls-remote stalls, 1 unexplained guide12)
- Excluded 4 absent from run set ✓; discovery NO-DISCOVERY-BUG ✓
- REAL candidates spot-rechecked: 5 run, 0 NOW-PASS, 0 proven regressions
- Bottom line: the 38% FAIL rate is overwhelmingly snapshot-token
  harnesses asserting frozen DF/HEAD/sha/census state that has since
  moved — by design at authoring time, stale now. Runner discovery and
  dispatch behaved correctly; counts are an honest snapshot of a
  moving tree (2794→2797→2805→2812 files, TEST-GUIDE edited mid-run).
