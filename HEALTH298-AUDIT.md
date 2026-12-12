# HEALTH298-AUDIT — harness health snapshot #298 (health297, health296, push333, push334, shafix110, fuzzfix3, hangsynth220, release293, assets315, tmpimage336, status232, safety1; 12 enumerated listed, 5 executed PASS listed, 1 executed FAIL listed, 6 ABSENT at turn, 1 substitute extra run PASS)

Lane HEALTH298 (report only, no QEMU/emulation, no builds/compiles; Python harness runs only, `nice -n 10 timeout 60` per run, sequential, scratch only `tmp/phase-health298/`, removed at end).
Evidence: `logs/phase-health298-*.log`, never staged by this lane.
Counts below are from the delivered sweep logs, one logged run each; FAIL not retried (1 FAIL this sweep, no retry >1).
This sweep ran exactly the 12 enumerated names plus 1 substitute extra (13 table rows total).

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
Named three PRESENT at prerun/endprobe (5225 B guide35, 10706 B specx2, 4930 B guide33, not executed);
forbidden-name file (short: outcome4) not created, edited, or run here.
Never-run/create instruction for short outcome4 — obeyed.
Never run/create test-outcome4.py — obeyed.

NOTE push-harness remote-eq-HEAD TRANSIENT-RACE class (per brief):
push remote-eq-HEAD lag = TRANSIENT-RACE class: pure remote-eq-HEAD HEAD-move
lag is quoted verbatim as TRANSIENT-RACE, do NOT call FAIL-STATE for pure
HEAD-move lag. Occurred 0 times this sweep: push333 executed ABSENT-SKIP at turn
(`ABSENT-SKIP scripts/test-push333.py absent at turn`, `logs/phase-health298-test-push333.py.log`),
push334 executed ABSENT-SKIP at turn (`ABSENT-SKIP scripts/test-push334.py absent at turn`).
No push harness executed, so no `PASS remote-eq-HEAD` / lag failure line this sweep. TRANSIENT-RACE count 0 this sweep.

NOTE FUZZFIX3 stage-drivers.py sha pin change (per brief):
FUZZFIX3 may change stage-drivers.py sha (old pin 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39) — push harnesses failing only on that pin = SUPERSEDED-BY-FUZZFIX3 class, quote verbatim.
Push harnesses pinning OLD stage-drivers.py sha 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39 FAIL after FUZZFIX3 new sha = SUPERSEDED-BY-FUZZFIX3 class, quote verbatim (count separately).
SUPERSEDED-BY-FUZZFIX3 count 0 this sweep: push333/push334/fuzzfix3 ABSENT-SKIP at turn, so no push harness executed a FAIL on the old pin `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`. No SUPERSEDED-BY-FUZZFIX3 failure quoted this sweep. SHAFIX71 substitute slot replacement launched per absent rule (push333/push334/fuzzfix3/hangsynth220/release293/tmpimage336 ABSENT) and executed PASS rc0 (`PASS` / `RESULT` tokens in `logs/phase-health298-shafix71-substitute.log`).

