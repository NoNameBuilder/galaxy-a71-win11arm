# HEALTH147-AUDIT — harness health snapshot #147 (health146, health145, push211, push212, shafix75, stockready26, hangsynth111, release122, assets144, tmpimage148, status121, safety1; 12 listed, 6 executed PASS listed, 0 executed FAIL-STATE listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH147 (report only, no QEMU/emulation, no builds/compiles; Python
harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch
only `tmp/phase-health147/`, removed at end).
Evidence: `logs/phase-health147-*.log`, never staged by this lane.
Counts below are from the single correct sweep,
one run each, no retry.

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at end probe (5225 B, 10706 B, 4930 B, sizes unchanged);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push211 PASS with
remote-eq-HEAD equal at turn (HEAD stable, no lag line as failure);
push212 ABSENT-SKIP at turn. TRANSIENT-RACE count 0 this sweep.
Push211 turn line verbatim: `PASS remote-eq-HEAD remote=9b82943028066302ccad63b343d586807c9932da HEAD=9b82943028066302ccad63b343d586807c9932da COMMIT=9b82943028066302ccad63b343d586807c9932da`.
Push211 overall verbatim: `OVERALL PASS (0 fail)`.

NOTE HEALTH147 in-flight state: brief states in-flight
STATUS121/RELEASE122/HANGSYNTH111/ASSETS144/TMPIMAGE148/STOCKREADY26/PUSH212
at HEAD `9b82943028066302ccad63b343d586807c9932da` (per PUSH211).
HEAD first probe, prerun, all turns, endprobe and end this lane:
`9b82943028066302ccad63b343d586807c9932da`; no inter-lane HEAD move observed
during this sweep, no commit by this lane.
`STATUS121-AUDIT.md` PRESENT 48714 B while `scripts/test-status121.py`
ABSENT at prerun/turn/end; `STOCKREADY26-AUDIT.md` PRESENT 8814 B.

## HEAD (start/end)

- HEAD first probe (start): `9b82943028066302ccad63b343d586807c9932da`
  (`logs/phase-health147-headstart.log`, `logs/phase-health147-prerun.log`).
- HEAD prerun: `9b82943028066302ccad63b343d586807c9932da`.
- HEAD turns: all 12 listed + substitute at
  `9b82943028066302ccad63b343d586807c9932da` (HEAD-at-turn in each log).
- HEAD endprobe/end: `9b82943028066302ccad63b343d586807c9932da`
  (`logs/phase-health147-endprobe.log`, `logs/phase-health147-end.log`);
  no inter-lane move prerun→end this lane.
- Prior HEAD: HEALTH146 endprobe/end
  `253b0e49796818e2684e4449d04b18ab2a030281`; move
  `253b0e49796818e2684e4449d04b18ab2a030281` → `9b82943028066302ccad63b343d586807c9932da`
  landed before HEALTH147 first probe (inter-lane PUSH210 move, per SHAFIX75).
