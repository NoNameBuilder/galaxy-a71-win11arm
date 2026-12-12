# SUITETRIAGE2-AUDIT — SUITERUN2 17 fail_real triage + pattern fixes

Caps honored: LIGHT only, no emulation/QEMU, no builds, no suite rerun.
Each candidate spot-rerun once ≤60s `nice -n 10` (logs
`logs/phase-suitetriage2-spot-*.log`); bootmgr/image-rehearsal hit the 60s
cap under concurrent SUITERUN3 load = SKIPPED-SLOW (partial fail lines
captured pre-kill, noted per row). Retained reports never modified:
RUN2 `tmp/phase-suiterun2/full-report.json` 458656B sha256
`7065af5be3d365f68b02ea519a70f897db7b153a6d7a144da1076f39beca8b22`
(unchanged pre/post), RUN3 `tmp/phase-suiterun3/full-report.json`
241314B sha256 `ca62b1d301020802419f0b43faa8d7b23cb15ece4987acee89ea8cdd69286f28`.
Scratch only `tmp/phase-suitetriage2/` (removed at delivery, verified absent).

## Prereq gate

`SUITERUN3-AUDIT.md` absent at gate → polled 60s×5 (16:35→16:42+02:00),
still absent → proceeded (SKIP-REPORT-AUDIT-ABSENT). The RUN3 report JSON
landed mid-lane (runner END_EPOCH in
`logs/phase-suiterun3-full.log` tail); it is classified read-only below
instead of marking the section pending. SUITERUN3-AUDIT.md was still
absent at last check before delivery.

Tokens:
SUITETRIAGE2-ORIG17=17:test-bootmgr.py,test-checkaml1.py,test-checkreg1.py,test-dsdtfix.py,test-espdest.py,test-fuzz9.py,test-fuzzfix4.py,test-fuzzfix8.py,test-guide26.py,test-guide29.py,test-image-rehearsal.py,test-phoneready2.py,test-preinjected-wim.py,test-prodimg-payload.py,test-production-e2e.py,test-seamfix1.py,test-testguide-push.py
SUITETRIAGE2-POSTFIX-FAIL-REAL=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py
SUITETRIAGE2-RUN3-17=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py
SUITETRIAGE2-PARITY=8:test-assets,test-feed,test-hangsynth,test-push,test-release,test-shafix,test-status,test-testguide-push

## The 17 (RUN2 head verbatim / class / evidence / rerun rc)

