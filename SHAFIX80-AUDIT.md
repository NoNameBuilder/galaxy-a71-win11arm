# SHAFIX80-AUDIT — scripts/test-release142.py HEALTH163 FAIL already resolved, no edit

Lane SHAFIX80 (report only first, no edits unless proven stable bug).
Python harness only (`nice -n 10 timeout 60`, ≤60s each, sequential).
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix80/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-release142.py`,
`RELEASE142-AUDIT.md`, `HEALTH163-AUDIT.md` untouched — no stable bug).
Logs: `logs/phase-shafix80-*.log`.
Deliverables: `SHAFIX80-AUDIT.md`, `scripts/test-shafix80.py`,
`logs/phase-shafix80-*.log`.

HEAD: HEALTH163 turns `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`;
HEAD current this lane `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`
(prerun→poll→reruns identical).

## Verdict

`scripts/test-release142.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern).
HEALTH163 ran the subject while its own lane was still editing it:
script `14878 B` at prerun/turn → `14876 B` at endprobe (HEALTH163 verbatim);
final settled script now `14876 B`. The HEALTH163-turn version demanded
tokens the then-current `RELEASE142-AUDIT.md` did not carry
(FAIL list verbatim below); settled harness no longer demands them
(each FAIL token count 0 in settled script, prerun log).
Stable reruns rc0 twice now at HEAD
`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`.
Bug NOT stable/proven in settled harness, no edit. Settled audits never edited.

Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.

## HEALTH163 claims (verbatim)

`scripts/test-release142.py` rc1 (`logs/phase-health163-test-release142.py.log`):

`FAIL  token 'tmp/phase-release141/' present`
`FAIL  token 'test-release141' present`
`FAIL  token 'RELEASE140' present`
`FAIL  token 'STOCKSESS28' present`
`FAIL  token 'PHONEREADY28' present`

HEALTH163 table verbatim (`HEALTH163-AUDIT.md` line 70):
`| scripts/test-release142.py | 1 | FAIL  token 'tmp/phase-release141/' present; FAIL  token 'test-release141' present; FAIL  token 'RELEASE140' present; FAIL  token 'STOCKSESS28' present; FAIL  token 'PHONEREADY28' present | logs/phase-health163-test-release142.py.log |`
HEALTH163 classification verbatim: `FAIL-STATE: 1` — `scripts/test-release142.py` rc1
this sweep, one run, no retry.
HEALTH163 subject line verbatim: script PRESENT 14878 B at prerun/turn, 14876 B at endprobe (changed in-flight after turn); `RELEASE142-AUDIT.md` PRESENT 27078 B at prerun/endprobe; `RESULT FAIL: 5 checks failed`; fails verbatim: `FAIL  token 'tmp/phase-release141/' present`, `FAIL  token 'test-release141' present`, `FAIL  token 'RELEASE140' present`, `FAIL  token 'STOCKSESS28' present`, `FAIL  token 'PHONEREADY28' present`.
HEALTH163 in-flight note verbatim: RELEASE142 script changed in-flight after its turn (14878 B at prerun/turn → 14876 B at endprobe); executed once at turn size, FAIL-STATE rc1, no retry.

## Repro now (verbatim, twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-release142.py` | 1 | 0 | `logs/phase-shafix80-rerun1.log` | `RESULT PASS` |
| `scripts/test-release142.py` | 2 | 0 | `logs/phase-shafix80-rerun2.log` | `RESULT PASS` |

Rerun timing: rerun1 `elapsed_ns=236531844` (start_ns `1797053102182948555`),
rerun2 `elapsed_ns=226333432` (start_ns `1797053102441138788`); both rc0 ≤60 s.
Rerun logs `8868 B` (rerun1), `8868 B` (rerun2); sha256
`be4f3cc9fc8e4259862e05168b879386baeddb189878012ad0d6890dcc820e8d` (rerun1),
`cde208ab2e00f4f3c1d6579ff90c632ab0ac21548734e82e22ceb53476aa1a51` (rerun2).
Only difference: trailing `rc=/elapsed_ns=/start_ns=/end_ns=` timing line.
rc1/FAIL does NOT reproduce on stable files + current HEAD `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`.

## Diagnosis: in-flight edit (stable poll)

