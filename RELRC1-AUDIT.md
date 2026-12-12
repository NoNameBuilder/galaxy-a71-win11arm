# RELRC1-AUDIT — RELEASE49 re-validation post SHAFIX56 (static only, no edits to RELEASE49)

Lane RELRC1. Static only: NO edits to `RELEASE49-AUDIT.md`, `scripts/test-release49.py`,
`TEST-GUIDE.md`, or any sibling. NO EMULATION/QEMU, NO builds. Python harness runs only
(`nice -n 10 timeout 60`, ≤60s each). Git read-only only. Scratch only
`tmp/phase-relrc1/` (removed, verified absent below).
Logs: `logs/phase-relrc1-*.log`. Deliverables only: this audit,
`scripts/test-relrc1.py`, `logs/phase-relrc1-*.log`.

VERDICT: RELEASE49-CURRENT
STALE-LIST: none

## Sources read

- `SHAFIX56-AUDIT.md` — race diagnosis (+9B token), harness rc0 untouched.
- `HEALTH78-AUDIT.md` — release49 FAIL at that moment (in-flight landing).
- `RELEASE49-AUDIT.md` live — 35232 B, 319 lines.
- `scripts/test-release49.py` — live harness, 17750 B.
- `TEST-GUIDE.md` live — 42032 B, 661 lines (line 528 check).
- `RELEASE50-AUDIT.md` sibling — successor, snapshot-or-absent check (below).

## Old harness run now (verbatim, `logs/phase-relrc1-test-release49.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-release49.py` | 0 | `RESULT PASS` |

Log tail verbatim:

```text
RESULT PASS
RC=0
```

Exit code recorded in log as `RC=0`. This matches the SHAFIX56 repro
(`RESULT PASS`, rc0) and contradicts no live RELEASE49 content.

## HEALTH78 moment (historical, not current)

HEALTH78 recorded, at its turn only:

```text
FAIL  token '`APPLICABLE-4096` line 528' present
RESULT FAIL: 1 checks failed
```

(`HEALTH78-AUDIT.md` results table, `scripts/test-release49.py` rc1 row;
log `logs/phase-health78-test-release49.py.log`.)

SHAFIX56 diagnosed this as a transient race, not stale content:
HEALTH78 prerun had script ABSENT and audit 35223 B; script landed
17750 B; HEALTH78 turn ran rc1; audit then grew to 35232 B.
Delta `35232-35223 = 9` = `len(' line 528') = 9`, i.e. the
9-byte suffix completing the token in the final RELEASE49 edit,
seconds after the HEALTH78 turn. SHAFIX56 classification:
ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH78 turn) → NO EDIT,
harness sha unchanged pre/post lane.

## Live token checks (`logs/phase-relrc1-inventory.log`)

- Audit side — `RELEASE49-AUDIT.md:153` (live, 35232 B, 319 lines):
  `` `APPLICABLE-4096` line 528 at `TEST-GUIDE.md:528`; ``
  Token `` `APPLICABLE-4096` line 528 `` present at RELEASE49:153: True.
- Guide side — `TEST-GUIDE.md:528` (live, 42032 B, 661 lines):
  `` `APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, … ``
  Token `APPLICABLE-4096` at TEST-GUIDE:528: True.
- Harness untouched: `scripts/test-release49.py` sha256
  `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`
  (17750 B), identical to the SHAFIX56 pre/post sha. No edit needed or made.
- Gates in RELEASE49: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `READINESS-CHAIN: PRESENT-L1-L5` — all live in the audit and asserted
  by the old harness (rc0 now, above).

## RELEASE50 sibling (snapshot-or-absent, gates 0/7)

`RELEASE50-AUDIT.md` is the successor lane (gate delta since RELEASE49).
Live now: PRESENT 35128 B, 333 lines (`logs/phase-relrc1-inventory.log`).

- Gates: RELEASE50 carries the same `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `READINESS-CHAIN: PRESENT-L1-L5`
  (count of `PASS: 0 BLOCKED: 7` and of `PRESENT-L1-L5` each matches
  RELEASE49 in the inventory log). No gate flip since RELEASE49.
- Snapshot corroboration: RELEASE50 sources quote
  `` `RELEASE49-AUDIT.md` PRESENT 35232 B 319 lines `` and its §0 row
  repeats PRESENT 35232 B 319 lines with `PASS: 0 BLOCKED: 7` —
  exactly the live RELEASE49 size/line count measured this lane.
  Successor snapshot therefore corroborates, not contradicts, RELEASE49.
- Snapshot-or-absent form: RELEASE50 itself uses snapshot-or-absent
  siblings (§0 header, printed-only volatile state). A successor
  landing after the RELEASE49 snapshot is the expected successor-lane
  recheck RELEASE49 §0 describes, not staleness of RELEASE49.
  HEAD is volatile/printed-only in both harnesses, not asserted live.
  Current HEAD at inventory: `f729b9ca40d202533dd0dbd9f7f6de445833b8fd`
  (printed only, `logs/phase-relrc1-inventory.log`).

No stale item found in RELEASE49 against live guide, live harness,
or the RELEASE50 successor snapshot.

## Harness / seed

- `scripts/test-relrc1.py` (stdlib only): asserts audit tokens
  (`` `APPLICABLE-4096` line 528 `` token, `PRESENT-L1-L5` token /
  `READINESS-CHAIN: PRESENT-L1-L5`, `PASS: 0 BLOCKED: 7`,
  `VERDICT: RELEASE49-CURRENT`, HEALTH78 FAIL strings quoted above,
  SHAFIX56 9-byte race tokens, untouched harness sha, RELEASE50
  snapshot-or-absent + 35232 B 319 lines quote), plus live checks:
  RELEASE49:153 token, TEST-GUIDE:528 `APPLICABLE-4096` token,
  RELEASE49 gates/chain tokens, RELEASE50 gates/chain/snapshot
  tokens if present (snapshot-or-absent: printed only if absent,
  never a live size assert on RELEASE50), `scripts/test-release49.py`
  sha live-match. HEAD printed only.
- Seed `--seed`: copies this audit to `tmp/phase-relrc1/`, flips
  `` `APPLICABLE-4096` line 528 `` → `` `APPLICABLE-4096` line 529 ``
  (all occurrences) in the tmp copy; seeded verify must FAIL rc1
  (`logs/phase-relrc1-seed.log`); production audit bytes unchanged.
- Post-cleanup rerun of `scripts/test-relrc1.py` must PASS rc0
  (`logs/phase-relrc1-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-relrc1/` removed, verified absent
(`logs/phase-relrc1-cleanup.log`).
Deliverables only: `RELRC1-AUDIT.md`, `scripts/test-relrc1.py`,
`logs/phase-relrc1-*.log`. No edits to RELEASE49, its harness, or guides.
