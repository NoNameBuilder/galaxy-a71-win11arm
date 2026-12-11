# TRIAGE2-AUDIT — pending-flip harnesses post GUIDE36/37 fold-ins

Lane TRIAGE2 (classify+fix only, no QEMU/emulation, no builds/compiles;
Python harness only, `nice -n 10 timeout 60`, ≤60s each; scratch only
`tmp/phase-triage2/`, removed at end verified absent; git read-only
except the 3 harness edits below). Evidence: `logs/phase-triage2-*.log`.

HEAD at repro/measure: `400e40c29dd01aea86f4e4f0d278031dfb25dc23`
(`logs/phase-triage2-measure.log`). GUIDE37 landed before this lane:
`GUIDE37-AUDIT.md` present, `OUTCOME-AUDIT.md:42` `DECISION-ROWS: 27`,
`:107` `| R27 |` boot12-fd12 row (GUIDE37-AUDIT §2: `DECISION-ROWS: 26→27`
at :42). Sources read: HEALTH20-AUDIT FAIL list (guide35/outcome4/
photoform4/specx2 FAIL-STATE, guide36 TRANSIENT-RACE sole
`FAIL outcome-o1-decision26`), GUIDE36-AUDIT §3/§4 (pending flips by
design; `test-guide36.py` supersedes), SHAFIX41 §3 (guide36 DEFERRED spec:
fix `outcome-o1-decision26` 26→27 only once GUIDE37 landed), SHAFIX26
§5 (OBSOLETE-BY-DESIGN precedent: snapshot-scoped point-in-time gates,
push57/58, no edits).

## Decision rule applied (docstring/purpose first)

- LIVE-GUARD (asserts current living-doc state, no census-date/catalog/
  TOTAL pin): fix stale tokens minimal to measured live values → FIXED.
- SNAPSHOT-CENSUS (asserts then-state at its audit date): NO edit →
  OBSOLETE-BY-DESIGN (health sweeps must expect FAIL-STATE-by-design).
- guide36: FIX iff GUIDE37 landed (R27 present live); else DEFERRED.

Repro of every target ran BEFORE classify (`logs/phase-triage2-repro-*.log`,
each ends `rc=1` at repro). Live tokens measured in
`logs/phase-triage2-measure.log` (BISECT:25 `R09FD4 PASS — present,
87 desc, Heap 2/1` + `1564672 B` + `10cd638f…99dd0d` full sha; OUTCOME:106
R26 `present, 1564672 B, sha256 \`10cd638f…99dd0d\``; PHOTO:48
`` `r09rev` present … present 1564672 B sha256 `10cd638f…99dd0d`
(87 desc, Heap 2/1, WLAN present)``; img r09rev 1564672 B sha
`10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`).

## Table: harness × repro × class × disposition

| harness | repro rc + fails (verbatim) | class (evidence quote) | disposition |
|---|---|---|---|
| scripts/test-guide35.py | rc1 `FAIL live-oc-r26-pending`; `FAIL live-bi-pending`; `FAIL live-tg-pending count=0`; `FAIL live-ph-pending`; `RESULT passes=32 fails=4` | SNAPSHOT (docstring: `Pre-fold-in spec harness: … live docs still pending-build`; GUIDE35 §0 snapshot `2026-12-11T23:37:16Z`, §5 `live pre-fold-in pending-build state`; GUIDE36 §3 `test-guide36.py supersedes them`) | OBSOLETE-BY-DESIGN, no edit |
| scripts/test-outcome4.py | rc1 `RESULT FAIL: 9 checks failed` — `FAIL audit: token 'oversize-flag pending-build …' present`; `'R09FD3-AUDIT.md\` (sibling) \| PRESENT STOP NEGATIVE'`; `'87 desc'`; `'V-R09only expect 87 desc, Heap 2/1'`; `'DECISION-ROWS: 26'`; `DECISION-ROWS 26 == R-row count`; R26/§2 pending lines; `no invented present/size claim for r09rev` | SNAPSHOT-CENSUS (docstring: `Mode: EDIT case, pending-build … R09FD3 audit is STOP NEGATIVE … no size/sha is claimed`; OUTCOME4-AUDIT: `R09FD3 sibling snapshot … ABSENT at snapshot`, `EDIT pending-build mode`) | OBSOLETE-BY-DESIGN, no edit |
| scripts/test-photoform4.py | rc1 `FAIL form: token 'pending-build' present`; `FAIL form: token 'R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed' present`; `RESULT FAIL: 2 checks failed` | LIVE-GUARD (docstring: `harness for PHOTO-INTAKE.md R09 pointer. Asserts: tokens … total lines <= 52` — living-doc pointer + structural guard, no census/catalog/TOTAL pin; GUIDE35 §4 lists it as the PHOTO line check for P1) | FIXED (below) |
| scripts/test-specx2.py | rc1 `RESULT passes=200 fails=15` — `FAIL r09rev pending-build line present in BISECT-PROTOCOL/OUTCOME/PHOTO-INTAKE`; `FAIL … r09rev line carries no 64hex sha / no >=6-digit size token` (×11); `FAIL OUTCOME:106 abbrev 10cd638f…99dd0d matches img on line` | SNAPSHOT-CENSUS (docstring: `vs ASSETS3-AUDIT sec.2 live catalog (13 present imgs…) + proposed … + absent pending`; SPECX2-AUDIT Snapshots: hashes/line counts, `r09rev ABSENT, boot12-fd12 ABSENT`, census §1/§2) | OBSOLETE-BY-DESIGN, no edit |
| scripts/test-guide33.py | rc1 `FAIL outcome-r26-pending`; `FAIL bisect-pending`; `FAIL testguide-pending count=0`; `FAIL photo-pending`; `FAIL no-invented-digits bad=[…7 lines…]`; `FAIL audit-census-occ audit=50 live=53`; `FAIL audit-census-lines audit=43 live=45`; `RESULT passes=29 fails=7` | SNAPSHOT-CENSUS (docstring: `r09rev pending-build census tokens`; GUIDE33 §0: `Census time …2026-12-11T23:33:52Z`, `ABSENT at census`, `TOTAL-OCC: 50 / TOTAL-LINES: 43` — harness asserts live == audit census) | OBSOLETE-BY-DESIGN, no edit |
| scripts/test-guide34.py | rc1 `FAIL bisect-pending-preserved`; `FAIL outcome-r26-pending-preserved`; `RESULT passes=19 fails=2` (all other 19 PASS) | LIVE-GUARD (docstring: `canonical R08→R11→R09 token in each edited file`; GUIDE34 §2 D1–D4 canonical/diagnostic checks remain live in BISECT/OUTCOME after GUIDE36; GUIDE35 §4: `Its two pending-preserved checks flip by design post-fold-in; update with lane`) | FIXED (below) |
| scripts/test-guide36.py | rc1 `FAIL outcome-o1-decision26`; `RESULT passes=27 fails=1` (sole fail) | LIVE-GUARD + guide36 rule (docstring: `GUIDE35 r09rev fold-in present tokens` in living docs; GUIDE37 landed: R27 `OUTCOME-AUDIT.md:107`, `DECISION-ROWS: 27` at `:42` — SHAFIX41 §3 spec met) | FIXED (below), not DEFERRED |