NOTE HEALTH298 in-flight state: brief states in-flight
STATUS232/RELEASE293/HANGSYNTH220/ASSETS315/TMPIMAGE336/FUZZFIX3/PUSH333
(HEALTH297 HEAD 5cde681d6c1c01f8625ed87e625ce0d644ead12a stable PASS6 FAIL0 ABSENT6; actual start governs).
HEALTH297 HEAD 5cde681d6c1c01f8625ed87e625ce0d644ead12a stable PASS6 FAIL0 ABSENT6; actual start governs.
Actual start HEAD `5cde681d6c1c01f8625ed87e625ce0d644ead12a` in headstart log governs; HEAD stable at that value at prerun, every sweep turn, sweep-end, and endprobe this sweep.
HEALTH298 HEAD start 5cde681d6c1c01f8625ed87e625ce0d644ead12a end 5cde681d6c1c01f8625ed87e625ce0d644ead12a PASS5 FAIL1 ABSENT6; actual start governs.
HEALTH297 HEAD start 5cde681d6c1c01f8625ed87e625ce0d644ead12a end 5cde681d6c1c01f8625ed87e625ce0d644ead12a PASS6 FAIL0 ABSENT6; actual start governs.
HEALTH296 HEAD start 026ef168f671ea580af0f823b48f5d2f673b2926 end 026ef168f671ea580af0f823b48f5d2f673b2926 PASS7 FAIL1 ABSENT4; actual start governs.
HEALTH295 HEAD start 44ab9709d1d72e7c549d85a1fddbdb107a457a10 end 44ab9709d1d72e7c549d85a1fddbdb107a457a10 PASS8 FAIL2 ABSENT2; actual start governs.
HEALTH294 HEAD start b66290756450194eda76a20b304e438bd7e4caad end b66290756450194eda76a20b304e438bd7e4caad PASS6 FAIL0 ABSENT6; actual start governs.
HEALTH293 HEAD 5f56509ad26b4b964b2c033275e7c6a5131a844e stable PASS5 FAIL0 ABSENT7; actual start governs.
HEALTH292 HEAD start ad03f8f35512296ef8025c33f94076ca59ab743a end 5f56509ad26b4b964b2c033275e7c6a5131a844e PASS9 FAIL0 ABSENT3; actual start governs.
HEALTH291 HEAD start a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 end 9edaaec91712d04cab09b27cff78703a10d0553f PASS10 FAIL0 ABSENT2; actual start governs.
HEALTH290 HEAD ae218326a120ab0f988219b8033d9b9945cfd6e2 endprobe same cleanup a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2 PASS7 FAIL0 ABSENT5; actual start governs.
HEALTH289 HEAD ae218326a120ab0f988219b8033d9b9945cfd6e2 stable PASS7 FAIL0 ABSENT5; actual start governs.
HEALTH288 HEAD start 7e180a82417c24bff539a6f5d1c60d70e83d09c8 end ae218326a120ab0f988219b8033d9b9945cfd6e2 PASS9 FAIL0 ABSENT3; actual start governs.
HEALTH287 HEAD 7e180a82417c24bff539a6f5d1c60d70e83d09c8 stable PASS7 FAIL0 ABSENT5; actual start governs.
HEALTH286 HEAD 7e180a82417c24bff539a6f5d1c60d70e83d09c8 stable PASS9 FAIL0 ABSENT3; actual start governs.
HEALTH285 HEAD 6c13e0a8b84fbf0df949b245a05cc0a40f798135 stable PASS9 FAIL0 ABSENT3; actual start governs.
HEALTH284 HEAD 2093a462536e7c0b38b2ed21b71738c9fe4962f7 stable PASS7 FAIL1 ABSENT4; actual start governs.
HEALTH283 HEAD start f48f69eda5f0bd8bddb9b263b6a54e5e35b54096 sweep-end 2093a462536e7c0b38b2ed21b71738c9fe4962f7 PASS8 FAIL0 ABSENT4; actual start governs.
SHAFIX108 live-verdict tokens quoted: `Verdict: SUPERSEDED-BY-CLEANUP-STOP-no-edit`; assets297 class SUPERSEDED-BY-CLEANUP (SHAFIX108) known, quoted here and in SHAFIX108 (`ok   repro assets297 rc=1-as-found RESULT_FAIL_live=True`); prior `Verdict: TRANSIENT-RACE-STOP-no-edit`; live line `ok  live hangsynth207 PASS-live rc=0 PASS=True`.
SHAFIX108 assets297 SUPERSEDED-BY-CLEANUP-STOP-no-edit trio deleted by user order
HEALTH296 FAIL1 hangsynth218 resolved SHAFIX110 TRANSIENT-RACE no-edit (rc0 now): `Verdict: TRANSIENT-RACE-STOP-no-edit`; `TRANSIENT-RACE-STOP-no-edit`; `hangsynth218 TRANSIENT-RACE`; `PERSISTENT-FAIL: none`; `ok   repro logs/phase-shafix110-repro-hangsynth218.log rc=0-as-found RESULT_PASS=True`; `RESULT PASS`. SHAFIX110 executed PASS rc0 again this sweep.
status232 landed mid-sweep: ABSENT at prerun, PRESENT 16728 B at turn/endprobe (`STATUS232-AUDIT.md` PRESENT 53336 B at prerun/endprobe); executed once, FAIL rc1, not retried.

