# HANGSYNTH55-AUDIT — hang ruled-out registry v55 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth55/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth55-*.log`.
Base: `acpi/HANGSYNTH54-AUDIT.md` PRESENT (155411 B, 1225 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D54-01 STOCKSESS7 restated
`SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`)
`STALE: 0`, restates D51-01 carried not a re-fold),
29 rows DEAD 27 LIVE 2 (registry carried), DEVICE-GATE BOOT `67108864` B
sourced size-GO thresholds all size-GO flash STOP pending same-session
device print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged at v54 (carried).
This file is a delta vs v54, not a full registry reprint: no v54 verdict
flips on boot-cause; counts carried unchanged.
v55 delta facts: PITGATE7 pending in brief, PRESENT at snapshot this lane
(8034 B, 170 lines, `scripts/test-pitgate7.py` PRESENT 7673 B,
`logs/phase-pitgate7-*` count 6, `tmp/phase-pitgate7` ABSENT = lane cleaned,
snapshot-or-absent) — folded §1 D55-01 (dump/parser gate words only):
`Flash STOP unchanged:` there, live dump 389B junk rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
flash STOP unchanged;
SHAFIX57 sibling snapshot-or-absent (ABSENT at first probe this lane,
PRESENT 5101 B, 103 lines at final snapshot, `scripts/test-shafix57.py`
ABSENT = no new harness that lane, `logs/phase-shafix57-*` count 6,
`tmp/phase-shafix57` ABSENT = lane cleaned, snapshot-or-absent) — folded
§1 D55-02 (race-closure / harness-health words only, no edit): HEALTH83
FAIL `FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'`
token quoted there classified TRANSIENT-RACE, token live count 1 at
`STATUS63-AUDIT.md:197`, untouched `scripts/test-status63.py` sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`,
harness `RESULT PASS` rc0 there, flash STOP unchanged;
HEALTH83 sibling §0-carried at snapshot (15196 B, 247 lines,
`scripts/test-health83.py` PRESENT 3402 B, `logs/phase-health83-*` count 18,
`tmp/phase-health83` ABSENT = lane cleaned, snapshot-or-absent) —
`PASS: 11` `FAIL-STATE: 1` `OBSOLETE-BY-DESIGN: 0` `TRANSIENT-RACE: 0`
`ENV: 0` `ABSENT: 1` `TOTAL: 13` there, status63 FAIL noted there
(`FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` +
`RESULT FAIL (1 fails)`, script 14054 B at prerun → 14153 B at turn/end
there), harness-health words only, no delta row for HEALTH83 itself,
no gate flip; boot-cause effect NONE on every row; flash STOP unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V55: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth55-probe.log`):
`acpi/HANGSYNTH54-AUDIT.md` is PRESENT at snapshot (155411 B, 1225 lines,
`scripts/test-hangsynth54.py` PRESENT 29655 B, `logs/phase-hangsynth54-*`
count 8, `tmp/phase-hangsynth54` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D54-01 there, DEAD 27
LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PITGATE7-AUDIT.md` is PRESENT at snapshot (8034 B, 170 lines,
`scripts/test-pitgate7.py` PRESENT 7673 B, `logs/phase-pitgate7-*` count 6,
`tmp/phase-pitgate7` ABSENT = lane cleaned, snapshot-or-absent; pending in
brief, PRESENT here) — folded §1 D55-01 (dump/parser gate words only):
`Flash STOP unchanged:` there, dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, flash STOP unchanged.
`SHAFIX57-AUDIT.md` is PRESENT at final snapshot (5101 B, 103 lines, ABSENT
at first probe this lane then PRESENT later — snapshot-or-absent successor
recheck, `scripts/test-status63.py` PRESENT 14153 B untouched sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`,
`scripts/test-shafix57.py` ABSENT = no new harness that lane,
`logs/phase-shafix57-*` count 6, `tmp/phase-shafix57` ABSENT = lane cleaned,
snapshot-or-absent) — folded §1 D55-02 (race-closure words only, no edit):
`ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH83 turn) → NO EDIT` there,
HEALTH83 FAIL token quoted there, token live at `STATUS63-AUDIT.md:197`,
harness `RESULT PASS` rc0 there, flash STOP unchanged.
`HEALTH83-AUDIT.md` is PRESENT at snapshot (15196 B, 247 lines,
`scripts/test-health83.py` PRESENT 3402 B, `logs/phase-health83-*` count 18,
`tmp/phase-health83` ABSENT = lane cleaned, snapshot-or-absent) — carried
here §0, no delta row: `PASS: 11` `FAIL-STATE: 1` `OBSOLETE-BY-DESIGN: 0`
`TRANSIENT-RACE: 0` `ENV: 0` `ABSENT: 1` `TOTAL: 13` there, status63 FAIL
noted there (`FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'`
+ `RESULT FAIL (1 fails)`), `scripts/test-push154.py` ABSENT-SKIP there
(substitute `scripts/test-stockready2.py` PASS there), HEAD
`c0e2c639188cbcc371b5e4228f37469c50739356` there, no gate flip, boot-cause
NONE; successor recheck (SHAFIX57 D55-02 classifies the FAIL TRANSIENT-RACE).

