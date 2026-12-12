# SHAFIX78-AUDIT — scripts/test-assets155.py HEALTH158 FAIL already resolved, no edit

Lane SHAFIX78 (report only first, no edits unless proven stable bug).
Python harness only (`nice -n 10 timeout 60`, ≤60s each, sequential).
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix78/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-assets155.py`,
`ASSETS155-AUDIT.md`, `HEALTH158-AUDIT.md` untouched — no stable bug).
Logs: `logs/phase-shafix78-*.log`.
Deliverables: `SHAFIX78-AUDIT.md`, `scripts/test-shafix78.py`,
`logs/phase-shafix78-*.log`.

HEAD: HEALTH158 turns `2a64f82874cc876a5285328833c4f2f6d7e3f73a`;
HEAD current this lane `ef72667ca6c1926331402b69b3ece30be2c56a0f`
(`/home/signalss/galaxy-a71-win11arm`, prerun→poll→reruns identical).

## Verdict

`scripts/test-assets155.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern).
HEALTH158 ran the subject while its own lane was still editing it
(timeline below): script `42063 B` at turn, `41965 B` at HEALTH158 end
probe; final settled script now `41965 B`. The HEALTH158-turn version
carried the double-brace bug verbatim:
`live = {{n for n in os.listdir(ROOT / "out") if n.endswith(".img")}}`
Settled line 81 now verbatim:
`live = {n for n in os.listdir(ROOT / "out") if n.endswith(".img")}`
Stable reruns rc0 twice now (STEP0) on settled files at HEAD
`ef72667ca6c1926331402b69b3ece30be2c56a0f`.
Bug NOT stable/proven in settled harness, no edit. Settled audits never edited.

## HEALTH158 claims (verbatim)

`scripts/test-assets155.py` rc1 (`logs/phase-health158-test-assets155.py.log`):

`FAIL {name} in audit :: missing {tok!r}`
`FAIL tmp/{d} PRESENT in audit`
`TypeError: cannot use 'set' as a set element (unhashable type: 'set')`
`rc=1`

HEALTH158 table verbatim (`HEALTH158-AUDIT.md` line 65):
`| scripts/test-assets155.py | 1 | FAIL {name} in audit :: missing {tok!r}; FAIL tmp/{d} PRESENT in audit; TypeError: cannot use 'set' as a set element (unhashable type: 'set') | logs/phase-health158-test-assets155.py.log |`
HEALTH158 classification verbatim: `FAIL-STATE: 1` — `scripts/test-assets155.py` rc1
this sweep, one run, no retry; counts `PASS: 8`, `FAIL-STATE: 1`, `ABSENT: 3`.
HEALTH158 subject line verbatim: script PRESENT 42063 B at
turn, 41965 B at end probe (in-flight edit during sweep; one run, no retry);
`ASSETS155-AUDIT.md` PRESENT 52665 B.
Traceback detail verbatim from HEALTH158 log:
`  File "/home/signalss/galaxy-a71-win11arm/scripts/test-assets155.py", line 81, in verify`
`    live = {{n for n in os.listdir(ROOT / "out") if n.endswith(".img")}}`
`TypeError: cannot use 'set' as a set element (unhashable type: 'set')`
Traceback count 1 there; other HEALTH158 logs 0.

