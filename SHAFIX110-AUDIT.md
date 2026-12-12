# SHAFIX110-AUDIT — HEALTH296 FAIL1 recheck `scripts/test-hangsynth218.py` (repro rc0 now, TRANSIENT-RACE, in-flight audit landing, HEAD moved)

Lane SHAFIX110 (repro-first; edit ONLY if persistent real FAIL; Python harness runs only `nice -n 10 timeout 60` each, no QEMU/emulation, no builds/compiles, scratch only `tmp/phase-shafix110/`, removed at end).
Evidence: `logs/phase-shafix110-*.log`, never staged by this lane.

Verdict: TRANSIENT-RACE-STOP-no-edit
GENUINE-FIX: none
No edit to `scripts/test-hangsynth218.py` or `acpi/HANGSYNTH218-AUDIT.md` (preserve snapshot records).

## HEALTH296 record (verbatim, quoted)

- `HEALTH296-AUDIT.md`: HEAD start/end `026ef168f671ea580af0f823b48f5d2f673b2926`, cleanup probe `5cde681d6c1c01f8625ed87e625ce0d644ead12a`, PASS7 FAIL1 ABSENT4, Traceback count 0.
- FAIL harness (1): `scripts/test-hangsynth218.py`.
- hangsynth218 HEALTH296 log (`logs/phase-health296-test-hangsynth218.py.log`), verbatim: `RESULT FAIL: 2 checks failed`; `FAIL MISSING token: STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `rc=1`.
- HEALTH296 in-flight state: `scripts/test-hangsynth218.py` ABSENT at prerun, PRESENT 10341 B at turn/endprobe (landed during sweep, executed FAIL rc1 at its turn); `HANGSYNTH218-AUDIT.md` ABSENT at prerun/endprobe in HEALTH296 (audit still landing at its turn, incomplete form lacked the two carried V217 tokens).

## Repro NOW (once, verbatim)

- Command `nice -n 10 timeout 60 python3 scripts/test-hangsynth218.py` run once: `logs/phase-shafix110-repro-hangsynth218.log` — rc=0, `RESULT PASS`, no FAIL lines. Lines: `snapshot-or-absent PRESENT: FUZZFIX2-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)`; `snapshot-or-absent PRESENT: RELEASE290-AUDIT.md (snapshot §0 only, never a delta row; test/logs/tmp state never asserted live)`.
- HEAD now: `5cde681d6c1c01f8625ed87e625ce0d644ead12a` (`logs/phase-shafix110-stat.log`, `logs/phase-shafix110-evidence.log`) — HEAD moved since HEALTH296 start `026ef168f671ea580af0f823b48f5d2f673b2926` to its cleanup probe `5cde681d6c1c01f8625ed87e625ce0d644ead12a`. Commits: `026ef16 work: push330 record, status230, release231, health257, assets244, tmpimage232` then `5cde681 work: push331 record, status231, release232, health258, assets245, tmpimage233`.

| harness | HEALTH296 rc + fails | NOW rc | NOW result | class |
|---|---|---|---|---|
| `scripts/test-hangsynth218.py` | rc=1, 2 FAIL MISSING token lines above | 0 | `RESULT PASS` | TRANSIENT-RACE |

## Per-harness classification

- hangsynth218 TRANSIENT-RACE: script landed mid-sweep (ABSENT at HEALTH296 prerun, PRESENT 10341 B at turn) and audit it validates was ABSENT at HEALTH296 prerun/endprobe (in-flight landing); now `acpi/HANGSYNTH218-AUDIT.md` PRESENT 104473 B and both HEALTH296-missing tokens present now (grep counts: `STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED` => 1; `STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED` => 1; line 94 `STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED carried; STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED carried`; `logs/phase-shafix110-evidence.log`). Script unchanged 10341 B. Harness+audit still untracked (`?? acpi/HANGSYNTH218-AUDIT.md`, `?? scripts/test-hangsynth218.py`) — landing completed after HEALTH296 turn, not committed yet. Rc0 now, same fails gone.
- PERSISTENT-FAIL: none. No FAIL reproduces NOW. SUPERSEDED-BY-*: none needed; HEAD-move/in-flight-audit-landing already explains it.
- Action: STOP no-edit (TRANSIENT-RACE per SHAFIX53-109 precedent: rc0 now). `scripts/test-hangsynth218.py` untouched by this lane.

## Harness / seed / cleanup

- Harness: `scripts/test-shafix110.py` (stdlib only; token asserts on this audit incl. verdict token as found `TRANSIENT-RACE-STOP-no-edit`, HEALTH296 verbatim fails, NOW rc0 repro lines from `logs/phase-shafix110-repro-hangsynth218.log`; does NOT rerun `scripts/test-hangsynth218.py`).
- Logs: `logs/phase-shafix110-stat.log`, `logs/phase-shafix110-repro-hangsynth218.log`, `logs/phase-shafix110-evidence.log`, `logs/phase-shafix110-seed.log`, `logs/phase-shafix110-test-shafix110.log`, `logs/phase-shafix110-postcleanup.log`, `logs/phase-shafix110-cleanup.log`.
- Seed: flipped verdict token in tmp copy must FAIL rc1 (`ok   seed: flipped token TRANSIENT-RACE-STOP-no-edit->TRANSIENT-RACE-STOP-no-ediX rejected`); tmp seed copy under `tmp/phase-shafix110/` only, removed at end (`logs/phase-shafix110-seed.log`).
- Post-cleanup PASS: `scripts/test-shafix110.py` PASS rc0 (`RESULT PASS`) after tmp seed copy removed (`logs/phase-shafix110-postcleanup.log`); scratch `tmp/phase-shafix110/` removed, verify absent (`logs/phase-shafix110-cleanup.log`).
- SHAFIX110-AUDIT.md
- scripts/test-shafix110.py
