# SHAFIX83-AUDIT — scripts/test-status140.py HEALTH168 FAIL already resolved, no edit

Lane SHAFIX83 (report only first, no edits unless proven stable bug).
Python harness only (`nice -n 10 timeout 60`, ≤60s each, sequential).
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix83/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-status140.py`,
`STATUS140-AUDIT.md`, `HEALTH168-AUDIT.md` untouched — no stable bug).
Logs: `logs/phase-shafix83-*.log`.
Deliverables: `SHAFIX83-AUDIT.md`, `scripts/test-shafix83.py`,
`logs/phase-shafix83-*.log`.

HEAD: HEALTH168 turns `0c07af97866a1133a8acaa23a5c8ae37c56579ac`;
HEAD prerun this lane `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`,
post-rerun `a2aa749d164da4df6faaab91f65fe6ef3becaf55`
(HEAD move unrelated, subject files untracked/stable).

## Verdict

`scripts/test-status140.py`: TRANSIENT-RACE / in-flight, no edit (SHAFIX53-82 pattern).
HEALTH168 ran the subject while its lane was still landing script+audit:
script `14873 B` at turn → settled `15042 B` after the HEALTH168-turn log;
`STATUS140-AUDIT.md` PRESENT `43366 B` at turn → settled `43451 B` after it
(HEALTH168 verbatim below).
The HEALTH168-turn script was the pre-settle version (its live sibs/tokens
are STATUS138-era, see log quote below); its 50 FAIL tokens (verbatim below)
are not in the settled STATUS140 audit and not demanded by the settled script.
Settled script+audit now pass rc0 twice (`RESULT PASS`, reruns below).
Script mtime is after the HEALTH168-turn log (timeline below).
Stable reruns rc0 twice now at HEAD
`abaa5edc9a314386a75e4422dfe3fca5ed8b737c`.
Bug NOT stable/proven in settled harness+audit, no edit. Settled audits never edited.

Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.

## HEALTH168 claims (verbatim)

`scripts/test-status140.py` rc1 (`logs/phase-health168-test-status140.py.log`):

HEALTH168 table verbatim (`HEALTH168-AUDIT.md` line 66):
`| scripts/test-status140.py | 1 | RESULT FAIL (50 fails) | logs/phase-health168-test-status140.py.log |`
HEALTH168 classification verbatim: `FAIL-STATE: 1` — `scripts/test-status140.py` rc1
this sweep, one run, no retry.
HEALTH168 subject line verbatim: script PRESENT 14873 B; `STATUS140-AUDIT.md` PRESENT 43366 B; `RESULT FAIL (50 fails)`.
HEALTH168 in-flight note verbatim: STATUS140 in flight per brief, listed FAIL-STATE rc1: `scripts/test-status140.py` PRESENT 14873 B; `STATUS140-AUDIT.md` PRESENT 43366 B; `RESULT FAIL (50 fails)`.

HEALTH168-turn log fail asserts verbatim (all 50):

```
FAIL audit token missing: 'work: push226 record, status133, release127, health153, assets140, tmpimage128'
FAIL audit token missing: '12 files changed, 2828 insertions(+)'
FAIL audit token missing: 'STATUS138-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'HANGSYNTH127-AUDIT.md` ABSENT at snapshot'
FAIL audit token missing: 'STOCKSESS30-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'PUSH230-AUDIT.md` ABSENT at snapshot'
FAIL audit token missing: 'PUSH229-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'PUSH228-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'RELEASE146-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'HANGSYNTH126-AUDIT.md` PRESENT settled'
FAIL audit token missing: 'RUNBOOK-CURRENT'
FAIL audit token missing: 'PHOTO-CURRENT'
FAIL audit token missing: '-8708096'
FAIL audit token missing: '-8294400'
FAIL audit token missing: '-8470528'
FAIL audit token missing: '-5513216'
FAIL audit token missing: '12.96'
FAIL audit token missing: '14.46'
FAIL audit token missing: '12:57'
FAIL audit token missing: '14:27'
FAIL audit token missing: '46656'
FAIL audit token missing: '46670'
FAIL audit token missing: '52071'
FAIL audit token missing: '2026-12-12T07:31:10.120507+02:00'
FAIL audit token missing: '2026-12-12T07:31:10.799106+02:00'
FAIL audit token missing: '080570434c1564dfc56a6e78fa145a56c6ac6998'
FAIL audit token missing: 'dd05518cbdc8ebd10ca864fa66dca64afe8a4568'
FAIL audit token missing: 'scripts/test-status138.py'
FAIL audit token missing: 'tmp/phase-status138'
FAIL audit token missing: 'scripts/test-release146.py'
FAIL audit token missing: 'scripts/test-hangsynth126.py'
FAIL audit token missing: 'scripts/test-stocksess30.py'
FAIL audit token missing: 'scripts/test-push229.py'
FAIL audit token missing: 'scripts/test-push228.py'
FAIL audit token missing: '44682'
FAIL audit token missing: '14884'
FAIL audit token missing: '27843'
FAIL audit token missing: '14774'
FAIL audit token missing: '11336'
FAIL audit token missing: '4354'
FAIL audit token missing: '10563'
FAIL audit token missing: '4451'
FAIL audit token missing: '10651'
FAIL audit token missing: '26897'
FAIL audit token missing: '14700'
FAIL audit token missing: '44238'
FAIL audit token missing: '10949'
FAIL audit token missing: 'brief-expected start token `40d57714`'
FAIL audit token missing: 'token form as found `40d5771`'
FAIL audit token missing: 'token form as found `67187280`'
RESULT FAIL (50 fails)
```

