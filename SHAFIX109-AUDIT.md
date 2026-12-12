# SHAFIX109-AUDIT — HEALTH295 FAIL2 recheck `scripts/test-hangsynth217.py` + `scripts/test-status230.py` (both repro rc0 now, TRANSIENT-RACE, in-flight audit landing, HEAD moved)

Lane SHAFIX109 (repro-first; edit ONLY if persistent real FAIL; Python harness runs only `nice -n 10 timeout 60` each, no QEMU/emulation, no builds/compiles, scratch only `tmp/phase-shafix109/`, removed at end).
Evidence: `logs/phase-shafix109-*.log`, never staged by this lane.

Verdict: TRANSIENT-RACE-STOP-no-edit
GENUINE-FIX: none
No edit to `scripts/test-hangsynth217.py`, `acpi/HANGSYNTH217-AUDIT.md`, `scripts/test-status230.py`, or `STATUS230-AUDIT.md` (preserve snapshot records).

## HEALTH295 record (verbatim, quoted)

- `HEALTH295-AUDIT.md`: HEAD start/end `44ab9709d1d72e7c549d85a1fddbdb107a457a10`, cleanup probe `026ef168f671ea580af0f823b48f5d2f673b2926`, PASS8 FAIL2 ABSENT2, Traceback count 0.
- FAIL harnesses (2): `scripts/test-hangsynth217.py`, `scripts/test-status230.py`.
- hangsynth217 HEALTH295 log (`logs/phase-health295-test-hangsynth217.py.log`), verbatim: `RESULT FAIL: 6 checks failed`; `FAIL MISSING token: snapshot §0 only here, NOT a v217 delta row`; `FAIL MISSING token: distinct_root_causes=9`; `FAIL MISSING token: version folded STOCKREADY60 at v214`; `FAIL MISSING token: version folded STOCKSESS58 at v214`; `FAIL MISSING token: FUZZ2 effect`; `FAIL MISSING token: FUZZFIX2 effect`; `rc=1`.
- status230 HEALTH295 log (`logs/phase-health295-test-status230.py.log`), verbatim: `FAIL audit token missing: 'Flash STOP unchanged'`; `FAIL audit token missing: 'scripts/test-release284.py'`; `FAIL audit token missing: 'scripts/test-hangsynth215.py'`; `RESULT FAIL (3 fails)`; `rc=1`.
- HEALTH295 in-flight state: `scripts/test-hangsynth217.py` PRESENT 12734 B at prerun/turn/endprobe, `HANGSYNTH217-AUDIT.md` ABSENT at prerun/endprobe; `scripts/test-status230.py` ABSENT at prerun, PRESENT 17068 B at turn/endprobe (landed during sweep, executed FAIL rc1 at its turn), `STATUS230-AUDIT.md` PRESENT 54990 B at prerun/endprobe.

## Repro NOW (once each, verbatim)

- Command `nice -n 10 timeout 60 python3 scripts/test-hangsynth217.py` run once: `logs/phase-shafix109-repro-hangsynth217.log` — rc=0, `RESULT PASS`, no FAIL lines. Lines: `snapshot-or-absent PRESENT: FUZZ2-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)`; `snapshot-or-absent PRESENT: FUZZFIX2-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)`; `snapshot-or-absent PRESENT: RELEASE288-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)`.
- Command `nice -n 10 timeout 60 python3 scripts/test-status230.py` run once: `logs/phase-shafix109-repro-status230.log` — rc=0, `RESULT PASS`, no FAIL lines. Lines: `TESTGUIDE_LIVE stale_absent=1 8388608=3`; `PHONE_LIVE lines=52 AP_YES=1`; `BISECT_LIVE lines=543 AP_YES=1 STALE_ABSENT=0 META=1`; `OUTCOME_LIVE lines=189 DROWS=1 N67108864=0`; `PHOTO_LIVE lines=48 N67108864=0`; `DL_CP_CSC_DXB1_COUNT=0`.
- HEAD now: `026ef168f671ea580af0f823b48f5d2f673b2926` (`logs/phase-shafix109-stat.log`, `logs/phase-shafix109-evidence.log`) — HEAD moved since HEALTH295 `44ab9709d1d72e7c549d85a1fddbdb107a457a10` mid/after sweep. Commit `026ef16 work: push330 record, status230, release231, health257, assets244, tmpimage232` landed `STATUS230-AUDIT.md` (+485) and `scripts/test-status230.py` (+184) after HEALTH295.

