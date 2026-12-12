# SUITEREPORT1-AUDIT — scripts/suite-report.py (REAL-signal reporter)

Caps honored: LIGHT only, no QEMU/emulation, no builds, no suite rerun.
Reads existing `tmp/phase-runner1/full-report.json` only (453991B,
untouched, read-only) plus synthetic JSONs in `tmp/phase-suitereport1/`
(scratch, removed after harness run, verified absent at delivery).
`scripts/run-host-tests.py` not modified (RUNNERFUZZ1 owns it).
Python stdlib only, `nice -n 10`, each run <1s.
Evidence logs: `logs/phase-suitereport1-real.log`,
`logs/phase-suitereport1-real-json.log`,
`logs/phase-suitereport1-harness.log`.

Verdict tokens: `1713+1063+17=2793`, `973+31+5+6+8+5+35=1063`.

## 1. Report schema (source: runner writer lines, read-only)

`scripts/run-host-tests.py` L182-183 (per-test row):

```python
results.append({"name": name, "rc": rc, "status": status,
                "duration_s": duration, "fail_head_line": head})
```

L200-205 (report object):

```python
data = {"complete": True, "timeout_s": args.timeout,
        "only": list(args.only), "wall_s": wall_s,
        "discovered": len(discovered),
        "excluded_hardcoded": list(EXCLUDED),
        "skip_excluded": excluded_present,
        "results": results, "summary": summary}
```

Live parse of the real report: keys
`complete, timeout_s, only, wall_s, discovered, excluded_hardcoded,
skip_excluded, results, summary`; summary
`PASS=1713 FAIL=1063 TIMEOUT=17 SKIP-EXCLUDED=4 RUN=2793 DISCOVERED=2797`;
2793 results, statuses PASS/FAIL/TIMEOUT, sample row
`{'name': 'test-accfix1.py', 'rc': 0, 'status': 'PASS', 'duration_s': 1.85, 'fail_head_line': ''}`.
Head line is the first captured stderr/stdout line (runner L50-55
`_head_line`), often an early PASS/INFO line — corroboration only,
never a classifier input here (see sec.2).

## 2. Classification patterns (SUITETRIAGE1 taxonomy, quoted)

Triage grouping rule (SUITETRIAGE1 L53-55), verbatim:
"Clusters grouped by filename family + first-fail-line signature, with
exemplar harness code inspected for the big families. Head line is the
first captured line (often an early PASS/ok), quoted verbatim."

Implemented name-based: live prefix/name counts on the real report
reproduce every triage cluster count exactly (asserted in the harness),
so head-line substrings are not needed and not used. Excluded FAIL
clusters:

| Reporter cluster | n | Name rule | Triage quote (verbatim head / cause) |
|---|---|---|---|
| snapshot-push | 325 | prefix `test-push` | `PASS commit-exists 4957a0e296c01e4cf7a63f2428174331b262ce6c` (322 of 325); "Each asserts HEAD==its own commit + `ls-remote origin HEAD == HEAD`" |
| snapshot-assets | 316 | prefix `test-assets` | `PASS ASSETS10-AUDIT.md present`; "Asserts audit-embedded DF_FREE/HEAD/img-count tokens frozen at authoring" |
| snapshot-release | 289 | prefix `test-release` | `ok    gate rows sequential ['G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7']`; "Asserts RELEASE(N)-audit token sets" |
| snapshot-status | 14 | prefix `test-status` | `DISK_GATE_LIVE free=45383041024 gate=7441920000 margin=37941121024 verdict=PASS (snapshot-only, not asserted; gate watch)` |
| snapshot-shafix | 12 | prefix `test-shafix` | `file /home/signalss/galaxy-a71-win11arm/SHAFIX103-AUDIT.md lines=39`; "Asserts verbatim prior-harness FAIL lines/tokens" |
| snapshot-hangsynth | 11 | prefix `test-hangsynth` | `ok    audit: DELTA-ROWS token present`; "Board-sha/HEAD/audit-token snapshot at authoring" |
| snapshot-feed | 6 | prefix `test-feed` | `FAIL: live feed dir present (audit says FEED_ABSENT; update audit+harness); live feed GenFw present+exec (audit says absent; update audit+harness)` |
| live-tmp-state | 31 | prefixes `test-tmpimage`, `test-tmprm` | `FAIL fails=['tmp/phase-drivers2 unexpectedly present (TRIO_ABSENT)']` (25); "Asserts tmp/phase-* trio absent / phase counts at authoring instant" |
| race-concurrent-edit | 5 | exact names `test-guide7.py`, `test-guide8.py`, `test-safety1.py`, `test-runner1.py`, `test-runbook.py` | `PASS live severity blocks-user=5 exp=5` (guide7); "TEST-GUIDE.md census edited mid-run" |
| snapshot-sha | 6 | exact names `test-audint.py`, `test-mcfgint.py`, `test-manifest.py`, `test-verify4.py`, `test-fuzzfix1.py`, `test-fdmemmap.py` | `FAIL  stage-drivers-sha-eq-expected  9d873d38645b… expected=7b45ef9cee6b…` (verify4) |
| missing-artifact | 8 | exact names `test-gpu-imm.py`, `test-audio-acpi.py`, `test-sdslot-acpi.py`, `test-touchwin.py`, `test-merged6.py`, `test-sensors-acpi.py`, `test-r09fd2.py`, `test-r09fd3.py` | `FAIL missing-input /home/signalss/galaxy-a71-win11arm/acpi/merged5/a71-merged5.dsl` (gpu-imm) |
| other-singletons | 35 | exact names (triage sec.2 list): test-audstack, audwin, cleanup, diskguard, docpush, dxepost, efirt, fd11prep, flashcmd, flashdry, fuzz8, genfwdiag, heap2int, mcfg, mcfgstack, merge8, pilwin, pit, prodimg, prodimg2, production-image, relrc1, rtcsurya, scmdiag, specx, taswimint, testguide, touchint, ukeint, verify2, verify3, wim-stage, winimg, winpeint, winpesynth (all `.py`) | "Each named individually; no shared signature. Not proven regressions" |