HEALTH168-turn log live line verbatim (pre-settle sibs STATUS138-era):
`SIBS_AT_SNAPSHOT_NOW {'STATUS138-AUDIT.md': True, 'RELEASE147-AUDIT.md': True, 'acpi/HANGSYNTH127-AUDIT.md': True, 'STOCKSESS30-AUDIT.md': True, 'PUSH230-AUDIT.md': True, 'PUSH229-AUDIT.md': True, 'PUSH228-AUDIT.md': True}`

## Repro now (verbatim, twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-status140.py` | 1 | 0 | `logs/phase-shafix83-rerun1.log` | `RESULT PASS` |
| `scripts/test-status140.py` | 2 | 0 | `logs/phase-shafix83-rerun2.log` | `RESULT PASS` |

Rerun timing: rerun1 `0.129s` (start `2026-12-12T07:40:48+02:00`),
rerun2 `0.096s` (start `2026-12-12T07:40:48+02:00`); both rc0 ≤60 s.
Rerun logs `751 B` (rerun1), `751 B` (rerun2); sha256
`92a18754846d7f754b98f19bad102a433a12033ea2b5bc315e1d0fca3ad90418` (rerun1),
`0ae531c292c5f25db1e4961b88b640ffb6d15d7447e170bb371fda0e3b287738` (rerun2).
rc1/FAIL does NOT reproduce on stable files + current HEAD `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`.

## Diagnosis: in-flight script+audit rewrite (stable prerun)

Stable settled files (`logs/phase-shafix83-prerun.log`; sha/size/mtime
identical prerun→reruns, HEAD at prerun `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`):

- `scripts/test-status140.py` sha256
  `4dff7a990fa65a93f36423e530ef2211d8c00aecbbadd32ac2eba9665d9defdf`,
  size `15042 B`, mtime_ns `1797053943501701238`.
- `STATUS140-AUDIT.md` sha256
  `bcc4840d3eee075b24b272aad103f2e73a8bc3927904da5676253d17a61272c5`,
  size `43451 B`, mtime_ns `1797053950071766600`.
- `HEALTH168-AUDIT.md` sha256
  `2239f263112b73473e51570a084878215466c242024b43ccc40c88d9019cbc4c`,
  size `21057 B`, mtime_ns `1797053997893242417`.
- `logs/phase-health168-test-status140.py.log` sha256
  `d7e7dec56dc30009a5411003ac0f97f1ead5e154b79240c49298d6fa27b36f17`,
  size `3318 B`, mtime_ns `1797053874393013854`.
- `logs/phase-status140-harness.log` sha256
  `17bbd21812a82a2ab2b956679f4ed640f53ad402e65a0282f12ce9cca2db1445`,
  size `751 B`, mtime_ns `1797053952889794636`.

