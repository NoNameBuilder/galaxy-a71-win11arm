# SHAFIX73-AUDIT — scripts/test-release116.py HEALTH144 FAIL-STATE already resolved, no edit

Lane SHAFIX73. Python harness only (`nice -n 10`, ≤60s each).
No emulation/QEMU ever, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix73/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-release116.py`,
`RELEASE116-AUDIT.md`, `HEALTH144-AUDIT.md` untouched — no proven bug).
Logs: `logs/phase-shafix73-*.log`.
Deliverables: `SHAFIX73-AUDIT.md`, `scripts/test-shafix73.py`,
`logs/phase-shafix73-*.log`.

HEAD: HEALTH144 HEAD start `8418d2bc6359b623c503d46559228c1565f6ea1f`, end
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (PUSH207 inter-lane move after
HEALTH144 endprobe); HEAD current this lane
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (prerun→poll→stable reruns
identical, no move this lane). Subject harness prints live HEAD only,
never asserts it (`scripts/test-release116.py:96`
`(volatile, printed not asserted)`), so HEAD move alone does not fail it;
the race proven below is the in-flight RELEASE116 audit tail.

## Verdict

`scripts/test-release116.py`: TRANSIENT-RACE / audit-tail or HEAD-move, no edit (SHAFIX53-72 pattern).
HEALTH144 ran at its release116 turn before final `RELEASE116-AUDIT.md`
landed (audit mtime_ns below, ~6.6 s after HEALTH144 test log); audit
PRESENT 28417 B at HEALTH144 end probe and RELEASE116 lane reported PASS
rc0 post-cleanup at delivery. Stable reruns rc0 twice now (STEP0) plus
twice post-poll on settled files at current HEAD. Bug NOT proven, no
edit. Settled audits never edited.

## HEALTH144 claim (verbatim)

`scripts/test-release116.py` rc2 (`logs/phase-health144-test-release116.py.log`):

`RESULT BLOCKED (audit missing)`
`rc 2`

HEALTH144 classification verbatim (`HEALTH144-AUDIT.md:67,94-95,105`):
`scripts/test-release116.py` | 2 | RESULT BLOCKED (audit missing) |
`logs/phase-health144-test-release116.py.log`; `FAIL-STATE: 1` —
`scripts/test-release116.py` rc2 `RESULT BLOCKED (audit missing)`
(audit ABSENT at turn, PRESENT 28417 B at end probe).
Traceback count 0 there.

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-release116.py` | 1 (STEP0) | 0 | `logs/phase-shafix73-rerun1.log` | `RESULT PASS` |
| `scripts/test-release116.py` | 2 (STEP0) | 0 | `logs/phase-shafix73-rerun2.log` | `RESULT PASS` |
| `scripts/test-release116.py` | stable-1 (post-poll) | 0 | `logs/phase-shafix73-stable1.log` | `RESULT PASS` |
| `scripts/test-release116.py` | stable-2 (post-poll) | 0 | `logs/phase-shafix73-stable2.log` | `RESULT PASS` |

All four logs identical sha256
`d604e56b5c782f656ddcc3fd57dbf4f213d3320c5cff9b7dc9705744830153cb`,
9014 B. rc2 does NOT reproduce on stable files + current HEAD
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`.

## Diagnosis: pre-final audit tail (diag log)

Stable settled files (`logs/phase-shafix73-prerun.log`,
`logs/phase-shafix73-poll.log` 4 polls ~1 s apart,
`logs/phase-shafix73-diag.log`; sha/size/mtime identical prerun→poll→
stable reruns, HEAD identical):

- `RELEASE116-AUDIT.md` sha256
  `3743d68059f27fbf5aa100456af5ce20189c97c27f2eab0896e349af012268f5`,
  size `28417 B`, mtime_ns `1797050075299904984`.
- `scripts/test-release116.py` sha256
  `0b620f3fa29928f36341a55c0a42df5ed72cbb262f735cfba939966fad89e7d7`,
  size `15118 B`, mtime_ns `1797050051527667518`.
- `HEALTH144-AUDIT.md` sha256
  `66d63467639e337246444d77e8c1f87eb5f1b00f87600fce52d7f40aa80aa3f3`,
  size `16006 B`, mtime_ns `1797050151108662110`.
- `logs/phase-health144-test-release116.py.log` sha256
  `a0b444faec7050546d60664fa200dadb2b82acd5d3b3ee3314a3ac2a07da20db`,
  size `219 B`, mtime_ns `1797050068654838607`.

Timeline (mtime_ns `logs/phase-shafix73-diag.log`): script
`1797050051527667518`; HEALTH144 test log `1797050068654838607`; final
RELEASE116 audit `1797050075299904984` (6645066377 ns, ~6.6 s, after
HEALTH144 log); HEALTH144 audit `1797050151108662110`; this lane STEP0
rerun-1 log `1797050174340894098`, rerun-2 log `1797050174563896325`.
HEALTH144 recorded script `15118 B` at turn and audit PRESENT `28417 B`
at end probe; current sizes identical `15118 B` / `28417 B` — audit
simply had not landed at turn, landed seconds later, and has not
changed since. All three files untracked (`??`) at HEAD
`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` at prerun.

Token logic quoted (`scripts/test-release116.py:145` `def main():`;
`scripts/test-release116.py:146`
`if not AUDIT.exists(): print("RESULT BLOCKED (audit missing)"); return 2`;
`scripts/test-release116.py:96` live HEAD `(volatile, printed not asserted)`).
Diag counts in final audit/script: `PRESENT-L1-L5` audit 11 / script 9;
`RESULT BLOCKED (audit missing)` audit 0 / script 1 (only the
missing-audit guard at line 146). The script HEALTH144 ran correctly
reported the audit absent in the in-flight snapshot at its turn; the
final audit landed moments later and PASS. No logic fault proven on
stable files: harness correctly reported missing audit before it
landed. Weakening the guard would falsely PASS a missing audit; bug
NOT proven, no edit.

## Seed + post-cleanup

- Seed: tmp copy in `tmp/phase-shafix73/seed-SHAFIX73-AUDIT.md` with token
  `TRANSIENT-RACE` flipped to `TRANSIENT-RACX` (all occurrences) validated
  FAIL rc1 (`logs/phase-shafix73-seed.log`); production audit untouched.
- Post-cleanup: scratch removed first, then
  `scripts/test-shafix73.py` PASS rc0 and `scripts/test-release116.py`
  PASS rc0 (`logs/phase-shafix73-postcleanup.log`, contains
  `SCRATCH_ABSENT_OK`).

Scratch `tmp/phase-shafix73/` removed and verified absent.
