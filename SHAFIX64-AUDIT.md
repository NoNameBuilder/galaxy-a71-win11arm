# SHAFIX64-AUDIT — scripts/test-hangsynth72.py HEALTH102 13-token FAIL already resolved, no edit

Lane SHAFIX64. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles, git read-only. Scratch only
`tmp/phase-shafix64/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-hangsynth72.py` untouched — STOP-as-fix,
race proven below).
Logs: `logs/phase-shafix64-*.log`.

HEAD: `32c1a8d8a76c0588da8f17704df887df88386cb4` now
(`logs/phase-shafix64-cleanup.log`; HEALTH102 prerun/turns/end same SHA,
first capture `43107844183c2db253e5dc80dbba13461bbedc7f`).

## HEALTH102 repro claim (verbatim)

HEALTH102-AUDIT.md Results table + FAIL asserts (`logs/phase-health102-test-hangsynth72.log`):

```text
| scripts/test-hangsynth72.py | 1 | FAIL asserts verbatim below; `RESULT FAIL: 13` | logs/phase-health102-test-hangsynth72.log |
FAIL  audit: token 'Not `PHOTO-STALE`'
FAIL  audit: token 'PHONEREADY12-folded-v71 (D71-01)'
FAIL  audit: token 'RUNBOOK-CURRENT — no STALE token found'
FAIL  audit: token '5853721210'
FAIL  audit: token 'It is present locally now (5853721210 B)'
FAIL  audit: token 'non-meta AP name'
FAIL  audit: token 'PHONEREADY11 `RUNBOOK-CURRENT`'
FAIL  audit: token 'RELEASE72-AUDIT.md'
FAIL  audit: token 'logs/phase-release72-*'
FAIL  audit: token 'tmp/phase-release72'
FAIL  audit: token 'RELEASE72-snapshot'
FAIL  audit: token 'no RELEASE72 file in set'
FAIL  audit: token 'LIVE-RESIDUALS-V71: 4'
RESULT FAIL: 13
```

13 FAIL asserts, rc1, one run no retry. HEALTH102 recorded script
ABSENT at prerun, PRESENT `24187 B` at turn/end; `acpi/HANGSYNTH72-AUDIT.md`
`64324 B` at prerun, `64943 B` at end (`HEALTH102-AUDIT.md:43-46,107,127`).

## Repro now (verbatim; `logs/phase-shafix64-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-hangsynth72.py` | 0 | `RESULT PASS` |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: harness-tail + audit-tail race, both sides quoted

- Harness side (live, `24187 B`) — `scripts/test-hangsynth72.py:37`
  token `"not \`PHOTO-STALE\`"`, `:42` `"PHONEREADY12-folded-v71 (D71-01)"`,
  `"RUNBOOK-CURRENT — no STALE token found"`, `5853721210`,
  `"It is present locally now (5853721210 B)"`, `"non-meta AP name"`,
  `"PHONEREADY11 \`RUNBOOK-CURRENT\`"`, `:43` `"RELEASE72-AUDIT.md"`,
  `"logs/phase-release72-*"`, `"tmp/phase-release72"`, `"RELEASE72-snapshot"`,
  `"no RELEASE72 file in set"`, `:49` `"LIVE-RESIDUALS-V71: 4"`.
  Harness has lowercase `not \`PHOTO-STALE\`` (`True`), capital
  `Not \`PHOTO-STALE\`` (`False`) — the capital form in the HEALTH102 log
  no longer exists in the file (`logs/phase-shafix64-diag.log`).
- Audit side (live, `64943 B`; `logs/phase-shafix64-diag.log`):
  - `not \`PHOTO-STALE\`` byte 1825 line 27 count 2 (`0 stale tokens there, not \`PHOTO-STALE\` there`)
  - `PHONEREADY12-folded-v71 (D71-01)` byte 31164 line 235 count 1
  - `RUNBOOK-CURRENT — no STALE token found` byte 19751 line 155 count 1
  - `5853721210` byte 19913 line 155 count 2
  - `It is present locally now (5853721210 B)` byte 19933 line 155 count 1
  - `non-meta AP name` byte 19982 line 155 count 1
  - `PHONEREADY11 \`RUNBOOK-CURRENT\`` byte 20014 line 155 count 1
  - `RELEASE72-AUDIT.md` byte 4309 line 55 count 1
  - `logs/phase-release72-*` byte 4418 line 55 count 1
  - `tmp/phase-release72` byte 4465 line 55 count 1
  - `RELEASE72-snapshot` byte 4507 line 55 count 1
  - `no RELEASE72 file in set` byte 4527 line 55 count 1
  - `LIVE-RESIDUALS-V71: 4` byte 48756 line 450 count 1 (`(was LIVE-RESIDUALS-V71: 4 at v71)`)
  - Capital `Not \`PHOTO-STALE\`` byte -1 count 0 in final audit (superseded by lowercase form).