Note on SHAFIX40 §5 grouping guide33/34/35/outcome4/photoform4/specx2 as
`historical-census harness flips`: re-triaged here per docstring/purpose —
guide34 (canonical D1–D4 living guard, 19/21 still PASS) and photoform4
(PHOTO pointer + lines≤52 living guard, no census pin) are LIVE-GUARD;
the other four carry explicit pre-fold-in/spec, EDIT-pending,
ASSETS3-catalog, or TOTAL-census pins and stay SNAPSHOT-CENSUS.

## Fixes (minimal, stale tokens only; measured live values above)

- `scripts/test-guide36.py`: `outcome-o1-decision26` →
  `outcome-o1-decision27`: `"DECISION-ROWS: 26"` → `"DECISION-ROWS: 27"`
  (live `OUTCOME-AUDIT.md:42`). Historical GUIDE35 delta text
  `DECISION-ROWS stays 26` (OUTCOME:39) kept verbatim — it still matches
  live and records the GUIDE36-era count. No other token changed
  (repro sole fail; r09rev/fd12 tokens re-measured, all other 27 PASS).
- `scripts/test-guide34.py`: `bisect-pending-preserved` →
  `bisect-present-preserved` (`R09FD4 PASS`, `present, 87 desc, Heap 2/1`,
  `1564672 B`, `10cd638f`, no `pending-build` — BISECT:25);
  `outcome-r26-pending-preserved` → `outcome-r26-present-preserved`
  (`present, 1564672 B`, `10cd638f…99dd0d`, no `pending-build` — OUTCOME:106).
  All D1–D4 canonical/diagnostic checks untouched.
- `scripts/test-photoform4.py`: TOKENS `pending-build` →
  `present 1564672 B sha256 \`10cd638f…99dd0d\`` and
  `R09FD3 STOP NEGATIVE, no FD/img; no size/sha claimed` →
  `(87 desc, Heap 2/1, WLAN present)` (PHOTO:48, GUIDE36 P1 form);
  docstring wording updated to match. Seed (strip `r09rev`) unchanged.

No edits to test-guide35.py, test-outcome4.py, test-specx2.py,
test-guide33.py (`git status` shows only the 3 files above modified).

## Post-fix verification (rc verbatim)

| Run | Result | Log |
|---|---|---|
| test-guide36 normal | PASS rc0 `RESULT passes=28 fails=0` | logs/phase-triage2-harness-test-guide36.log |
| test-guide36 `--seed` (1564672→1564673 tmp copies) | FAIL rc1 `SEED-RESULT fails=10 scratch_absent=True` | logs/phase-triage2-seed-test-guide36.log |
| test-guide34 normal | PASS rc0 `RESULT passes=21 fails=0` | logs/phase-triage2-harness-test-guide34.log |
| test-guide34 `--seed` (canonical flip tmp copies) | FAIL rc1 `SEED-RESULT fails=6 scratch_absent=True` | logs/phase-triage2-seed-test-guide34.log |
| test-photoform4 normal | PASS rc0 `RESULT PASS` | logs/phase-triage2-harness-test-photoform4.log |
| test-photoform4 `--seed` (strip r09rev tmp copy) | FAIL rc1 `RESULT FAIL (seed expected): 2 checks failed` | logs/phase-triage2-seed-test-photoform4.log |
| post-cleanup normals (3) | PASS rc0 each | logs/phase-triage2-harness-postcleanup-*.log |

## Cleanup

Scratch `tmp/phase-triage2/` removed, verified absent; harness seed
leftovers (`tmp/phase-photoform4/` empty dir from its seed; guide36/
guide34 seed dirs self-cleaned) removed, verified absent
(`logs/phase-triage2-cleanup.log`). Deliverables only: fixed scripts
(`scripts/test-guide34.py`, `scripts/test-guide36.py`,
`scripts/test-photoform4.py`), `TRIAGE2-AUDIT.md`,
`logs/phase-triage2-*.log`.