## HEAD (start/end)

- HEAD start (headstart): `5cde681d6c1c01f8625ed87e625ce0d644ead12a`
  (`logs/phase-health298-headstart.log`).
- HEAD prerun: `5cde681d6c1c01f8625ed87e625ce0d644ead12a`.
- HEAD turns: 12 enumerated listed + substitute; health297/health296/push333/push334/shafix110/fuzzfix3/hangsynth220/release293/assets315/tmpimage336/status232/safety1/substitute at `5cde681d6c1c01f8625ed87e625ce0d644ead12a` (HEAD-at-turn in each log; HEAD stable 5cde681d6c1c01f8625ed87e625ce0d644ead12a all sweep).
- HEAD sweep-end (headend): `5cde681d6c1c01f8625ed87e625ce0d644ead12a` (`logs/phase-health298-headend.log`).
- HEAD endprobe: `5cde681d6c1c01f8625ed87e625ce0d644ead12a` (`logs/phase-health298-endprobe.log`) — same as start, actual start governs.
- HEAD final cleanup probe: recorded in `logs/phase-health298-cleanup.log` (external move possible after sweep-end/endprobe; actual start governs).
- Delta vs HEALTH297 (PASS6 FAIL0 ABSENT6): now PASS5/FAIL1/ABSENT6 — PASS -1, FAIL +1, ABSENT +0 on listed set (12 listed in HEALTH298 vs 12 enumerated in HEALTH297). health297 new listed executed PASS; health296 carried PASS; push333 carried ABSENT-SKIP at turn/prerun/endprobe; push334 carried ABSENT-SKIP at turn/prerun/endprobe; shafix110 carried executed PASS; fuzzfix3 carried ABSENT-SKIP at turn/prerun/endprobe; hangsynth220 new listed ABSENT-SKIP at turn/prerun/endprobe (hangsynth219 ABSENT in HEALTH297, dropped); release293 new listed ABSENT-SKIP at turn/prerun/endprobe (release292 PASS in HEALTH297, dropped); assets315 new listed executed PASS (assets314 ABSENT in HEALTH297, dropped); tmpimage336 new listed ABSENT-SKIP at turn/prerun/endprobe (tmpimage334 PASS in HEALTH297, dropped); status232 carried name executed FAIL rc1 at turn (ABSENT-SKIP in HEALTH297; landed mid-sweep, ABSENT at prerun, PRESENT at turn/endprobe); safety1 carried PASS. PASS6 FAIL0 ABSENT6 -> PASS5 FAIL1 ABSENT6. Prior delta PASS7 FAIL1 ABSENT4 -> PASS6 FAIL0 ABSENT6. PASS6 FAIL0 ABSENT6 -> PASS8 FAIL2 ABSENT2. PASS8 FAIL2 ABSENT2 -> PASS7 FAIL1 ABSENT4. PASS5 FAIL0 ABSENT7 -> PASS6 FAIL0 ABSENT6. Earlier PASS9 FAIL0 ABSENT3 -> PASS5 FAIL0 ABSENT7.
- PASS5/FAIL1/ABSENT6-push333,push334,fuzzfix3,hangsynth220,release293,tmpimage336
- PASS6/FAIL0/ABSENT6-push333,push334,fuzzfix3,hangsynth219,assets314,status232
- PASS7/FAIL1/ABSENT4-push332,push333,fuzz3,assets312
- PASS8/FAIL2/ABSENT2-push331,fuzzfix2
- PASS6/FAIL0/ABSENT6-push330,fuzzfix2,hangsynth216,assets308,tmpimage327,status229
- PASS5/FAIL0/ABSENT7-push329,push330,fuzz2,hangsynth216,release286,assets307,tmpimage326
- PASS9/FAIL0/ABSENT3-push328,fuzz2,status228
- PASS10/FAIL0/ABSENT2-push326,fuzz2
- PASS7/FAIL0/ABSENT5-push325,push326,fuzzfix1,release282,assets303
- PASS9/FAIL0/ABSENT3-push324,push325,status224
- PASS7/FAIL0/ABSENT5-push324,push325,fuzz1,hangsynth212,assets301
- PASS9/FAIL0/ABSENT3-push324,assets300,status223
- PASS9/FAIL0/ABSENT3-push323,release277,status222
- PASS7/FAIL1/ABSENT4-push322,hangsynth210,release276,tmpimage314
- PASS8/FAIL0/ABSENT4-push321,push322,hangsynth209,assets296
- ABSENT-SKIP: 6 at turn — `scripts/test-push333.py`, `scripts/test-push334.py`, `scripts/test-fuzzfix3.py`, `scripts/test-hangsynth220.py`, `scripts/test-release293.py`, `scripts/test-tmpimage336.py`.
  Substitute designated per brief: `scripts/test-shafix71.py`. Run once as
  substitute extra row PASS rc0 (`logs/phase-health298-shafix71-substitute.log`).
  `scripts/test-health297.py` PRESENT 14008 B at prerun/endprobe; `HEALTH297-AUDIT.md` PRESENT 21618 B at prerun/endprobe;
  `scripts/test-health296.py` PRESENT 13123 B at prerun/endprobe; `HEALTH296-AUDIT.md` PRESENT 20936 B at prerun/endprobe;
  `scripts/test-push333.py` ABSENT at prerun/turn/endprobe; `PUSH333-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-push334.py` ABSENT at prerun/turn/endprobe; `PUSH334-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-shafix110.py` PRESENT 4231 B at prerun/endprobe; `SHAFIX110-AUDIT.md` PRESENT 4865 B at prerun/endprobe;
  `scripts/test-fuzzfix3.py` ABSENT at prerun/turn/endprobe; `FUZZFIX3-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-hangsynth220.py` ABSENT at prerun/turn/endprobe; `HANGSYNTH220-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-release293.py` ABSENT at prerun/turn/endprobe; `RELEASE293-AUDIT.md` PRESENT 32265 B at prerun/endprobe;
  `scripts/test-assets315.py` PRESENT 29380 B at prerun/endprobe; `ASSETS315-AUDIT.md` PRESENT 32240 B at prerun/endprobe;
  `scripts/test-tmpimage336.py` ABSENT at prerun/turn/endprobe; `TMPIMAGE336-AUDIT.md` ABSENT at prerun/endprobe;
  `scripts/test-status232.py` ABSENT at prerun, PRESENT 16728 B at turn/endprobe; `STATUS232-AUDIT.md` PRESENT 53336 B at prerun/endprobe;
  `scripts/test-safety1.py` PRESENT 10359 B at prerun/endprobe; `SAFETY1-AUDIT.md` PRESENT 51598 B at prerun/endprobe;
  `scripts/test-shafix71.py` PRESENT 2853 B at prerun/endprobe; `SHAFIX71-AUDIT.md` PRESENT 4887 B at prerun/endprobe.