Snapshot-scoped-by-design aggregate = 325+316+289+14+12+11+6 = 973.

Divergence from triage split, by design: triage taxonomy is
`973+31+5+6+9+4+35=1063` (missing-artifact 9, real-candidate 4). The
reporter moves `test-muperfect.py` from missing-artifact to fail_real,
because triage sec.4 targets it as a real harness bug: "Unhandled
FileNotFoundError: `scripts/fd-build-windows8.sh` absent (moved to
MISSING-ARTIFACT above; harness also lacks the missing-input guard
gpu-imm has)". Reporter split is therefore `973+31+5+6+8+5+35=1063`:
missing-artifact 8 excluded, fail_real 5.

Any FAIL matching no rule above is `fail_real`. On the real report
that is exactly the 5 SUITEFIX1-targeted tests: test-chksum2.py,
test-dwc3-hunt.py, test-hostguide.py, test-muperfect.py,
test-uke-port2.py (triage sec.4 spot-rechecks; triage sec.2
REAL-REGRESSION-CANDIDATE 4 = chksum2/dwc3-hunt/hostguide/uke-port2,
"Did not fit snapshot families on head line alone").

TIMEOUT rules (triage sec.3, verbatim summary): "11 plausibly legit
heavy image/WIM/compile/meta harnesses a 30s cap cuts (runner default
is 60s); 5 ls-remote network stalls (push328/329/44/45,
testguide-push); 1 unexplained no-output kill (guide12)."

| Reporter cluster | n | Rule |
|---|---|---|
| timeout-known-slow | 11 | exact names: test-bootmgr, test-dsdtfix, test-espdest, test-fuzzfix4, test-image-rehearsal, test-preinjected-wim, test-prodimg1, test-prodreh, test-production-e2e, test-winpe-real1, test-winpebuild (all `.py`) — quoted token `timeout-known-slow 11` |
| timeout-infra-git-stall | 5 | exact names: test-push328.py, test-push329.py, test-push44.py, test-push45.py, test-testguide-push.py — quoted token `timeout-infra-git-stall 5` |
| (real) | 1 | any other TIMEOUT; on the real report test-guide12.py (`timeout>30s`, "Unexplained: no output captured before kill") |

## 3. CLI decisions

- `suite-report.py REPORT.json [--json] [--include-snapshot]`.
- Default text: `PASS <n>`, `FAIL-REAL <n>` + `- name : head` lines,
  `TIMEOUT-REAL <n>` + lines, per-cluster `EXCLUDED ...` counts
  (snapshot aggregate, live-tmp, race, snapshot-sha, missing, other,
  timeout-known-slow, timeout-infra-git-stall), final
  `TOTALS PASS=.. FAIL=.. TIMEOUT=.. RUN=.. RECONCILED`.
- `--include-snapshot` decision: grouped counts only — prints
  `SNAPSHOT-INCLUDED grouped-counts-only` plus the 7 snapshot
  subcluster counts. Never member names, never 973 lines.
- `--json`: `{"pass": int, "fail_real": [names], "timeout_real":
  [names], "clusters": {granular-cluster: count}, "totals": {...}}`.
  Flag `--include-snapshot` does not change JSON (clusters are always
  grouped counts).
