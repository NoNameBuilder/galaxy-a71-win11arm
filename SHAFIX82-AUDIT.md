# SHAFIX82-AUDIT — scripts/test-hangsynth126.py HEALTH166 FAIL already resolved, no edit

Lane SHAFIX82 (report only first, no edits unless proven stable bug).
Python harness only (`nice -n 10 timeout 60`, ≤60s each, sequential).
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix82/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-hangsynth126.py`,
`acpi/HANGSYNTH126-AUDIT.md`, `HEALTH166-AUDIT.md` untouched — no stable bug).
Logs: `logs/phase-shafix82-*.log`.
Deliverables: `SHAFIX82-AUDIT.md`, `scripts/test-shafix82.py`,
`logs/phase-shafix82-*.log`.

HEAD: HEALTH166 turns `67187280a58b5349dda8b4e67b6e7c73b024ab10`;
HEAD current this lane `40d57714f1b59f7132a9eba0db8d054095780421`
(prerun→reruns identical; HEAD move unrelated, subject files untracked/stable).

## Verdict

`scripts/test-hangsynth126.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-81 pattern).
HEALTH166 ran the subject while its audit lane was still landing the audit:
script `10759 B` at prerun → PRESENT `10949 B` at turn/endprobe (grew in-flight before turn);
`HANGSYNTH126-AUDIT.md` ABSENT at prerun/endprobe (HEALTH166 verbatim below).
The HEALTH166-turn audit version lacked the two tokens the settled script demands
(FAIL list verbatim below); settled audit now carries each of them
(line 116 `version folded PITGATE26 at v125`, line 48 `no acpi/RELEASE145-AUDIT.md`;
prerun log `TOKEN_IN_AUDIT` True ×2).
Audit mtime is after the HEALTH166-turn log (timeline below).
Stable reruns rc0 twice now at HEAD
`40d57714f1b59f7132a9eba0db8d054095780421`.
Bug NOT stable/proven in settled harness+audit, no edit. Settled audits never edited.

Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.

## HEALTH166 claims (verbatim)

`scripts/test-hangsynth126.py` rc1 (`logs/phase-health166-test-hangsynth126.py.log`):

` - MISSING token: version folded PITGATE26`
` - MISSING token: acpi/RELEASE145-AUDIT.md`
`FAIL`

HEALTH166 table verbatim (`HEALTH166-AUDIT.md` line 66):
`| scripts/test-hangsynth126.py | 1 | MISSING token: version folded PITGATE26; MISSING token: acpi/RELEASE145-AUDIT.md | logs/phase-health166-test-hangsynth126.py.log |`
HEALTH166 classification verbatim: `FAIL-STATE: 1` — `scripts/test-hangsynth126.py` rc1
this sweep, one run, no retry.
HEALTH166 subject line verbatim: script 10759 B at prerun, PRESENT 10949 B at turn/endprobe (grew in-flight before turn); `HANGSYNTH126-AUDIT.md` ABSENT at prerun/endprobe; `FAIL`; fail asserts verbatim ` - MISSING token: version folded PITGATE26`, ` - MISSING token: acpi/RELEASE145-AUDIT.md`.
HEALTH166 in-flight note verbatim: HANGSYNTH126 script grew in-flight before turn: 10759 B at prerun → 10949 B at turn/endprobe; executed once at turn, FAIL rc1, no retry.

## Repro now (verbatim, twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-hangsynth126.py` | 1 | 0 | `logs/phase-shafix82-rerun1.log` | `PASS hangsynth126: chain PASS-L5, DEVSESS29-folded D126-01 (DEVSESS30 absent, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth126.py` | 2 | 0 | `logs/phase-shafix82-rerun2.log` | `PASS hangsynth126: chain PASS-L5, DEVSESS29-folded D126-01 (DEVSESS30 absent, DELTA-ROWS 1) closure words flash STOP unchanged, residuals/tree/obsolete confirmed` |

Rerun timing: rerun1 `real 0m0.113s` (start `2026-12-12T07:32:44+02:00`),
rerun2 `real 0m0.103s` (start `2026-12-12T07:32:46+02:00`); both rc0 ≤60 s.
Rerun logs `1027 B` (rerun1), `1027 B` (rerun2); sha256
`d88bb2b011c2e5cef782d64d9fefdb3cb2ee48f3e5ef20035127e5f9c347b268` (rerun1),
`17e80c8a6318b99db8c933c6bfcc0b6fb075b77f0e36a7878f70bf7e2f5dfd2f` (rerun2).
rc1/FAIL does NOT reproduce on stable files + current HEAD `40d57714f1b59f7132a9eba0db8d054095780421`.

## Diagnosis: in-flight audit tail (stable prerun)

Stable settled files (`logs/phase-shafix82-prerun.log`; sha/size/mtime
identical prerun→reruns, HEAD identical):