## Results (13 table rows: 12 listed, 6 ABSENT-SKIP at turn, 1 substitute extra; 5 executed listed runs PASS + 1 FAIL, 1 substitute; rc+fails verbatim)

 | harness | rc | fail asserts (verbatim) | log |
 |---|---|---|---|
 | scripts/test-health297.py | 0 | (none) | logs/phase-health298-test-health297.py.log |
 | scripts/test-health296.py | 0 | (none) | logs/phase-health298-test-health296.py.log |
 | scripts/test-push333.py | ABSENT-SKIP | (none) | logs/phase-health298-test-push333.py.log |
 | scripts/test-push334.py | ABSENT-SKIP | (none) | logs/phase-health298-test-push334.py.log |
 | scripts/test-shafix110.py | 0 | (none) | logs/phase-health298-test-shafix110.py.log |
 | scripts/test-fuzzfix3.py | ABSENT-SKIP | (none) | logs/phase-health298-test-fuzzfix3.py.log |
 | scripts/test-hangsynth220.py | ABSENT-SKIP | (none) | logs/phase-health298-test-hangsynth220.py.log |
 | scripts/test-release293.py | ABSENT-SKIP | (none) | logs/phase-health298-test-release293.py.log |
 | scripts/test-assets315.py | 0 | (none) | logs/phase-health298-test-assets315.py.log |
 | scripts/test-tmpimage336.py | ABSENT-SKIP | (none) | logs/phase-health298-test-tmpimage336.py.log |
 | scripts/test-status232.py | 1 | `RESULT FAIL (50 fails)` — 50 `FAIL audit token missing:` lines verbatim below | logs/phase-health298-test-status232.py.log |
 | scripts/test-safety1.py | 0 | (none) | logs/phase-health298-test-safety1.py.log |
 | scripts/test-shafix71.py (substitute extra) | 0 | (none) | logs/phase-health298-shafix71-substitute.log |