- ABSENT-SKIP: 6 at turn — `scripts/test-push212.py`,
  `scripts/test-hangsynth111.py`, `scripts/test-release122.py`,
  `scripts/test-assets144.py`, `scripts/test-tmpimage148.py`,
  `scripts/test-status121.py` (all still ABSENT at end probe).
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health147-test-shafix71-substitute.log`).

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 7 executed runs; rc+fails verbatim)

| harness | rc | fail asserts (verbatim) | log |
|---|---|---|---|
| scripts/test-health146.py | 0 | (none) | logs/phase-health147-test-health146.py.log |
| scripts/test-health145.py | 0 | (none) | logs/phase-health147-test-health145.py.log |
| scripts/test-push211.py | 0 | (none) | logs/phase-health147-test-push211.py.log |
| scripts/test-push212.py | ABSENT-SKIP | (none) | logs/phase-health147-test-push212.py.log |
| scripts/test-shafix75.py | 0 | (none) | logs/phase-health147-test-shafix75.py.log |
| scripts/test-stockready26.py | 0 | (none) | logs/phase-health147-test-stockready26.py.log |
| scripts/test-hangsynth111.py | ABSENT-SKIP | (none) | logs/phase-health147-test-hangsynth111.py.log |
| scripts/test-release122.py | ABSENT-SKIP | (none) | logs/phase-health147-test-release122.py.log |
| scripts/test-assets144.py | ABSENT-SKIP | (none) | logs/phase-health147-test-assets144.py.log |
| scripts/test-tmpimage148.py | ABSENT-SKIP | (none) | logs/phase-health147-test-tmpimage148.py.log |
| scripts/test-status121.py | ABSENT-SKIP | (none) | logs/phase-health147-test-status121.py.log |
| scripts/test-safety1.py | 0 | (none) | logs/phase-health147-test-safety1.py.log |
| scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health147-test-shafix71-substitute.log |

Per-log overall lines: health146 `PASS`;
health145 `PASS`;
push211 `PASS remote-eq-HEAD remote=9b82943028066302ccad63b343d586807c9932da HEAD=9b82943028066302ccad63b343d586807c9932da COMMIT=9b82943028066302ccad63b343d586807c9932da OVERALL PASS (0 fail)`;
push212 `ABSENT-SKIP scripts/test-push212.py absent at turn`;
shafix75 `PASS`;
stockready26 `PASS`;
hangsynth111 `ABSENT-SKIP scripts/test-hangsynth111.py absent at turn`;
release122 `ABSENT-SKIP scripts/test-release122.py absent at turn`;
assets144 `ABSENT-SKIP scripts/test-assets144.py absent at turn`;
tmpimage148 `ABSENT-SKIP scripts/test-tmpimage148.py absent at turn`;
status121 `ABSENT-SKIP scripts/test-status121.py absent at turn`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS`.
No Traceback exception (`^Traceback` count 0 in every executed/absent log),
no SyntaxError in any executed log here.
Traceback count: 0.
Push remote-eq-HEAD lag line this sweep: none as failure (push211 PASS
remote-eq-HEAD equal; push212 ABSENT-SKIP); class definition verbatim above.

FAIL classification:

