# RUNNERSKIP1-AUDIT — `--skip-snapshot` mode for scripts/run-host-tests.py

Caps honored: LIGHT only, no QEMU/emulation, no builds, no full-suite
run. Python stdlib only, `nice -n 10`, every run ≤60s (list-scale plus
two tiny single-test runs). Scratch only `tmp/phase-runnerskip1/`
(removed, verified absent at delivery). Evidence:
`logs/phase-runnerskip1-*.log`.

Start sha (live, matches expected): `b8556b5a083e5a5f6ef79c1da23cec83037f1e56d11ab008702f4cbd747e45bb`
(run-host-tests.py, RUNNERFUZZ1 hardening: empty-pattern refuse, report
validation, timeout cap — all preserved untouched).
New sha: `e40540853c0f08c428ae4c98618516b04281d79417373f0df68dd6710757a538`.
Caveat: SUITERUN2 lane may run the suite concurrently; it already loaded
the runner at process start, so this edit does not affect its in-flight
process. Concurrent lanes add `test-*.py` files during the lane, so
discovery counts below are a delivery-time snapshot; the harness
recounts live and never hardcodes them.

## 1. Design (minimal diff)

- New flag `--skip-snapshot` (store_true). When set, snapshot-matched
  names are removed from the runnable pool before `--only` filtering.
  Default unchanged: plain run = all non-EXCLUDED-4 tests.
- Pattern source decision: COPY, not import. `suite-report.py` exposes
  `SNAPSHOT_PREFIXES` cleanly and has an `if __name__ == "__main__"`
  guard (no import side effects), but its hyphenated filename blocks a
  plain `import`, forcing an importlib file-loader shim (~10 lines) in
  the runner. Copied list carries `# sync: suite-report.py
  SNAPSHOT_PREFIXES` comment. Drift risk: if suite-report.py prefixes
  change, runner copy goes stale — mitigated live by the harness,
  which recounts snapshot names via suite-report.py itself and asserts
  the runner's skip section equals that recount exactly.
- SKIP set = the 7 snapshot-scoped-by-design prefix families ONLY
  (`test-push`, `test-assets`, `test-release`, `test-status`,
  `test-shafix`, `test-hangsynth`, `test-feed`; RUNNER1 taxonomy
  `325+316+289+14+12+11+6=973`). Deliberately NOT skipped (signal,
  still runnable in skip mode): live-tmp (`test-tmpimage`,
  `test-tmprm`), race-guide exact names, snapshot-sha exact names,
  missing-artifact, other-singletons — none added to the copy.
- `skipped_snapshot` = snapshot names removed from the runnable pool
  (runnable_all ∩ prefixes), i.e. discovery-level, before `--only`.
  With `--only` narrowing, the count/list still describes the pool
  exclusion, so summary `SKIPPED-SNAPSHOT=N` always equals
  `len(skipped_snapshot)` and the `--list` snapshot section.
- `--list` plain: byte-identical sections to before (RUNNABLE + RUN
  lines + SKIP-EXCLUDED). `--list --skip-snapshot` adds a separate
  `SKIP-SNAPSHOT <n>` count line + `SKIP-SNAPSHOT <name>` lines after
  the always-present SKIP-EXCLUDED section. EXCLUDED-4 listed in both
  modes, never in any RUN set.
- Empty-after-filter contract: `--only` matching only snapshot tests
  with the flag on filters to 0 in the reduced pool and hits the
  existing `parser.error("--only matched no runnable tests: ...")`
  path → clean rc2, no traceback, 0 run. Implemented by filtering
  `--only` against the reduced pool; no new error path invented.
- Run summary: plain mode SUMMARY line byte-identical. Flag-on mode
  appends ` SKIPPED-SNAPSHOT=<n>` and adds summary key
  `SKIPPED-SNAPSHOT` (int).
- Report JSON (additive only): new top-level `skip_snapshot: bool`
  (always present) and `skipped_snapshot: [names]` (pool-level list,
  `[]` when flag off). suite-report.py ignores unknown top-level and
  summary keys (verified live, sec.3), so old reports and new reports
  both parse.