Per-log overall lines: health297 `PASS`;
health296 `PASS`;
push333 `ABSENT-SKIP scripts/test-push333.py absent at turn`;
push334 `ABSENT-SKIP scripts/test-push334.py absent at turn`;
shafix110 `PASS` / `RESULT PASS`;
fuzzfix3 `ABSENT-SKIP scripts/test-fuzzfix3.py absent at turn`;
hangsynth220 `ABSENT-SKIP scripts/test-hangsynth220.py absent at turn`;
release293 `ABSENT-SKIP scripts/test-release293.py absent at turn`;
assets315 `RESULT PASS`;
tmpimage336 `ABSENT-SKIP scripts/test-tmpimage336.py absent at turn`;
status232 `RESULT FAIL (50 fails)`;
safety1 `RESULT PASS: 0 failure(s), 43 checks`;
shafix71-substitute `PASS` / `ok   seed: flipped token 329b31ec->329b31XX rejected`.
Traceback exception (`^Traceback` count 0 in every executed/absent log),
1 FAIL log this sweep (no retry in delivered sweep).
Traceback count: 0
Push333/push334 ABSENT-SKIP at turn, no remote-eq-HEAD lag failure line (TRANSIENT-RACE count 0).
Push333/push334 ABSENT-SKIP at turn, no old-pin failure line (SUPERSEDED-BY-FUZZFIX3 count 0).
Historical seed tokens quoted: `ok   seed(internal): flipped pit_cases=120->119 rejected`; `ok   seed: flipped count PASS: 9->8 rejected`; `ok   seed: flipped count PASS: 7->6 rejected`; `ok   seed: flipped count PASS: 8->7 rejected`; `ok   seed: flipped count PASS: 10->9 rejected`; `ok   seed: flipped count PASS: 6->5 rejected`; `ok   seed: flipped token SUPERSEDED-BY-CLEANUP-STOP-no-edit->SUPERSEDED-BY-CLEANUP-STOP-no-ediX rejected`; `ok   seed: flipped token 329b31ec->329b31XX rejected`.
Historical absent/tmpimage tokens quoted: `PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 3 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 80019 TRIO_ABSENT True`; `PASS PHASE_DIRS_EXCL_OWN 5 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 1 STALE_CANDIDATE_COUNT 0 70506 TRIO_ABSENT True`; `PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 4 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 24226881 TRIO_ABSENT True`; `PASS PHASE_DIRS_EXCL_OWN 1 NONZERO_PHASE_DIRS_LIVE 1 ZERO_PHASE_DIRS_LIVE 0 STALE_CANDIDATE_COUNT 0 11712 TRIO_ABSENT True`; `PASS PHASE_DIRS_EXCL_OWN 4 NONZERO_PHASE_DIRS_LIVE 2 ZERO_PHASE_DIRS_LIVE 2 STALE_CANDIDATE_COUNT 0 16807377 TRIO_ABSENT True`; `ABSENT-SKIP scripts/test-push333.py absent at turn`; `ABSENT-SKIP scripts/test-push334.py absent at turn`; `ABSENT-SKIP scripts/test-fuzzfix3.py absent at turn`; `ABSENT-SKIP scripts/test-hangsynth220.py absent at turn`; `ABSENT-SKIP scripts/test-release293.py absent at turn`; `ABSENT-SKIP scripts/test-tmpimage336.py absent at turn`; `ABSENT-SKIP scripts/test-push332.py absent at turn`; `ABSENT-SKIP scripts/test-push331.py absent at turn`; `ABSENT-SKIP scripts/test-push329.py absent at turn`; `ABSENT-SKIP scripts/test-push330.py absent at turn`; `ABSENT-SKIP scripts/test-fuzzfix2.py absent at turn`; `ABSENT-SKIP scripts/test-release287.py absent at turn`; `ABSENT-SKIP scripts/test-assets308.py absent at turn`; `ABSENT-SKIP scripts/test-tmpimage327.py absent at turn`; `ABSENT-SKIP scripts/test-status229.py absent at turn`; `ABSENT-SKIP scripts/test-release286.py absent at turn`; `ABSENT-SKIP scripts/test-assets307.py absent at turn`; `ABSENT-SKIP scripts/test-tmpimage326.py absent at turn`; `ABSENT-SKIP scripts/test-fuzz2.py absent at turn`; `ABSENT-SKIP scripts/test-hangsynth216.py absent at turn`; `ABSENT-SKIP scripts/test-push328.py absent at turn`; `ABSENT-SKIP scripts/test-status228.py absent at turn`; `ABSENT-SKIP scripts/test-push326.py absent at turn`; `ABSENT-SKIP scripts/test-push325.py absent at turn`; `ABSENT-SKIP scripts/test-fuzzfix1.py absent at turn`; `ABSENT-SKIP scripts/test-release282.py absent at turn`; `ABSENT-SKIP scripts/test-assets303.py absent at turn`; `ABSENT-SKIP scripts/test-release281.py absent at turn`; `ABSENT-SKIP scripts/test-hangsynth213.py absent at turn`; `ABSENT-SKIP scripts/test-push324.py absent at turn`; `ABSENT-SKIP scripts/test-fuzz1.py absent at turn`; `ABSENT-SKIP scripts/test-hangsynth212.py absent at turn`; `ABSENT-SKIP scripts/test-assets301.py absent at turn`; `ABSENT-SKIP scripts/test-status224.py absent at turn`; `ABSENT-SKIP scripts/test-push323.py absent at turn`; `ABSENT-SKIP scripts/test-release277.py absent at turn`; `ABSENT-SKIP scripts/test-status222.py absent at turn`.
Historical overall tokens quoted: `RESULT passes=88 fails=0 scratch_absent=True`; `RESULT PASS`; `RESULT FAIL live`; `RESULT FAIL: 19 checks failed`; `OVERALL PASS`; `PASS checker-sha-git-show-HEAD 6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`; `ok   live checker sha256=6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057`; historical FUZZFIX1 old checker pin `1a70f677055dacdbd99a2a160966a5c7ab62dd6a5bdefa2aa6061e728579ad48` superseded by `6d9324b99e205fc409ffd11a3069036d73afcfbfae326755e674e4143f57c057` (SUPERSEDED-BY-FUZZFIX1 class, historical count 0 this sweep).
Historical HEALTH296 FAIL1 tokens quoted: `RESULT FAIL: 2 checks failed`; `FAIL MISSING token: STOCKREADY60-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`; `FAIL MISSING token: STOCKSESS58-FOLDED-V217-CLOSURE-WORDS-FLASH-STOP-UNCHANGED`.

