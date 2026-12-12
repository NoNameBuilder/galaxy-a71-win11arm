# FUZZ17-AUDIT — seeded fuzz of scripts/run-host-tests.py NEW --skip-snapshot mode (RUNNERSKIP1)

Caps honored: PYTHON-ONLY, LIGHT only, `nice -n 10`, fuzz wall ≤45s,
per-case 2s (subprocess-enforced), no emulation/QEMU ever, no builds,
no full-suite run (real tree used at `--list` scale plus tiny
single-test runs only). Scratch only `tmp/phase-fuzzfix17/`
(fuzz tree + reports; removed by harness/final cleanup, verified
absent at delivery). Evidence: `logs/phase-fuzzfix17-*.log`.

Caveat: SUITERUN2 lane's background suite may be live with an
already-loaded older runner process; edits to the runner file do
not affect a loaded process. This lane made no runner edit at all
(verdict NONE-FOUND, below), so no in-flight process is affected
either way; all fuzz invocations are fresh processes on the live
file. Concurrent lanes landed new `scripts/test-*.py` files during
this lane (observed mid-run, below), so discovery counts are
delivery-time snapshots; the harness recounts live and hardcodes
nothing.

## Gate + target snapshot

- PREREQ GATE PASS on first probe (no polling needed):
  `RUNNERSKIP1-AUDIT.md` present, and `--help` lists
  `--skip-snapshot`; `--list --skip-snapshot` rc0 (probe instant:
  DISCOVERED 2829, skip RUNNABLE 1354).
- Start=end sha256 `scripts/run-host-tests.py`:
  `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538`
  (matches RUNNERSKIP1 new sha; unchanged — no runner fix needed).
- `scripts/suite-report.py` sha256 (unchanged, read-only):
  `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f`.
- Verdict: **NONE-FOUND** (0 runner violations in final rerun;
  no FUZZFIX17 fix file — single-audit delivery).

## Pattern source + sync verdict (live, set equality PASS)

Decision (RUNNERSKIP1 sec.1): COPY, not import — hyphenated
`suite-report.py` filename would need an importlib shim; runner
carries a sync comment. Live code quotes:

runner `run-host-tests.py:37-46`:
`# sync: suite-report.py SNAPSHOT_PREFIXES ...` /
`SNAPSHOT_PREFIXES = ("test-push", "test-assets", "test-release",
"test-status", "test-shafix", "test-hangsynth", "test-feed")` /
`def _is_snapshot(name): return name.startswith(SNAPSHOT_PREFIXES)`.

suite-report `suite-report.py:30-38`: same 7 prefixes paired with
cluster names (`("test-push", "snapshot-push")`, ...,
`("test-feed", "snapshot-feed")`).

Drift check (fuzz case `drift-00`, both modules loaded live):
runner tuple == suite-report prefix tuple exactly —
`('test-push', 'test-assets', 'test-release', 'test-status',
'test-shafix', 'test-hangsynth', 'test-feed')`. **DRIFT: none.**
Skip semantics live in runner lines 150-153 (pool reduction before
`--only`), 174-177 (`--list` SKIP-SNAPSHOT section, flag-on only),
219-225 (summary `SKIPPED-SNAPSHOT`), 231-232 (report additive
fields `skip_snapshot`/`skipped_snapshot`).

## Counts (live recounts; tree moves under concurrent lanes)

| Instant | DISCOVERED | Plain RUNNABLE | Snapshot in pool | Skip RUNNABLE |
|---|---|---|---|---|
| RUNNERSKIP1 delivery | 2828 | 2824 | 1471 | 1353 |
| FUZZ17 rerun start | 2831* | 2827 | 1472 | 1355 |
| FUZZ17 rerun end | 2832* | 2828 | 1473 | 1355 |
| Baseline harnesses (verbatim run) | 2832 | 2828 | 1473 | 1355 |

(*DISCOVERED = plain + EXCLUDED present 4; rerun INFO lines print
plain/snap.) Mid-run delta observed by the driver itself:
`delta_names=['test-push346.py']` — a concurrent lane landing one
snapshot harness during the 37.9s rerun, exactly explaining
2827→2828. Delta vs RUNNERSKIP1 baseline (2824→2828 plain) is
only newly landed test files between lanes plus that named file;
plain-unchanged proof is stronger than token compare: every
real-tree `--list` fuzz case asserted RUN set == live glob recount
(glob minus EXCLUDED-4) taken at check time, and
`test-runnerskip1.py` verbatim asserts the same live equality.
Own `scripts/test-fuzzfix17.py` (+1 plain, non-snapshot) landed
after the fuzz rerun; harness recounts live. EXCLUDED-4
(test-guide35/test-outcome4/test-specx2/test-guide33) absent from
every RUN set in both modes (asserted per case).

## Method (seed 20261229, 227 cases)

