# FUZZFIX32-AUDIT — fixes for FUZZ32 findings in scripts/suite-report.py

Findings detail: FUZZ32-AUDIT.md (V1-V3). Caps honored as there.
Taxonomy tokens (retained, unchanged post-fix): RUN1
`973+31+5+6+8+35=1058` excluded + `FAIL-REAL 5` = 1063 FAIL,
`TIMEOUT-REAL 1` (guide12); RUN2
SUITETRIAGE2-POSTFIX-FAIL-REAL=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py;
RUN3 fail_real 105 postfix. results=230 seed=20261244 fuzz; rerun
post-fix violations=0, wall 20.5s (<45s cap), every case ≤2s
(`logs/phase-fuzzfix32-rerun.log`); pre-fix 22.6s, 27 intent
violations, 0 hard (`logs/phase-fuzzfix32-fuzz1.log`).

## Shas

- Start `scripts/suite-report.py`:
  `aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9`
- End `scripts/suite-report.py`:
  `1d287e8f424d104c52f4c328996a9ab7edebea7f1f82bd73e9ddccb42cf3a05c`
- `scripts/run-host-tests.py` UNCHANGED (no pattern bug found; prefix
  parity preserved untouched):
  `728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`
  before AND after.
- Retained reports READ-ONLY, sha256+size before AND after (proof in
  `logs/phase-fuzzfix32-retained.log` + final hashes log):
  RUN1 `tmp/phase-runner1/full-report.json` 453991B
  `332ba2359005aa4bb5e9e128b94dfb85cbbf9b9ea8cf3f7317707bc0a9fa5256`;
  RUN2 `tmp/phase-suiterun2/full-report.json` 458656B
  `7065af5be3d365f68b02ea519a70f897db7b153a6d7a144da1076f39beca8b22`;
  RUN3 `tmp/phase-suiterun3/full-report.json` 241314B
  `ca62b1d301020802419f0b43faa8d7b23cb15ece4987acee89ea8cdd69286f28`.

## Fixes (minimal, stdlib only, `scripts/suite-report.py` only)

F32-1 (V1 forge separators/C1) L312-313 + comment L317-319:
`_ONE_LINE_TABLE` extended with C1 controls 128-159 and U+2028/U+2029
→ space (same mapping style as FUZZFIX16 F2 translate table). Text
mode name/head with NEL/LS/PS/CSI now collapse to the single member
line `- test-forge.py PASS 9999 : h`; `--json` unchanged (encoder
escapes). LF/CR/ESC behavior identical to before.

F32-2 (V2 stderr forge) L178, L187, L191, L214, L217, L224, L228,
L231, L234, L238, L241, L244: every report-content interpolation in
InputError messages now uses `_one_line(name)` (and
`_one_line(str(path))` for the path) instead of raw `{name}`/`{path}`.
Normal names byte-identical (no control chars), so existing verdict
tokens (`duplicate result name`, `RUN+SKIP-EXCLUDED`) unchanged;
crafted names with LF/U+2028/U+0085 now yield exactly one ERROR line
on stderr. Repr-formatted values (`{status!r}` etc.) were already
escaped and untouched. Residual: generic-handler `ERROR: {exc}` for
non-InputError exceptions (e.g. deep-nest RecursionError) — message
contains no report content beyond parser position text, observed
single-line clean rc2.

F32-3 (V3 skip fields) L276-306, after the existing DISCOVERED bound:
when fields are PRESENT (absent on RUN1/RUN2-era reports → untouched
rc0 path), enforce RUNNERSKIP1/runner invariants, each rc2 with a
single-line message:
- summary `SKIPPED-SNAPSHOT`: exact `int` type (bool rejected),
  non-negative, and `DISCOVERED >= RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT`
  (message contains `RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT`). Bound is
  pool-level, so it holds under `--only` too (RUN only shrinks).