| harness | HEALTH295 rc + fails | NOW rc | NOW result | class |
|---|---|---|---|---|
| `scripts/test-hangsynth217.py` | rc=1, 6 FAIL MISSING token lines above | 0 | `RESULT PASS` | TRANSIENT-RACE |
| `scripts/test-status230.py` | rc=1, 3 FAIL audit token missing lines above | 0 | `RESULT PASS` | TRANSIENT-RACE |

## Per-harness classification

- hangsynth217 TRANSIENT-RACE: audit it validates was ABSENT at HEALTH295 prerun/endprobe (in-flight landing); now `acpi/HANGSYNTH217-AUDIT.md` PRESENT 99634 B and all six HEALTH295-missing tokens present now (grep counts: `snapshot §0 only here, NOT a v217 delta row` => 6; `distinct_root_causes=9` => 1; `version folded STOCKREADY60 at v214` => 1; `version folded STOCKSESS58 at v214` => 1; `FUZZ2 effect` => 1; `FUZZFIX2 effect` => 1; `logs/phase-shafix109-evidence.log`). Harness+audit still untracked (`?? acpi/HANGSYNTH217-AUDIT.md`, `?? scripts/test-hangsynth217.py`) — landing completed after HEALTH295 turn, not committed yet. Rc0 now, same fails gone.
- status230 TRANSIENT-RACE: harness ABSENT at HEALTH295 prerun and landed mid-sweep; audit/harness grew after its HEALTH295 turn (`STATUS230-AUDIT.md` 54990 B -> 58405 B, `scripts/test-status230.py` 17068 B -> 17208 B) and landed committed in `026ef168f671ea580af0f823b48f5d2f673b2926`. All three HEALTH295-missing tokens present now (grep counts: `Flash STOP unchanged` => 1; `scripts/test-release284.py` => 1; `scripts/test-hangsynth215.py` => 1; `logs/phase-shafix109-evidence.log`). Rc0 now, same fails gone.
- PERSISTENT-FAIL: none. No FAIL reproduces NOW. SUPERSEDED-BY-*: none needed; HEAD-move/in-flight-audit-landing already explains both.
- Action: STOP no-edit for both harnesses (TRANSIENT-RACE per SHAFIX53-108 precedent: rc0 now). `scripts/test-hangsynth217.py` and `scripts/test-status230.py` untouched by this lane.

## Harness / seed / cleanup

- Harness: `scripts/test-shafix109.py` (stdlib only; token asserts on this audit incl. verdict token as found `TRANSIENT-RACE-STOP-no-edit`, HEALTH295 verbatim fails, NOW rc0 repro lines from `logs/phase-shafix109-repro-hangsynth217.log` + `logs/phase-shafix109-repro-status230.log`; does NOT rerun either failing harness).
- Logs: `logs/phase-shafix109-stat.log`, `logs/phase-shafix109-repro-hangsynth217.log`, `logs/phase-shafix109-repro-status230.log`, `logs/phase-shafix109-evidence.log`, `logs/phase-shafix109-seed.log`, `logs/phase-shafix109-test-shafix109.log`, `logs/phase-shafix109-postcleanup.log`, `logs/phase-shafix109-cleanup.log`.
- Seed: flipped verdict token in tmp copy must FAIL rc1 (`ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`); tmp seed copy under `tmp/phase-shafix109/` only, removed at end (`logs/phase-shafix109-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix109.py` PASS rc0 (`RESULT PASS`) after tmp seed copy removed (`logs/phase-shafix109-postcleanup.log`); scratch `tmp/phase-shafix109/` removed, verify absent (`logs/phase-shafix109-cleanup.log`).
- SHAFIX109-AUDIT.md
- scripts/test-shafix109.py