Stable settled files (`logs/phase-shafix80-prerun.log`,
`logs/phase-shafix80-poll.log` 3 polls ~1 s apart; sha/size/mtime
identical prerun→poll→reruns, HEAD identical):

- `scripts/test-release142.py` sha256
  `3476fe4fb591374a37d6c7d03419987e9b4dfb93a461cbc6ac9ea3f934f951da`,
  size `14876 B`, mtime_ns `1797052979703163644`.
- `RELEASE142-AUDIT.md` sha256
  `6ffce0bdbc85f272d69a1e0db16cfa86850026752316418ee9c97dd5d7e368db`,
  size `27078 B`, mtime_ns `1797052965938028792`.
- `HEALTH163-AUDIT.md` sha256
  `c2acb1659c728a5e93d2a724b77d8208f0de3d3cac41e9051d3eef75b4a21225`,
  size `21359 B`, mtime_ns `1797053003471396646`.
- `logs/phase-health163-test-release142.py.log` sha256
  `c8f5d67c189f178a205b3766e5f232339535621a70fd7cacc71e646cb6060369`,
  size `8960 B`, mtime_ns `1797052976543132681`.

Timeline: audit mtime_ns `1797052965938028792`, HEALTH163-turn log
`1797052976543132681` (`10605103889` ns after audit), settled script
`1797052979703163644` (`3160030963` ns after HEALTH163-turn log,
`13765134852` ns after audit), HEALTH163 audit
`1797053003471396646` (`23768233002` ns after settled script).
HEALTH163 itself notes script `14878 B` prerun/turn → `14876 B` endprobe.
HEALTH163 therefore executed an intermediate, still-being-edited harness whose
token set included the 5 FAIL tokens above; settled harness dropped them
(each count 0 in settled script) and passes rc0 twice. No stable token-logic
bug proven, so no edit.

## Harness

- `scripts/test-shafix80.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-79 pattern)`,
  decision token
  `Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.`,
  `scripts/test-release142.py` token, HEALTH163 token form as found
  (all 5 `FAIL  token '...' present` lines verbatim above),
  HEALTH163 table row verbatim above,
  `RESULT FAIL: 5 checks failed`, `RESULT PASS`,
  HEAD SHA `74dc6b17baab25dfb168ef098eaaa00c2b8c5807`,
  timing tokens `236531844`, `226333432`, `1797053102182948555`, `1797053102441138788`,
  stable sha256/size/mtime_ns of subject script+audit,
  HEALTH163-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `10605103889`, `3160030963`, `13765134852`, `23768233002`,
  sizes `14878 B`, `14876 B`, `27078 B`, `21359 B`, `8960 B`, `8868 B`,
  sha256 `3476fe4fb591374a37d6c7d03419987e9b4dfb93a461cbc6ac9ea3f934f951da`,
  `6ffce0bdbc85f272d69a1e0db16cfa86850026752316418ee9c97dd5d7e368db`,
  `c2acb1659c728a5e93d2a724b77d8208f0de3d3cac41e9051d3eef75b4a21225`,
  `c8f5d67c189f178a205b3766e5f232339535621a70fd7cacc71e646cb6060369`,
  `be4f3cc9fc8e4259862e05168b879386baeddb189878012ad0d6890dcc820e8d`,
  `cde208ab2e00f4f3c1d6579ff90c632ab0ac21548734e82e22ceb53476aa1a51`,
  log paths `logs/phase-shafix80-rerun1.log`,
  `logs/phase-shafix80-rerun2.log`, `logs/phase-shafix80-prerun.log`,
  `logs/phase-shafix80-poll.log`, `logs/phase-shafix80-seed.log`,
  `logs/phase-shafix80-postcleanup.log`, `logs/phase-shafix80-cleanup.log`,
  `logs/phase-health163-test-release142.py.log`,
  `tmp/phase-shafix80/`, `SCRATCH_ABSENT_OK`, `SHAFIX80-AUDIT.md`,
  `scripts/test-shafix80.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix80/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix80-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix80-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix80/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix80-cleanup.log`).
Deliverables only: `SHAFIX80-AUDIT.md`, `scripts/test-shafix80.py`,
`logs/phase-shafix80-*.log`.
