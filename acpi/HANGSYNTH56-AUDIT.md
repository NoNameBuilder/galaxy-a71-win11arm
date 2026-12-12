# HANGSYNTH56-AUDIT — hang ruled-out registry v56 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth56/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth56-*.log`.
Base: `acpi/HANGSYNTH55-AUDIT.md` PRESENT (40367 B, 461 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (D55-01 PITGATE7-folded
`Flash STOP unchanged:` 389B junk rc2 `BOOT-SIZE-NOT-FOUND` parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
D55-02 SHAFIX57-folded `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH83 turn) → NO EDIT`),
29 rows DEAD 27 LIVE 2 (registry carried), DEVICE-GATE BOOT `67108864` B
sourced size-GO thresholds all size-GO flash STOP pending same-session
device print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged at v55 (carried).
This file is a delta vs v55, not a full registry reprint: no v55 verdict
flips on boot-cause; counts carried unchanged.
v56 delta facts: DEVSESS9 pending in brief, PRESENT at snapshot this lane
(18365 B, 135 lines, `scripts/test-devsess9.py` PRESENT 4619 B,
`logs/phase-devsess9-*` count 6, `tmp/phase-devsess9` ABSENT = lane cleaned,
snapshot-or-absent) — folded §1 D56-01 (closure words only):
`SPEC-CURRENT` @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`)
there, 0 stale DEVSESS1 core tokens, spec-ready ≠ executed, live dump 389B
junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
flash STOP unchanged; STATUSRC1 pending in brief, PRESENT at snapshot
this lane (5435 B, 107 lines, `scripts/test-statusrc1.py` PRESENT 1451 B,
`logs/phase-statusrc1-*` count 8, `tmp/phase-statusrc1` ABSENT = lane
cleaned, snapshot-or-absent) — folded §1 D56-02 (closure words only, no
edit): verdict `STATUS63-CURRENT` there, fresh `scripts/test-status63.py`
rc0 `RESULT PASS` there, token
`ea8116b0c7cec75e35359ac709abfc5e1d67835d` live count 1 at
`STATUS63-AUDIT.md:197` there, untouched harness sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`,
flash STOP unchanged; RELEASE56 pending in brief, PRESENT at snapshot
this lane (32393 B, 289 lines, `scripts/test-release56.py` PRESENT
21571 B, `logs/phase-release56-*` count 5, `tmp/phase-release56` ABSENT =
lane cleaned, snapshot-or-absent) — folded §1 D56-03 (pending-words only):
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (form as found there, not folded
as a chain flip here), STOCKSESS8 `SPEC-CURRENT`
@`c0e2c639188cbcc371b5e4228f37469c50739356` short `c0e2c63` `STALE: 0`
there, STOCKREADY7 `RUNBOOK-CURRENT` `STALE: 0` there, STATUS64 snapshot
there, live dump still 389 B junk rc2, flash STOP unchanged;
boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V56: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth56-probe.log`):
`acpi/HANGSYNTH55-AUDIT.md` is PRESENT at snapshot (40367 B, 461 lines,
`scripts/test-hangsynth55.py` PRESENT 15740 B, `logs/phase-hangsynth55-*`
count 6, `tmp/phase-hangsynth55` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D55-01/D55-02 there,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS9-AUDIT.md` is PRESENT at snapshot (18365 B, 135 lines,
`scripts/test-devsess9.py` PRESENT 4619 B, `logs/phase-devsess9-*` count 6,
`tmp/phase-devsess9` ABSENT = lane cleaned, snapshot-or-absent; pending in
brief, PRESENT here) — folded §1 D56-01 (closure words only):
`SPEC-CURRENT` @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`)
there, 0 stale, dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND`, flash STOP unchanged.
`STATUSRC1-AUDIT.md` is PRESENT at snapshot (5435 B, 107 lines,
`scripts/test-statusrc1.py` PRESENT 1451 B, `logs/phase-statusrc1-*` count 8,
`tmp/phase-statusrc1` ABSENT = lane cleaned, snapshot-or-absent; pending in
brief, PRESENT here) — folded §1 D56-02 (closure words only, no edit):
`STATUS63-CURRENT` there, `RESULT PASS` rc0 there on
`scripts/test-status63.py`, token live at `STATUS63-AUDIT.md:197` there,
flash STOP unchanged.
`RELEASE56-AUDIT.md` is PRESENT at snapshot (32393 B, 289 lines,
`scripts/test-release56.py` PRESENT 21571 B, `logs/phase-release56-*` count 5,
`tmp/phase-release56` ABSENT = lane cleaned, snapshot-or-absent; pending in
brief, PRESENT here) — folded §1 D56-03 (pending-words only):
`PASS: 0 BLOCKED: 7` `CHANGED: 0` `UNCHANGED: 7` there,
`READINESS-CHAIN: PRESENT-L1-L5` there, flash STOP unchanged.
All other v55 §0 siblings (PITGATE7/SHAFIX57/HEALTH83/PITGATE6/DEVSESS8/
PHONEREADY8/RELEASE54/OUTCOMERC3/RELEASE53/RELEASE52/STOCKSESS7/SHAFIX56/
RELEASE49/HEALTH78/DEVSESS7/PITGATE5/SHAFIX55/STATUSRC3 and earlier carried
rows) are carried here §0 unchanged from v55 — snapshot tokens as in v55
`acpi/HANGSYNTH55-AUDIT.md` §0, successor recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH55
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH55-AUDIT.md` (base, `acpi/`) | PRESENT (40367 B, 461 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D55-01 PITGATE7-FOLDED-FLASH-STOP-UNCHANGED, D55-02 SHAFIX57-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS9/STATUSRC1/RELEASE56 folded token at v55 freeze |
| `DEVSESS9-AUDIT.md` (sibling, root) | PRESENT (18365 B, 135 lines) at snapshot (`scripts/test-devsess9.py` PRESENT 4619 B, `logs/phase-devsess9-*` count 6, `tmp/phase-devsess9` ABSENT = lane cleaned, snapshot-or-absent; pending in brief, PRESENT here): verdict folded §1 D56-01 — `SPEC-CURRENT` @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`) there (0 stale DEVSESS1 core tokens, spec-ready ≠ executed, PITGATE7 dump 389B rc2 `BOOT-SIZE-NOT-FOUND` parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`), closure words only, flash STOP unchanged |
| `STATUSRC1-AUDIT.md` (sibling, root) | PRESENT (5435 B, 107 lines) at snapshot (`scripts/test-statusrc1.py` PRESENT 1451 B, `logs/phase-statusrc1-*` count 8, `tmp/phase-statusrc1` ABSENT = lane cleaned, snapshot-or-absent; pending in brief, PRESENT here): verdict folded §1 D56-02 — `STATUS63-CURRENT` there, fresh `scripts/test-status63.py` rc0 `RESULT PASS` there (untouched sha `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`, token `ea8116b0c7cec75e35359ac709abfc5e1d67835d` count 1 at `STATUS63-AUDIT.md:197`), closure words only, flash STOP unchanged |
| `RELEASE56-AUDIT.md` (sibling, root) | PRESENT (32393 B, 289 lines) at snapshot (`scripts/test-release56.py` PRESENT 21571 B, `logs/phase-release56-*` count 5, `tmp/phase-release56` ABSENT = lane cleaned, snapshot-or-absent; pending in brief, PRESENT here): verdict folded §1 D56-03 — `PASS: 0 BLOCKED: 7` `CHANGED: 0` `UNCHANGED: 7` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, STOCKSESS8 `SPEC-CURRENT` @`c0e2c639188cbcc371b5e4228f37469c50739356` there, pending-words only, flash STOP unchanged |

## 1. Delta table vs v55

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v55; the v56 delta rows add no v55 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS9 effect is closure words
only (D56-01, flash STOP unchanged all candidates); STATUSRC1 effect is
closure/harness-health words only (D56-02, flash STOP unchanged);
RELEASE56 effect is pending-gate words only (D56-03, flash STOP unchanged);
D55-01/D55-02 carried rows are PITGATE7 dump/parser + SHAFIX57 race-closure
words only there; residuals/tree NO-CHANGE on every row; harness/device
effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D56-01 | DEVSESS9 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS9 not folded at v55 (pending in v56 brief; DEVSESS8-folded `SPEC-CURRENT` @`5697ab0` D53-01 carried is last devsess fold at v55), no DEVSESS9 folded at v55 | DEVSESS9-FOLDED-SPEC-CURRENT-9C16C74-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS9-AUDIT.md` PRESENT (18365 B, 135 lines at snapshot, `scripts/test-devsess9.py` PRESENT 4619 B, `logs/phase-devsess9-*` count 6 at snapshot, `tmp/phase-devsess9` ABSENT = lane cleaned, snapshot-or-absent; pending in brief, PRESENT here): verdict quoted — `SPEC-CURRENT` @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`) there, `0 stale DEVSESS1 core tokens` there, `STALE: 0` in substance there (SPEC-CURRENT form as found: `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens), since DEVSESS8 (`5697ab0`) DEVSESS1 core diff empty there, PITGATE7 landed @`5efe6ea` there (`5efe6ea39e8687e0f57edc74187e46877770c1e6` (`5efe6ea`)); execution gated there — spec-ready ≠ executed, live dump still 389B junk `size=389`-class there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, no `parsed_int`, `BOOT_bytes` unknown → STOP all there; live re-stat `mtime_ns=1797012606081462440` identical there, 0 `Entry #` there; parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) MATCH vs PITPARSE5/PITGATE7 there; gate thresholds `1488896`/`1517568`/`1533952`/`1542144`/`1564672` + `67108864` + `16384 × 4096 = 67108864` restated there, `APPLICABLE-4096` there, gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there; stale quoted if any: `is **not` + `present locally yet**` ABSENT there (count 0, replaced by `present locally now (5853721210 B)` there, ruled RESOLVED there, NOT a DEVSESS1 token) and `It is not present locally yet` ABSENT there (count 0 there) — 0 stale DEVSESS1 core tokens, verdict `SPEC-CURRENT` not `SPEC-STALE` there, no verdict flip; DEVSESS9 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-devsess9.py` added by DEVSESS9 lane, corroborates D56-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess9.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D56-02 | STATUSRC1 STATUS63 audit+harness re-validation post SHAFIX57 (closure/harness-health words only, flash STOP unchanged all) | STATUSRC1 not folded at v55 (no STATUSRC1 folded at v55; SHAFIX57-folded `ALREADY-RESOLVED TRANSIENT-RACE NO EDIT` D55-02 carried is last statusrc/shafix fold at v55), no STATUSRC1 folded at v55 | STATUSRC1-FOLDED-STATUS63-CURRENT-RESULT-PASS-NO-EDIT-FLASH-STOP-UNCHANGED | `STATUSRC1-AUDIT.md` PRESENT (5435 B, 107 lines at snapshot, `scripts/test-statusrc1.py` PRESENT 1451 B, `logs/phase-statusrc1-*` count 8 at snapshot, `tmp/phase-statusrc1` ABSENT = lane cleaned, snapshot-or-absent; pending in brief, PRESENT here): verdict quoted — `STATUS63-CURRENT` there, NO edits to `STATUS63-AUDIT.md` / `scripts/test-status63.py` there; fresh run there `scripts/test-status63.py` rc0 `RESULT PASS` there (log tail `DL_CP_CSC_DXB1_COUNT=0` / `RESULT PASS` there, no FAIL line there); token `ea8116b0c7cec75e35359ac709abfc5e1d67835d` count 1 at `STATUS63-AUDIT.md:197` there (`token_in_line197 True count 1` there), `STATUS63` 40662 B there, harness 14153 B there sha256 `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db` untouched there (same sha as SHAFIX57 D55-02 carried); `SLOT-ORDER-PROVEN` token present there; stale quoted if any: `Stale list: (none)` there, HEAD `c0e2c639188cbcc371b5e4228f37469c50739356` short `c0e2c639`/`c0e2c63` frozen at STATUS63 there vs live `9c16c7472f13bdea40eab67cb9bec95db2085b72` there — snapshot-not-stale there, 0 stale tokens, no verdict flip; `STATUS64-AUDIT.md` PRESENT 42022 B there snapshot-or-absent there (successor recheck, not folded into STATUS63 there); STATUSRC1 effect closure/no-edit words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-status63.py` untouched by STATUSRC1 lane and by this lane, corroborates D56-02; `scripts/test-statusrc1.py` is STATUSRC1-lane corroboration), no obsolete-4/fixed-3 addition (§1a) — `test-status63.py` is not in the obsolete-4 set, not added to fixed-3; device-gate effect: none in substance — flash STOP unchanged all candidates (no dump, no photo, no gate word changed by STATUSRC1 there); rollback STOP unchanged in substance (2/4 carried); device effect: none |
| D56-03 | RELEASE56 v0.2.0-alpha gate-state delta since RELEASE55 (pending-gate words only, flash STOP unchanged all) | RELEASE56 not folded at v55 (no RELEASE56 folded at v55; RELEASE55-carried `PASS: 0 BLOCKED: 7` unchanged gates is last release fold at v55), no RELEASE56 folded at v55 | RELEASE56-FOLDED-PASS0-BLOCKED7-CHANGED0-UNCHANGED7-FLASH-STOP-UNCHANGED | `RELEASE56-AUDIT.md` PRESENT (32393 B, 289 lines at snapshot, `scripts/test-release56.py` PRESENT 21571 B, `logs/phase-release56-*` count 5 at snapshot, `tmp/phase-release56` ABSENT = lane cleaned, snapshot-or-absent; pending in brief, PRESENT here): verdict quoted — `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there, `UNCHANGED: 7` there, `BLOCKER-REFINED: 0` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there (form as found there), `CHAIN-STATE-CHANGED: 0` there; STOCKSESS8 there `SPEC-CURRENT` @`c0e2c639188cbcc371b5e4228f37469c50739356` short `c0e2c63` `STALE: 0` there (10629 B 115 lines there), STOCKREADY7 there `RUNBOOK-CURRENT` `STALE: 0` there (7851 B 103 lines there), STATUS64 there PRESENT 42022 B 538 lines snapshot-or-absent there — all evidence words only there, no dump/photo/patch/doc edit folded there; G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` there, live dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND` there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` MATCH-class there, `67108864`/`16384`/`APPLICABLE-4096` wording only there, spec ≠ dump there; tag `v0.1.0-alpha` only there, `v0.2.0-alpha-absent` token there; stale quoted if any: `stock AP is absent` count 1 in TEST-GUIDE there is carried guide-state there, not a new stale gate token at v56 — 0 new stale tokens, no verdict flip (all 7 gates UNCHANGED there); RELEASE56 effect pending-gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-release56.py` added by RELEASE56 lane, corroborates D56-03), no obsolete-4/fixed-3 addition (§1a) — `test-release56.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (no real dump, no photo, no gate flip there; `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining there); rollback STOP unchanged in substance (2/4 carried); device effect: none |

| D55-01 | PITGATE7 live PIT dump + parser gate refresh (dump/parser gate words only, flash STOP unchanged all) | PITGATE7 not folded at v54 (pending in v55 brief), no PITGATE7 folded at v54 | PITGATE7-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | carried §1 D55-01 from v55 unchanged (see v55 §1 D55-01 verbatim there): `Flash STOP unchanged:` there, live dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`; boot-cause NONE; flash STOP unchanged; not re-folded as a v56 row |
| D55-02 | SHAFIX57 test-status63 HEALTH83 race closure (race-closure/harness-health words only, flash STOP unchanged all) | SHAFIX57 not folded at v54 (no SHAFIX57 folded at v54), no SHAFIX57 folded at v54 | SHAFIX57-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT-FLASH-STOP-UNCHANGED | carried §1 D55-02 from v55 unchanged (see v55 §1 D55-02 verbatim there): `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH83 turn) → NO EDIT` there, token live count 1 at `STATUS63-AUDIT.md:197` there, `RESULT PASS` rc0 there; boot-cause NONE; flash STOP unchanged; not re-folded as a v56 row (STATUSRC1 D56-02 is its successor re-validation) |

Notes: DEVSESS9 (D56-01) is the successor closure to DEVSESS8 carried:
DEVSESS1 §§0-6 re-validated `SPEC-CURRENT` at `9c16c74`, 0 stale core
tokens; quoted stale candidates (`is **not` + `present locally yet**`,
`It is not present locally yet`) are ABSENT live and were never DEVSESS1
tokens — spec-ready ≠ executed, dump still 389B junk rc2. STATUSRC1
(D56-02) is the successor re-validation to SHAFIX57 (D55-02 carried):
`STATUS63-CURRENT`, fresh harness `RESULT PASS` rc0, token count 1 at
`:197`, frozen HEAD `c0e2c63` vs live `9c16c74` is snapshot-not-stale,
`Stale list: (none)` — not stale, not obsolete. RELEASE56 (D56-03) is the
successor pending-gate restatement to RELEASE55 carried: `PASS: 0 BLOCKED: 7`
`CHANGED: 0` `UNCHANGED: 7`, chain form `PRESENT-L1-L5` there, all gates
evidence-words-only — no flip, no new dump/photo/patch. Flash STOP
unchanged on the D56-01/D56-02/D56-03 rows (junk dump governs, not
doc/harness wording) and rollback STOP unchanged in substance (CP/CSC
files still absent 2/4, carried) on every row.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by DEVSESS9-folded
(§1 D56-01) / STATUSRC1-folded (§1 D56-02) / RELEASE56-folded (§1 D56-03) /
PITGATE7-folded (§1 D55-01 carried) / SHAFIX57-folded (§1 D55-02 carried) /
HEALTH83-PRESENT-cleaned (§0-carried) / STOCKSESS7-restated / PHONEREADY8 /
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

Notes: Obsolete-4 set restated verbatim for v56 health sweeps (carried
from v55/v54 §1a, no change — DEVSESS9-folded (D56-01) / STATUSRC1-folded
(D56-02) / RELEASE56-folded (D56-03) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
DEVSESS9 disposition (D56-01) likewise adds no harness to either set
(`scripts/test-devsess9.py` is its own lane corroboration, closure words only).
STATUSRC1 disposition (D56-02) is NO-EDIT evidence, not an addition:
`scripts/test-status63.py` `STATUS63-CURRENT` rc0 untouched (sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`) — not in
the obsolete-4 set, not added to the fixed-3 set (same form as SHAFIX57
D55-02 carried; `scripts/test-statusrc1.py` is STATUSRC1-lane corroboration).
RELEASE56 disposition (D56-03) likewise adds no harness to either set
(`scripts/test-release56.py` is its own lane corroboration, pending words only).
PITGATE7/SHAFIX57 dispositions (D55-01/D55-02 carried) likewise add none.
Obsolete set updated exact list (v56):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
DEVSESS9 file in set, no STATUSRC1 file in set, no RELEASE56 file in set, no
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
GUIDE45 file in set) — unchanged by DEVSESS9-folded / STATUSRC1-folded /
RELEASE56-folded / PITGATE7-folded / SHAFIX57-folded (carried).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v55 (`READINESS-CHAIN: PASS-L5`, v55 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS9 (D56-01,
closure words only) folds no chain link; STATUSRC1 (D56-02,
closure/no-edit words only) and RELEASE56 (D56-03, pending-gate words only,
chain form `PRESENT-L1-L5` there noted §1) fold no chain link here;
PITGATE7/SHAFIX57 (D55-01/D55-02 carried) likewise fold no chain link;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v55), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D56-01 is DEVSESS1 closure words;
D56-02 is STATUS63 closure/no-edit words; D56-03 is release pending-gate
words; D55-01/D55-02 carried likewise).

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

DEVSESS9 effect on this gate (D56-01): DEVSESS1 §§0-6 closure words only —
`SPEC-CURRENT` @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`) there,
0 stale there; live dump restated 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`
there, no `parsed_int`, `BOOT_bytes` unknown → STOP all there; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH there; live re-stat `mtime_ns=1797012606081462440` there,
0 `Entry #` there; `16384 × 4096 = 67108864` (`APPLICABLE-4096`) there,
measured-dump-governs, web PIT is not a device dump; spec-ready ≠ executed
there; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there.
Flash STOP unchanged; rollback STOP unchanged in substance (2/4).

STATUSRC1 effect on this gate (D56-02): closure/no-edit/harness-health
words only — `STATUS63-CURRENT` there, `scripts/test-status63.py` untouched
sha256 `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`,
fresh `RESULT PASS` rc0 there, token `ea8116b0c7cec75e35359ac709abfc5e1d67835d`
count 1 at `STATUS63-AUDIT.md:197` there, `SLOT-ORDER-PROVEN` there,
`Stale list: (none)` there — no dump, no photo, no gate word changed.
Flash STOP unchanged; rollback STOP unchanged in substance.

RELEASE56 effect on this gate (D56-03): pending-gate words only —
`PASS: 0 BLOCKED: 7` `CHANGED: 0` `UNCHANGED: 7` there, chain
`READINESS-CHAIN: PRESENT-L1-L5` there, G3 remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE` there, live dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`
there, STOCKSESS8 `SPEC-CURRENT` @`c0e2c639188cbcc371b5e4228f37469c50739356`
there, STOCKREADY7 `RUNBOOK-CURRENT` there, STATUS64 snapshot there —
evidence words only, no gate flip there.
Flash STOP unchanged; rollback STOP unchanged in substance.

Carried gate words unchanged in substance (v55 §3 carried): PITGATE7
D55-01 / SHAFIX57 D55-02 / PITGATE6 D52-01 devsess8 D53-01 stocksess7
D54-01 etc. — live dump still 389 B junk,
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

## 4. Live residuals v56 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V56: 4 — order CONFIRMED same as v55 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v56
delta rows are closure/pending-gate facts (D56-01, D56-02, D56-03), with
boot-cause NONE and device effect none; D55-01/D55-02 carried rows likewise
dump/parser + race-closure words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v56 row supplies photo text; DEVSESS9/STATUSRC1/RELEASE56 words are wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v56 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS9 folded closure (D56-01) plus STATUSRC1/RELEASE56 carried rows prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v56 row adds margin evidence, no rank change without photo.

## 5. Decision tree v56 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v55 §5 / v54 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH55-AUDIT.md` §5. DEVSESS9 D56-01 / STATUSRC1 D56-02 / RELEASE56 D56-03 words add no leaf and reword no leaf.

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
14 leaves unchanged). D56-01/D56-02/D56-03 words add no new asset and reword no
leaf; D55-01/D55-02 carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6 re-validated DEVSESS9 (D56-01) + STATUSRC1-closurewords (D56-02) + RELEASE56-pendingwords (D56-03) + carried v55 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v55 §6 unchanged
(DEVSESS1 §§0-6 `SPEC-CURRENT`, DEVSESS9 re-validates `SPEC-CURRENT`
@`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`) there, STOCKSESS1
§§0-5 `SPEC-CURRENT` `STALE: 0`, rollback STOP-until-CP/CSC-supplied 2/4,
Odin on Windows only, #502 `NO-EVIDENCE`).

1. **Preconditions + Download mode (§0).** SM-A715F only, battery ≥50%,
   USB data cable, bootloader already unlocked; Phone off → Volume Down +
   Power → Download Mode screen; any other screen → STOP. Tool sanity:
   `adb --version` + `heimdall version` (`adb absent expected` gloss).
   Sha verify bisect img (1517568 B) else STOP.
2. **detect + print-pit (same session).** `heimdall detect` positive only,
   else STOP; fresh `heimdall print-pit > tmp/phase-flash-pit.txt` rc 0
   with `--- Entry #` lines — else STOP, never reuse old pit file
   (live file now 389B junk `size=389`, 0 `Entry #`).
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

D56 effects on this whole sequence: DEVSESS9 (D56-01) closure words only
(`SPEC-CURRENT` @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`),
0 stale, spec-ready ≠ executed, 389B junk rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`, parser sha MATCH, `mtime_ns=1797012606081462440`,
web `16384 × 4096 = 67108864` size-GO only, measured-dump-governs,
gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.`);
flash STOP unchanged all candidates. STATUSRC1 (D56-02) closure/no-edit
words only (`STATUS63-CURRENT`, `scripts/test-status63.py` untouched sha
`118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`,
token `ea8116b0c7cec75e35359ac709abfc5e1d67835d` count 1 at
`STATUS63-AUDIT.md:197`, `SLOT-ORDER-PROVEN`, `RESULT PASS` rc0,
`Stale list: (none)`); flash STOP unchanged. RELEASE56 (D56-03)
pending-gate words only (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
`UNCHANGED: 7`, `READINESS-CHAIN: PRESENT-L1-L5` there form, G3
`G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining, STOCKSESS8
`SPEC-CURRENT` @`c0e2c639188cbcc371b5e4228f37469c50739356` there);
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth56.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (3) + sequential D56 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D56-01 DEVSESS9 `SPEC-CURRENT`
  @`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`) + 0 stale +
  389B junk rc2 `BOOT-SIZE-NOT-FOUND` + no `parsed_int` + parser MATCH
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  stale quoted `present locally yet` ABSENT + `test-devsess9.py` present;
  D56-02 STATUSRC1 `STATUS63-CURRENT` + `RESULT PASS` + token live count 1 at
  `STATUS63-AUDIT.md:197` + `SLOT-ORDER-PROVEN` + `Stale list: (none)` +
  `test-status63.py` untouched sha
  `118082189bb508fc4537147a32cbeaa7abb2ed5a223ada12a52d9eb55825a5db`;
  D56-03 RELEASE56 `PASS: 0 BLOCKED: 7` + `CHANGED: 0` + `UNCHANGED: 7` +
  `READINESS-CHAIN: PRESENT-L1-L5` form + `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE` + STOCKSESS8 `SPEC-CURRENT`
  @`c0e2c639188cbcc371b5e4228f37469c50739356` + `RUNBOOK-CURRENT` +
  `test-release56.py` present),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87ce…` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS9/STATUSRC1/RELEASE56 are evidence
  in §1a, not additions), residual count + rank order (confirm/no-reorder
  vs v55), tree-leaf count (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines
  verbatim vs `acpi/HANGSYNTH55-AUDIT.md` §5), live bounded checks
  (DEVSESS9/STATUSRC1/RELEASE56 tokens live, test-status63.py sha,
  dump 389B, parser sha, PHONE/STOCK forms carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth56/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth56/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth56-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth56.py`,
`logs/phase-hangsynth56-*.log`. No git ops, no builds, no QEMU.