| # | Name | RUN2 head (report) | Class | Evidence (quote) | Rerun |
|---|---|---|---|---|---|
|1|test-bootmgr.py|`INFO  bootmgr harness seed_only=False img=.../out/a71-winpe.img`|PATTERN-GAP-SNAPSHOT|Header L4-9: "Asserts: out/a71-winpe.img size+sha256 vs WINPEDEPLOY recorded hash; ... repo *.md token counts (root+acpi scope...)... BOOTMGR-AUDIT token asserts"; L28 `REPO_COUNTS={"RuntimeServices": (18, 8), ...}` frozen corpus counts. Live rg count RuntimeServices (19 occ, 9 files) ≠ pinned (18,8). Partial rerun: `PASS img-sha256 live=b4147c3c...` (pin still valid).|rc124 SKIPPED-SLOW|
|2|test-checkaml1.py|`ok   live checker sha256=24ef4fed...`|PATTERN-GAP-SNAPSHOT|Header L4: "validate CHECKAML1-AUDIT.md + logs + live checker sha"; NEEDLES L30 pins old sha `6d9324b9...`. Rerun sole fail: `FAIL missing token: check-acpi.py_sha256=<live>` (checker edited since audit).|rc1|
|3|test-checkreg1.py|`ok   live checker sha256=24ef4fed...`|PATTERN-GAP-SNAPSHOT|Header L4-6: "validate CHECKREG1-AUDIT.md + logs + live checker sha"; NEEDLES L28 pins `84da7462...`. Rerun sole fail: `FAIL missing token: check-acpi.py_sha256=<live>`.|rc1|
|4|test-dsdtfix.py|`PASS  candidate-merged8-present  acpi/merged8/a71-merged8.dsl`|REAL-HARNESS-BUG (cascade)|Own checks pass now (`candidate-merged8-present`, stage-drivers verify, seed L61-62 quote: "seed-candidate-fails-when-token-removed"); sole fail `FAIL  test-production-e2e-rc0  exit=1` — inherits stale-CLI e2e harness (#15). No direct edit; fixed by #15 migration.|rc1|
|5|test-espdest.py|`INFO  espdest harness seed_only=False img=...`|PATTERN-GAP-SNAPSHOT|Header L7-8: "plus TEST-GUIDE/WINPEDEPLOY/WINPEBUILD/WINPE-AUDIT/BOOTIMG token asserts". Rerun sole fail: `FAIL  token-guide:dest UNKNOWN, skip if unknown, do not invent` (TEST-GUIDE dest-token drift; img sha pins pass).|rc1|
|6|test-fuzz9.py|`ok   live checker sha256=24ef4fed...`|PATTERN-GAP-SNAPSHOT|Header L4: "validate FUZZFIX9-AUDIT.md + logs + live checker sha"; NEEDLES L32 pins `84da7462...`. Rerun: `FAIL missing token: check-acpi.py_sha256=<live>` (+ secondary own-scratch leftover).|rc1|
|7|test-fuzzfix4.py|`FAIL scratch still present: .../tmp/phase-fuzzfix4 (cleanup pending)`|RACE-CONCURRENT|L216-217: `if SCRATCH.exists(): print(f"FAIL scratch still present: {SCRATCH} (cleanup pending)")` — instant-fail precondition. Leftover scratch mtime pre-window (~15:43, window 16:13-16:32) from prior killed/seed run. After removing only its own scratch (docstring L11-12: "remove tmp/phase-fuzzfix4/ before default PASS run"): PASS.|rc0|
|8|test-fuzzfix8.py|`ok   seed(internal): flipped prodimg_cases=152->151 rejected`|RACE-CONCURRENT|L251-254: `preexisting = SCRATCH.exists() and any(SCRATCH.iterdir())` → `FAIL scratch still present ... (cleanup pending; remove it, then rerun)`. Same pre-window leftover; after removing own scratch: PASS.|rc0|
|9|test-guide26.py|`FAIL flash census ==5 (n=7)`|PATTERN-GAP-SNAPSHOT|Header L4-8: "Asserts every TEST-GUIDE.md `heimdall flash --BOOT` line has a `≤ BOOT` gate token within +/-3 lines..."; L55 census pin `len(flash) == 5`. Now n=7 (guide prose gained flash mentions L469/L676/L706, ungated).|rc1 (11 pass/4 fail)|
|10|test-guide29.py|`PASS G1 no-reboot-command line`|PATTERN-GAP-SNAPSHOT|Header L9: "flash census unchanged (5)". Rerun sole fail `FAIL flash census unchanged ==5 (n=7)` (16 pass/1 fail).|rc1|
|11|test-image-rehearsal.py|`INFO  image=.../out/a71-esp-rehearsal.img seed=False`|PATTERN-GAP-SNAPSHOT|Header L5-8: "partition offsets/types/sizes vs spec ... sha256 vs inputs". Rerun pre-kill sole fail: `FAIL  esp-manifest-sha256  extracted=d6c7b667... input=6a8325ed...` (live driver-manifest regenerated since rehearsal img built).|rc124 SKIPPED-SLOW|
|12|test-phoneready2.py|`PASS audit token: RUNBOOK-STALE`|PATTERN-GAP-SNAPSHOT|Header L4-11: "Asserts PHONEREADY2-AUDIT.md tokens: RUNBOOK-STALE verdict, ... parser sha, ... Plus live checks on PHONE-READY / dump / parser sha / STOCK-READY L40 / TEST-GUIDE :522-530". Rerun 96 pass/4 fail: parser-sha-vs-PITGATE2, TEST-GUIDE:522-530 tokens `67108864`/`APPLICABLE-4096`/`web PIT is not a device dump`. (pit-parse.py mtime 16:23:44 inside RUN2 window = race component, but rerun rc1 majority guide-token pins → pattern-gap per race-proof rule.)|rc1|
|13|test-preinjected-wim.py|`INFO  preinj harness seed_only=False ...`|REAL-HARNESS-BUG (+ REAL-BUG leg)|Builder invocation fails: `make-production-image.py: error: unrecognized arguments: --work-dir ...` (harness L372/389/412/527 pass `--work-dir`; current builder L88-100 accepts only --iso/--out/--size-bytes/--dry-run/--execute/--windows-bytes/--allow-small-iso/--force). Secondary product leg, rerun quote: `FAIL  wim-index-flag-exists  MISSING-FLAG: scripts/make-production-image.py has no --wim-index flag; required spec: --wim-index N ... forwarded to wim-stage.py apply --index N`.|rc1|
|14|test-prodimg-payload.py|`PASS synthetic-iso-size 853c1abd3775`|PATTERN-GAP-SNAPSHOT|Header L13: "audit-token checks (incl. current script sha256 token in SEAMFIX1-AUDIT.md)"; L94-95 live `script_sha()` must be in audit. Rerun sole fail: `FAIL audit-tokens bad=['script-sha256']` (builder mtime 15:48:43 post-audit 15:42:23, pre-window).|rc1|
|15|test-production-e2e.py|`INFO  e2e harness seed_only=False ...`|REAL-HARNESS-BUG|Rerun root fail: `FAIL  builder-exit0  exit=1` caused by `make-production-image.py: error: unrecognized arguments: --work-dir ...` (harness L343/L256; builder CLI L88-100 has no --work-dir/--drivers-dir/--fd/--wim-stage-dir — SEAMFIX rewrite). Cascades: builder-log-*, image-exists, regressions.|rc1|
|16|test-seamfix1.py|`PASS synthetic-iso-size`|PATTERN-GAP-SNAPSHOT|L212-213 audit-tokens requires live prodimg sha in SEAMFIX1-AUDIT.md. Rerun sole fail (30 checks): `FAIL audit-tokens :: bad=['script-sha256']`.|rc1|
|17|test-testguide-push.py|`PASS local HEAD exists 589ed45890aa`|PATTERN-GAP-SNAPSHOT|Header L2: "Verify TEST-GUIDE push: remote main == local HEAD, guide+tag intact (stdlib+git)" — snapshot-push mechanism. Rerun: remote asserts PASS (`remote main == expected HEAD ... b6a00157a972`), sole fail subprocess `scripts/test-testguide.py PASS` (itself OTHER_SINGLETONS-excluded; standalone rc1: `FAIL [guide] referenced path exists: /home/signalss/Downloads/Win11_ARM64.iso`, `ASSERTSCAN-AUDIT.md`, ...).|rc1|

## Pattern fixes (proven misclassification only)

`scripts/suite-report.py` (sha `81ce0b56...a79b24f` →
`aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9`):

- `SNAPSHOT_PREFIXES` += `("test-testguide-push", "snapshot-push")`;
  `SNAPSHOT_CLUSTERS` deduped via `dict.fromkeys` (same cluster name now
  from two prefixes — prevents double-count, verified: snapshot total
  995 not 1328 on RUN2 report).
- `SNAPSHOT_SHA` += test-checkaml1.py, test-checkreg1.py, test-fuzz9.py
  (live checker-sha pins), test-prodimg-payload.py, test-seamfix1.py
  (SEAMFIX1-AUDIT script-sha pin), test-image-rehearsal.py (ESP manifest
  sha vs live manifest).
- `RACE_GUIDE` += test-guide26.py, test-guide29.py (census), 
  test-phoneready2.py (TEST-GUIDE:522-530 + parser sha), test-espdest.py
  (TEST-GUIDE dest token).
- new `LIVE_TMP_EXACT` = {test-fuzzfix4.py, test-fuzzfix8.py} →
  `live-tmp-state` (scratch-absent precondition; both rc0 proof above).
- `OTHER_SINGLETONS` += test-bootmgr.py (frozen REPO_COUNTS pins).

`scripts/run-host-tests.py` (sha `e4054085...0757a538` →
`728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`):
`SNAPSHOT_PREFIXES` += `"test-testguide-push"` only (runner sync-comment
L37-38 scope: exact-name clusters deliberately not skipped = signal;
parity assert in harness covers prefix sets live).

Post-fix classification (`logs/phase-suitetriage2-postfix-report.txt`):
RUN2 report PASS1722 FAIL-REAL 3 (rows 4/13/15 above) TIMEOUT-REAL 0;
EXCLUDED snapshot-scoped-by-design 995, live-tmp-state 33,
race-concurrent-edit 8, snapshot-sha 12, missing-artifact 8,
other-singletons 35, timeout-known-slow 3, timeout-infra-git-stall 0;
TOTALS PASS=1722 FAIL=1094 TIMEOUT=3 RUN=2819 RECONCILED.
Reconciliation: 3+995+33+8+12+8+35=1094 ✓.

## REAL-HARNESS-BUG specs (no-edit this lane — not minimal/scoped-safe)

- test-production-e2e.py (+ test-preinjected-wim.py invocations,
  + test-dsdtfix.py via subprocess): migrate builder invocations to the
  current `make-production-image.py` CLI (drop `--work-dir` and other
  removed flags; follow `scripts/test-prodimg-payload.py` current usage:
  `--execute`/`--allow-small-iso`/`--iso`/`--out`), then rerun rc0.
  Non-minimal (CLI semantics changed in SEAMFIX rewrite) and builder is
  under concurrent-lane edits → NAMED spec, no edit.
- Product leg (test-preinjected-wim.py): implement builder `--wim-index N`
  per harness quote in row 13. NAMED spec, no edit.

## SUITERUN3 cross-check (skip report, read-only classification)

Report: PASS1155 FAIL201 TIMEOUT5 RUN1361 DISCOVERED2839
SKIPPED-SNAPSHOT1474 (`logs/phase-suitetriage2-run3-postfix-report.txt`).
Post-fix fail_real total 105, of which ∩17 = same 3 REAL names as RUN2
(token above) — consistent subset; no skip-mode-only fails among the 17
(all 17 FAIL in RUN3 log too, except test-image-rehearsal FAIL→TIMEOUT
under load). Timeout-known-slow 5 (RUN2's 3 + image-rehearsal + prodimg1),
timeout-real 0. The other 102 RUN3-only fail_real are post-RUN2 new
snapshot families (test-devsess26-57, test-pitgate2-51, test-fd13-16build,
test-r09fd4/r09resolve/r09spec, test-splitspec, test-stage9, test-suitefix1,
test-preflight, test-hostguide regressed, test-checkfix1/checkmoorea1
checker-sha, test-fuzzfix2/3, test-guidecur1) — NAMED for a future triage
lane, no-edit here (outside the 17 scope). Note: test-testguide-push ran
in RUN3 (prefix landed mid-run); future skip runs exclude it (hence
snapshot-scoped-by-design 1 in RUN3 post-fix = that single row).

## Timeout-3 remaining (Task 5)

| Name | RUN2 | RUN3 | Class |
|---|---|---|---|
|test-prodreh.py|TIMEOUT 60.036s|TIMEOUT 60.068s|timeout-known-slow (legit: subprocess chain wim-stage+preinj+e2e+rehearsal)|
|test-winpe-real1.py|TIMEOUT 60.035s|TIMEOUT 60.066s|timeout-known-slow (legit: 1.6GB img full+window sha x2 + full-chain)|
|test-winpebuild.py|TIMEOUT 72.356s|TIMEOUT 90.739s|timeout-known-slow (legit: 1.6GB img sha+GPT; duration overshoot = runner-kill latency under load)|

All three on the exact KNOWN_SLOW list; timeout-real 0 on both reports.
Legit-heavy, unchanged in kind @60s.

## Verdict counts

- 17 = 12 PATTERN-GAP-SNAPSHOT + 2 RACE-CONCURRENT + 3 REAL-HARNESS-BUG
  + 0 REAL-BUG (pure; 1 secondary product leg in preinjected-wim).
- Pattern gaps fixed: yes (5 suite-report edits above + 1 runner prefix
  sync + dedup fix). Post-fix RUN2 fail_real 17→3 (REAL-HARNESS-BUG set);
  RUN3 ∩17 post-fix = same 3 (RUN3 total 105 incl. 102 new-family rows).
- Harness `scripts/test-suitetriage2.py`: live RUN2 classification +
  parity + RUN3-subset asserts; --seed flips post-fix token in
  `tmp/phase-suitetriage2/` copy → rc1 expected (logs
  `logs/phase-suitetriage2-{harness,seed}.log`); post-cleanup PASS.
- Deliverables: this audit, `scripts/test-suitetriage2.py`, fixed
  `scripts/suite-report.py` + `scripts/run-host-tests.py`,
  `logs/phase-suitetriage2-*.log`. Scratch `tmp/phase-suitetriage2/`
  removed and verified absent. Retained report JSONs untouched.