## 2. Counts (live at delivery; tree moves under concurrent lanes)

| Mode | Value |
|---|---|
| DISCOVERED | 2828 |
| Plain RUNNABLE (discovered − EXCLUDED-4) | 2824 |
| Snapshot-prefix names in runnable pool (SKIPPED-SNAPSHOT) | 1471 |
| Skip-mode RUNNABLE (2824 − 1471) | 1353 |

Per-family live snapshot counts (suite-report prefixes on live glob):
push 343, assets 317, release 295, status 236, hangsynth 221, shafix
44, feed 15 (sum 1471). These exceed the RUNNER1 `973` because lanes
have minted more snapshot harnesses since; prefixes, not the frozen
count, define the skip set.

Plain-unchanged proof: pre-change baseline `--list` captured before
the edit (DISCOVERED 2823 / RUNNABLE 2819 at that instant); post-change
plain `--list` diff vs baseline = exactly the two files added by
concurrent lanes during this lane (`test-runnerskip1.py`,
`test-suiterun2.py`), nothing removed or reclassified.

## 3. Tests (scripts/test-runnerskip1.py; logs/phase-runnerskip1-*.log)

Deviation from spec, evidence-backed: spec tiny-run target
`test-safety1.py` FAILs live (rc1, 9 failed checks — race-census drift,
it is in suite-report's race cluster), so it cannot show PASS 1. The
harness uses `test-accfix1.py` instead (non-snapshot, 4.5K, probed
live PASS rc0) with the same assert shape. Safety1 deviation is
asserted nowhere; it was run once manually (flag-ON `--only`, RUN=1,
SKIPPED-SNAPSHOT=1470 in summary) only to confirm pool mechanics.

Harness asserts (all live):
- Plain `--list` RUN set == independent recount (glob − EXCLUDED-4);
  no snapshot section; EXCLUDED-4 absent from RUN.
- `--list --skip-snapshot` RUN set == plain − snapshot recount via
  suite-report.py `SNAPSHOT_PREFIXES` loaded live; SKIP-SNAPSHOT
  section == recount; EXCLUDED-4 absent/present correctly.
- `--skip-snapshot --only test-push` → rc2 clean, "matched no
  runnable", no traceback, 0 run. (Bare `push` per spec draft also
  substring-matches non-snapshot `test-docpush.py` /
  `test-testguide-push.py` live, so it would run those; `test-push`
  matches snapshot family only.)
- Tiny real run flag ON: `--skip-snapshot --only test-accfix1.py
  --report <scratch>` → PASS 1, summary `SKIPPED-SNAPSHOT=<live
  recount>`; report `skip_snapshot=true`,
  `skipped_snapshot`==recount, RUN=1; suite-report.py `--json` rc0.
- Tiny real run flag OFF: `--only test-accfix1.py --report <scratch>`
  → PASS 1, plain summary (no SKIPPED-SNAPSHOT token);
  `skip_snapshot=false`, `skipped_snapshot=[]`, no summary key;
  suite-report.py `--json` rc0.
- Scratch `tmp/phase-runnerskip1/` removed by harness; absent check.

Seed: `--seed` flips `325+316+289+14+12+11+6=973` → `...=972` in a
scratch copy of this audit under `tmp/phase-runnerskip1/`; validation
of the copy fails → rc1 (`SEED_EXPECTED_FAIL`, expected). Post-cleanup
default run → PASS rc0 (`RESULT PASS`).

## 4. Changed runner (only file modified besides deliverables)

Additive diff only: docstring paragraph, `SNAPSHOT_PREFIXES` copy +
`_is_snapshot`, `--skip-snapshot` argparse flag, pool reduction before
`--only`, `--list` snapshot section (flag-on only), conditional
summary token/key, two additive report fields. RUNNERFUZZ1 hardening
(empty `--only` refuse, `--report` validation, timeout cap) untouched.

Deliverables: `RUNNERSKIP1-AUDIT.md`, `scripts/test-runnerskip1.py`,
`logs/phase-runnerskip1-*.log`, modified `scripts/run-host-tests.py`.
Nothing else touched; `tmp/phase-runnerskip1/` absent at delivery.
