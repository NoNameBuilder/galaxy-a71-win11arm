# SHAFIX74-AUDIT — scripts/test-hangsynth108.py HEALTH145 FAIL-STATE already resolved, no edit

Lane SHAFIX74. Python harness only (`nice -n 10`, ≤60s each).
No emulation/QEMU ever, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix74/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-hangsynth108.py`,
`acpi/HANGSYNTH108-AUDIT.md`, `HEALTH145-AUDIT.md`, `PITGATE21-AUDIT.md`
untouched — no proven bug).
Logs: `logs/phase-shafix74-*.log`.
Deliverables: `SHAFIX74-AUDIT.md`, `scripts/test-shafix74.py`,
`logs/phase-shafix74-*.log`.

HEAD: HEALTH145 start `ee6509f2b4ad563c4187b2c5ebf3a6d566f79510`, end
`fba9b95da71113e90fa38c6813ecdde2b51949cd` (inter-lane move before
prerun); HEAD current this lane
`fba9b95da71113e90fa38c6813ecdde2b51949cd` (prerun→poll→stable reruns
identical, no move this lane).

## Verdict

`scripts/test-hangsynth108.py`: TRANSIENT-RACE / in-flight sibling or audit-tail, no edit (SHAFIX53-73 pattern).
HEALTH145 ran at its hangsynth108 turn before the final
`acpi/HANGSYNTH108-AUDIT.md` landed (audit mtime_ns below, 5742057318 ns
after HEALTH145 test log); audit PRESENT 48956 B at HEALTH145 end probe
and HANGSYNTH108 lane reported PASS rc0 post-cleanup at delivery. PITGATE21
lane was in-flight then (launched after HANGSYNTH108 completed); its files
landed later still (below). Stable reruns rc0 twice now (STEP0) plus
twice post-poll on settled files at current HEAD. Bug NOT proven, no
edit. Settled audits never edited.

## HEALTH145 claim (verbatim)

`scripts/test-hangsynth108.py` rc1 (`logs/phase-health145-test-hangsynth108.py.log`):

`FAIL`
` - MISSING token: test-pitgate21.py`
`rc 1`

HEALTH145 classification verbatim (`HEALTH145-AUDIT.md`):
`| scripts/test-hangsynth108.py | 1 | FAIL - MISSING token: test-pitgate21.py | logs/phase-health145-test-hangsynth108.py.log |`
`FAIL-STATE: 1` —
`scripts/test-hangsynth108.py` rc1 `MISSING token: test-pitgate21.py`
(`scripts/test-pitgate21.py` ABSENT at turn/end probe; counted FAIL-STATE at turn, no retry).
Traceback count 0 there (`Traceback count: 0.`).

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-hangsynth108.py` | 1 (STEP0) | 0 | `logs/phase-shafix74-rerun1.log` | `PASS hangsynth108: chain PASS-L5, D108-01 STOCKSESS24-folded SPEC-CURRENT @ee6509f flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth108.py` | 2 (STEP0) | 0 | `logs/phase-shafix74-rerun2.log` | `PASS hangsynth108: chain PASS-L5, D108-01 STOCKSESS24-folded SPEC-CURRENT @ee6509f flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth108.py` | stable-1 (post-poll) | 0 | `logs/phase-shafix74-stable1.log` | `PASS hangsynth108: chain PASS-L5, D108-01 STOCKSESS24-folded SPEC-CURRENT @ee6509f flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth108.py` | stable-2 (post-poll) | 0 | `logs/phase-shafix74-stable2.log` | `PASS hangsynth108: chain PASS-L5, D108-01 STOCKSESS24-folded SPEC-CURRENT @ee6509f flash STOP unchanged, residuals/tree/obsolete confirmed` |

Stable-1/stable-2 logs identical sha256
`3f32717c53f2fda405f8df745b3422d4dcb35c1019c0d3039e36b768c68a5da1`,
959 B. rc1 does NOT reproduce on stable files + current HEAD
`fba9b95da71113e90fa38c6813ecdde2b51949cd`.

## Diagnosis: pre-final audit tail, pitgate21 sibling later (diag log)

Stable settled files (`logs/phase-shafix74-prerun.log`,
`logs/phase-shafix74-poll.log` 4 polls ~1 s apart,
`logs/phase-shafix74-diag.log`; sha/size/mtime identical prerun→poll→
stable reruns, HEAD identical):

- `acpi/HANGSYNTH108-AUDIT.md` sha256
  `da745cf9e8e9f7cfaf7b9ae6f2ed5c450e29998e032674fa38fa84f0204422ff`,
  size `48956 B`, mtime_ns `1797050283788986782`.