- `scripts/test-hangsynth126.py` sha256
  `4804f844de3c8212d40db0f3c7d61a9f36a9500ffa4e9d8c468761ea7b03ef40`,
  size `10949 B`, mtime_ns `1797053460901409450`.
- `acpi/HANGSYNTH126-AUDIT.md` sha256
  `bf2c1b5a216ce9ed5f62e08c8c8493bbbc026993e8f483940fe9611159fcbc0d`,
  size `44238 B`, mtime_ns `1797053506205357665`.
- `HEALTH166-AUDIT.md` sha256
  `24b9e9a991dc218d6e69d061055d70029fc8780ec1bbf7c533f319e50bfe82eb`,
  size `19860 B`, mtime_ns `1797053515855453324`.
- `logs/phase-health166-test-hangsynth126.py.log` sha256
  `16f54598bcb941b8d6174c8924ce33cb9f62efbf779edb7c8bc66669ce4a1bb6`,
  size `966 B`, mtime_ns `1797053465686956143`.

Timeline: script mtime_ns `1797053460901409450`, HEALTH166-turn log
`1797053465686956143` (`4785546693` ns after script), settled audit
`1797053506205357665` (`40518401522` ns after HEALTH166-turn log,
`45303948215` ns after script), HEALTH166 audit
`1797053515855453324` (`9650095659` ns after settled audit).
HEALTH166 itself notes audit ABSENT at prerun/endprobe and script
`10759 B` at prerun → `10949 B` at turn.
HEALTH166 therefore executed the settled script against a not-yet-landed audit whose
token set lacked the 2 FAIL tokens above; settled audit added them (lines 116, 48)
and passes rc0 twice (`TOKEN_IN_AUDIT 'version folded PITGATE26' True`,
`TOKEN_IN_AUDIT 'acpi/RELEASE145-AUDIT.md' True`).
No stable token-logic bug proven, so no edit.
Note: HEAD moved HEALTH166→now (`67187280a58b5349dda8b4e67b6e7c73b024ab10` → `40d57714f1b59f7132a9eba0db8d054095780421`)
but subject files are untracked/stable and both FAIL tokens are present verbatim in the settled audit, so HEAD move is not the cause.

## Harness

- `scripts/test-shafix82.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-81 pattern)`,
  decision token
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `scripts/test-hangsynth126.py` token, HEALTH166 token form as found
  (` - MISSING token: version folded PITGATE26` and ` - MISSING token: acpi/RELEASE145-AUDIT.md` verbatim above),
  HEALTH166 table row verbatim above,
  `FAIL`,
  `PASS hangsynth126: chain PASS-L5`,
  HEAD SHAs `67187280a58b5349dda8b4e67b6e7c73b024ab10`, `40d57714f1b59f7132a9eba0db8d054095780421`,
  timing tokens `0m0.113s`, `0m0.103s`, `2026-12-12T07:32:44+02:00`, `2026-12-12T07:32:46+02:00`,
  stable sha256/size/mtime_ns of subject script+audit,
  HEALTH166-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `4785546693`, `40518401522`, `45303948215`, `9650095659`,
  sizes `10949 B`, `44238 B`, `19860 B`, `966 B`, `1027 B`, `10759 B`,
  sha256 `4804f844de3c8212d40db0f3c7d61a9f36a9500ffa4e9d8c468761ea7b03ef40`,
  `bf2c1b5a216ce9ed5f62e08c8c8493bbbc026993e8f483940fe9611159fcbc0d`,
  `24b9e9a991dc218d6e69d061055d70029fc8780ec1bbf7c533f319e50bfe82eb`,
  `16f54598bcb941b8d6174c8924ce33cb9f62efbf779edb7c8bc66669ce4a1bb6`,
  `d88bb2b011c2e5cef782d64d9fefdb3cb2ee48f3e5ef20035127e5f9c347b268`,
  `17e80c8a6318b99db8c933c6bfcc0b6fb075b77f0e36a7878f70bf7e2f5dfd2f`,
  log paths `logs/phase-shafix82-rerun1.log`,
  `logs/phase-shafix82-rerun2.log`, `logs/phase-shafix82-prerun.log`,
  `logs/phase-shafix82-seed.log`,
  `logs/phase-shafix82-postcleanup.log`, `logs/phase-shafix82-cleanup.log`,
  `logs/phase-health166-test-hangsynth126.py.log`,
  `tmp/phase-shafix82/`, `SCRATCH_ABSENT_OK`, `SHAFIX82-AUDIT.md`,
  `scripts/test-shafix82.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix82/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix82-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix82-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix82/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix82-cleanup.log`).
Deliverables only: `SHAFIX82-AUDIT.md`, `scripts/test-shafix82.py`,
`logs/phase-shafix82-*.log`.
