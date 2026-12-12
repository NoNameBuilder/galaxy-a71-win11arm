# SHAFIX76-AUDIT — scripts/test-hangsynth111.py HEALTH149 FAIL-STATE already resolved, no edit

Lane SHAFIX76 (report only first, no edits unless proven harness bug).
Python harness only (`nice -n 10`, ≤60s each). No emulation/QEMU ever,
no builds/compiles, git read-only. Scratch only `tmp/phase-shafix76/`
(removed, verified absent below).
Edited: NOTHING in subject harness/audit (`scripts/test-hangsynth111.py`,
`acpi/HANGSYNTH111-AUDIT.md`, `HEALTH149-AUDIT.md` untouched — no proven bug).
Logs: `logs/phase-shafix76-*.log`.
Deliverables: `SHAFIX76-AUDIT.md`, `scripts/test-shafix76.py`,
`logs/phase-shafix76-*.log`.

HEAD: HEALTH149 start/turns `437b933caa2ab39f2e68739c390f9240540a5a6b`, end
`009c477a449a1fbaadc9e71482cc885f16ab98ff` (PUSH213 move after turns);
HEAD current this lane `009c477a449a1fbaadc9e71482cc885f16ab98ff`
(headstart→poll→STEP0 reruns identical); HEAD end this lane
`9f1a63bbc616fb0cc4f5dc882052480826226c56` (inter-lane PUSH213 move
`009c477a449a1fbaadc9e71482cc885f16ab98ff` → `9f1a63bbc616fb0cc4f5dc882052480826226c56`
landed after stable reruns, at postcleanup tail; subject files unchanged,
sha256 identical, none in that commit diff).

## Verdict