- FAIL-STATE: 0 — no executed harness rc1 this sweep, one run each, no retry.
- TRANSIENT-RACE: 0 — push211 PASS remote-eq-HEAD equal at turn, push212 ABSENT-SKIP, no remote-eq-HEAD lag failure line this sweep (HEAD stable `9b82943028066302ccad63b343d586807c9932da` prerun→turns→endprobe).
- ENV: 0 (no rc 124/timeout), one executed run each, no retry.
- ABSENT: 6 — `scripts/test-push212.py`, `scripts/test-hangsynth111.py`, `scripts/test-release122.py`, `scripts/test-assets144.py`, `scripts/test-tmpimage148.py`, `scripts/test-status121.py` absent at turn and at end probe.
- `scripts/test-health146.py` — PASS rc0: script PRESENT 4048 B; `HEALTH146-AUDIT.md` PRESENT 19573 B; `PASS`; seed line `ok   seed: flipped count PASS: 9->7 rejected`.
- `scripts/test-health145.py` — PASS rc0: script PRESENT 3558 B; `HEALTH145-AUDIT.md` PRESENT 16955 B; `PASS`; seed line `ok   seed: flipped count PASS: 8->6 rejected`.
- `scripts/test-push211.py` — PASS rc0: script PRESENT 10929 B; `PUSH211-AUDIT.md` PRESENT 4612 B (prerun and end probe); push line verbatim above `OVERALL PASS (0 fail)`.
- `scripts/test-push212.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `PUSH212-AUDIT.md` ABSENT at end probe.
- `scripts/test-shafix75.py` — PASS rc0: script PRESENT 5101 B; `SHAFIX75-AUDIT.md` PRESENT 12215 B; `PASS`; seed line `ok   seed: flipped token TRANSIENT-RACE->TRANSIENT-RACX rejected`.
- `scripts/test-stockready26.py` — PASS rc0: script PRESENT 9052 B; `STOCKREADY26-AUDIT.md` PRESENT 8814 B; `PASS`; seed line `ok   seed: flipped SUPPLY-SOURCE-FOUND token rejected`.
- `scripts/test-hangsynth111.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `HANGSYNTH111-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH111-AUDIT.md` ABSENT at end probe.
- `scripts/test-release122.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `RELEASE122-AUDIT.md` ABSENT at end probe.
- `scripts/test-assets144.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `ASSETS144-AUDIT.md` ABSENT at end probe.
- `scripts/test-tmpimage148.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `TMPIMAGE148-AUDIT.md` ABSENT at end probe.
- `scripts/test-status121.py` — ABSENT-SKIP: script ABSENT at prerun/turn/end; `STATUS121-AUDIT.md` PRESENT 48714 B at prerun and end probe.
- `scripts/test-safety1.py` — PASS rc0: script PRESENT 10359 B; `SAFETY1-AUDIT.md` PRESENT 51598 B; `RESULT PASS: 0 failure(s), 43 checks`.
- `scripts/test-shafix71.py` — PASS rc0 substitute extra: script PRESENT 2853 B; `SHAFIX71-AUDIT.md` PRESENT 4887 B; run once only as substitute; seed line `ok   seed: flipped token 329b31ec->329b31XX rejected`.

SHAFIX75 disposition (quoted verbatim from `SHAFIX75-AUDIT.md`):
`scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern).
`scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern).
Brief shorthand verbatim: both rc0x2 TRANSIENT-RACE script/audit-tail, no edits.
ASCII shorthand verbatim: rc0x2 TRANSIENT-RACE script-or-audit-tail, no edits.
Unicode shorthand verbatim: rc0×2 TRANSIENT-RACE script-or-audit-tail, no edits.
Stable-rerun line in that disposition: `Stable reruns rc0 twice now (STEP0) plus twice post-poll for each subject on settled files at HEAD`.

## Deliberately excluded / in-flight

- EXCLUDED obsolete exact4 (OBSOLETE-BY-DESIGN, not run):
  `scripts/test-guide35.py`, forbidden-name (short: outcome4),
  `scripts/test-specx2.py`, `scripts/test-guide33.py` — named three
  PRESENT at end probe (5225 B, 10706 B, 4930 B);
  counted OBSOLETE-BY-DESIGN: 0 in executed table (excluded, not executed).
- STATUS121 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-status121.py` ABSENT; `STATUS121-AUDIT.md` PRESENT 48714 B.
- RELEASE122 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-release122.py` ABSENT; `RELEASE122-AUDIT.md` ABSENT.
- HANGSYNTH111 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-hangsynth111.py` ABSENT; `HANGSYNTH111-AUDIT.md` ABSENT at root, `acpi/HANGSYNTH111-AUDIT.md` ABSENT.
- ASSETS144 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-assets144.py` ABSENT; `ASSETS144-AUDIT.md` ABSENT.
- TMPIMAGE148 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-tmpimage148.py` ABSENT; `TMPIMAGE148-AUDIT.md` ABSENT.
- STOCKREADY26 — in flight per brief, listed here PASS rc0:
  `scripts/test-stockready26.py` PRESENT 9052 B; `STOCKREADY26-AUDIT.md` PRESENT 8814 B.
- PUSH212 — in flight per brief, listed here ABSENT-SKIP:
  `scripts/test-push212.py` ABSENT; `PUSH212-AUDIT.md` ABSENT.

In-flight set per brief: STATUS121/RELEASE122/HANGSYNTH111/ASSETS144/TMPIMAGE148/STOCKREADY26/PUSH212 — state above each (HEAD `9b82943028066302ccad63b343d586807c9932da` per PUSH211 → observed HEALTH147 first probe/prerun→turns→endprobe/end `9b82943028066302ccad63b343d586807c9932da`, no observed move).

## Summary counts

- PASS: 6
- FAIL-STATE: 0
- OBSOLETE-BY-DESIGN: 0
- TRANSIENT-RACE: 0
- ENV: 0
- ABSENT: 6
- TOTAL: 13

TOTAL 13 = 12 listed (6 present executed PASS, 0 present executed FAIL-STATE, 0 TRANSIENT-RACE, 6 ABSENT-SKIP at turn, 0 other)
+ 1 substitute extra row (`scripts/test-shafix71.py` PASS rc0);
7 executed runs, 0 FAIL-STATE among them.
PASS 6 + FAIL-STATE 0 + OBSOLETE-BY-DESIGN 0 + TRANSIENT-RACE 0 +
ENV 0 + ABSENT 6 = 12 listed; TOTAL 13 incl. substitute extra PASS.

FAIL harnesses (0): (none)

FAIL-STATE harnesses (0): (none)
TRANSIENT-RACE harnesses (0): (none)
ABSENT harnesses (6): scripts/test-push212.py, scripts/test-hangsynth111.py, scripts/test-release122.py, scripts/test-assets144.py, scripts/test-tmpimage148.py, scripts/test-status121.py

