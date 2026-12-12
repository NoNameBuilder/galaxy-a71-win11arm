# SHAFIX72-AUDIT — scripts/test-release113.py HEALTH141 FAIL-STATE already resolved, no edit

Lane SHAFIX72. Python harness only (`nice -n 10`, ≤60s each).
No emulation/QEMU ever, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix72/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-release113.py`,
`RELEASE113-AUDIT.md`, `HEALTH141-AUDIT.md` untouched — no proven bug).
Logs: `logs/phase-shafix72-*.log`.
Deliverables: `SHAFIX72-AUDIT.md`, `scripts/test-shafix72.py`,
`logs/phase-shafix72-*.log`.

HEAD: HEALTH141 HEAD `ae81de85c30e2a5265484745f43c100df4dfb82a` stable
throughout that lane; HEAD current this lane
`455ac0a32fe78e7f2d379f28f5c4575b286f9230` (`455ac0a`, PUSH205 moved after
HEALTH141, prerun→poll→stable reruns identical, no move this lane).
Subject harness prints live HEAD only, never asserts it
(`scripts/test-release113.py:102` `info live HEAD ... (volatile, printed not asserted)`),
so HEAD move alone does not fail it; the race proven below is the
in-flight RELEASE113 audit/script tail.

## Verdict

`scripts/test-release113.py`: TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-71 pattern).
HEALTH141 ran against pre-final in-flight RELEASE113 files; final audit
and script landed after the HEALTH141 test log (mtime_ns below), and the
RELEASE113 lane reported PASS rc0 post-cleanup at delivery. Stable reruns
rc0 twice now on settled files at current HEAD. Bug NOT proven, no edit.
Settled audits never edited.

## HEALTH141 claim (verbatim)

`scripts/test-release113.py` rc1 (`logs/phase-health141-test-release113.log`):

`FAIL  token 'STALE: 0' present`
`FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present`
`FAIL  token 'tmp/phase-release112/' present`
`FAIL  token 'test-release112' present`
`FAIL  token 'RELEASE111' present`
`RESULT FAIL: 5 checks failed`

HEALTH141 classification verbatim (`HEALTH141-AUDIT.md:59,85,96`):
`scripts/test-release113.py` | 1 | FAIL-STATE rc1, script PRESENT 15710 B
at turn/end, `RELEASE113-AUDIT.md` PRESENT 27991 B at end probe.
Traceback count 0 there.

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-release113.py` | 1 (STEP0) | 1 | `logs/phase-shafix72-rerun1.log` | `RESULT FAIL: 1 checks failed` |
| `scripts/test-release113.py` | 2 (STEP0) | 0 | `logs/phase-shafix72-rerun2.log` | `RESULT PASS` |
| `scripts/test-release113.py` | stable-1 (post-poll) | 0 | `logs/phase-shafix72-stable1.log` | `RESULT PASS` |
| `scripts/test-release113.py` | stable-2 (post-poll) | 0 | `logs/phase-shafix72-stable2.log` | `RESULT PASS` |

STEP0 rerun-1 sole fail verbatim:
`FAIL  token '3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb' present`
`RESULT FAIL: 1 checks failed`

That rerun straddled the final script edit: its log mtime_ns
`1797049748503638093` is ~9 ms after the final script mtime_ns
`1797049748494638003` (below) — it ran pre-edit bytecode in memory; the
immediate rerun-2 loaded the final script and PASS rc0. On stable files
(poll below) the harness PASS rc0 twice. rc1 does NOT reproduce on stable
files + current HEAD `455ac0a32fe78e7f2d379f28f5c4575b286f9230`.

## Diagnosis: pre-final audit/script tail (diag log)

Stable settled files (`logs/phase-shafix72-prerun.log`,
`logs/phase-shafix72-poll.log` 4 polls ~3 s apart,
`logs/phase-shafix72-diag.log`; sha/size/mtime identical prerun→poll→
stable reruns, HEAD identical):

- `scripts/test-release113.py` sha256
  `f9858127394985ee74f400985ae1ec4e65b7f6601a9b4f87c959727a8363cca3`,
  size `15645 B`, mtime_ns `1797049748494638003`.
- `RELEASE113-AUDIT.md` sha256
  `2b6307a169340fda41670b5db3c95bd669f4071ca627fe2d978046ce5ac42f58`,
  size `28009 B`, mtime_ns `1797049734996502926`.
- `HEALTH141-AUDIT.md` sha256
  `7cacc1370687693967fa41b9655ce6e6d3c720b5f6596f04b6f199c66bf4f47f`,
  size `14969 B`, mtime_ns `1797049698458137213`.
- `logs/phase-health141-test-release113.log` sha256
  `d0139ce0653d3d5706d85dfe2f8e6723eb2e2cecd081a4484ead9322e9726b3f`,
  size `9062 B`, mtime_ns `1797049681734969794`.

Timeline (mtime_ns `logs/phase-shafix72-diag.log`): HEALTH141 test log
`1797049681734969794`; HEALTH141 audit `1797049698458137213`; final
RELEASE113 audit `1797049734996502926` (~53 s after HEALTH141 log);
final script `1797049748494638003` (~67 s after HEALTH141 log, ~13 s
after final audit); STEP0 rerun-1 log `1797049748503638093`, rerun-2 log
`1797049748766640725`. HEALTH141 recorded script `15710 B` and audit
`27991 B` at turn/end; current sizes `15645 B` / `28009 B` differ — both
files were still being edited after HEALTH141. All three files untracked
(`??`) at HEAD `455ac0a32fe78e7f2d379f28f5c4575b286f9230` at prerun.

Token logic quoted (`scripts/test-release113.py:22` TOKENS includes
`'STALE: 0'`; `scripts/test-release113.py:36-37` TOKENS includes `'tmp/phase-release113/'`,
`'test-release113'`, `'RELEASE112'`, `'RELEASE113'`;
`scripts/test-release113.py:149` `for tok in TOKENS: chk(tok in text,f"token {tok[:70]!r} present")`
against `RELEASE113-AUDIT.md`).
Diag counts in final audit/script: `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`
audit 0 / script 0; `tmp/phase-release112/` 0 / 0; `test-release112`
0 / 0; `RELEASE111` audit 0 / script 1 (live stable-zero list `:76`, not
TOKENS); `STALE: 0` audit 1 (line 54). The pre-final script HEALTH141 ran
expected the 5 tokens above against a pre-final audit tail missing them;
the final script/audit pair dropped/added them consistently and PASS.
No logic fault proven on stable files: harness correctly reported
mismatches in the in-flight snapshot it was run against. Weakening
tokens would falsely PASS a stale snapshot claim; bug NOT proven, no edit.

## Seed + post-cleanup

- Seed: tmp copy in `tmp/phase-shafix72/seed-SHAFIX72-AUDIT.md` with token
  `TRANSIENT-RACE` flipped to `TRANSIENT-RACX` (all occurrences) validated
  FAIL rc1 (`logs/phase-shafix72-seed.log`); production audit untouched.
- Post-cleanup: scratch removed first, then
  `scripts/test-shafix72.py` PASS rc0 and `scripts/test-release113.py`
  PASS rc0 (`logs/phase-shafix72-postcleanup.log`, contains
  `SCRATCH_ABSENT_OK`).

Scratch `tmp/phase-shafix72/` removed and verified absent.