`scripts/test-hangsynth111.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern).
HEALTH149 ran the subject before its final script+audit pair landed (timeline
below): script `11289 B` at turn demanding 9 tokens absent from the interim
audit, final audit `62400 B` landed `31220857583` ns after the HEALTH149
turn log, final script `11564 B` landed `39891476375` ns after that log.
Subject lane reported PASS rc0 post-cleanup at delivery (HANGSYNTH111
PASS-L5 folded STOCKSESS25). Stable reruns rc0 twice now (STEP0) on settled
files at HEAD `009c477a449a1fbaadc9e71482cc885f16ab98ff`. Bug NOT proven,
no edit. Settled audits never edited.

## HEALTH149 claims (verbatim)

`scripts/test-hangsynth111.py` rc1 (`logs/phase-health149-test-hangsynth111.py.log`):

`FAIL`
` - MISSING token: PITGATE20-AUDIT.md`
` - MISSING token: test-pitgate20.py`
` - MISSING token: 8543 B`
` - MISSING token: 7511 B`
` - MISSING token: STOCKSESS23-AUDIT.md`
` - MISSING token: test-stocksess23.py`
` - MISSING token: 14605 B`
` - MISSING token: 12870 B`
` - MISSING token: RELEASE119-AUDIT.md`
`rc=1`

HEALTH149 table verbatim (`HEALTH149-AUDIT.md` line 63):
`| scripts/test-hangsynth111.py | 1 | FAIL: MISSING token: PITGATE20-AUDIT.md; MISSING token: test-pitgate20.py; MISSING token: 8543 B; MISSING token: 7511 B; MISSING token: STOCKSESS23-AUDIT.md; MISSING token: test-stocksess23.py; MISSING token: 14605 B; MISSING token: 12870 B; MISSING token: RELEASE119-AUDIT.md | logs/phase-health149-test-hangsynth111.py.log |`
HEALTH149 classification verbatim: `FAIL-STATE: 1` — `scripts/test-hangsynth111.py` rc1
this sweep, one run, no retry; counts `PASS: 9`, `FAIL-STATE: 1`, `ABSENT: 2`.
HEALTH149 subject line verbatim: script `PRESENT 11289 B at turn (11564 B at end probe, no rerun)`;
`acpi/HANGSYNTH111-AUDIT.md` `PRESENT 62400 B at end probe`.
Traceback count 0 there (`Traceback count: 0.`); grep `^Traceback` in HEALTH149 subject log: 0.

## Repro now (verbatim, STEP0 twice)

| harness | run | rc | log | result |
|---|---|---|---|---|
| `scripts/test-hangsynth111.py` | 1 (STEP0) | 0 | `logs/phase-shafix76-rerun1.log` | `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed` |
| `scripts/test-hangsynth111.py` | 2 (STEP0) | 0 | `logs/phase-shafix76-rerun2.log` | `PASS hangsynth111: chain PASS-L5, D111-01 STOCKSESS25-folded closure words flash STOP unchanged, residuals/tree/obsolete confirmed` |

Rerun logs identical sha256 `c1a43fb1099aa34ad27a0c2e90fb5f4e766d4e05867d77d3d0b39982d6c17a29`,
1254 B each. rc1 does NOT reproduce on stable files + current HEAD
`009c477a449a1fbaadc9e71482cc885f16ab98ff`.

## Diagnosis: pre-final tails (stable poll)

Stable settled files (`logs/phase-shafix76-prerun.log`,
`logs/phase-shafix76-stable1.log`, `logs/phase-shafix76-stable2.log`,
`logs/phase-shafix76-poll.log` 3 polls ~1 s apart; sha/size/mtime identical
prerun→poll→reruns, HEAD identical):

- `scripts/test-hangsynth111.py` sha256
  `19dd5d2473af22907a48978e38fa0c90616490483fde177ee60d21b4e8774134`,
  size `11564 B`, mtime_ns `1797050992381233651`.
- `acpi/HANGSYNTH111-AUDIT.md` sha256
  `ce4ac6c7a63a289a94d144e138c2d28a2ac4348ba6c6bf9bc536a7375efdb2a5`,
  size `62400 B`, mtime_ns `1797050983710614859`.
- `HEALTH149-AUDIT.md` sha256
  `0358aa4ffb2a219a81edd45ae19aeee3c6c8ad094bcd7665b927d5bf9c5761bd`,
  size `18539 B`, mtime_ns `1797051065769385329`.
- `logs/phase-health149-test-hangsynth111.py.log` sha256
  `b0bc60ead29650d1d734b9c4bcbf8e58723110bba9483e5a50de2205fdd76b7a`,
  size `1474 B`, mtime_ns `1797050952489757276`.

Timeline: final audit mtime_ns `1797050983710614859`,
`31220857583` ns (~31.2 s) after HEALTH149 turn log `1797050952489757276`;
final script mtime_ns `1797050992381233651`, `39891476375` ns (~39.9 s)
after HEALTH149 turn log, size `11564 B` (275 B larger than `11289 B` at
turn per HEALTH149). The 9 missing tokens are now present in the settled
audit, e.g. line 49 carries `PITGATE20-AUDIT.md` (`8543 B`,
`scripts/test-pitgate20.py` `7511 B`), `STOCKSESS23-AUDIT.md` (`14605 B`,
`scripts/test-stocksess23.py` `12870 B`), and `RELEASE119-AUDIT.md`.
HEALTH149 therefore executed a pre-final in-flight pair; no token-logic
bug in the settled harness is proven, so no edit.

## Harness

- `scripts/test-shafix76.py` (stdlib): asserts verdict token
  `TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-75 pattern)`,
  HEALTH149 rc1 fails verbatim (all 9 `MISSING token:` lines above), HEAD SHAs
  `437b933caa2ab39f2e68739c390f9240540a5a6b` and
  `009c477a449a1fbaadc9e71482cc885f16ab98ff`, STEP0 PASS line verbatim,
  stable sha256/size/mtime_ns of subject script+audit, HEALTH149-AUDIT.md and
  its subject log (shas/sizes/mtimes above), timeline deltas
  `31220857583` and `39891476375`, log paths `logs/phase-shafix76-rerun1.log`,
  `logs/phase-shafix76-rerun2.log`, `logs/phase-shafix76-poll.log`,
  `logs/phase-shafix76-seed.log`, `logs/phase-shafix76-postcleanup.log`,
  `logs/phase-health149-test-hangsynth111.py.log`,
  `tmp/phase-shafix76/`, `SCRATCH_ABSENT_OK`, `SHAFIX76-AUDIT.md`,
  `scripts/test-shafix76.py`, and seed line
  `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-shafix76/` with token flipped
  (`TRANSIENT-RACE` → `TRANSIENT-RACX`) must FAIL rc1
  (`logs/phase-shafix76-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-shafix76-postcleanup.log`).

## Cleanup

Scratch `tmp/phase-shafix76/` removed at lane end, verified absent
(`SCRATCH_ABSENT_OK`, `logs/phase-shafix76-cleanup.log`).
Deliverables only: `SHAFIX76-AUDIT.md`, `scripts/test-shafix76.py`,
`logs/phase-shafix76-*.log`.