All other v54 §0 siblings (PITGATE6/DEVSESS8/PHONEREADY8/RELEASE54/
OUTCOMERC3/RELEASE53/RELEASE52/STOCKSESS7/SHAFIX56/RELEASE49/HEALTH78/
DEVSESS7/PITGATE5/SHAFIX55/STATUSRC3 and earlier carried rows) are carried
here §0 unchanged from v54 — snapshot tokens as in v54 `acpi/HANGSYNTH54-AUDIT.md`
§0, successor recheck, no gate flip, boot-cause NONE. Sibling audits live
at project root (not `acpi/`), except HANGSYNTH54 itself (base, `acpi/`).
Live checks bounded forms only: `lexists`/names + named stat sizes +
named-token reads, no img hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH54-AUDIT.md` (base, `acpi/`) | PRESENT (155411 B, 1225 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D54-01 STOCKSESS7-RESTATED-SPEC-CURRENT-81C31DB-STALE0, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no PITGATE7/SHAFIX57/HEALTH83 folded token at v54 freeze |
| `PITGATE7-AUDIT.md` (sibling, root) | PRESENT (8034 B, 170 lines) at snapshot (`scripts/test-pitgate7.py` PRESENT 7673 B, `logs/phase-pitgate7-*` count 6, `tmp/phase-pitgate7` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D55-01 — `Flash STOP unchanged:` there (dump 389B junk `size=389` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser sha MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`), dump/parser gate words only, flash STOP unchanged |
| `SHAFIX57-AUDIT.md` (sibling, root) | PRESENT at final snapshot (5101 B, 103 lines, ABSENT at first probe this lane then PRESENT later = snapshot-or-absent successor recheck, `scripts/test-status63.py` PRESENT 14153 B untouched sha `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`, `scripts/test-shafix57.py` ABSENT = no new harness that lane, `logs/phase-shafix57-*` count 6, `tmp/phase-shafix57` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D55-02 — `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH83 turn) → NO EDIT` there, race-closure words only, flash STOP unchanged |
| `HEALTH83-AUDIT.md` (sibling, root) | PRESENT (15196 B, 247 lines) at snapshot (`scripts/test-health83.py` PRESENT 3402 B, `logs/phase-health83-*` count 18, `tmp/phase-health83` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 11`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13`, status63 FAIL token `FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` + `RESULT FAIL (1 fails)` noted there, no gate flip, boot-cause NONE; successor recheck |

## 1. Delta table vs v54

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v54; the v55 delta rows add no v54 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; PITGATE7 effect is dump/parser gate
words only (D55-01, flash STOP unchanged all candidates); SHAFIX57 effect
is race-closure/harness-health words only (D55-02, flash STOP unchanged);
D54-01 carried row is STOCKSESS7 restated closure words only there;
residuals/tree NO-CHANGE on every row; harness/device effect per row.
HEALTH83 `PASS: 11` `FAIL-STATE: 1` (§0-carried, status63 FAIL noted
HEALTH83, corroboration for D55-02) adds no delta row: no verdict folded,
no gate flip, boot-cause NONE, flash STOP unchanged.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D55-01 | PITGATE7 live PIT dump + parser gate refresh (dump/parser gate words only, flash STOP unchanged all) | PITGATE7 not folded at v54 (pending in v55 brief; PITGATE6-folded `Flash STOP unchanged` 389B junk rc2 D52-01 carried is last pitgate fold at v54), no PITGATE7 folded at v54 | PITGATE7-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | `PITGATE7-AUDIT.md` PRESENT (8034 B, 170 lines at snapshot, `scripts/test-pitgate7.py` PRESENT 7673 B, `logs/phase-pitgate7-*` count 6 at snapshot, `tmp/phase-pitgate7` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, live dump `tmp/phase-flash-pit.txt` `size=389` `mtime_ns=1797012606081462440` 0 `Entry #`, Heimdall v2.2.2 `ERROR: Protocol initialisation failed!` there, parser rc2 `BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim (`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`) there, no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates there; parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) MATCH vs PITPARSE5 there; web `16384 × 4096 = 67108864` (`APPLICABLE-4096`) clears every candidate size-only there, measured-dump-governs, web PIT is not a device dump, size-GO ≠ flash-GO there; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there; full HEAD `5efe6ea39e8687e0f57edc74187e46877770c1e6` (`5efe6ea`) live git HEAD there (PITGATE7-lane snapshot, not a gate flip); stale quoted if any: `STATUS63-AUDIT.md` PRESENT at first lane-start probe there is snapshot-or-absent wording only, not a stale gate token, 0 stale gate tokens, no verdict flip; PITGATE7 effect dump/parser gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-pitgate7.py` added by PITGATE7 lane, corroborates D55-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate7.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D55-02 | SHAFIX57 test-status63 HEALTH83 race closure (race-closure/harness-health words only, flash STOP unchanged all) | SHAFIX57 not folded at v54 (no SHAFIX57 folded at v54; SHAFIX56-folded `ALREADY-RESOLVED TRANSIENT-RACE NO EDIT` D51-02 carried is last shafix fold), no SHAFIX57 folded at v54 | SHAFIX57-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT-FLASH-STOP-UNCHANGED | `SHAFIX57-AUDIT.md` PRESENT at final snapshot (5101 B, 103 lines at snapshot, ABSENT at first probe this lane then PRESENT later = snapshot-or-absent successor recheck, `scripts/test-status63.py` PRESENT 14153 B untouched, `scripts/test-shafix57.py` ABSENT = no new harness that lane, `logs/phase-shafix57-*` count 6 at snapshot, `tmp/phase-shafix57` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH83 turn) → NO EDIT` there, edited NOTHING there; HEALTH83 FAIL quoted there — `FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` there, `RESULT FAIL (1 fails)` there, `FAIL-STATE: 1` there, script 14054 B at HEALTH83 prerun → 14153 B at turn/end there, `STATUS63-AUDIT.md` 40567 B at HEALTH83 prerun/end → 40662 B completed there (stale quoted if any: that FAIL token is the quoted stale candidate there — classified TRANSIENT-RACE at HEALTH83 turn, not a live stale token, 0 live stale tokens after its 95 B mid-line insertion at `:197` (`40662-40567 = 95`), no verdict flip); live token `ea8116b0c7cec75e35359ac709abfc5e1d67835d` count 1 at `STATUS63-AUDIT.md:197` there; untouched `scripts/test-status63.py` sha256 `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db` pre/post there, `RESULT PASS` rc0 there post-fix and post-cleanup there; `HEALTH83-AUDIT.md` §0-carried corroborates there/§0 here — `PASS: 11` `FAIL-STATE: 1` `TOTAL: 13` there (HEALTH83 FAIL noted, harness-health words only); SHAFIX57 effect race-closure/no-edit words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-status63.py` untouched by SHAFIX57 lane and by this lane, corroborates D55-02; `scripts/test-shafix57.py` ABSENT), no obsolete-4/fixed-3 addition (§1a) — `test-status63.py` is not in the obsolete-4 set, not added to fixed-3, ALREADY-RESOLVED → NO EDIT (same form as SHAFIX56 D51-02 carried); device-gate effect: none in substance — flash STOP unchanged all candidates (no dump, no photo, no gate word changed by SHAFIX57 there); rollback STOP unchanged in substance (2/4 carried); device effect: none |

| D54-01 | STOCKSESS7 STOCKSESS1 §§0-5 restatement (stock-session closure words only, flash STOP unchanged all) | STOCKSESS7 folded §1 D51-01 carried at v53 (`SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) `STALE: 0` there, diff vs `a1ac6c99` empty there), no STOCKSESS7 restated at v53 | STOCKSESS7-RESTATED-SPEC-CURRENT-81C31DB-STALE0-FLASH-STOP-UNCHANGED | carried §1 D54-01 from v54 unchanged (see v54 §1 D54-01 verbatim there): `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) `STALE: 0`, diff empty, stale quoted if any: none — `No STALE token found — nothing to quote verbatim as stale.` there; boot-cause NONE; flash STOP unchanged; not re-folded as a v55 row |

Notes: PITGATE7 (D55-01) is the successor dump/parser refresh to PITGATE6
(D52-01 carried): same 389B junk dump, same `mtime_ns=1797012606081462440`,
parser rc2 `BOOT-SIZE-NOT-FOUND`, parser MATCH — a gate restatement, not a
device dump, not a GO. No operational stale token exists to quote there
(`STATUS63-AUDIT.md` PRESENT-at-first-probe at PITGATE7 is snapshot-or-absent
in-flight wording). SHAFIX57 (D55-02) is the successor race closure to
SHAFIX56 (D51-02 carried): HEALTH83 FAIL token quoted there
(`FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'`) is
classified TRANSIENT-RACE there (95 B segment at `:197` landed seconds
later, 40567 → 40662 B), token live count 1 at `STATUS63-AUDIT.md:197`,
untouched harness PASS — not stale, not obsolete. HEALTH83 (§0-carried)
`PASS: 11` `FAIL-STATE: 1` adds no delta row: no verdict folded, no gate
flip, boot-cause NONE. STOCKSESS7 (D54-01 carried) restates D51-01 only.
Flash STOP unchanged on the D55-01/D55-02 rows (junk dump governs, not
doc/harness wording) and rollback STOP unchanged in substance (CP/CSC
files still absent 2/4, carried) on every row.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by PITGATE7-folded
(§1 D55-01) / SHAFIX57-folded (§1 D55-02) / HEALTH83-PRESENT-cleaned
(§0-carried) / STOCKSESS7-restated (§1 D54-01 carried) / PHONEREADY8 /
RELEASE54 / DEVSESS8-folded / OUTCOMERC3 / RELEASE53 / PITGATE6-folded /
RELEASE52 / STOCKSESS7-folded / SHAFIX56-folded / RELEASE49 / HEALTH78 /
DEVSESS7-folded / OUTCOMERC2 / RELEASE48 / PITGATE5-folded / SHAFIX55-folded /
STATUSRC3 / STOCKSESS6-folded / DEVSESS6-folded / PHONEREADY6 / RELEASE45 /
PITGATE4-folded / RELEASE43 / STOCKSESS5-folded / STATUS51-folded /
RELEASE42 / OUTCOMERC1-folded / PHOTOREC4-landed / RELEASE41 / RELEASE40 /
DEVSESS5-landed / RELEASE38-landed / PITGATE3(carried) / RELEASE37(carried) /
RELEASE36(PRESENT-carried) — OUTCOME3 / GUIDE46 / PHOTOREC3 / RELEASE35 /
DEVSESS4 / OUTCOME2 / RELEASE34 / BISECT3 / SHAFIX52 / SHAFIX53 / RELEASE33
likewise add none, none adds or removes an obsolete harness) — health
sweeps must expect FAIL-by-design for these 4 (OBSOLETE-BY-DESIGN,
FAIL-by-design, no edit, rc1 by design):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py`.

| harness | disposition |
|---|---|
| `scripts/test-guide36.py` | FIXED — `outcome-o1-decision26` → `outcome-o1-decision27` (`DECISION-ROWS: 27`, GUIDE37 landed R27), PASS rc0 |
| `scripts/test-guide34.py` | FIXED — `bisect-present-preserved` + `outcome-r26-present-preserved`, PASS rc0 |
| `scripts/test-photoform4.py` | FIXED — TOKENS → `present 1564672 B sha256 \`10cd638f…99dd0d\`` + `(87 desc, Heap 2/1, WLAN present)`, PASS rc0 |
| `scripts/test-guide35.py` | OBSOLETE-BY-DESIGN — SNAPSHOT pre-fold-in spec (`live docs still pending-build`), superseded by `test-guide36.py`, no edit, FAIL rc1 by design |
| `scripts/test-outcome4.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS EDIT pending-build (R09FD3 STOP NEGATIVE snapshot), no edit, FAIL rc1 by design |
| `scripts/test-specx2.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS vs ASSETS3 live catalog (r09rev/boot12-fd12 ABSENT then), no edit, FAIL rc1 by design |
| `scripts/test-guide33.py` | OBSOLETE-BY-DESIGN — SNAPSHOT-CENSUS (`TOTAL-OCC: 50 / TOTAL-LINES: 43` census pin, live 53/45), no edit, FAIL rc1 by design |

Notes: Obsolete-4 set restated verbatim for v55 health sweeps (carried
from v54/v53 §1a, no change — PITGATE7-folded (D55-01) / SHAFIX57-folded
(D55-02) / HEALTH83 (§0-carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PITGATE7 disposition (D55-01) likewise adds no harness to either set
(`scripts/test-pitgate7.py` is its own lane corroboration, gate words only).
SHAFIX57 disposition (D55-02) is NO-EDIT evidence, not an addition:
`scripts/test-status63.py` ALREADY-RESOLVED rc0 untouched (sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`) — not in
the obsolete-4 set, not added to the fixed-3 set (same form as SHAFIX56
D51-02 carried; `scripts/test-shafix57.py` ABSENT).
HEALTH83-PRESENT-cleaned (§0-carried) adds none to either set
(`scripts/test-health83.py` is its own lane corroboration, harness-health
words only).
Obsolete set updated exact list (v55):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
PITGATE7 file in set, no SHAFIX57 file in set, no HEALTH83 file in set, no
STOCKSESS7-restated file in set, no PHONEREADY8 file in set, no RELEASE54
file in set, no DEVSESS8 file in set, no OUTCOMERC3 file in set, no
RELEASE53 file in set, no PITGATE6 file in set, no RELEASE52 file in set, no
STOCKSESS7 file in set, no SHAFIX56 file in set, no RELEASE49 file in set, no
HEALTH78 file in set, no DEVSESS7 file in set, no OUTCOMERC2 file in set, no
RELEASE48 file in set, no PITGATE5 file in set, no SHAFIX55 file in set, no
STATUSRC3 file in set, no STOCKSESS6 file in set, no DEVSESS6 file in set, no
PHONEREADY6 file in set, no RELEASE45 file in set, no PITGATE4 file in set, no
RELEASE43 file in set, no STOCKSESS5 file in set, no STATUS51 file in set, no
RELEASE42 file in set, no DEVSESS5 file in set, no RELEASE38 file in set, no
OUTCOMERC1 file in set, no PHOTOREC4 file in set, no RELEASE41 file in set, no
RELEASE40 file in set, no PHONEREADY4 file in set, no STOCKREADY2 file in set,
no SHAFIX54 file in set, no RELEASE37 file in set, no RELEASE36 file in set, no
PITGATE3 file in set, no OUTCOME3 file in set, no GUIDE46 file in set, no
PHOTOREC3 file in set, no RELEASE35 file in set, no DEVSESS4 file in set, no
OUTCOME2 file in set, no RELEASE34 file in set, no BISECT3 file in set, no
SHAFIX52 file in set, no SHAFIX53 file in set, no RELEASE33 file in set, no
GUIDE45 file in set) — unchanged by PITGATE7-folded / SHAFIX57-folded /
HEALTH83-PRESENT-cleaned / STOCKSESS7-restated (carried).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v54 (`READINESS-CHAIN: PASS-L5`, v54 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PITGATE7 (D55-01,
dump/parser gate words only) folds no chain link; SHAFIX57 (D55-02
carried form as race-closure/no-edit words only) and HEALTH83 (§0-carried,
harness-health words only) fold no chain link; STOCKSESS7 (D54-01 carried,
stock-session closure words only) folds no chain link; all earlier carried
rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v54), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D55-01 is dump/parser gate words;
D55-02 is race-closure/no-edit words; HEALTH83 §0-carried is harness-health
words; D54-01 carried is stock-session closure words).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via carried folds; this lane
flashes nothing. PASS-L5 (§2) is build readiness only, asset only, not a
fix, no device evidence. Device-gate blockers (both open, tokens): PIT
dump absent on host as usable dump — live file is junk (`size=389`, 389 B
junk, 0 `Entry #`, `no PIT dump on host` usable, `BOOT-SIZE-NOT-FOUND`
exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN) and photo absent
(`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion); GO iff `BOOT_bytes ≥ img_size`;
`F` unstated/unclear → STOP — do not flash on an unstated conversion.
Exit-2 fallback: `BOOT-SIZE-NOT-FOUND` exit 2, `Exit: 0 found, 2 not found`;
eyeball alone does not unlock a flash — GO needs fresh same-session
capture, print-pit rc 0, pit-parse rc 0, stated `F` next to `parsed_int`.

DEVICE-GATE restated: BOOT `67108864` size-GO all, flash STOP pending
device dump+photo (same-session device print-pit+photo). Thresholds
carried unchanged (one line each):
pristine `BOOT_bytes ≥ 1488896`; bisect `BOOT_bytes ≥ 1517568`
(smallest first-flash candidate, Stage 1); boot10-context
`BOOT_bytes ≥ 1533952`; seclog `BOOT_bytes ≥ 1542144`; 1564672-group
(boot12-fd12/r08rev/r11rev/r09rev) `BOOT_bytes ≥ 1564672` else STOP
(`PIT-BOOT-OVERSIZE`). Order is protocol order, not pure size order.
1564672 B candidates are oversize vs the 1533952 boot10 token by
+30720 B, fit UNKNOWN until same-session pit-parse. Sourced BOOT size
`67108864` B clears every threshold (also rejected 512 B candidate
`8388608` B would clear, noted rejected not applicable) — thresholds
all size-GO, size-GO only, not flash-GO.

PITGATE7 effect on this gate (D55-01): dump/parser gate words only —
live dump restated `tmp/phase-flash-pit.txt` `size=389`,
`mtime_ns=1797012606081462440` unchanged vs PITGATE6/DEVSESS8 there, 0 `Entry #`,
Heimdall v2.2.2 `ERROR: Protocol initialisation failed!` there; parser rc2
`BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim
(`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`) there,
no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates there; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5 there; `16384 × 4096 = 67108864` (`APPLICABLE-4096`)
clears all sizes arithmetically, measured-dump-governs, web PIT is not a
device dump; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there.
`STATUS63-AUDIT.md` sibling there snapshot-or-absent PRESENT at first lane-start probe there — snapshot-only, contents not folded beyond
snapshot-or-absent there, no gate flip here (`5efe6ea39e8687e0f57edc74187e46877770c1e6` (`5efe6ea`) PITGATE7-lane HEAD there). Flash STOP unchanged;
rollback STOP unchanged in substance (2/4).

SHAFIX57 effect on this gate (D55-02): race-closure/no-edit/harness-health words only —
`scripts/test-status63.py` untouched sha256
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`
pre/post there, `RESULT PASS` rc0 there; HEALTH83 FAIL token
`FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` quoted there was
TRANSIENT-RACE at its turn (`STATUS63-AUDIT.md` 40567 → 40662 B expansion
seconds later, delta 95 = mid-line segment at `:197`, token live count 1 at `:197`),
ALREADY-RESOLVED → NO EDIT, not obsolete, not a live-guard update.
Flash STOP unchanged; rollback STOP unchanged in substance.

HEALTH83 §0 effect on this gate: none in substance (`PASS: 11`, `FAIL-STATE: 1`,
`OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`, `TOTAL: 13` in
`HEALTH83-AUDIT.md`; status63 FAIL noted there — harness-health words only,
SHAFIX57 D55-02 classifies it TRANSIENT-RACE) — no gate flip.

Carried gate words unchanged in substance (v54 §3 carried): PITGATE6
D52-01 devsess8 D53-01 stocksess7 D54-01 etc. — live dump still 389 B junk,
parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown →
STOP all candidates, `67108864` arithmetic clears all, measured-dump-governs.
Measured dump governs: web PIT is not a device dump (`16384×4096`,
`BOOT_bytes=67108864`).
Flash STOP unchanged; rollback STOP unchanged in substance
(STOP-until-CP/CSC-supplied, 2/4: `CP-PRESENT: NO`, `CSC-PRESENT: NO`,
`HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, `slot readiness 2/4`,
`SUPPLY-SOURCE-FOUND` additive only, `STOP until supplied`, Odin on Windows
only, heimdall `.lz4` issue #502 `NO-EVIDENCE`, `≤ BOOT` gates `:10` bisect
1517568 B + `:37` stock boot live). Photo discriminators (form fields,
verbatim): `MemoryBaseAddress=` line visible ⇒ both GCD stages passed;
1-line `Exception at` only = SEC era, ~47-line dump ending ASSERT = DXE era.
Photo blocker token: no device photo evidence on host at snapshot, photo-gated.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 4. Live residuals v55 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V55: 4 — order CONFIRMED same as v54 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v55
delta rows are dump/parser + race-closure/harness-health facts (D55-01,
D55-02), with boot-cause NONE and device effect none; HEALTH83 §0-carried
row is harness-health words only, boot-cause NONE (D54-01 carried likewise);
none supplies device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v55 row supplies photo text; PITGATE7/SHAFIX57/HEALTH83 words are wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v55 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE7 folded restatement (D55-01) plus SHAFIX57/HEALTH83 carried rows prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v55 row adds margin evidence, no rank change without photo.

## 5. Decision tree v55 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v54 §5 / v53 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH54-AUDIT.md` §5. PITGATE7 D55-01 / SHAFIX57 D55-02 / HEALTH83 §0-carried words add no leaf and reword no leaf.

| Leaf | Path / last-line | Next action (leaf) |
|---|---|---|
| DT-01 | FD2=C frozen predecessor: `CoreInitializeMemoryServices:` only / partial glyph, no ASSERT | `FD2S-SECL` spec: seclog restore + sec_log readout bypasses FB writer; proceeds past GCD lines ⇒ §2(ii) confirmed, still frozen ⇒ not R01-internal |
| DT-02 | FD2=C exact Appendix-A ASSERT line (any DEAD-registry text verbatim) | `READBACK-SPEC` only; file line verbatim, no patch spec until readback/live discriminator resolves §2(i)/(iii) |
| DT-03 | FD2=C `Loading driver <GUID>` / `…at … <name>.efi` last | Named-driver lane spec (GUID→driver first); `FD12-NODWC3` only if last line names Xhci GUIDs |
| DT-04 | FD2=C SEC text: `Failed to Locate "DXE Heap"…` / `Failed to Configure MMU!` / `Failed to Decompress FV!` / `Failed to Load DXE Core!` / `[Sec] Hob.c` / `[Sec] MemoryInitPei.c(50)` / `[Sec] FwVol.c` | SEC-lane spec per exact text (lookup/MMU/FV/HOB-cap branches); no DxeCore or memmap patch justified |
| DT-05 | FD2=C `[EnvDxe]` text (Appendix F) | EnvDxe-lane spec owns; no memmap patch (RO2-21) |
| DT-06 | FD2=C exception dump (Appendix G) or no text after SEC banner | Exception lane: transcribe PC/ESR/FAR verbatim, no Length patch; no-text subcase ⇒ silent-window lane, `FD2S-SECL` only with sec_log plan attached |
| DT-07 | FD2=A → pristine A1 (passes, MemoryBaseAddress present) | `FD2S-SECL` spec first (R01/seclog-drop discriminator, ROWSTRIAGE outcome-A order); pristine base/build exonerated |
| DT-08 | FD2=A → pristine A2 (same hang text verbatim) | Outside-stack lane: pristine-base/build spec + `READBACK-SPEC`; photo text is prime evidence; no FD2/memmap/seclog patch justified |
| DT-09 | FD2=A → pristine different text | Appendix-A map: route to DT-01..DT-06 leaf by exact last line; do not force into A1/A2 |
| DT-10 | FD2=B → boot11 D (same Length text, same location as FD10) | Memmap-revert variant sequence (specs): `FD12-MM-R09R18` → `FD12-MM-R11OFF` → `FD12-MM-R08OFF+R09R18` → `FD12-MM-FULLREV`; backups `FD12-MM-R12OFF`, `FD12-MM-R14OFF`; `FD12-MP-FLOOR` only if last line is verbatim `:529` |
| DT-11 | FD2=B → boot11 D-later, last line names XhciDxe/XhciPciEmulation dispatch | `FD12-NODWC3` revert spec (drop Xhci pair from DXE.inc/APRIORI.inc); merged8 ACPI still later, not suspect here |
| DT-12 | FD2=B → boot11 D-later, other `Loading driver` last | Named-driver lane spec for that driver; no memmap/DWC3 patch without the name |
| DT-13 | FD2=B → boot11 D-different (different pre-DxeCore text/no text) | Appendix-A map: treat as C, route to DT-01..DT-06 by exact last line; do not call it D |
| DT-14 | FD2=B → boot11 passes DxeCore and DWC3 dispatch (no D hang) | boot12 = FD11-stack pack spec as-is (no FD12 patch); next-stage photo protocol, post-DxeCore/merged8 lane owns any later hang |

Tree-leaf count statement: TREE-LEAVES: 14 (DT-01..DT-14 above, count 14,
14 leaves unchanged). D55-01/D55-02 words add no new asset and reword no
leaf; HEALTH83 §0-carried words likewise; D54-01 carried words likewise;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6 + PITGATE7-dump/parser-words (D55-01) + SHAFIX57-racewords (D55-02) + HEALTH83-healthwords (§0-carried, status63 FAIL noted) + carried v54 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v54 §6 unchanged
(DEVSESS1 §§0-6 `SPEC-CURRENT`, STOCKSESS1 §§0-5 `SPEC-CURRENT` `STALE: 0`,
rollback STOP-until-CP/CSC-supplied 2/4, Odin on Windows only, #502
`NO-EVIDENCE`).

1. **Preconditions + Download mode (§0).** SM-A715F only, battery ≥50%,
   USB data cable, bootloader already unlocked; Phone off → Volume Down +
   Power → Download Mode screen; any other screen → STOP. Tool sanity:
   `adb --version` + `heimdall version` (`adb absent expected` gloss).
   Sha verify bisect img (1517568 B) else STOP.
2. **detect + print-pit (same session).** `heimdall detect` positive only,
   else STOP; fresh `heimdall print-pit > tmp/phase-flash-pit.txt` rc 0
   with `--- Entry #` lines — else STOP, never reuse old pit file
   (live file now PITGATE7 `size=389` junk, 0 `Entry #`).
3. **pit-parse gate (§2).** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`;
   rc0 prints `parsed_int` (rc2 = `BOOT-SIZE-NOT-FOUND` → STOP). State
   `F = 4096` (`APPLICABLE-4096`) + `BOOT_bytes = parsed_int × F` next to
   `parsed_int`, compare thresholds (≥1488896 / ≥1517568 / ≥1533952 /
   ≥1542144 / ≥1564672) else STOP. Measured dump governs: web `67108864`
   size-GO only, never flash-GO (`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`).
4. **Flash candidate order (§4).** Stage 1 bisect first, one flash at a
   time, stop+report between stages; outcome A → pristine/seclog,
   B → boot11 → memmaprev sequence `R08→R11→R09`; FD12 Stage-3 late.
   Rollback words only: `slot readiness 2/4`, `CP-PRESENT: NO`,
   `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   `user download same-package needed`, `SUPPLY-SOURCE-FOUND`,
   `STOP until supplied`, `STOP-until-CP/CSC-supplied`, Odin on Windows
   only, #502 `NO-EVIDENCE`.
5. **Photo intake (§5).** Whole screen frozen frame, transcribe
   hex-verbatim, one `PHOTO-INTAKE.md` form per flash+boot: §1 record,
   §2 (`MemoryBaseAddress=`, `Exception at` SEC/DXE), §3 outcome class.
   Abort branches (parser rc2, heimdall rc≠0, `PIT-BOOT-OVERSIZE`,
   `F` unknown, sha mismatch) are STOP.

D55 effects on this whole sequence: PITGATE7 (D55-01) dump/parser gate
words only (`size=389` junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
parser sha MATCH, `mtime_ns=1797012606081462440`, web `16384 × 4096 = 67108864`
size-GO only, measured-dump-governs, gate line verbatim
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`); flash
STOP unchanged all candidates. SHAFIX57 (D55-02) race-closure/harness-health
words only (`scripts/test-status63.py` untouched sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`,
HEALTH83 FAIL token `ea8116b0c7cec75e35359ac709abfc5e1d67835d` TRANSIENT-RACE,
token live count 1 at `STATUS63-AUDIT.md:197`, `RESULT PASS` rc0,
ALREADY-RESOLVED → NO EDIT, `FAIL-STATE: 1`); flash STOP unchanged.
HEALTH83 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no
sequence step and no gate flip (`PASS: 11`, `FAIL-STATE: 1`, `TOTAL: 13`
there, status63 FAIL noted there); rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth55.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D55 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D55-01 PITGATE7 `Flash STOP unchanged:` + 389B junk rc2
  `BOOT-SIZE-NOT-FOUND` + no `parsed_int` + parser MATCH
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  `test-pitgate7.py` present; D55-02 SHAFIX57 `ALREADY-RESOLVED` +
  `TRANSIENT-RACE` + `NO EDIT` + HEALTH83 FAIL token
  `FAIL audit token missing: 'ea8116b0c7cec75e35359ac709abfc5e1d67835d'` +
  `RESULT FAIL (1 fails)` + `FAIL-STATE: 1` + token live count 1 at
  `STATUS63-AUDIT.md:197` + `test-status63.py` untouched sha
  `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db` +
  `scripts/test-shafix57.py` ABSENT),
  HEALTH83 §0-carried tokens (`PASS: 11`, `FAIL-STATE: 1`,
  `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 1`,
  `TOTAL: 13`, status63 FAIL noted),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87ce…` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; PITGATE7/SHAFIX57/HEALTH83 are evidence
  in §1a, not additions), residual count + rank order (confirm/no-reorder
  vs v54), tree-leaf count (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines
  verbatim vs `acpi/HANGSYNTH54-AUDIT.md` §5), live bounded checks
  (PITGATE7/SHAFIX57/HEALTH83 tokens live, test-status63.py sha,
  dump 389B, parser sha, PHONE/STOCK forms carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth55/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth55/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth55-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth55.py`,
`logs/phase-hangsynth55-*.log`. No git ops, no builds, no QEMU.