- top-level `skip_snapshot`: exact `bool` type if present.
- top-level `skipped_snapshot`: list of non-surrogate strings if
  present, and `len == summary SKIPPED-SNAPSHOT` (or 0 when the
  summary key is absent, matching runner flag-off shape).
RUN3 real shape (true / 1474 strings / 1474 / 2839=1361+4+1474) rc0;
tiny flag-off (false / [] / no summary key) and flag-on-consistent
synthetic shapes rc0. Documented residual: a consistently lying pair
(summary 0 + top []) still rc0 — pool member names are not derivable
from results; emitted totals are computed from entries regardless.

No pattern-table changes: A/B evidence showed SUITETRIAGE2 additions
classify exactly as designed (exact sets disjoint, no prefix
shadowing of exact names, dedup correct, REAL-5 fallthrough intact).
`scripts/run-host-tests.py` untouched, so parity holds by construction
and re-verified live below.

## Rerun (same seed 20261244, same driver)

`logs/phase-fuzzfix32-rerun.log`: 230 cases (A117 B4 C69 R40),
violations=0, wall 20.5s, controls RUN2 4/4. Changed verdicts vs
pre-fix: exactly the 27 V1-V3 cases (forge name/head NEL/LS/PS/CSI
8, errforge 5, skip-hostile 14) rc0→single-line-rc0 or rc0→clean-rc2;
all 117 A pattern cases, retained B, and 40 RNG cases identical
verdicts (RNG honest buckets computed independently in driver).

## Baselines (post-fix)

- Retained `--json` (`logs/phase-fuzzfix32-retained.log`): RUN1
  fail_real exact 5 + timeout_real `[test-guide12.py]` + clusters
  973/31/5/6/8/35 + known-slow 11/git-stall 5, RUN=2793; RUN2
  fail_real exact 3 + timeout_real [] + clusters snapshot 995 /
  live-tmp 33 / race 8 / sha 12 / missing 8 / other 35 /
  known-slow 3, RUN=2819; RUN3 fail_real 105 + timeout_real [] +
  clusters snapshot 1 / live-tmp 33 / race 8 / sha 11 / missing 8 /
  other 35 / known-slow 5, RUN=1361. Text output byte-identical to
  `logs/phase-suitetriage2-{,run3-}postfix-report.txt` (diff IDENTICAL).
  Tokens unchanged because no pattern semantics changed — fixes touch
  only text-collapse coverage, ERROR rendering, and skip-field
  validation, none exercised by retained reports' verdicts.
- `scripts/test-suitetriage2.py` PASS rc0 and
  `scripts/test-fuzzfix16.py` PASS rc0 spot
  (`logs/phase-fuzzfix32-baselines.log`): SUITETRIAGE2 tokens +
  parity 8 intact; FUZZ16 tokens (`duplicate result name`,
  forge single-line, RUN1 exact-5/clusters) intact — no synthetic
  expectation needed updating (F32-2 preserves the duplicate token
  for plain names; F32-1 only widens the collapse set).
- `scripts/test-fuzzfix32.py` (this lane harness): live spots — RUN2
  fail_real==3 exact, RUN1 exact 5, RUN3 ==105, parity assert,
  near-miss verdict `fail_real:test-checkaml1x.py` + exact
  `snapshot-sha:test-checkaml1.py`, U+2028 forge single-line, hostile
  SKIPPED-SNAPSHOT rc2. `--seed` flips `results=230` in a scratch
  audit copy → SEED_EXPECTED_FAIL rc1. Post-cleanup PASS
  (`logs/phase-fuzzfix32-harness.log`,
  `logs/phase-fuzzfix32-seed.log`).

Deliverables: FUZZ32-AUDIT.md, FUZZFIX32-AUDIT.md (this file),
`scripts/suite-report.py` (fixed; runner copy unchanged),
`scripts/test-fuzzfix32.py`, `logs/phase-fuzzfix32-*.log`. Scratch
`tmp/phase-fuzzfix32/` removed, verified absent at delivery.