Timing (`logs/phase-shafix64-diag.log`):

- HEALTH102 turn log `logs/phase-health102-test-hangsynth72.log` mtime
  `2026-12-12T05:02:10+0200` (header `2026-12-12T03:02:10Z`), `RESULT FAIL: 13`,
  rc1, against in-flight audit `64324 B` at prerun.
- `scripts/test-hangsynth72.py` final mtime `05:02:26` (~16 s after the
  HEALTH102 turn log), size `24187 B` — edited after the turn by the
  in-flight HANGSYNTH72 lane (capital→lowercase `not` token proven above).
- `acpi/HANGSYNTH72-AUDIT.md` final mtime `05:02:26`, size `64943 B`
  (HEALTH102 recorded `64324 B` prerun → `64943 B` end; delta +619 B).
- HANGSYNTH72 own logs then PASS: `logs/phase-hangsynth72-harness.log`
  (mtime `05:02:30`) `RESULT PASS`;
  `logs/phase-hangsynth72-pass-postclean.log` (mtime `05:02:35`) `RESULT PASS`;
  seed `logs/phase-hangsynth72-seed.log` `RESULT FAIL (seed expected): 5`;
  `logs/phase-hangsynth72-cleanup.log` (mtime `05:02:35`).

So at HEALTH102's turn both files were still in-flight forms and the
asserts correctly failed against them; the HANGSYNTH72 lane itself
completed both seconds later. Audit tokens now present (above), harness
tokens not stale.

## Classification: ALREADY-RESOLVED (harness/audit-tail TRANSIENT-RACE at HEALTH102 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57/58/59/60/61/62/63 precedent (audit/harness completed
after health turn, harness correct rc0, STOP no-edit): audit-token
asserts are the live contract and they PASS unchanged; hence no edit.
Neither a live-guard token update (pinned wording already equals live
wording, `:37,42,43,49`) nor an OBSOLETE/snapshot-frozen claim applies —
docstring (`scripts/test-hangsynth72.py:2-4`) is
`"""test-hangsynth72.py — stdlib harness for acpi/HANGSYNTH72-AUDIT.md. Usage: nice -n 10 python3 scripts/test-hangsynth72.py [--seed] --seed flips PASS-L5 -> PASS-L9 in tmp copy (must FAIL rc1)."""` with no snapshot-frozen statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-hangsynth72.py` (sha256
`cb2ae53214f0303b3b59c479a77231fbd33ceb24e7c14870a78f61feb4d45c81`
pre- and post-lane, incl. gate asserts, seed path, and live checks)
and `acpi/HANGSYNTH72-AUDIT.md` (sha256
`da3a88396b1c1b0ab5e3c551945d8e64735abe0cf39e86756c133867a9a59a1b`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| hangsynth72 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix64-repro.log` |
| PASS-L5 seed (tmp copy in `tmp/phase-shafix64/seed-HANGSYNTH72-AUDIT.md`, `PASS-L5`→`PASS-L9`, harness `check()` on copy) | 5 FAIL (`PASS-L5` tokens), `RESULT FAIL (seed expected): 5`, rc1 | `logs/phase-shafix64-seed.log` |
| hangsynth72 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix64-postfix.log` |
| post-cleanup hangsynth72 | `RESULT PASS`, rc0 | `logs/phase-shafix64-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix64/` removed, verified absent
(`logs/phase-shafix64-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-hangsynth72/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked).
Deliverables only: untouched `scripts/test-hangsynth72.py`,
`SHAFIX64-AUDIT.md`, `logs/phase-shafix64-*.log`.