Literal `{name}` / `{tok!r}` / `{d}` fail lines in that log are the
in-flight version's unformatted placeholder strings, not settled-file
output: settled `check()` (line 27) verbatim:
`print(f"{'PASS' if ok else 'FAIL'} {name}" + (f" :: {detail}" if detail and not ok else ""))`

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-assets155.py` | 1 (STEP0) | 0 | `logs/phase-shafix78-rerun1.log` | `RESULT PASS 1116/1116` |
| `scripts/test-assets155.py` | 2 (STEP0) | 0 | `logs/phase-shafix78-rerun2.log` | `RESULT PASS 1116/1116` |

Rerun logs `59443 B` each, 1397 lines each; sha256
`f86d9b9914918538ef72c0c83c9c27b3c52c660d6dec757a5ae1dc15c287fe94` (rerun1),
`6c7f59f67ab698b5429754e8c0255477a984916fb1ed226521cfd7c8884ae575` (rerun2).
Only differences: `EXPECTED_IMGS` set iteration order and volatile
`DF_FREE_LIVE` printed line. rc1/TypeError does NOT reproduce on stable
files + current HEAD `ef72667ca6c1926331402b69b3ece30be2c56a0f`.

## Diagnosis: in-flight edit (stable poll)

Stable settled files (`logs/phase-shafix78-prerun.log`,
`logs/phase-shafix78-poll.log` 3 polls ~1 s apart; sha/size/mtime
identical prerun→poll→reruns, HEAD identical):

- `scripts/test-assets155.py` sha256
  `72c917523faf8b47b8747d8bbd94ea337f077c144ebc2584a2d88666d68f9dbf`,
  size `41965 B`, mtime_ns `1797052096861121506`.
- `ASSETS155-AUDIT.md` sha256
  `4bc08daf12a2291ba543d3f3c29b38dc87a6c79d44e95ebd5a63b14ae7645270`,
  size `52665 B`, mtime_ns `1797052083034861277`.
- `HEALTH158-AUDIT.md` sha256
  `ce6bc7fa7340ca2d5647d0674ca7877eec5e55b327d3bd861651833dec744077`,
  size `19438 B`, mtime_ns `1797052213538533121`.
- `logs/phase-health158-test-assets155.py.log` sha256
  `77f3a72a8f2476e4aa1c61aa5a57903ce9ad979f311bb724f617d57a1c196721`,
  size `26537 B`, mtime_ns `1797052095312344626`.

Timeline: `ASSETS155-AUDIT.md` mtime_ns `1797052083034861277`,
`12277483349` ns (~12.3 s) before HEALTH158 turn log — audit
already settled at HEALTH158 turn, so this is not audit-missing;
script was the moving file. Final script mtime_ns
`1797052096861121506`, `1548776880` ns (~1.5 s) after HEALTH158 turn
log `1797052095312344626`, `13826260229` ns after ASSETS155 audit,
`40202642921` ns (~40.2 s) before HEALTH158 endprobe log
`1797052137063764427` — matching HEALTH158's own note script
`42063 B` at turn → `41965 B` at end probe (`-98` B). HEALTH158
therefore executed an intermediate, still-being-edited harness:
double-brace set at line 81 crashed after the placeholder FAIL lines.
Settled harness (single-brace line 81, f-string `check()`) passes
rc0 twice. No stable token-logic bug proven, so no edit.

## Harness

- `scripts/test-shafix78.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX77 pattern)`,
  `scripts/test-assets155.py` token, HEALTH158 token form as found
  (`FAIL {name} in audit :: missing {tok!r}`,
  `FAIL tmp/{d} PRESENT in audit`,
  `TypeError: cannot use 'set' as a set element (unhashable type: 'set')`),
  HEALTH158-turn double-brace line and settled single-brace line 81
  verbatim, HEAD SHAs `ef72667ca6c1926331402b69b3ece30be2c56a0f` and
  `2a64f82874cc876a5285328833c4f2f6d7e3f73a`, rerun `RESULT PASS 1116/1116`,
  stable sha256/size/mtime_ns of subject script+audit,
  HEALTH158-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `1548776880`, `12277483349`, `13826260229`,
  `40202642921`, `-98`, sizes `42063 B`, `41965 B`, `52665 B`,
  log paths `logs/phase-shafix78-rerun1.log`,
  `logs/phase-shafix78-rerun2.log`, `logs/phase-shafix78-prerun.log`,
  `logs/phase-shafix78-poll.log`, `logs/phase-shafix78-seed.log`,
  `logs/phase-shafix78-postcleanup.log`, `logs/phase-shafix78-cleanup.log`,
  `logs/phase-health158-test-assets155.py.log`,
  `tmp/phase-shafix78/`, `SCRATCH_ABSENT_OK`, `SHAFIX78-AUDIT.md`,
  `scripts/test-shafix78.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix78/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix78-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix78-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix78/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix78-cleanup.log`).
Deliverables only: `SHAFIX78-AUDIT.md`, `scripts/test-shafix78.py`,
`logs/phase-shafix78-*.log`.