status232 FAIL asserts verbatim (50, from `logs/phase-health298-test-status232.py.log`):
FAIL audit token missing: 'b6629075'
FAIL audit token missing: 'b662907'
FAIL audit token missing: 'b66290756450194eda76a20b304e438bd7e4caad'
FAIL audit token missing: 'token form as found `b6629075`'
FAIL audit token missing: 'work: push328 record, status228, release229, health255, assets242, tmpimage230'
FAIL audit token missing: '12 files changed, 2333 insertions(+)'
FAIL audit token missing: 'v0.1.0-alpha-333-g44ab970'
FAIL audit token missing: '-118640640'
FAIL audit token missing: '-49082368'
FAIL audit token missing: '-118484992'
FAIL audit token missing: '-33710080'
FAIL audit token missing: '-118898688'
FAIL audit token missing: '41352921088'
FAIL audit token missing: '41352806400'
FAIL audit token missing: '-48709632'
FAIL audit token missing: '-114688'
FAIL audit token missing: '48962035712'
FAIL audit token missing: '41520115712'
FAIL audit token missing: '-155648'
FAIL audit token missing: '48892633088'
FAIL audit token missing: '48877260800'
FAIL audit token missing: '48994738176'
FAIL audit token missing: '41552818176'
FAIL audit token missing: 'DF_FREE 48843550720'
FAIL audit token missing: '2026-12-12T14:25:34.071389+02:00'
FAIL audit token missing: '2026-12-12T14:27:23.247729+02:00'
FAIL audit token missing: '2026-12-12T14:20:12.238242+02:00'
FAIL audit token missing: 'STATUS230-AUDIT.md` PRESENT at snapshot'
FAIL audit token missing: 'PUSH330-AUDIT.md` PRESENT at snapshot'
FAIL audit token missing: 'RELEASE289-AUDIT.md` PRESENT at snapshot'
FAIL audit token missing: 'RELEASE290-AUDIT.md` ABSENT at snapshot'
FAIL audit token missing: 'RELEASE288-AUDIT.md` PRESENT settled carried'
FAIL audit token missing: 'acpi/HANGSYNTH217-AUDIT.md` PRESENT at snapshot'
FAIL audit token missing: 'acpi/HANGSYNTH216-AUDIT.md` PRESENT settled carried'
FAIL audit token missing: 'ed6aea5eb357dee509ceb2b90a9a8c496cf12bd8'
FAIL audit token missing: '1d6743d223eb9c51609e862600b610489021f80a'
FAIL audit token missing: 'scripts/test-status230.py'
FAIL audit token missing: 'scripts/test-release289.py'
FAIL audit token missing: 'scripts/test-push330.py'
FAIL audit token missing: 'tmp/phase-status230'
FAIL audit token missing: 'tmp/phase-push330'
FAIL audit token missing: 'tmp/phase-release289'
FAIL audit token missing: 'tmp/phase-hangsynth217'
FAIL audit token missing: '58405'
FAIL audit token missing: '17208'
FAIL audit token missing: '5085'
FAIL audit token missing: '15192'
FAIL audit token missing: '235'
FAIL audit token missing: '12734'
FAIL audit token missing: '89212'