## Delta vs HEALTH146 (PASS9/FAIL-STATE2-hangsynth109+assets141/ABSENT1)

HEALTH146 counts: PASS: 9, FAIL-STATE: 2, OBSOLETE-BY-DESIGN: 0,
TRANSIENT-RACE: 0, ENV: 0, ABSENT: 1, TOTAL: 13. HEALTH147 counts:
PASS: 6, FAIL-STATE: 0, OBSOLETE-BY-DESIGN: 0, TRANSIENT-RACE: 0,
ENV: 0, ABSENT: 6, TOTAL: 13. PASS count 9 → 6, FAIL-STATE 2 → 0,
ABSENT 1 → 6, TOTAL 13 → 13 (both incl. 1 substitute extra PASS).
Shorthand: PASS9/FAIL-STATE2-hangsynth109+assets141/ABSENT1 HEALTH146 → PASS6/FAIL-STATE0/ABSENT6 HEALTH147.

Overlap PASS→PASS both sweeps (listed): `test-health145.py`, `test-safety1.py` PASS both sweeps; `test-health146.py` is new here (predecessor harness, PASS here).
Overlap FAIL-STATE→not listed: `test-hangsynth109.py` FAIL-STATE HEALTH146 rc1 `MISSING token: STOCKSESS25-AUDIT.md`, not listed here (SHAFIX75 disposition above: `scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)); `test-assets141.py` FAIL-STATE HEALTH146 rc1 `RESULT FAIL 1077/1079`, not listed here (SHAFIX75 disposition above: `scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern)).
Overlap ABSENT→not listed / PASS successor: `test-push210.py` ABSENT HEALTH146, not listed here; `test-push211.py` PASS here (successor slot).
Overlap PASS→ABSENT-successor here: (none) (hangsynth111/assets144/release122/status121/tmpimage148/push212 successors ABSENT here, predecessors not PASS-listed here).
Newly listed PASS here: `test-health146.py` (predecessor harness), `test-push211.py`, `test-shafix75.py`, `test-stockready26.py`.
Newly listed FAIL-STATE here: (none).
Newly listed ABSENT-SKIP here: `test-push212.py`, `test-hangsynth111.py`, `test-release122.py`, `test-assets144.py`, `test-tmpimage148.py`, `test-status121.py`.
Not in this run list (in HEALTH146, no claim here): `test-health144.py`,
`test-push209.py`, `test-push210.py`, `test-shafix74.py`, `test-devsess24.py`,
`test-hangsynth109.py`, `test-release119.py`, `test-assets141.py`, `test-tmpimage143.py`, `test-status118.py`
(`test-shafix71.py` substitute extra PASS in both sweeps, not listed).
Substitute in HEALTH146: `scripts/test-shafix71.py` extra PASS rc0.
Substitute designated here: `scripts/test-shafix71.py` substitute extra
row PASS rc0 (triggered by 6 ABSENT at turn).

In-flight state changes since HEALTH146: HEAD `253b0e49796818e2684e4449d04b18ab2a030281` HEALTH146 endprobe/end → `9b82943028066302ccad63b343d586807c9932da` HEALTH147 first probe→end stable;
STATUS121 new listed here ABSENT-SKIP (successor to STATUS118 PASS-there; STATUS121 audit PRESENT, script ABSENT);
RELEASE122 new listed here ABSENT-SKIP (successor to RELEASE119 PASS-there);
HANGSYNTH111 new listed here ABSENT-SKIP (successor to HANGSYNTH109 FAIL-STATE-there, SHAFIX75 TRANSIENT-RACE script/audit-tail);
ASSETS144 new listed here ABSENT-SKIP (successor to ASSETS141 FAIL-STATE-there, SHAFIX75 TRANSIENT-RACE script/audit-tail);
TMPIMAGE148 new listed here ABSENT-SKIP (successor to TMPIMAGE143 PASS-there);
STOCKREADY26 new listed here PASS rc0 (successor to DEVSESS24 PASS-there in run-list slot);
PUSH212 new listed here ABSENT-SKIP (successor to PUSH210 ABSENT-there; PUSH211 PASS here);
excluded obsolete exact4 unchanged, not run.

## Harness

