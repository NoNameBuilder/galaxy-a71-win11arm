# SHAFIX56-AUDIT — scripts/test-release49.py HEALTH78 `APPLICABLE-4096` line 528 FAIL already resolved, no edit

Lane SHAFIX56. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix56/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-release49.py` untouched, sha unchanged).
Logs: `logs/phase-shafix56-*.log`.

HEAD: `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` at prehash/cleanup
(`logs/phase-shafix56-prehash.log`, `logs/phase-shafix56-cleanup.log`).

## HEALTH78 repro claim (verbatim)

HEALTH78-AUDIT.md Results table + FAIL-STATE classification:

```text
| scripts/test-release49.py | 1 | `FAIL  token '`APPLICABLE-4096` line 528' present` + `RESULT FAIL: 1 checks failed` | logs/phase-health78-test-release49.py.log |
FAIL  token '`APPLICABLE-4096` line 528' present
RESULT FAIL: 1 checks failed
```

(`logs/phase-health78-test-release49.py.log` same FAIL, `RC=1`.
HEALTH78 also recorded script ABSENT at prerun → PRESENT `17750 B`
at turn/end, `RELEASE49-AUDIT.md` PRESENT `35223 B` at prerun,
`35232 B` at end, and release49 as landed mid-sweep.)

## Repro now (verbatim; `logs/phase-shafix56-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-release49.py` | 0 | `RESULT PASS` (all audit/source/live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-release49.py:29` (TOKENS, checked by
  `verify()` against `RELEASE49-AUDIT.md`):
  `` '`APPLICABLE-4096` line 528', ``
  Live-guide side — `scripts/test-release49.py:85`:
  `chk(len(tgl)>=528 and "APPLICABLE-4096" in tgl[527],"live TEST-GUIDE:528 APPLICABLE-4096 token")`
- Audit side (live) — `RELEASE49-AUDIT.md:153` (35232 B):
  `` `APPLICABLE-4096` line 528 at `TEST-GUIDE.md:528`; ``
  Live measured (`logs/phase-shafix56-prehash.log`): token
  `` '`APPLICABLE-4096` line 528' `` in text `True`, count 1.
- Guide side (live) — `TEST-GUIDE.md:528` (42032 B, 661 lines):
  `` `APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, … ``
  Lines 522/529/530 also intact (`BOOT_bytes = parsed_int × F`,
  `BOOT_bytes=67108864 …`, `Flash gate STOP pending …`); guide mtime
  `2026-12-12 02:07:52`, long before the HEALTH78 turn, and the
  failing HEALTH78 log itself shows `ok live TEST-GUIDE:522/528/529/530`
  — so the line-528 token is not stale/moved (no GUIDE40 drift).

Timing (in-flight RELEASE49 landing raced HEALTH78's turn;
`logs/phase-shafix56-diag.log`):

- HEALTH78 prerun log mtime `2026-12-12T04:01:38.640`: script ABSENT,
  audit `35223 B`.
- `scripts/test-release49.py` mtime `2026-12-12T04:01:39.309`, `17750 B`.
- HEALTH78 turn log mtime `2026-12-12T04:01:42.661`, rc1 above.
- `RELEASE49-AUDIT.md` mtime `2026-12-12T04:01:46.158`, `35232 B`.
- HEALTH78 end log mtime `2026-12-12T04:01:48.032` recorded audit `35232 B`.
- Delta `35232-35223 = 9` = exactly `len(' line 528') = 9`, consistent
  with that suffix being inserted in the final audit edit between the
  HEALTH78 turn (04:01:42) and the audit mtime (04:01:46), completing
  the token. (Intermediate 35223 B content is no longer retained, so
  no direct byte-diff is available; timing + token + size delta agree.)
- RELEASE49's own logs then PASS: `logs/phase-release49-harness.log`
  (04:01:48) `RESULT PASS`; `logs/phase-release49-pass-postclean.log`
  (04:01:51) `RESULT PASS`.

So at HEALTH78's turn the audit file was still the in-flight form
without that suffix and the assert correctly failed; the RELEASE49
lane itself completed the edit seconds later. The audit/guide are
not missing token content now, and the harness token is not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH78 turn) → NO EDIT

Per SHAFIX54/55 precedent (audit truncated then expanded, harness
correct rc0, STOP no-edit): audit-token asserts are the live contract
and they PASS unchanged; token present at `RELEASE49-AUDIT.md:153`
and live guide token at `TEST-GUIDE.md:528`; hence no edit. Neither
a live-guard token update (pinned wording already equals live
wording) nor an OBSOLETE/snapshot-frozen claim applies — docstring is
`"""test-release49.py — stdlib harness for RELEASE49-AUDIT.md (gate delta since RELEASE48). Tokens PRESENT-L1-L5 + OUTCOME-CURRENT + PHOTO-CURRENT; live PIT stat+parser rc2, chain L1-L5 stat, tags. NO img hashing. --seed flips PRESENT-L1-L5 in tmp copy (FAIL rc1). Exit 0 PASS, 1 FAIL, 2 BLOCKED."""`
with no snapshot-frozen statement, and the live audit+guide satisfy it.

Preserved unchanged: all of `scripts/test-release49.py` (sha256
`7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`
pre- and post-lane), incl. the `` `APPLICABLE-4096` line 528 `` assert
(:29), gate-verdict/count asserts, live TEST-GUIDE:522-530 checks,
seed path, and live checks.

## Verification

| run | result | log |
|---|---|---|
| release49 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix56-repro.log` |
| APPLICABLE seed (tmp copy in `tmp/phase-shafix56/`, `` `APPLICABLE-4096` line 528 ``→`` `APPLICABLE-4096` line 529 ``, harness `verify()` on copy) | `` FAIL  token '`APPLICABLE-4096` line 528' present ``, `RESULT FAIL: 1 checks failed`, rc1 | `logs/phase-shafix56-seed.log` |
| release49 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix56-postfix.log` |
| post-cleanup release49 | `RESULT PASS`, rc0 | `logs/phase-shafix56-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix56/` removed, verified absent
(`logs/phase-shafix56-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-release49/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-release49.py`,
`SHAFIX56-AUDIT.md`, `logs/phase-shafix56-*.log`.