Deterministic RNG seed **20261229**. 227 cases: drift-check 1;
flag forms 22 (`--skip-snapshot=true/1/junk/false`, duplicates,
flag after `--`, trailing `--`, `--skip-snapshotjunk`,
case variants, unknown `--` forms, abbrev forms); real-tree
`--only` × skip/plain 42 (snapshot-only, real, mixed-duplicate,
excluded-only, nomatch, empty, unicode/case, `test-`/`.py`
broad patterns — all via `--list`, oracle = live recount);
`--timeout` forms × skip 25 (valid incl. `+5`/`05`/unicode-digit/
` 5`, garbage/0/negative/float/empty/86401/huge/5000-digit,
missing value); `--report` validation under skip 18 (list-combo,
empty, dir, outside, `~`, symlink-dir/file escape, parent-is-file,
>255B component, `.py` sentinel victim, traversal — all pre-run
rc2; plus 4 tiny valid real runs); scratch-tree pattern edges 75
(24 fake tests in a copied runner tree — discovery root is
script-relative, runner line 32 `ROOT = Path(__file__)...`, so the
copy is faithful; snapshot lookalikes `test-feeding`/`test-pushfake`
vs containing-but-not-prefix `test-docpush`/`test-testguide-push`/
`test-zzfeed`, live-tmp `test-tmpimage1`, snapshot-sha `test-audint`,
race-name `test-safety1` fakes; `--list` ×60 pattern/skip matrix,
run-mode ×11, reports ×4 incl. suite-report parse); help/unknown 14;
seeded flag-order combos 30 (RNG shuffle of whole flag units).

Oracle per case: elapsed ≤2s (kill = TIMEOUT2S violation),
rc ∈ {0,1,2}, no `Traceback`, no result lines on rejects,
skip mode never lists/runs/reports a snapshot-prefix name,
EXCLUDED-4 never in any RUN/results set, `--list` RUN set ==
expected filtered pool exactly, empty-after-filter (incl.
empty-pattern refuse, RUNNERFUZZ1 hardening) → clean rc2,
report cases: JSON strict-parses, `skip_snapshot` bool +
`skipped_snapshot` pool list + summary `SKIPPED-SNAPSHOT`
consistent, `scripts/suite-report.py --json` rc0 and its
classification consistent (no skipped name in results;
real `test-audint` FAIL classified `snapshot-sha`, not fail_real).

## Results

First run (225 cases, `logs/phase-fuzzfix17-fuzz1.log`): 6
violations, **all fuzz-driver bugs, runner behaviour correct in
each** (minimized):

- B37 oracle string bug: driver expected pattern
  `test-accfix11.py` (bad `.replace` hack); argv correctly carried
  `test-accfix1` and runner correctly rc0-listed it in skip mode.
- F15/F24/F27 generation bug: RNG inserted `--skip-snapshot`
  between `--timeout`/`--only` and its value; runner correctly
  rc2-clean (`expected one argument`, no traceback). Driver now
  shuffles whole flag units (same seed; two explicit split-pair
  cases G13/G14 retained as rejects).
- D18 TIMEOUT2S: vehicle `test-accfix1` measured 1.77–1.93s
  wall under load average 26 (concurrent lanes; siblings'
  in-report durations 1.78–1.85s) against the 2s/case cap —
  environment load, not runner hang (3 sibling runs completed
  PASS rc0 with consistent reports). Report-case vehicle switched
  to `test-audint.py` (snapshot-sha cluster, fast FAIL rc1 live,
  0.26s wall); accfix1 PASS-vehicle coverage retained via
  `test-runnerskip1.py` + `test-fuzzfix17.py` harnesses (60s
  harness timeouts, standard for this repo).

Two further driver-only faults surfaced on the first rerun and
were fixed before the counted rerun (broken-symlink guard at
setup; stale `d-report.json` from run 1 not cleaned at driver
start; audint classification assert scoped to real-tree cases).
No runner line changed at any point.

Final rerun, same seed 20261229 (`logs/phase-fuzzfix17-rerun.log`):
**227 cases, 0 violations, wall 37.90s** (≤45s), rc0.

Non-violations noted: argparse `allow_abbrev` is inherited
default — `--skip`/`--skip-snap`/`--s` act as `--skip-snapshot`
with exactly correct skip semantics (asserted as list cases);
pre-existing for all long flags since RUNNER1, deliberately not
changed here (minimal scope; semantics safe). Unicode-digit
`--timeout` accepted as int (RUNNERFUZZ1 noted, left as-is).
Trailing bare `--` → rc2 unrecognized (parser has no positionals).
RUNNERFUZZ1 hardened surfaces intact under skip mode: empty
`--only` refuse, `--report` validation refusals pre-run,
`--timeout` cap 86400 — each re-asserted in categories B/C/D.

## Baselines (verbatim, post-fuzz; runner unchanged)

- `scripts/test-runnerskip1.py`: PASS rc0
  (`logs/phase-fuzzfix17-baseline-runnerskip1.log`) — plain==live
  recount, skip==plain−snapshot (1473), snapshot-only rc2, tiny
  flag on/off reports parse in suite-report.
- `scripts/test-runnerfuzz1.py`: PASS rc0
  (`logs/phase-fuzzfix17-baseline-runnerfuzz1.log`) — excluded-only,
  bad/huge timeout, traversal/dir report refuse, empty `--only`,
  tiny run + strict report.
- Harness `scripts/test-fuzzfix17.py`: `--seed` flips
  `skipped_snapshot` token in a scratch copy of this audit →
  `SEED_EXPECTED_FAIL` rc1 (expected); default run PASS rc0
  (plain vs skip `--list` delta>0 == snapshot recount,
  snapshot-only `--only test-push`+skip rc2 clean, suite-report
  parses skip-report with consistent fields). See
  `logs/phase-fuzzfix17-harness.log`. Scratch
  `tmp/phase-fuzzfix17/` removed by harness, verified absent.

Deliverables: `FUZZ17-AUDIT.md` (this file; no FUZZFIX17-AUDIT.md
— NONE-FOUND), `scripts/test-fuzzfix17.py`,
`logs/phase-fuzzfix17-*.log`. Runner untouched:
sha256 start=end `e40540853c0f...a538`.
