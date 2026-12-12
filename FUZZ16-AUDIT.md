# FUZZ16-AUDIT — fuzz of scripts/suite-report.py (pre-fix findings)

Caps honored: LIGHT only, `nice -n 10`, no QEMU/emulation, no builds, no
suite rerun. Synthetic JSONs only under `tmp/phase-fuzzfix16/` (scratch,
removed at delivery, verified absent); real report
`tmp/phase-runner1/full-report.json` READ-ONLY (sha256 before/after in
FUZZFIX16-AUDIT.md). Deterministic RNG seed 20261228. Per-case timeout 2s.

Start sha256 `scripts/suite-report.py`:
`fed2a3cad5b00c5fc61c5761420b0a01adc5914420fe73bda8e3f0f1273cab74`
Contract (script docstring L8-10, quoted): "Exit: 0 = report classified
(even if fail_real non-empty; this is a reporter, not a gate), 2 =
missing/malformed/mismatched input (clean ERROR line on stderr, no
traceback)." Runner semantics quoted from `scripts/run-host-tests.py`
(read-only): per-test row L182-183 `{"name","rc","status","duration_s",
"fail_head_line"}`; report L200-205 with `summary{PASS,FAIL,TIMEOUT,
SKIP-EXCLUDED,RUN,DISCOVERED}`; discovery L130 sorted glob `test-*.py`
(unique bare filenames, each run once — hence duplicate names in a
report are impossible from the runner, verdict rc2); `_head_line`
L50-55 first non-empty captured line truncated to 300 chars.

## Method / counts

results=257 cases: 25 pattern-edge (B, always `--json`, bucket asserted),
132 explicit schema mutations (A), 100 RNG-composed (R000-R099, 1-3
mutations over random 0-6 entry reports). Modes rotated default /
`--json` / `--include-snapshot`. Oracle per case: elapsed <=2s; rc in
{0,2}; no `Traceback`; rc2 => `ERROR:` on stderr and empty stdout; rc0
`--json` parses; rc0 reconciliation (json: pass+fail_real+timeout_real+
sum(clusters)==RUN==entries; text: TOTALS PASS+FAIL+TIMEOUT==RUN,
FAIL-REAL+excluded FAIL clusters==FAIL, TIMEOUT-REAL+excluded==TIMEOUT).
Control every 30th case: real report `--json` fail_real exact 5 +
timeout_real `[test-guide12.py]` + clusters exact — 8/8 ok.

First run: 257 cases, wall 33.5s, 0 hard-oracle violations (rc/timing/
traceback/reconciliation all held). 5 contract-intent violations found
by targeted probes (below); all fixed in FUZZFIX16-AUDIT.md.

## Violations (pre-fix, minimized repros)

V1 NAME-FORGE (text mode). Own invariant broken: `_one_line` comment
promised "a crafted name/head cannot forge extra output lines", but
only the head was collapsed, never the name. Repro entry:
`{"name":"test-forge.py\nPASS 9999","rc":1,"status":"FAIL",
"duration_s":0.1,"fail_head_line":"boom"}` (valid summary PASS0 FAIL1
RUN1). Pre-fix text output contained own forged line `PASS 9999 : boom`
(rc0). `\r` variant forged `FAIL-REAL 0`; ESC variant emitted raw
`\x1b[2J`. `--json` unaffected (encoder escapes). Token consumers of
text mode (e.g. token-grep harnesses) could be fed fake lines.

V2 HUGE-HEAD TEXT TIME (margin). Valid report, one FAIL head of
15,000,000 chars (file <16MiB cap): text mode 1.76s (per-char Python
join in `_one_line`), `--json` 0.19s. Under 2s on this host but <15%
margin; loaded host would breach. Fix: `str.translate` table.

V3 WHITESPACE-ONLY NAME ACCEPTED. Entry name `" "` (otherwise valid)
returned rc0 with `fail_real:[" "]` in `--json`. Runner names are glob
filenames; whitespace-only is schema-invalid intent. Fix: `name.strip()`.

V4 SUMMARY TOTALS LYING (DISCOVERED/SKIP-EXCLUDED). Pre-fix rc0 for
`DISCOVERED=1` with RUN=3 and for `SKIP-EXCLUDED=999999`. PASS/FAIL/
TIMEOUT/RUN lies already rc2 (computed-vs-summary check). DISCOVERED
has no entries-sum, but runner guarantees `DISCOVERED >= RUN +
SKIP-EXCLUDED` (L130/L190-193: discovered glob ⊇ runnable ∪ excluded).
Fix: that inequality rc2. `DISCOVERED=999999` (>= bound) still rc0 —
not derivable from entries; output totals are computed from entries,
so no silent wrong sums (documented residual).

