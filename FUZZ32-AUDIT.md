# FUZZ32-AUDIT — fuzz of scripts/suite-report.py on SUITETRIAGE2 patterns (pre-fix findings)

Caps honored: LIGHT only, `nice -n 10`, no QEMU/emulation, no builds,
no suite rerun. Synthetic JSONs only under `tmp/phase-fuzzfix32/`
(scratch, removed at delivery, verified absent); retained reports
READ-ONLY (sha256 before/after below). Deterministic RNG
seed=20261244. Per-case timeout 2s, fuzz wall <=45s.
results=230 cases: 117 pattern-edge (A, hand-written expected buckets),
4 retained-report regressions (B), 69 schema/hostile (C), 40 RNG-composed
(R000-R039, honest/mutated-summary reports). Modes rotated default /
`--json` / `--include-snapshot`. RUN2 `--json` control every 10 RNG
cases (4/4 ok).

Contract (suite-report.py docstring L8-10, quoted): "Exit: 0 = report
classified (even if fail_real non-empty; this is a reporter, not a
gate), 2 = missing/malformed/mismatched input (clean ERROR line on
stderr, no traceback)." FUZZFIX16 fixes carried in: `_one_line`
name/head collapse (text mode), `name.strip()` rc2, `DISCOVERED >=
RUN+SKIP-EXCLUDED` rc2, duplicate names rc2 (`duplicate result name`),
16MiB stat cap, ascii-stdout `backslashreplace`.

Start sha256: suite-report.py
`aef92f901e38aa5fbe0eae3055f82b88ce87921de2a1ea42e7446b6a346a70c9`,
run-host-tests.py
`728632f5f595130f0f744645d5c2c383e8cc1e9161e5e2ba655bbbd09b31809e`
(both match SUITETRIAGE2 delivery shas). Fixes in FUZZFIX32-AUDIT.md;
this file records pre-fix actuals.

## SUITETRIAGE2 pattern additions (live quotes)

```python
("test-testguide-push", "snapshot-push"),          # L40, SNAPSHOT_PREFIXES
SNAPSHOT_CLUSTERS = tuple(dict.fromkeys(            # L42-43 dedup
    name for _, name in SNAPSHOT_PREFIXES))
LIVE_TMP_EXACT = frozenset((                        # L49-50
    "test-fuzzfix4.py", "test-fuzzfix8.py"))
"test-guide26.py", "test-guide29.py", "test-phoneready2.py",
"test-espdest.py"))                                 # L57-58, RACE_GUIDE +=
"test-checkaml1.py", "test-checkreg1.py", "test-fuzz9.py",
"test-prodimg-payload.py", "test-seamfix1.py",
"test-image-rehearsal.py"))                         # L66-68, SNAPSHOT_SHA +=
"test-bootmgr.py"))                                 # L91, OTHER_SINGLETONS +=
```
Runner copy L40-42 `SNAPSHOT_PREFIXES = ("test-push", "test-assets",
"test-release", "test-status", "test-shafix", "test-hangsynth",
"test-feed", "test-testguide-push")`. Parity (live set equality, 8):
SUITETRIAGE2-PARITY=8:test-assets,test-feed,test-hangsynth,test-push,test-release,test-shafix,test-status,test-testguide-push
— HOLDS pre-fix; no drift. Runner deliberately skips only prefix
families (run-host-tests.py L37-38 comment); exact clusters stay signal.

## Pattern-edge actuals (A+B, all as designed — no pattern fix)

