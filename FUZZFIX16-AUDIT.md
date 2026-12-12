# FUZZFIX16-AUDIT — fixes for FUZZ16 findings in scripts/suite-report.py

Findings detail: FUZZ16-AUDIT.md (V1-V5). Caps honored as there.
Taxonomy token `973+31+5+6+8+5+35=1063`; verdict tokens
`1713+1063+17=2793`, `FAIL-REAL 5`, `TIMEOUT-REAL 1`,
`EXCLUDED snapshot-scoped-by-design 973`, `timeout-known-slow 11`,
`timeout-infra-git-stall 5` unchanged post-fix (see baselines).

results=257 fuzz cases (seed 20261228), rerun post-fix: 0 contract
violations, wall 36.1s (`logs/phase-fuzzfix16-rerun.log`); pre-fix run
33.5s wall with V1-V5 found by probes (`logs/phase-fuzzfix16-fuzz1.log`).

## Shas

- Start `scripts/suite-report.py`:
  `fed2a3cad5b00c5fc61c5761420b0a01adc5914420fe73bda8e3f0f1273cab74`
- End `scripts/suite-report.py`:
  `81ce0b56f7a5e208cb8ab44902b9c2f820d0c25a2d0bd140a678cef40a79b24f`
- Real report `tmp/phase-runner1/full-report.json` sha256 before AND
  after (read-only, untouched proof):
  `332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`

## Fixes (minimal, stdlib only, `scripts/suite-report.py`)

F1 (V1 name forge) L314, L317: text-mode member lines now print
`_one_line(r['name'])` for both fail_real and timeout_real, matching
the pre-existing `_one_line` comment contract. `--json` unchanged
(names raw, encoder-escaped). Post-fix forge repro prints single line
`- test-forge.py PASS 9999 : boom` (token `- test-forge.py PASS 9999`),
no forged own-line; `\r` and ESC variants likewise collapsed.

F2 (V2 huge-head margin) L257-264: `_one_line` per-char join replaced
by `str.translate` with `_ONE_LINE_TABLE` (C0 controls except tab, CR,
LF, DEL -> space; identical mapping). 15MB-head text mode 1.76s ->
0.16s.

F3 (V3 whitespace name) L187: name check `not name` -> `not
name.strip()`; whitespace-only name now rc2 `missing name`.

F4 (V4 lying totals) L246-253: after RUN check, rc2 when
`summary["DISCOVERED"] < summary["RUN"] + summary["SKIP-EXCLUDED"]`
(message contains `RUN+SKIP-EXCLUDED`). Runner-guaranteed inequality
(run-host-tests.py L130, L190-193), so no legitimate report trips it.
Residual: `DISCOVERED` inflated above the bound remains rc0 —
underivable from entries; emitted totals are computed from entries,
never from summary, so sums stay correct.

F5 (V5 ascii stdout) L282-286: `main` reconfigures stdout with
`errors="backslashreplace"` (guarded try/except). Text mode under
`PYTHONIOENCODING=ascii` now rc0 with complete output (13 lines)
instead of rc2 after 19 partial bytes. No effect under UTF-8.

Duplicate rule (unchanged, confirmed): duplicate entry names rc2 with
verdict `duplicate result name: <name>` (L221-222 pre-existing). Justified
by runner semantics — sorted glob discovery, each filename run once
(run-host-tests.py L130, L158) — so a duplicate can only be a corrupted
or concatenated report; dedupe would silently double-count or drop,
rc2 is the safe verdict. Size cap (unchanged): 16MiB stat cap rc2
before read; 5MB valid rc0, 17MB rc2 observed.

## Rerun (same seed, same driver)

`logs/phase-fuzzfix16-rerun.log`: 257 cases, violations=0, wall 36.1s
(<45s cap), every case <=2s (worst observed ~0.2s class), controls
every 30th ok 8/8. Changed-verdict cases vs pre-fix: name-badtype-7
(`" "`) rc0->rc2; DISCOVERED-lt-RUN rc0->rc2; SKIP-EXCLUDED-huge
rc0->rc2 (via F4 bound); forge probes single-line; 15MB-head text
1.76s->0.16s; ascii-stdout text rc2-partial->rc0-complete.

## Baselines (post-fix)

- Real report default (`logs/phase-fuzzfix16-real.log`): `PASS 1713`,
  `FAIL-REAL 5` (test-chksum2.py, test-dwc3-hunt.py, test-hostguide.py,
  test-muperfect.py, test-uke-port2.py), `TIMEOUT-REAL 1`
  (test-guide12.py), excluded 973/31/5/6/8/35, timeout-known-slow 11,
  timeout-infra-git-stall 5, `TOTALS ... RUN=2793 RECONCILED`.
  Identical bytes to pre-fix SUITEREPORT1 output.
- Real report `--json` (`logs/phase-fuzzfix16-real-json.log`):
  fail_real exact 5 set, timeout_real `[test-guide12.py]`, clusters
  exact (snapshot-push 325/assets 316/release 289/status 14/shafix
  12/hangsynth 11/feed 6, live-tmp 31, race 5, snapshot-sha 6,
  missing 8, other 35, timeout-known-slow 11, git-stall 5).
- `scripts/test-suitereport1.py` PASS rc0
  (`logs/phase-fuzzfix16-baseline-suitereport1.log`, RESULT PASS,
  scratch `tmp/phase-suitereport1/` absent after).
- `scripts/test-fuzzfix16.py` (this lane harness): live spots —
  malformed rc2; duplicate-entry verdict token
  `duplicate result name`; real-report fail_real set assert; forge
  single-line; whitespace-name rc2; DISCOVERED-lie rc2. `--seed` flips
  `973+31+5+6+8+5+35=1063` in a scratch copy -> SEED_EXPECTED_FAIL rc1.
  Post-cleanup PASS (`logs/phase-fuzzfix16-harness.log`,
  `logs/phase-fuzzfix16-seed.log`).

Deliverables: FUZZ16-AUDIT.md, FUZZFIX16-AUDIT.md (this file),
`scripts/suite-report.py` (fixed), `scripts/test-fuzzfix16.py`,
`logs/phase-fuzzfix16-*.log`. Scratch `tmp/phase-fuzzfix16/` removed,
verified absent at delivery. `tmp/phase-runner1/full-report.json` and
`scripts/run-host-tests.py` untouched by this lane.