- `scripts/test-health147.py` (stdlib): asserts count tokens
  (`PASS: 6`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`,
  `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 6`, `TOTAL: 13`), HEAD SHAs
  (`9b82943028066302ccad63b343d586807c9932da`,
  `253b0e49796818e2684e4449d04b18ab2a030281`,
  `a978ebad7b1bcfffa6ca84c35cf84f5949951e99`), `ABSENT-SKIP`,
  `OBSOLETE-BY-DESIGN`, `FAIL harnesses (0): (none)`,
  `FAIL-STATE harnesses (0): (none)`,
  `TRANSIENT-RACE harnesses (0): (none)`,
  `ABSENT harnesses (6): scripts/test-push212.py, scripts/test-hangsynth111.py, scripts/test-release122.py, scripts/test-assets144.py, scripts/test-tmpimage148.py, scripts/test-status121.py`,
  `PASS9/FAIL-STATE2-hangsynth109+assets141/ABSENT1`, `PASS6/FAIL-STATE0/ABSENT6`, `push remote-eq-HEAD lag = TRANSIENT-RACE class`,
  `MISSING token: STOCKSESS25-AUDIT.md`,
  `RESULT FAIL 1077/1079`,
  `RESULT PASS: 0 failure(s), 43 checks`,
  `scripts/test-hangsynth109.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern),
  `scripts/test-assets141.py`: TRANSIENT-RACE / in-flight script-or-audit-tail, no edit (SHAFIX53-74 pattern),
  `both rc0x2 TRANSIENT-RACE script/audit-tail, no edits`,
  `ABSENT-SKIP scripts/test-push212.py absent at turn`,
  `ABSENT-SKIP scripts/test-hangsynth111.py absent at turn`,
  `ABSENT-SKIP scripts/test-release122.py absent at turn`,
  `ABSENT-SKIP scripts/test-assets144.py absent at turn`,
  `ABSENT-SKIP scripts/test-tmpimage148.py absent at turn`,
  `ABSENT-SKIP scripts/test-status121.py absent at turn`,
  `seed: flipped count PASS: 6->4 rejected`, `PASS`,
  every table harness name (12 listed rows + substitute extra row),
  each excluded name (`scripts/test-guide35.py`, short outcome4,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`),
  and each in-flight/listed audit+script name (`scripts/test-status121.py`,
  `STATUS121-AUDIT.md`, `scripts/test-release122.py`, `RELEASE122-AUDIT.md`,
  `scripts/test-hangsynth111.py`, `HANGSYNTH111-AUDIT.md`, `acpi/HANGSYNTH111-AUDIT.md`,
  `scripts/test-assets144.py`, `ASSETS144-AUDIT.md`,
  `scripts/test-tmpimage148.py`, `TMPIMAGE148-AUDIT.md`,
  `scripts/test-stockready26.py`, `STOCKREADY26-AUDIT.md`,
  `scripts/test-push212.py`, `PUSH212-AUDIT.md`,
  `scripts/test-push211.py`, `PUSH211-AUDIT.md`,
  `scripts/test-health146.py`, `HEALTH146-AUDIT.md`,
  `scripts/test-health145.py`, `HEALTH145-AUDIT.md`,
  `scripts/test-health144.py`, `HEALTH144-AUDIT.md`,
  `scripts/test-safety1.py`, `SAFETY1-AUDIT.md`,
  `scripts/test-shafix75.py`, `SHAFIX75-AUDIT.md`,
  `scripts/test-hangsynth109.py`, `HANGSYNTH109-AUDIT.md`,
  `scripts/test-assets141.py`, `ASSETS141-AUDIT.md`,
  `scripts/test-shafix71.py`, `SHAFIX71-AUDIT.md`).
  Optional path arg validates that file instead.
- Seed: copy of this audit in `tmp/phase-health147/` with count token
  flipped (`PASS: 6` → `PASS: 4`) must FAIL rc1
  (`logs/phase-health147-seed.log`).
- Post-cleanup rerun expected PASS rc0
  (`logs/phase-health147-test-health147.py.log`).

## Cleanup

Scratch `tmp/phase-health147/` removed at lane end, verified absent
(`logs/phase-health147-cleanup.log`).
Deliverables only: `HEALTH147-AUDIT.md`, `scripts/test-health147.py`,
`logs/phase-health147-*.log`.
