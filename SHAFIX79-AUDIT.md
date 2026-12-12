# SHAFIX79-AUDIT — scripts/test-hangsynth120.py HEALTH160 FAIL already resolved, no edit

Lane SHAFIX79 (report only first, no edits unless proven stable bug).
Python harness only (`nice -n 10 timeout 60`, ≤60s each, sequential).
No emulation/QEMU ever, no builds/compiles, git read-only.
Scratch only `tmp/phase-shafix79/` (removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-hangsynth120.py`,
`acpi/HANGSYNTH120-AUDIT.md`, `HEALTH160-AUDIT.md` untouched — no stable bug).
Logs: `logs/phase-shafix79-*.log`.
Deliverables: `SHAFIX79-AUDIT.md`, `scripts/test-shafix79.py`,
`logs/phase-shafix79-*.log`.

HEAD: HEALTH160 turns `e4a84422b318396791844ca5145c050a64f6d06d`;
HEAD current this lane `48d610439d81755b8c3f5e5fc09e04e59b72aecb`
(prerun→poll→reruns identical).

## Verdict

`scripts/test-hangsynth120.py`: TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern).
HEALTH160 ran the subject while its own lane was still editing it:
script `14296 B` at prerun → `14801 B` at turn/endprobe (HEALTH160 verbatim);
final settled script now `14654 B`. The HEALTH160-turn version demanded
tokens the then-current `acpi/HANGSYNTH120-AUDIT.md` did not carry
(MISSING list verbatim below); settled harness no longer demands them
(`6457 B` count 0 in settled script and settled audit).
Stable reruns rc0 twice now at HEAD
`48d610439d81755b8c3f5e5fc09e04e59b72aecb`.
Bug NOT stable/proven in settled harness, no edit. Settled audits never edited.

Decision: rc0×2 now → TRANSIENT-RACE/audit-tail, NO edits to subject harness/audit.

## HEALTH160 claims (verbatim)

`scripts/test-hangsynth120.py` rc1 (`logs/phase-health160-test-hangsynth120.py.log`):

`MISSING token: 6457 B`
`MISSING token: 7574 B`
`MISSING token: STOCKSESS26-AUDIT.md`
`MISSING token: test-stocksess26.py`
`MISSING token: 12145 B`
`MISSING token: 9574 B`
`MISSING token: 4025 B`
`MISSING token: PITGATE22-AUDIT.md`
`MISSING token: test-pitgate22.py`
`MISSING token: RELEASE132-AUDIT.md`
`MISSING token: RELEASE131-AUDIT.md`
`MISSING token: RELEASE129-AUDIT.md`

HEALTH160 table verbatim (`HEALTH160-AUDIT.md` line 64):
`| scripts/test-hangsynth120.py | 1 | MISSING token: 6457 B; MISSING token: 7574 B; MISSING token: STOCKSESS26-AUDIT.md; MISSING token: test-stocksess26.py; MISSING token: 12145 B; MISSING token: 9574 B; MISSING token: 4025 B; MISSING token: PITGATE22-AUDIT.md; MISSING token: test-pitgate22.py; MISSING token: RELEASE132-AUDIT.md; MISSING token: RELEASE131-AUDIT.md; MISSING token: RELEASE129-AUDIT.md | logs/phase-health160-test-hangsynth120.py.log |`
HEALTH160 classification verbatim: `FAIL-STATE: 1` — `scripts/test-hangsynth120.py` rc1
this sweep, one run, no retry.
HEALTH160 subject line verbatim: script PRESENT 14801 B at turn (14296 B at prerun,
in-flight edit; 14801 B at endprobe); `HANGSYNTH120-AUDIT.md` ABSENT at prerun/end probe;
`FAIL`; fails verbatim: `MISSING token: 6457 B`, `MISSING token: 7574 B`, `MISSING token: STOCKSESS26-AUDIT.md`, `MISSING token: test-stocksess26.py`, `MISSING token: 12145 B`, `MISSING token: 9574 B`, `MISSING token: 4025 B`, `MISSING token: PITGATE22-AUDIT.md`, `MISSING token: test-pitgate22.py`, `MISSING token: RELEASE132-AUDIT.md`, `MISSING token: RELEASE131-AUDIT.md`, `MISSING token: RELEASE129-AUDIT.md`.
HEALTH160-turn log also verbatim: `PRESENT scripts/test-hangsynth120.py 14801`,
`harness test-hangsynth118.py: PRESENT 13106 B`, `snapshot-or-absent: DEVSESS28-AUDIT.md ABSENT`,
`present: RELEASE130-AUDIT.md 30623 B` — in-flight version differs from settled
(settled: `harness test-hangsynth119.py: PRESENT 14159 B`, DEVSESS28 PRESENT 18853 B,
no RELEASE130 live line).

## Repro now (verbatim, twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-hangsynth120.py` | 1 | 0 | `logs/phase-shafix79-rerun1.log` | `PASS hangsynth120: chain PASS-L5, STOCKSESS27-carried (STOCKSESS28 absent, DELTA-ROWS 0) closure words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth120.py` | 2 | 0 | `logs/phase-shafix79-rerun2.log` | `PASS hangsynth120: chain PASS-L5, STOCKSESS27-carried (STOCKSESS28 absent, DELTA-ROWS 0) closure words flash STOP unchanged, residuals/tree/obsolete confirmed` |

Rerun timing: rerun1 `elapsed_ns=113424888` (start_ns `1797052625982934485`),
rerun2 `elapsed_ns=99079498` (start_ns `1797052628187580303`); both rc0 ≤60 s.
Rerun logs `1945 B` (rerun1), `1944 B` (rerun2); sha256
`08ea75b9a453c44d24c9c19c852e1378fc1efebf5267da261f55fa657cd13d9a` (rerun1),
`ee512e1119a4f2794c90c3fb4af27fff6664d98b7bd9f2828609ff913f610840` (rerun2).
Only difference: trailing `rc=/elapsed_ns=/start_ns=/end_ns=` timing line.
rc1/MISSING does NOT reproduce on stable files + current HEAD `48d610439d81755b8c3f5e5fc09e04e59b72aecb`.

## Diagnosis: in-flight edit (stable poll)

Stable settled files (`logs/phase-shafix79-prerun.log`,
`logs/phase-shafix79-poll.log` 3 polls ~1 s apart; sha/size/mtime
identical prerun→poll→reruns, HEAD identical):

- `scripts/test-hangsynth120.py` sha256
  `4f516a1f28e5f8f1f80abcc506a0aaa1ea541f283322b4b2ad6d0ceadbb17a49`,
  size `14654 B`, mtime_ns `1797052544630790607`.
- `acpi/HANGSYNTH120-AUDIT.md` sha256
  `64756f2318c71342e95dc0920717b17685dc1e3161dd0da310c355f558a87212`,
  size `74780 B`, mtime_ns `1797052431706724664`.
- `HEALTH160-AUDIT.md` sha256
  `43a7f16f106b439b4a546affbb1e74c930ecceec162b9f5f24198f5c02773ab8`,
  size `20369 B`, mtime_ns `1797052557199984556`.
- `logs/phase-health160-test-hangsynth120.py.log` sha256
  `59ae0aa6fb326739e76abf5c9ef48e83d58925d8a25a3a6466f6b187b1db2d87`,
  size `2180 B`, mtime_ns `1797052493317343259`.

Timeline: audit mtime_ns `1797052431706724664`, HEALTH160-turn log
`1797052493317343259` (`61610618595` ns after audit), settled script
`1797052544630790607` (`51313447348` ns after HEALTH160-turn log,
`112924065943` ns after audit), HEALTH160 audit
`1797052557199984556` (`12569193949` ns after settled script).
HEALTH160 itself notes script `14296 B` prerun → `14801 B` turn, audit
ABSENT at prerun/endprobe (root-form probe; settled audit lives at
`acpi/HANGSYNTH120-AUDIT.md`). HEALTH160 therefore executed an
intermediate, still-being-edited harness whose token set included the
12 MISSING tokens above; settled harness dropped them and passes rc0
twice. No stable token-logic bug proven, so no edit.

## Harness

- `scripts/test-shafix79.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / in-flight-edit, no edit (SHAFIX53-78 pattern)`,
  `scripts/test-hangsynth120.py` token, HEALTH160 token form as found
  (all 12 `MISSING token: ...` lines verbatim above),
  HEAD SHAs `48d610439d81755b8c3f5e5fc09e04e59b72aecb` and
  `e4a84422b318396791844ca5145c050a64f6d06d`,
  rerun `PASS hangsynth120: chain PASS-L5, STOCKSESS27-carried (STOCKSESS28 absent, DELTA-ROWS 0) closure words flash STOP unchanged, residuals/tree/obsolete confirmed`,
  timing tokens `113424888`, `99079498`,
  stable sha256/size/mtime_ns of subject script+audit,
  HEALTH160-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `61610618595`, `51313447348`, `112924065943`, `12569193949`,
  sizes `14801 B`, `14296 B`, `14654 B`, `74780 B`,
  log paths `logs/phase-shafix79-rerun1.log`,
  `logs/phase-shafix79-rerun2.log`, `logs/phase-shafix79-prerun.log`,
  `logs/phase-shafix79-poll.log`, `logs/phase-shafix79-seed.log`,
  `logs/phase-shafix79-postcleanup.log`, `logs/phase-shafix79-cleanup.log`,
  `logs/phase-health160-test-hangsynth120.py.log`,
  `tmp/phase-shafix79/`, `SCRATCH_ABSENT_OK`, `SHAFIX79-AUDIT.md`,
  `scripts/test-shafix79.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix79/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix79-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix79-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix79/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix79-cleanup.log`).
Deliverables only: `SHAFIX79-AUDIT.md`, `scripts/test-shafix79.py`,
`logs/phase-shafix79-*.log`.