V5 ASCII-STDOUT TEXT MODE rc2 + PARTIAL STDOUT. With
`PYTHONIOENCODING=ascii`, unicode name/head in text mode: rc2, stdout
already emitted `PASS 0\nFAIL-REAL 1\n` (19 bytes) then
`ERROR: 'ascii' codec can't encode...`. No traceback, rc in {0,2}, but
a classified report flipped to error by terminal encoding, mid-print.
`--json` rc0 (ensure_ascii). Fix: `sys.stdout.reconfigure(
errors="backslashreplace")` guarded, in `main`.

## Pattern-edge actuals (B cases, all as designed — no fix)

| Input | Actual bucket | Why |
|---|---|---|
| `test-push9999.py` FAIL | snapshot-push | prefix family rule (SUITEREPORT1 sec.2) |
| `test-pushing.py`, bare `test-push` FAIL | snapshot-push | coarse prefix, documented sec.6 |
| `test-hostguide2.py` FAIL | fail_real | fail_real is fallthrough, NOT exact-5 set; hostguide itself also fallthrough. Safe direction |
| `TEST-PUSH1.py`, `test-PUSH1.py` FAIL | fail_real | prefix match case-sensitive |
| ` test-push1.py`, `scripts/test-push1.py` FAIL | fail_real | startswith on bare filename assumed |
| `test-guide12` TIMEOUT (no `.py`) | timeout_real | exact-name sets include `.py` |
| `test-bootmgr` TIMEOUT (no `.py`) | timeout_real | same |
| `test-bootmgr.py` FAIL | fail_real | known-slow applies to TIMEOUT only |
| `test-push328` TIMEOUT (no `.py`) | timeout_real | git-stall needs exact name |
| `test-push999.py` TIMEOUT | timeout_real | snapshot prefixes never apply to TIMEOUT branch |
| `test-guide7.py` TIMEOUT | timeout_real | race set is FAIL-only |
| `test-tmpimagefoo.py`, `test-tmprm2.py` FAIL | live-tmp-state | prefix rule |
| `test-feed2.py`, `test-shafix999.py` FAIL | snapshot-feed / snapshot-shafix | prefix rule |
| `test-chksum2.py`, `test-muperfect.py` FAIL | fail_real | control / deliberate (SUITEREPORT1: muperfect real harness bug) |

## Non-violations observed (rc per contract, no traceback)

BOM rc0 (utf-8-sig). UTF-16 rc2. Truncated JSON (10/50/90%) rc2.
Invalid UTF-8 / NUL bytes rc2. Top-level list/string/null/number/bool
rc2. `complete` false/1/"true"/null rc2. Non-dict entries, missing any
of the 5 keys, bad name/status/rc/duration/head types rc2 (incl. rc
"0"/1.0/true, PASS+rc!=0, TIMEOUT+rc!=null, FAIL+rc==0; FAIL rc null
and rc=-1 and rc=10^18 rc0 per runner OSError/signal semantics).
`NaN`/`Infinity`/`1e999` duration rc2 (finite check); 5000-digit
duration rc2 (json int-parse limit -> malformed). Lone surrogates in
name/head (`\ud800`) rc2 both modes. Duplicate exact entry and
duplicate name different status rc2 (`duplicate result name`);
duplicate differing only by case rc0 (distinct names). Extra unknown
keys (top/entry/summary) rc0 tolerated. Duplicate JSON keys last-wins
rc0. Deep-nested extra key (5000 levels) rc0 on Python 3.14 scanner —
ignored key, no crash. Empty results + honest zero summary rc0;
lying summary rc2. Valid 5.5MB report rc0 0.15s; 17MB garbage rc2 by
16MiB stat cap before read (0.09s). Head with newline/tab/CR/ANSI:
head collapsed in text mode pre-fix already (`_one_line`), raw in
`--json` only via name fields (heads never emitted in `--json`).

Evidence: `logs/phase-fuzzfix16-fuzz1.log` (pre-fix),
`logs/phase-fuzzfix16-rerun.log` (post-fix, FUZZFIX16-AUDIT.md).