- Exit: 0 when a report is classified (reporter, not a gate — even
  with fail_real non-empty); 2 clean `ERROR: ...` on stderr, no
  traceback, for missing file, malformed JSON, bad schema (non-object,
  missing results, bad status, duplicate names, incomplete report),
  or totals mismatch (computed counts vs `summary`, `RUN` vs results
  length, and internal PASS+FAIL+TIMEOUT == RUN after classification).

## 4. Real-report output (verbatim, `logs/phase-suitereport1-real.log`)

```
PASS 1713
FAIL-REAL 5
- test-chksum2.py : --- source (basecore feed) ---
- test-dwc3-hunt.py : mode: POSITIVE (usable stock pair found externally, FD11 vendoring required)
- test-hostguide.py : mode=static seed=False
- test-muperfect.py : Traceback (most recent call last):
- test-uke-port2.py : INFO NO Windows driver compile attempted/claimed (no MSVC ARM64/WDK on this Linux host)
TIMEOUT-REAL 1
- test-guide12.py : timeout>30s
EXCLUDED snapshot-scoped-by-design 973
EXCLUDED live-tmp-state 31
EXCLUDED race-concurrent-edit 5
EXCLUDED snapshot-sha 6
EXCLUDED missing-artifact 8
EXCLUDED other-singletons 35
EXCLUDED-TIMEOUT timeout-known-slow 11
EXCLUDED-TIMEOUT timeout-infra-git-stall 5
TOTALS PASS=1713 FAIL=1063 TIMEOUT=17 RUN=2793 RECONCILED
```

Quoted tokens: `EXCLUDED snapshot-scoped-by-design 973`, `FAIL-REAL 5`,
`TIMEOUT-REAL 1`. `--json` output (`logs/phase-suitereport1-real-json.log`):
fail_real `[test-chksum2, test-dwc3-hunt, test-hostguide, test-muperfect,
test-uke-port2]` (`.py`), timeout_real `[test-guide12.py]`, clusters
push 325 / assets 316 / release 289 / status 14 / shafix 12 /
hangsynth 11 / feed 6 / live-tmp 31 / race 5 / snapshot-sha 6 /
missing 8 / other 35 / timeout-known-slow 11 / timeout-infra-git-stall 5.

## 5. Tests (`scripts/test-suitereport1.py`, log `logs/phase-suitereport1-harness.log`)

- Seed: `--seed` flips taxonomy token `973+31+5+6+8+5+35=1063` in a
  scratch copy under `tmp/phase-suitereport1/`; validation of the copy
  fails — harness rc1 (expected, `SEED_EXPECTED_FAIL`).
- Default (post-cleanup): audit tokens present; real-report `--json`
  asserts pass=1713, fail_real set == expected 5, timeout_real ==
  `[test-guide12.py]`, clusters dict exact, totals/sums reconcile,
  excluded-4 absent from run set; `--include-snapshot` grouped-only
  (no member names, <=40 lines).
- Synthetic tiny report in scratch (2 PASS, 1 fail-real
  test-chksum2.py, 1 fail-snapshot test-push999.py, 1 timeout-unknown
  test-mystery-timeout.py): text tokens, exact `--json`, grouped-only
  `--include-snapshot`; malformed JSON rc2, missing file rc2, summary
  mismatch rc2 — all clean `ERROR`, no Traceback.
- Scratch synthetics are removed by the harness before exit; seed
  scratch removed by lane cleanup; `tmp/phase-suitereport1/` absent
  at delivery.

## 6. Limits / maintenance

- Pattern drift: new snapshot harnesses minted under new families (or
  renamed/retired exact-name singletons) fall through to fail_real —
  safe direction (noise becomes visible, signal is never hidden), but
  the excluded sets must be re-derived from the next triage and this
  file's tables updated; the harness's hardcoded real-report asserts
  then fail loudly until regenerated for the new report.
- Prefix families are coarse by design (triage family definition): any
  future `test-push*`/`test-assets*`/`test-release*` FAIL is excluded
  even if that harness later gains a genuine regression — triage, not
  this reporter, is the arbiter for reclassifying a family.
- Timeout lists are exact-name (11 + 5 from the 30s run); a heavy
  harness exceeding a different `--timeout` may classify differently
  on a future report. Unknown timeouts surface as real — intended.
- Head lines are printed for context only; they are first-captured
  lines (often PASS/INFO), not diagnoses.

Deliverables: `SUITEREPORT1-AUDIT.md` (this file),
`scripts/suite-report.py`, `scripts/test-suitereport1.py`,
`logs/phase-suitereport1-{real,real-json,harness}.log`. Nothing else
changed; `tmp/phase-runner1/full-report.json` and
`scripts/run-host-tests.py` untouched.