- `scripts/test-hangsynth108.py` sha256
  `d653135c8a75e3886f412b92e9cf6b8f32ebcb2569f489ef78165e72cdc77661`,
  size `9638 B`, mtime_ns `1797050267659825776`.
- `scripts/test-pitgate21.py` sha256
  `e52b444f2287a863a0eaad0d385eb131f5261c9d4da283216985941014bcb47d`,
  size `7574 B`, mtime_ns `1797050347876915476`.
- `PITGATE21-AUDIT.md` sha256
  `fa8b20c0f0e043546e5b135dfef0e5c103c5925d729b7c1f431fa4377b67915e`,
  size `8601 B`, mtime_ns `1797050344631594069`.
- `HEALTH145-AUDIT.md` sha256
  `f3f4fabe517f249ae4207e114d3e01bf3cf6be778093a3cd604059557ef895f7`,
  size `16955 B`, mtime_ns `1797050305008198587`.
- `logs/phase-health145-test-hangsynth108.py.log` sha256
  `118de6ed69937f157121eb373525b021600473fb8ebb0aca2cfe00d8eae673f9`,
  size `1012 B`, mtime_ns `1797050278046929464`.

Timeline (mtime_ns `logs/phase-shafix74-diag.log`): script
`1797050267659825776`; HEALTH145 test log `1797050278046929464`; final
HANGSYNTH108 audit `1797050283788986782` (5742057318 ns, ~5.7 s, after
HEALTH145 log); HEALTH145 audit `1797050305008198587`; PITGATE21 audit
`1797050344631594069` (60842607287 ns after HANGSYNTH108 audit);
PITGATE21 script `1797050347876915476` (64087928694 ns after HANGSYNTH108
audit); this lane STEP0 rerun-1 log mtime_ns `1797050354554693106`.
HEALTH145 recorded script `9638 B` at turn and audit PRESENT `48956 B`
at end probe; current sizes identical `9638 B` / `48956 B` — audit
simply had not landed final at turn, landed seconds later, and has not
changed since. All five files untracked (`??`) at HEAD
`fba9b95da71113e90fa38c6813ecdde2b51949cd` at prerun/poll. PITGATE21
presence now: `scripts/test-pitgate21.py` PRESENT 7574 B and
`PITGATE21-AUDIT.md` PRESENT 8601 B at root (not `acpi/PITGATE21-AUDIT.md`,
which is ABSENT); both landed after the HANGSYNTH108 audit.

Token logic quoted (`scripts/test-hangsynth108.py:26` TOKENS ends
`"test-pitgate21.py",`; `scripts/test-hangsynth108.py:57-58`
`for tok in TOKENS:` / `if tok not in t: errs.append(f"MISSING token: {tok}")`;
`scripts/test-hangsynth108.py:99-101` pitgate21 harness printed
`(snapshot-or-absent)` with no error on absence).
Final audit lines 135-136:
`PITGATE21 disposition (ABSENT at snapshot) likewise adds no harness to either set`
``(`scripts/test-pitgate21.py` ABSENT at snapshot, `test-pitgate21.py` is not in the obsolete-4 set; snapshot-or-absent).``
Diag counts in final audit/script: `test-pitgate21.py` audit 2 / script 2.
The audit text token, not the pitgate21 file presence, gates rc:
at HEALTH145 turn the pre-final audit lacked the
135-136 disposition paragraph, so exactly one token failed (no other
MISSING lines, Traceback 0); the final audit landed ~5.7 s later with
that paragraph and PASS. Pitgate21 files landing minutes later cannot
retroactively fail it — line 99 snapshot-or-absent proves absence is
tolerated. Weakening/removing the token would falsely PASS a pre-final
audit missing its pitgate21 disposition; bug NOT proven, no edit.

## Seed + post-cleanup

- Seed: tmp copy in `tmp/phase-shafix74/seed-SHAFIX74-AUDIT.md` with token
  `TRANSIENT-RACE` flipped to `TRANSIENT-RACX` (all occurrences) validated
  FAIL rc1 (`logs/phase-shafix74-seed.log`); production audit untouched.
- Post-cleanup: scratch removed first, then
  `scripts/test-shafix74.py` PASS rc0 and `scripts/test-hangsynth108.py`
  PASS rc0 (`logs/phase-shafix74-postcleanup.log`, contains
  `SCRATCH_ABSENT_OK`).

Scratch `tmp/phase-shafix74/` removed and verified absent.
