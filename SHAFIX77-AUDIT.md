# SHAFIX77-AUDIT — scripts/test-release129.py HEALTH153 FAIL-STATE already resolved, no edit

Lane SHAFIX77 (report only first, no edits unless proven harness bug).
Python harness only (`nice -n 10`, ≤60s each). No emulation/QEMU ever,
no builds/compiles, git read-only. Scratch only `tmp/phase-shafix77/`
(removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-release129.py`,
`RELEASE129-AUDIT.md`, `HEALTH153-AUDIT.md` untouched — no proven bug).
Logs: `logs/phase-shafix77-*.log`.
Deliverables: `SHAFIX77-AUDIT.md`, `scripts/test-shafix77.py`,
`logs/phase-shafix77-*.log`.

HEAD: HEALTH153 start/prerun/turns/endprobe/end
`21075aadaf61351bb5a35ae4a086986483411e1b`; HEAD current this lane
`21075aadaf61351bb5a35ae4a086986483411e1b`
(headstart→poll→STEP0 reruns identical).

## Verdict

`scripts/test-release129.py`: TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern).
HEALTH153 ran the subject after its script landed but before its audit
landed (timeline below): script `17387 B` at turn, audit ABSENT at
turn/end probe, final audit `30781 B` landed `54313612651` ns after the
HEALTH153 turn log and `3375245211` ns after the HEALTH153 end log.
Subject lane's settled audit now present. Stable reruns rc0 twice now
(STEP0) on settled files at HEAD `21075aadaf61351bb5a35ae4a086986483411e1b`.
Bug NOT proven, no edit. Settled audits never edited.

## HEALTH153 claims (verbatim)

`scripts/test-release129.py` rc2 (`logs/phase-health153-test-release129.py.log`):

`RESULT BLOCKED (audit missing)`
`rc=2`

HEALTH153 table verbatim (`HEALTH153-AUDIT.md` line 68):
`| scripts/test-release129.py | 2 | RESULT BLOCKED (audit missing) | logs/phase-health153-test-release129.py.log |`
HEALTH153 classification verbatim: `FAIL-STATE: 1` — `scripts/test-release129.py` rc2
this sweep, one run, no retry; counts `PASS: 9`, `FAIL-STATE: 1`, `ABSENT: 2`.
HEALTH153 subject line verbatim: script `PRESENT 17387 B at turn/end probe (landed mid-sweep)`;
`RELEASE129-AUDIT.md` ABSENT at turn/end probe.
Traceback count 0 there (`Traceback count: 0.`); grep `^Traceback` in HEALTH153 subject log: 0.

Subject harness missing-audit path (line 171, verbatim):
`if not AUDIT.exists(): print("RESULT BLOCKED (audit missing)"); return 2`
That is the intended BLOCKED rc2 branch, not a token-logic bug: at HEALTH153
turn the audit file genuinely did not exist yet.

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-release129.py` | 1 (STEP0) | 0 | `logs/phase-shafix77-rerun1.log` | `RESULT PASS` |
| `scripts/test-release129.py` | 2 (STEP0) | 0 | `logs/phase-shafix77-rerun2.log` | `RESULT PASS` |

Rerun logs identical sha256 `e4c2a4fd360a664b4336f121b8f6fc06da015afd5ecd10f15033e33210280af8`,
10261 B each. rc2 does NOT reproduce on stable files + current HEAD
`21075aadaf61351bb5a35ae4a086986483411e1b`.

## Diagnosis: audit-tail (stable poll)

Stable settled files (`logs/phase-shafix77-prerun.log`,
`logs/phase-shafix77-stable1.log`, `logs/phase-shafix77-poll.log`
3 polls ~1 s apart; sha/size/mtime identical prerun→poll→reruns,
HEAD identical):

- `scripts/test-release129.py` sha256
  `bcbf1c228261ab6d801f465857834df0e242101f551b86dc953dd08dc453b51f`,
  size `17387 B`, mtime_ns `1797051480859718673`.
- `RELEASE129-AUDIT.md` sha256
  `d087f06fbda65b7826b975051c7e8c0f98042597d5de680a6d372ff18dc36b51`,
  size `30781 B`, mtime_ns `1797051544828849627`.
- `HEALTH153-AUDIT.md` sha256
  `64bedc93c0b2941938b20c3193e918ec9e0e15075693c987cda4122ccbcf7574`,
  size `18056 B`, mtime_ns `1797051533196677941`.
- `logs/phase-health153-test-release129.py.log` sha256
  `7da57bc5d151d9417a4ba3ea8b17ad99edc98e51be248c304e3016bee5073945`,
  size `82 B`, mtime_ns `1797051490515236976`.

Timeline: script mtime_ns `1797051480859718673`, `9655518303` ns before
HEALTH153 turn log `1797051490515236976` (script already landed, size
`17387 B` unchanged since turn per HEALTH153);
final audit mtime_ns `1797051544828849627`,
`54313612651` ns (~54.3 s) after HEALTH153 turn log `1797051490515236976`,
`11632171686` ns after `HEALTH153-AUDIT.md` `1797051533196677941`,
`32569383546` ns after HEALTH153 endprobe log `1797051512259466081`,
`3375245211` ns (~3.4 s) after HEALTH153 end log `1797051541453604416`.
HEALTH153 therefore executed the subject mid-lane before RELEASE129
audit landed — post-turn race / audit-tail (subject lane still in-flight
at HEALTH153 turn, settled by endprobe+). No token-logic bug in the
settled harness is proven, so no edit.

## Harness

- `scripts/test-shafix77.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / audit-tail, no edit (SHAFIX53-76 pattern)`,
  HEALTH153 rc2 fails verbatim (`RESULT BLOCKED (audit missing)`, `rc=2`),
  HEAD SHA `21075aadaf61351bb5a35ae4a086986483411e1b`, STEP0 `RESULT PASS`
  line verbatim, stable sha256/size/mtime_ns of subject script+audit,
  HEALTH153-AUDIT.md and its subject log (shas/sizes/mtimes above),
  timeline deltas `54313612651`, `11632171686`, `32569383546`,
  `3375245211`, `9655518303`, log paths `logs/phase-shafix77-rerun1.log`,
  `logs/phase-shafix77-rerun2.log`, `logs/phase-shafix77-poll.log`,
  `logs/phase-shafix77-seed.log`, `logs/phase-shafix77-postcleanup.log`,
  `logs/phase-shafix77-cleanup.log`,
  `logs/phase-health153-test-release129.py.log`,
  `tmp/phase-shafix77/`, `SCRATCH_ABSENT_OK`, `SHAFIX77-AUDIT.md`,
  `scripts/test-shafix77.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix77/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix77-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix77-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix77/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix77-cleanup.log`).
Deliverables only: `SHAFIX77-AUDIT.md`, `scripts/test-shafix77.py`,
`logs/phase-shafix77-*.log`.