| Input | Actual bucket | Why |
|---|---|---|
| SNAPSHOT_SHA exact 6 FAIL (checkaml1/checkreg1/fuzz9/prodimg-payload/seamfix1/image-rehearsal) | snapshot-sha | exact set L59-68 |
| SHA near misses (`test-checkaml1x.py`, no-`.py`, upper-case, leading/trailing space, `scripts/…`, `./…`) FAIL | fail_real | exact-token boundary; louder direction |
| `test-sha.py`/`test-sha1.py`/`test-sha999.py`/`test-sha-fix.py` FAIL | fail_real | no SHA pattern matches; only `test-shafix` prefix family exists |
| `test-shafix.py`/`test-shafix999.py`/`test-shafixx.py` FAIL | snapshot-shafix | coarse prefix family rule (SUITETRIAGE1, FUZZ16-documented) |
| RACE_GUIDE exact 4 FAIL (guide26/guide29/phoneready2/espdest) | race-concurrent-edit | exact set L57-58 |
| Race near misses (x-suffix/no-`.py`/upper) FAIL | fail_real | exact only |
| Same race/sha names TIMEOUT | timeout_real | FAIL clusters never apply to TIMEOUT branch (FUZZ16-designed); dual-listed names below excepted |
| `test-guide12.py` FAIL/TIMEOUT/PASS | fail_real / timeout_real / ignored | guide12 in no set; RUN1 sole timeout_real, RUN2 PASS — consistent |
| LIVE_TMP_EXACT exact 2 FAIL (fuzzfix4/fuzzfix8) | live-tmp-state | L49-50 exact |
| Live near misses (fuzzfix44/fuzzfix81/no-`.py`/upper) FAIL | fail_real | exact only, unlike `test-tmpimage*` prefixes |
| `test-fuzzfix4.py` TIMEOUT | timeout-known-slow | dual KNOWN_SLOW membership |
| `test-fuzzfix8.py` TIMEOUT | timeout_real | NOT in KNOWN_SLOW — asymmetry actual, historical (fuzzfix8 never slow-listed) |
| `test-bootmgr.py` FAIL / TIMEOUT | other-singletons / timeout-known-slow | dual OTHER+KNOWN_SLOW (L91 + L97) |
| Bootmgr near misses FAIL | fail_real | exact only |
| REAL-5 (muperfect/chksum2/dwc3-hunt/hostguide/uke-port2) FAIL | fail_real (all 5) | post-triage rule unchanged: none added to OTHER_SINGLETONS; fail_real is fallthrough, deliberate (muperfect = real harness bug per L69-72 comment). PASS in RUN2 ignored; synthetic FAIL must surface REAL — it does |
| `test-testguide-push.py` FAIL | snapshot-push | new prefix L40 (deduped cluster, count once) |
| `test-testguide-push2.py`/`-pushing.py`/no-`.py` FAIL | snapshot-push | coarse prefix family, same rule as `test-pushing.py` |
| `test-testguide-pus.py`, upper-case, typo `test-tesguide-push`, space/path variants FAIL | fail_real | prefix is exact string `test-testguide-push`, case-sensitive |
| `test-testguide.py` FAIL | other-singletons | exact OTHER name; does not start with `-push` prefix |
| `test-testguide-push.py` TIMEOUT | timeout-infra-git-stall | exact GIT_STALL membership (dual branch) |
| Duals: espdest FAIL→race / TIMEOUT→known-slow; image-rehearsal FAIL→snapshot-sha / TIMEOUT→known-slow | cross-branch | KNOWN_SLOW is TIMEOUT-only, FAIL sets are FAIL-only — no conflict |
| GIT_STALL push328/329/44/45 FAIL | snapshot-push | prefix precedence in `fail_cluster` (TIMEOUT→git-stall) |

Programmatic checks: FAIL exact sets pairwise disjoint (SHA/RACE/
LIVE_EXACT/MISSING/OTHER ∩ = ∅); no exact-set name is shadowed by a
snapshot/live-tmp prefix (only GIT_STALL cross-branch names match
prefixes, by design). Dedup verified synthetically: testguide-push +
push1 FAIL under `--include-snapshot` prints one `snapshot-push 2`
grouped line (not double-counted 995-style error SUITETRIAGE2 fixed).

## Retained regressions (B, actual post-SUITETRIAGE2 classification)

| Report | PASS | FAIL-REAL | TIMEOUT-REAL | Excluded FAIL clusters | TIMEOUT clusters | Sum |
|---|---|---|---|---|---|---|
| RUN1 runner1 (2793) | 1713 | 5: chksum2, dwc3-hunt, hostguide, muperfect, uke-port2 | 1: guide12 | snapshot 973, live-tmp 31, race 5, sha 6, missing 8, other 35 | known-slow 11, git-stall 5 | 5+973+31+5+6+8+35=1063 ✓ |
| RUN2 suiterun2 (2819) | 1722 | 3: dsdtfix, preinjected-wim, production-e2e | 0 | snapshot 995, live-tmp 33, race 8, sha 12, missing 8, other 35 | known-slow 3 | 3+995+33+8+12+8+35=1094 ✓ |
| RUN3 suiterun3 (1361) | 1155 | 105 (SUITERUN3 postfix set; ∩RUN2-17 = same 3) | 0 | snapshot 1, live-tmp 33, race 8, sha 11, missing 8, other 35 | known-slow 5 | 105+1+33+8+11+8+35=201 ✓ |