Timeline: HEALTH168-turn log mtime_ns `1797053874393013854`, settled script
`1797053943501701238` (`69108687384` ns after HEALTH168-turn log), settled audit
`1797053950071766600` (`75678752746` ns after HEALTH168-turn log,
`6570065362` ns after settled script), STATUS140 own harness log
`1797053952889794636` (`2818028036` ns after settled audit, `RESULT PASS`),
HEALTH168 audit `1797053997893242417` (`47821475817` ns after settled audit,
`123500228563` ns after HEALTH168-turn log).
HEALTH168 itself notes STATUS140 in-flight at its turn and script
`14873 B` / audit `43366 B` there.
HEALTH168 therefore executed the pre-settle (STATUS138-era token) script
against the then-status140 audit whose token set lacked the 50 FAIL tokens
above; settled pair (script `15042 B`, audit `43451 B`) passes rc0 twice,
and STATUS140's own harness log already recorded `RESULT PASS` before the
HEALTH168 audit landed. No stable token-logic bug proven, so no edit.
Note: HEAD moved during this lane (`abaa5edc9a314386a75e4422dfe3fca5ed8b737c` → `a2aa749d164da4df6faaab91f65fe6ef3becaf55`)
but subject files are untracked/stable and both reruns pass rc0, so HEAD move is not the cause.

## Harness

- `scripts/test-shafix83.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / in-flight, no edit (SHAFIX53-82 pattern)`,
  decision token
  `Decision: rc0×2 now → TRANSIENT-RACE/in-flight, NO edits to subject harness/audit.`,
  `scripts/test-status140.py` token, HEALTH168 token form as found
  (`FAIL audit token missing: 'work: push226 record, status133, release127, health153, assets140, tmpimage128'` and `FAIL audit token missing: 'token form as found \`67187280\`'` verbatim above),
  HEALTH168 table row verbatim above,
  `RESULT FAIL (50 fails)`, `RESULT PASS`,
  HEAD SHAs `0c07af97866a1133a8acaa23a5c8ae37c56579ac`, `abaa5edc9a314386a75e4422dfe3fca5ed8b737c`, `a2aa749d164da4df6faaab91f65fe6ef3becaf55`,
  timing tokens `0.129s`, `0.096s`, `2026-12-12T07:40:48+02:00`,
  stable sha256/size/mtime_ns of subject script+audit,
  HEALTH168-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `69108687384`, `75678752746`, `6570065362`, `2818028036`, `47821475817`, `123500228563`,
  sizes `15042 B`, `43451 B`, `21057 B`, `3318 B`, `751 B`, `14873 B`, `43366 B`,
  sha256 `4dff7a990fa65a93f36423e530ef2211d8c00aecbbadd32ac2eba9665d9defdf`,
  `bcc4840d3eee075b24b272aad103f2e73a8bc3927904da5676253d17a61272c5`,
  `2239f263112b73473e51570a084878215466c242024b43ccc40c88d9019cbc4c`,
  `d7e7dec56dc30009a5411003ac0f97f1ead5e154b79240c49298d6fa27b36f17`,
  `17bbd21812a82a2ab2b956679f4ed640f53ad402e65a0282f12ce9cca2db1445`,
  `92a18754846d7f754b98f19bad102a433a12033ea2b5bc315e1d0fca3ad90418`,
  `0ae531c292c5f25db1e4961b88b640ffb6d15d7447e170bb371fda0e3b287738`,
  log paths `logs/phase-shafix83-rerun1.log`,
  `logs/phase-shafix83-rerun2.log`, `logs/phase-shafix83-prerun.log`,
  `logs/phase-shafix83-seed.log`,
  `logs/phase-shafix83-postcleanup.log`, `logs/phase-shafix83-cleanup.log`,
  `logs/phase-health168-test-status140.py.log`,
  `tmp/phase-shafix83/`, `SCRATCH_ABSENT_OK`, `SHAFIX83-AUDIT.md`,
  `scripts/test-shafix83.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix83/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix83-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix83-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix83/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix83-cleanup.log`).
Deliverables only: `SHAFIX83-AUDIT.md`, `scripts/test-shafix83.py`,
`logs/phase-shafix83-*.log`.