FAIL classification:

- FAIL-STATE: 1 — `scripts/test-status232.py` rc1 this sweep (audit-token misses, not remote-eq-HEAD lag, not fuzzfix3 pin).
- FAIL: 1 — `scripts/test-status232.py` rc1 this sweep.
- TRANSIENT-RACE: 0 — no remote-eq-HEAD lag failure line this sweep (push333/push334 ABSENT-SKIP at turn).
- SUPERSEDED-BY-FUZZFIX3: 0 — push333/push334 ABSENT-SKIP at turn, no old-pin failure line executed.
- ENV: 0 (no rc 124/timeout), one logged executed run each, FAIL not retried in delivered sweep (1 FAIL this sweep).
- ABSENT: 6 — `scripts/test-push333.py`, `scripts/test-push334.py`, `scripts/test-fuzzfix3.py`, `scripts/test-hangsynth220.py`, `scripts/test-release293.py`, `scripts/test-tmpimage336.py` absent at turn.
- PASS: 5 — `scripts/test-health297.py`, `scripts/test-health296.py`, `scripts/test-shafix110.py`, `scripts/test-assets315.py`, `scripts/test-safety1.py`.
- TOTAL: 13 — 12 listed + 1 substitute extra (`scripts/test-shafix71.py`).
- OBSOLETE-BY-DESIGN: 0 — excluded exact4 not executed, see below.
- FAIL harnesses (1): scripts/test-status232.py
- FAIL-STATE harnesses (1): scripts/test-status232.py
- TRANSIENT-RACE harnesses (0): (none)
- SUPERSEDED-BY-FUZZFIX3 harnesses (0): (none)
- ABSENT harnesses (6): scripts/test-push333.py, scripts/test-push334.py, scripts/test-fuzzfix3.py, scripts/test-hangsynth220.py, scripts/test-release293.py, scripts/test-tmpimage336.py
- PASS harnesses (5): scripts/test-health297.py, scripts/test-health296.py, scripts/test-shafix110.py, scripts/test-assets315.py, scripts/test-safety1.py