SUITETRIAGE2-POSTFIX-FAIL-REAL=3:test-dsdtfix.py,test-preinjected-wim.py,test-production-e2e.py
RUN1 unchanged vs FUZZFIX16 explained name-by-name: every new exact
name in RUN1 is PASS (checkaml1, guide26/29, phoneready2), TIMEOUT on
known-slow/git-stall lists (bootmgr, espdest, fuzzfix4,
image-rehearsal, testguide-push), or ABSENT (checkreg1, fuzz9,
prodimg-payload, seamfix1, fuzzfix8) — so no RUN1 row reclassifies.
RUN3 sha 11 (not 12): image-rehearsal TIMEOUT→known-slow there.
Post-fix text output byte-identical to SUITETRIAGE2 postfix logs for
RUN2/RUN3 (`logs/phase-fuzzfix32-retained.log`).

## Violations (pre-fix, minimized repros) — 27 intent, 0 hard

First run: 230 cases, wall 22.6s, 0 hard-oracle violations (rc∈{0,2},
≤2s/case, no Traceback, reconciliation exact). 27 contract-intent
violations in C, all fixed in FUZZFIX32-AUDIT.md (rerun violations=0).

V1 TEXT FORGE via U+2028/U+2029/U+0085 + raw C1 CSI (8 cases). F1
collapsed only C0+DEL in `_one_line`; U+2028/U+2029/U+0085 are Python
`splitlines()` boundaries and U+009B is a raw terminal CSI. Repro
entry `{"name":"test-forge.py\u2028PASS 9999","rc":1,"status":"FAIL",
"duration_s":0.1,"fail_head_line":"h"}` (valid summary PASS0 FAIL1
RUN1): pre-fix text contained forged own line `PASS 9999 : h`. Same
via `fail_head_line`. Post-fix single line
- test-forge.py PASS 9999 : h
LF/CR/VT/FF/ESC variants already collapsed pre-fix (C0 table) — pass.

V2 STDERR FORGE via raw name in ERROR messages (5 cases). Every
per-entry InputError interpolated `{name}` raw, so a crafted name
forges lines in the rc2 ERROR output. Repros: bad-status name
`test-forge.py\nPASS 9999` → stderr lines `ERROR: results[0]
test-forge.py` + `PASS 9999: bad status 'BOGUS'`; duplicate-name LF
and U+2028 variants (`duplicate result name` token present);
negative-duration LF variant. rc2/no-Traceback/empty-stdout held;
"clean ERROR line" (singular) did not. Normal names unaffected.

V3 SKIPPED-SNAPSHOT FIELDS UNVALIDATED (14 cases). RUNNERSKIP1
invariants (RUNNERSKIP1-AUDIT sec.1: summary `SKIPPED-SNAPSHOT=N`
always equals `len(skipped_snapshot)`; runner L219-220/L229-236 pool
accounting gives `DISCOVERED >= RUN+SKIP-EXCLUDED+SKIPPED-SNAPSHOT`
even under `--only`) were not enforced: summary `"lots"`/`-5`/`true`/
`1.5`/`999999`, bound+1, top-list non-list/int-entries/length-mismatch,
top-list non-empty with summary absent, `skip_snapshot` `"yes"`/`1`/
`null` all rc0 pre-fix (silent acceptance of lying known fields;
unknown extra keys remain tolerated). RUN3 legit shape
(skip_snapshot=true, list 1474, summary 1474, DISCOVERED 2839 =
1361+4+1474) parses rc0 pre- and post-fix; old RUN1/RUN2 absent-field
shape rc0 both.

## Non-violations observed

Duplicate exact/different-status rc2 (`duplicate result name`);
whitespace-only name rc2; DISCOVERED<bound rc2; lone surrogates in
name/head rc2 both modes; unicode café/emoji rc0; BOM rc0; truncated/
top-level-list rc2; complete=1 rc2; summary PASS/RUN lies rc2; rc/
status inconsistencies rc2 (FAIL rc=null rc0 per runner OSError path);
duration negative/bool/NaN rc2; head non-string rc2; 2M-char head text
rc0 fast (translate table); 200k-char name rc0; 200k-deep extra key
rc2 clean (`Stack overflow…` via generic handler, no Traceback);
empty-honest rc0; unknown extra keys rc0. Bidi U+202E / ZWSP U+200B in
name/head: no `splitlines()` forge (display-only, outside `_one_line`
CR/LF+controls contract) — observed, not counted. Residuals unchanged
from FUZZFIX16: DISCOVERED inflated above bound rc0 (underivable);
SKIPPED-SNAPSHOT consistently-lying pair (summary 0 + top []) rc0
after fix too (pool names not derivable from results).

Evidence: `logs/phase-fuzzfix32-fuzz1.log` (pre-fix),
`logs/phase-fuzzfix32-rerun.log` (post-fix, FUZZFIX32-AUDIT.md),
`logs/phase-fuzzfix32-retained.log`.