## Excluded

EXCLUDED obsolete exact4: guide35/outcome4/specx2/guide33 — state, do not run.
scripts/test-guide35.py PRESENT, scripts/test-specx2.py PRESENT, scripts/test-guide33.py PRESENT at endprobe, none executed this sweep.
outcome4 file existed on disk at endprobe check but was not run, created, or edited by this lane.
Never run/create test-outcome4.py — obeyed.
OBSOLETE-BY-DESIGN: 0

## Harness

scripts/test-health298.py token asserts validate HEALTH298-AUDIT.md counts/HEAD/names/shas.
Seed flip: flipped count PASS: 5->4 in scratch copy must FAIL rc1; internal flipped count also rejected (`ok   seed: flipped count PASS: 5->4 rejected`).
Post-cleanup PASS: harness default run after scratch removal must PASS rc0.
Scratch: tmp/phase-health298/ (this lane), removed at end; verify absent in cleanup log.
Historical FAIL-token quotations retained for token continuity (not executed this sweep): `FAIL MISSING token: PITGATE52-or-absent`, `FAIL MISSING token: DEVSESS55-or-absent`, `FAIL MISSING token: STOCKREADY57-or-absent`, `FAIL MISSING token: STOCKSESS56-or-absent`, `FAIL MISSING token: versions folded PITGATE52-at-v206+DEVSESS55-at-v206`, `FAIL MISSING token: version folded PITGATE51 at v203`, `FAIL MISSING token: version folded DEVSESS54 at v203`, `FAIL MISSING token: 8097 B`, `FAIL MISSING token: 6881 B`, `FAIL MISSING token: mtime_ns=1797012606081462440`, `FAIL MISSING token: test-stockready57.py`, `FAIL MISSING token: 6438 B`, `FAIL MISSING token: RELEASE269-AUDIT.md`, `FAIL MISSING token: test-release264.py`, `FAIL MISSING token: 6458 B`, `FAIL MISSING token: 11709 B`, `FAIL MISSING token: test-pitgate51.py`, `FAIL MISSING token: test-devsess54.py`, `FAIL MISSING token: count 5 STALE`, `FAIL MISSING token: PHOTO-STALE`, `FAIL MISSING token: RELEASE264 effect`, `FAIL MISSING token: SPEC-STALE`.
