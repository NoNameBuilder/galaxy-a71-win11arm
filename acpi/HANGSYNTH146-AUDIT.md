# HANGSYNTH146-AUDIT — hang ruled-out registry v146 delta update (host-only docs, PHOTOREC33 folded closure-only)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth146/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth146-*.log`.
Base: `acpi/HANGSYNTH145-AUDIT.md` PRESENT at snapshot (49171 B, 343 lines, `scripts/test-hangsynth145.py` PRESENT 12304 B, `logs/phase-hangsynth145-*` count 6, `tmp/phase-hangsynth145` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (PITGATE32 folded D145-01 there + DEVSESS35 folded D145-02 there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v145
(carried, PITGATE32+DEVSESS35 folded v145 there; STOCKREADY37+STOCKSESS35 folded v144 carried there; PHOTOREC32+PHONEREADY34 folded v143 carried there; DEVSESS34 folded v142 carried there; PITGATE31 folded v141 carried there).
This file is a delta vs v145, not a full registry reprint: no v145 verdict
flips on boot-cause; counts carried unchanged.
v146 delta facts: PHOTOREC33 now present landed post-v145 snapshot (PHOTOREC33 successor to PHOTOREC32 folded v143); fold newest photorec closure words;
versions folded (PHOTOREC33 PHOTO-CURRENT; flash STOP unchanged; stale quoted if any);
PHOTOREC33 sibling snapshot-or-absent this lane: `PHOTOREC33-AUDIT.md` PRESENT at snapshot (12519 B, 138 lines, `scripts/test-photorec33.py` PRESENT 7642 B, `logs/phase-photorec33-*` count 6, `tmp/phase-photorec33` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`), folded v146 D146-01 (newest photorec present at v146 snapshot; PHOTOREC33 not folded at v145 there, PHOTOREC32 folded v143 D143-01 carried there, so this is a new fold at v146):
`PHOTO-CURRENT` there, `0 stale tokens in PHOTO-INTAKE.md` there, `PHOTO-INTAKE.md` 48 lines there, sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, unchanged since PHOTOREC32 there, `OUTCOME-CURRENT` there R01–R27 there, DEVSESS35 `SPEC-CURRENT` there @ `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there (short `159c2d4` there), HEAD at probe `9e44f179874847c369589714d11e4745a37d5726` there (short `9e44f17` there), `BOOT-SIZE-NOT-FOUND` there, `MemoryBaseAddress=` there, `Exception at` there, `SEC era` there, `DXE era` there, `47-line` there, `67108864` there web-only correctly absent in PHOTO-INTAKE there, 2 MISSING gaps-not-stale there (no dedicated fd12 §5 field there, no standalone `(A1)` label there), Not `PHOTO-STALE` there, closure words only;
stale quoted if any: count 7 `STALE` there, count 12 `stale` there, quoted verbatim there — No STALE item live against `PHOTO-INTAKE.md` there;
flash STOP unchanged;
PHONEREADY35 sibling snapshot-or-absent this lane: `PHONEREADY35-AUDIT.md` PRESENT at snapshot (11131 B, 136 lines, `scripts/test-phoneready35.py` PRESENT 9821 B, `logs/phase-phoneready35-*` count 7, `tmp/phase-phoneready35` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row (PHONEREADY35 effect §0 snapshot only, no gate flip):
`RUNBOOK-CURRENT` there, `PHOTO-CURRENT` there, `SPEC-CURRENT` there @`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there (short `159c2d4` there), `RUNBOOK-CURRENT` @`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` there (short `eb4e9d3` there), PHONE-READY.md 52 lines sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there;
flash STOP unchanged.
RELEASE175 sibling snapshot-or-absent this lane: `RELEASE175-AUDIT.md` PRESENT at snapshot (29648 B, 162 lines, `scripts/test-release175.py` PRESENT 16170 B, `logs/phase-release175-*` count 5, `tmp/phase-release175` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row (RELEASE175 effect §0 snapshot only, no gate flip):
`PASS: 0 BLOCKED: 7` there, `READINESS-CHAIN: PRESENT-L1-L5` there, `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there;
flash STOP unchanged.
SHAFIX84 sibling snapshot-or-absent this lane: `SHAFIX84-AUDIT.md` PRESENT at snapshot (7583 B, 142 lines, `scripts/test-shafix84.py` PRESENT 3653 B, `logs/phase-shafix84-*` count 2, `tmp/phase-shafix84` PRESENT at snapshot, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row (SHAFIX84 effect §0 snapshot only, no gate flip; HEALTH192 release174 race noted §0 only if present, health verdicts not folded beyond closure words):
`HEALTH192 FAIL already resolved, no edit` there, `scripts/test-release174.py` there untouched there, closure words only;
flash STOP unchanged.
HEALTH192 sibling snapshot-or-absent this lane: `HEALTH192-AUDIT.md` PRESENT at snapshot (24728 B, 294 lines, `scripts/test-health192.py` PRESENT 5546 B, `logs/phase-health192-*` count 19, `tmp/phase-health192` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row (HEALTH192 effect §0 snapshot only, no gate flip; release174 race words only, health verdicts not folded beyond closure words):
`STATUS158/RELEASE174/HANGSYNTH145/ASSETS198/TMPIMAGE204/PHOTOREC33/PUSH251` in-flight there, `TRANSIENT-RACE` there, `SHAFIX83 race verdict` there;
flash STOP unchanged.
version folded PHOTOREC33 at v146; versions folded PHOTOREC33-at-v146; PHOTOREC32-carried predecessor stated (PHOTOREC32 folded v143 D143-01 carried here, not folded anew at v146); PITGATE32-carried predecessor stated (PITGATE32 folded v145 D145-01 carried here, not folded anew at v146); DEVSESS35-carried predecessor stated (DEVSESS35 folded v145 D145-02 carried here, not folded anew at v146); PHONEREADY34-carried predecessor stated (PHONEREADY34 folded v143 D143-02 carried here, not folded anew at v146).
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V146: 4
LIVE-RESIDUALS-V145: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth146-probe.log`):
`acpi/HANGSYNTH145-AUDIT.md` PRESENT (49171 B, 343 lines, `scripts/test-hangsynth145.py` PRESENT 12304 B, `logs/phase-hangsynth145-*` count 6, `tmp/phase-hangsynth145` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 there, PITGATE32-folded D145-01 there + DEVSESS35-folded D145-02 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PHOTOREC33-AUDIT.md` PRESENT at snapshot (12519 B, 138 lines, `scripts/test-photorec33.py` PRESENT 7642 B, `logs/phase-photorec33-*` count 6, `tmp/phase-photorec33` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `PHOTO-CURRENT` there, `0 stale tokens in PHOTO-INTAKE.md` there, 48 lines sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, closure words only, folded v146 (newest photorec present, D146-01); stale quoted if any: count 7 `STALE` there, count 12 `stale` there, quoted verbatim there — No STALE item live against `PHOTO-INTAKE.md` there; flash STOP unchanged.
`PHONEREADY35-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (11131 B, 136 lines, `scripts/test-phoneready35.py` PRESENT 9821 B, `logs/phase-phoneready35-*` count 7, `tmp/phase-phoneready35` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row; `RUNBOOK-CURRENT` there, `PHOTO-CURRENT` there; flash STOP unchanged.
`RELEASE175-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (29648 B, 162 lines, `scripts/test-release175.py` PRESENT 16170 B, `logs/phase-release175-*` count 5, `tmp/phase-release175` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row; flash STOP unchanged.
`SHAFIX84-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (7583 B, 142 lines, `scripts/test-shafix84.py` PRESENT 3653 B, `logs/phase-shafix84-*` count 2, `tmp/phase-shafix84` PRESENT at snapshot, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row; `HEALTH192 FAIL already resolved, no edit` there, closure words only, health verdicts not folded beyond closure words; flash STOP unchanged.
`HEALTH192-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (24728 B, 294 lines, `scripts/test-health192.py` PRESENT 5546 B, `logs/phase-health192-*` count 19, `tmp/phase-health192` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v146 delta row (HEALTH192 release174 race noted §0 only if present; health verdicts not folded beyond closure words); `TRANSIENT-RACE` there; flash STOP unchanged.
`PITGATE32-AUDIT.md` PRESENT at snapshot (8760 B, 177 lines, `scripts/test-pitgate32.py` PRESENT 7735 B, `logs/phase-pitgate32-*` count 6, `tmp/phase-pitgate32` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, PITGATE32 folded v145 D145-01 carried here (not folded anew at v146); flash STOP unchanged.
`DEVSESS35-AUDIT.md` PRESENT at snapshot (19463 B, 155 lines, `scripts/test-devsess35.py` PRESENT 6769 B, `logs/phase-devsess35-*` count 7, `tmp/phase-devsess35` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` there @`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there (short `159c2d4` there), closure words only, DEVSESS35 folded v145 D145-02 carried here (not folded anew at v146); flash STOP unchanged.
`PHOTOREC32-AUDIT.md` PRESENT at snapshot (12253 B, 133 lines, `scripts/test-photorec32.py` PRESENT 7383 B, `logs/phase-photorec32-*` count 6, `tmp/phase-photorec32` ABSENT = lane cleaned, snapshot-or-absent) — `PHOTO-CURRENT` there, closure words only, PHOTOREC32 folded v143 D143-01 carried here (not folded anew at v146); flash STOP unchanged.
`PHONEREADY34-AUDIT.md` PRESENT at snapshot (10640 B, 129 lines, `scripts/test-phoneready34.py` PRESENT 9586 B, `logs/phase-phoneready34-*` count 7, `tmp/phase-phoneready34` ABSENT = lane cleaned, snapshot-or-absent) — `RUNBOOK-CURRENT` there @`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` there (short `eb4e9d3` there), closure words only, PHONEREADY34 folded v143 D143-02 carried here (not folded anew at v146); flash STOP unchanged.
`STOCKREADY37-AUDIT.md` / `STOCKSESS35-AUDIT.md` / `PITGATE31-AUDIT.md` / `DEVSESS34-AUDIT.md` PRESENT at snapshot (`scripts/test-stockready37.py` PRESENT 9759 B, `scripts/test-stocksess35.py` PRESENT 11557 B, `scripts/test-devsess34.py` PRESENT 6959 B, snapshot-or-absent) — closure/gate words only, folded v144/v144/v141/v142 carried here (not folded anew at v146); flash STOP unchanged.
All other v145 §0 siblings are carried here §0 by reference to v145 `acpi/HANGSYNTH145-AUDIT.md` §0 — successor recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH145
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH145-AUDIT.md` (base, `acpi/`) | PRESENT (49171 B, 343 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 there, PITGATE32-folded D145-01 there + DEVSESS35-folded D145-02 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded PHOTOREC33-at-v146 |
| `PHOTOREC33-AUDIT.md` (sibling, root) | PRESENT (12519 B, 138 lines, `scripts/test-photorec33.py` PRESENT 7642 B) at snapshot (`logs/phase-photorec33-*` count 6, `tmp/phase-photorec33` ABSENT = lane cleaned, snapshot-or-absent): folded v146 — `PHOTO-CURRENT` there, `0 stale tokens in PHOTO-INTAKE.md` there, closure words only, flash STOP unchanged, version folded PHOTOREC33 at v146 |
| `PHONEREADY35-AUDIT.md` (sibling, root) | PRESENT at snapshot (11131 B, 136 lines, `scripts/test-phoneready35.py` PRESENT 9821 B, `logs/phase-phoneready35-*` count 7, `tmp/phase-phoneready35` ABSENT = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, version folded PHOTOREC33-at-v146 |
| `RELEASE175-AUDIT.md` (sibling, root) | PRESENT at snapshot (29648 B, 162 lines, `scripts/test-release175.py` PRESENT 16170 B, `logs/phase-release175-*` count 5, `tmp/phase-release175` ABSENT = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, version folded PHOTOREC33-at-v146 |
| `SHAFIX84-AUDIT.md` (sibling, root) | PRESENT at snapshot (7583 B, 142 lines, `scripts/test-shafix84.py` PRESENT 3653 B, `logs/phase-shafix84-*` count 2, `tmp/phase-shafix84` PRESENT at snapshot, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, health verdicts not folded beyond closure words, version folded PHOTOREC33-at-v146 |
| `HEALTH192-AUDIT.md` (sibling, root) | PRESENT at snapshot (24728 B, 294 lines, `scripts/test-health192.py` PRESENT 5546 B, `logs/phase-health192-*` count 19, `tmp/phase-health192` ABSENT = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, health verdicts not folded beyond closure words, version folded PHOTOREC33-at-v146 |
| `PITGATE32-AUDIT.md` (sibling, root) | PRESENT (8760 B, 177 lines, `scripts/test-pitgate32.py` PRESENT 7735 B) at snapshot (`logs/phase-pitgate32-*` count 6, `tmp/phase-pitgate32` ABSENT = lane cleaned, snapshot-or-absent): folded v145 D145-01 carried here, NOT folded anew at v146 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, flash STOP unchanged |
| `DEVSESS35-AUDIT.md` (sibling, root) | PRESENT (19463 B, 155 lines, `scripts/test-devsess35.py` PRESENT 6769 B) at snapshot (`logs/phase-devsess35-*` count 7, `tmp/phase-devsess35` ABSENT = lane cleaned, snapshot-or-absent): folded v145 D145-02 carried here, NOT folded anew at v146 — `SPEC-CURRENT` there @`159c2d4` there, `0 stale DEVSESS1 core tokens` there, closure words only, flash STOP unchanged |
| `PHOTOREC32-AUDIT.md` (sibling, root) | PRESENT (12253 B, 133 lines, `scripts/test-photorec32.py` PRESENT 7383 B) at snapshot (`logs/phase-photorec32-*` count 6, `tmp/phase-photorec32` ABSENT = lane cleaned, snapshot-or-absent): folded v143 D143-01 carried here, NOT folded anew at v146 — `PHOTO-CURRENT` there, closure words only, flash STOP unchanged |
| `PHONEREADY34-AUDIT.md` (sibling, root) | PRESENT (10640 B, 129 lines, `scripts/test-phoneready34.py` PRESENT 9586 B) at snapshot (`logs/phase-phoneready34-*` count 7, `tmp/phase-phoneready34` ABSENT = lane cleaned, snapshot-or-absent): folded v143 D143-02 carried here, NOT folded anew at v146 — `RUNBOOK-CURRENT` there, closure words only, flash STOP unchanged |

## 1. Delta table vs v145

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v145; the v146 delta adds 1 new registry row (PHOTOREC33 folded D146-01, DELTA-ROWS: 1), so carried counts above do not change; D145-01 is carried here (PITGATE32 folded v145), D145-02 is carried here (DEVSESS35 folded v145), D144-01 is carried here (STOCKREADY37 folded v144), D144-02 is carried here (STOCKSESS35 folded v144), D143-01 is carried here (PHOTOREC32 folded v143), D143-02 is carried here (PHONEREADY34 folded v143), D142-01 is carried here (DEVSESS34 folded v142), D141-01 is carried here (STOCKSESS34 folded v141), D141-02 is carried here (PITGATE31 folded v141), D140-01 is carried here (PHONEREADY33 folded v140), D140-02 is carried here (STOCKREADY36 folded v140), D139-01 is carried here (DEVSESS33 folded v139), D139-02 is carried here (PITGATE30 folded v139), D139-03 is carried here (STOCKSESS33 folded v139), D136-01 is carried here (STOCKSESS32 folded v136), D135-01 is carried here (DEVSESS32 folded v135), D134-01 is carried here (PITGATE29 folded v134), D133-01 is carried here (STOCKSESS31 folded v133), D132-01 is carried here (DEVSESS31 folded v132), D131-01 is carried here (PITGATE28 folded v131), D130-01 is carried here (STOCKSESS30 folded v130), D129-01 is carried here (DEVSESS30 folded v129), D128-01 is carried here (PITGATE27 folded v128), D127-01 is carried here (STOCKSESS30 prior fold v127 @`6718728`), D126-01 is carried here (DEVSESS29 folded v126), D125-01 carried here (PITGATE26 folded v125), D124-01 carried here (STOCKSESS29 folded v124), D123-01 carried here (DEVSESS28 folded v123), D122-01 carried here (PITGATE25 folded v122), D121-01 carried here (STOCKSESS28 folded v121), D119-01..D112-01 carried here unchanged in substance (see v144 §1 rows). Every row states boot-cause effect explicitly: NONE on every row; PHOTOREC33-folded effect is closure words only (flash STOP unchanged, version folded PHOTOREC33-at-v146); earlier carried rows likewise closure/gate words only; residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D146-01 | PHOTOREC33 present / PHOTOREC33 folded closure words only at v146 (flash STOP unchanged all); PHOTOREC32-carried predecessor D143-01 | PHOTOREC33 not folded at v145 | PHOTOREC33-FOLDED-V146-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `PHOTOREC33-AUDIT.md` PRESENT (12519 B, 138 lines) there, `PHOTO-CURRENT` there, `0 stale tokens in PHOTO-INTAKE.md` there, `PHOTO-INTAKE.md` 48 lines there, sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, unchanged since PHOTOREC32 there, `OUTCOME-CURRENT` there R01–R27 there, DEVSESS35 `SPEC-CURRENT` there @ `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there (short `159c2d4` there), HEAD at probe `9e44f179874847c369589714d11e4745a37d5726` there (short `9e44f17` there), `BOOT-SIZE-NOT-FOUND` there, `MemoryBaseAddress=` there, `Exception at` there, `SEC era` there, `DXE era` there, `47-line` there, `67108864` there web-only correctly absent in PHOTO-INTAKE there, 2 MISSING gaps-not-stale there (no dedicated fd12 §5 field there, no standalone `(A1)` label there), Not `PHOTO-STALE` there, stale quoted if any: count 7 `STALE` there, count 12 `stale` there, quoted verbatim there — No STALE item live against `PHOTO-INTAKE.md` there, closure words only, version folded PHOTOREC33 at v146; boot-cause NONE; flash STOP unchanged; device effect: none |

Notes (v146): PHOTOREC33 PRESENT at snapshot — newest photorec present is PHOTOREC33, folded at v146 (D146-01; version folded PHOTOREC33 at v146). PHOTOREC32-carried predecessor D143-01 (carried here, not folded anew at v146). PITGATE32-carried predecessor D145-01 (carried here, not folded anew at v146). DEVSESS35-carried predecessor D145-02 (carried here, not folded anew at v146). PHONEREADY34-carried predecessor D143-02 (carried here, not folded anew at v146). PHONEREADY35 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v146. RELEASE175 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v146. SHAFIX84 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v146, health verdicts not folded beyond closure words. HEALTH192 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v146, health verdicts not folded beyond closure words. Flash STOP unchanged on every folded statement (closure words only).
Notes (v145, carried): PITGATE32-folded D145-01 + DEVSESS35-folded D145-02 carried here, closure/gate words only, boot-cause NONE, flash STOP unchanged. Earlier carried rows D144-01..D112-01 likewise closure/gate words only, boot-cause NONE, flash STOP unchanged.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
PHOTOREC33-folded-v146 (D146-01) / PITGATE32-carried-v145 (D145-01 carried) / DEVSESS35-carried-v145 (D145-02 carried) / PHONEREADY35-snapshot (§0) / RELEASE175-snapshot (§0) / SHAFIX84-snapshot (§0) / HEALTH192-snapshot (§0) / STOCKREADY37-carried-v144 (D144-01 carried) / STOCKSESS35-carried-v144 (D144-02 carried) / PHOTOREC32-carried-v143 (D143-01 carried) / PHONEREADY34-carried-v143 (D143-02 carried) / DEVSESS34-carried-v142 (D142-01 carried) / STOCKSESS34-carried-v141 (D141-01 carried) / PITGATE31-carried-v141 (D141-02 carried) / PHONEREADY33-carried-v140 (D140-01 carried) / STOCKREADY36-carried-v140 (D140-02 carried) / DEVSESS33-carried-v139 (D139-01 carried) / PITGATE30-carried-v139 (D139-02 carried) / STOCKSESS33-carried-v139 (D139-03 carried) / RELEASE174-snapshot (§0) / RELEASE172-snapshot (§0) / RELEASE171-snapshot (§0) / RELEASE170-snapshot (§0) / RELEASE169-snapshot (§0) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v146 health sweeps (carried
from v145 §1a, no change — PHOTOREC33-folded-v146 (D146-01) / PITGATE32-carried-v145 (D145-01 carried) / DEVSESS35-carried-v145 (D145-02 carried) / PHONEREADY35-snapshot (§0) / RELEASE175-snapshot (§0) / SHAFIX84-snapshot (§0) / HEALTH192-snapshot (§0) / STOCKREADY37-carried-v144 (D144-01 carried) / STOCKSESS35-carried-v144 (D144-02 carried) / PHOTOREC32-carried-v143 (D143-01 carried) / PHONEREADY34-carried-v143 (D143-02 carried) / DEVSESS34-carried-v142 (D142-01 carried) / STOCKSESS34-carried-v141 (D141-01 carried) / PITGATE31-carried-v141 (D141-02 carried) / PHONEREADY33-carried-v140 (D140-01 carried) / STOCKREADY36-carried-v140 (D140-02 carried) / DEVSESS33-carried-v139 (D139-01 carried) / PITGATE30-carried-v139 (D139-02 carried) / STOCKSESS33-carried-v139 (D139-03 carried) / RELEASE174-snapshot (§0) / RELEASE172-snapshot (§0) / RELEASE171-snapshot (§0) / RELEASE170-snapshot (§0) / RELEASE169-snapshot (§0) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
Obsolete set updated exact list (v146):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no PHOTOREC33 file in set, no PHONEREADY35 file in set, no RELEASE175 file in set, no SHAFIX84 file in set, no HEALTH192 file in set, no PITGATE32 file in set, no DEVSESS35 file in set, no RELEASE174 file in set, no STOCKREADY37 file in set, no STOCKSESS35 file in set, no RELEASE172 file in set, no PHOTOREC32 file in set, no PHONEREADY34 file in set, no RELEASE171 file in set, no DEVSESS34 file in set, no STOCKSESS34 file in set, no PITGATE31 file in set, no PHONEREADY33 file in set, no STOCKREADY36 file in set, no DEVSESS33 file in set, no PITGATE30 file in set, no STOCKSESS33 file in set, no RELEASE170 file in set, no RELEASE169 file in set) — unchanged by PHOTOREC33-folded-v146 / PITGATE32-carried-v145 / DEVSESS35-carried-v145 / PHONEREADY35-snapshot / RELEASE175-snapshot / SHAFIX84-snapshot / HEALTH192-snapshot / STOCKREADY37-carried-v144 / STOCKSESS35-carried-v144 / PHOTOREC32-carried-v143 / PHONEREADY34-carried-v143 / DEVSESS34-carried-v142 / STOCKSESS34-carried-v141 / PITGATE31-carried-v141 / PHONEREADY33-carried-v140 / STOCKREADY36-carried-v140 / DEVSESS33-carried-v139 / PITGATE30-carried-v139 / STOCKSESS33-carried-v139 / RELEASE174-snapshot / RELEASE172-snapshot / RELEASE171-snapshot / RELEASE170-snapshot / RELEASE169-snapshot.
PHOTOREC33 disposition (D146-01 folded v146) likewise adds no harness to either set
(`PHOTO-CURRENT` there, `0 stale tokens` there, 48 lines sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, closure words only, `test-photorec33.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PHOTOREC33 at v146; stale quoted if any: count 7 `STALE` there, count 12 `stale` there, quoted verbatim there — No STALE item live against `PHOTO-INTAKE.md` there).
PHONEREADY35 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-phoneready35.py` PRESENT 9821 B at snapshot, `test-phoneready35.py` is not in the obsolete-4 set; `RUNBOOK-CURRENT` there, `PHOTO-CURRENT` there).
RELEASE175 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release175.py` PRESENT 16170 B at snapshot, `test-release175.py` is not in the obsolete-4 set; `PASS: 0 BLOCKED: 7` there).
SHAFIX84 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-shafix84.py` PRESENT 3653 B at snapshot, `test-shafix84.py` is not in the obsolete-4 set; `HEALTH192 FAIL already resolved, no edit` there, closure words only, health verdicts not folded beyond closure words).
HEALTH192 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-health192.py` PRESENT 5546 B at snapshot, `test-health192.py` is not in the obsolete-4 set; `TRANSIENT-RACE` there, closure words only, health verdicts not folded beyond closure words).
PITGATE32 disposition (D145-01 folded v145 carried) likewise adds no harness to either set
(`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, `test-pitgate32.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PITGATE32 at v145; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — no stale token there to quote there).
DEVSESS35 disposition (D145-02 folded v145 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there @`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there short `159c2d4`, closure words only, `test-devsess35.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded DEVSESS35 at v145; stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there).
RELEASE174 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release174.py` PRESENT 16568 B at snapshot, `test-release174.py` is not in the obsolete-4 set; `PASS: 0 BLOCKED: 7` there).
STOCKREADY37 disposition (D144-01 folded v144 carried) likewise adds no harness to either set
(`RUNBOOK-CURRENT` there, closure words only, `test-stockready37.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS35 disposition (D144-02 folded v144 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there, closure words only, `test-stocksess35.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE31 disposition (D141-02 folded v141 carried) likewise adds no harness to either set
(`Flash STOP unchanged:` there, closure/gate words only, `test-pitgate31.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there).
DEVSESS34 disposition (D142-01 folded v142 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there @`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` there, closure words only, `test-devsess34.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v145 (`READINESS-CHAIN: PASS-L5`, v145 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PHOTOREC33-folded-v146 (D146-01 folded v146, closure words only) folds no chain link; PITGATE32-carried-v145 (D145-01 folded v145, closure/gate words only) folds no chain link; DEVSESS35-carried-v145 (D145-02 folded v145, closure words only) folds no chain link; STOCKREADY37-carried-v144 (D144-01 folded v144, closure words only) folds no chain link; STOCKSESS35-carried-v144 (D144-02 folded v144, closure words only) folds no chain link; all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v145), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (PHOTOREC33-folded-v146 is closure words D146-01 folded; PITGATE32-carried-v145 is closure/gate words D145-01 carried; DEVSESS35-carried-v145 is closure words D145-02 carried; STOCKREADY37-carried-v144 is closure words D144-01 carried; STOCKSESS35-carried-v144 is closure words D144-02 carried; PITGATE31-carried-v141 is closure/gate words D141-02 carried; DEVSESS34-carried-v142 is closure words D142-01 carried).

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

PHOTOREC33-folded effect (PHOTOREC33 effect; D146-01 folded v146, closure words only; PHOTOREC33-FOLDED-V146-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `PHOTOREC33-AUDIT.md` PRESENT 12519 B 138 lines there, `PHOTO-CURRENT` there, `0 stale tokens in PHOTO-INTAKE.md` there, `PHOTO-INTAKE.md` 48 lines there, sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, unchanged since PHOTOREC32 there, `OUTCOME-CURRENT` there R01–R27 there, DEVSESS35 `SPEC-CURRENT` there @ `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there, HEAD at probe `9e44f179874847c369589714d11e4745a37d5726` there, `BOOT-SIZE-NOT-FOUND` there, `MemoryBaseAddress=` there, `Exception at` there, `SEC era` there, `DXE era` there, `47-line` there, `67108864` there web-only correctly absent in PHOTO-INTAKE there, 2 MISSING gaps-not-stale there (no dedicated fd12 §5 field there, no standalone `(A1)` label there) — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PHOTOREC33-folded): count 7 `STALE` there, count 12 `stale` there, quoted verbatim there — No STALE item live against `PHOTO-INTAKE.md` there.
Version folded: PHOTOREC33 at v146 (PHOTOREC33 folded v146 D146-01 subject here; PITGATE32 folded v145 D145-01 carried here likewise).

PITGATE32-carried effect (PITGATE32 effect; D145-01 folded v145 carried here, closure/gate words only; PITGATE32-CARRIED-V145-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `PITGATE32-AUDIT.md` PRESENT 8760 B 177 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` junk there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `1488896` there, `1517568` there, `1533952` there, `1542144` there, `1564672` there, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE32-carried): count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — no stale token there to quote there.
Version folded: PHOTOREC33 at v146 (PITGATE32 folded v145 D145-01 carried here, not folded anew at v146).

DEVSESS35-carried effect (DEVSESS35 effect; D145-02 folded v145 carried here, closure words only; DEVSESS35-CARRIED-V145-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `DEVSESS35-AUDIT.md` PRESENT 19463 B 155 lines there, `SPEC-CURRENT` there, `0 stale DEVSESS1 core tokens` there, HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there (short `159c2d4` there), prior `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` there (short `ceb62d3` there), `36925baae5644921d928475fb7de253ab37776fd` there (short `36925ba` there), `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, `1517568` there, `1488896` there, `1533952` there, `1542144` there, `1564672` there, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS35-carried): count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there.
Version folded: PHOTOREC33 at v146 (DEVSESS35 folded v145 D145-02 carried here, not folded anew at v146).

RELEASE174 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — `RELEASE174-AUDIT.md` PRESENT 32132 B 170 lines there, `PASS: 0 BLOCKED: 7` there, `READINESS-CHAIN: PRESENT-L1-L5` there, `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `RUNBOOK-CURRENT` there, `PHOTO-CURRENT` there — no gate flip asserted by this snapshot. Flash STOP unchanged.

PHONEREADY35 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — `PHONEREADY35-AUDIT.md` PRESENT 11131 B 136 lines there, `RUNBOOK-CURRENT` there, `PHOTO-CURRENT` there, `SPEC-CURRENT` there @`159c2d4` there, `67108864` there — no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE175 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — `RELEASE175-AUDIT.md` PRESENT 29648 B 162 lines there, `PASS: 0 BLOCKED: 7` there, `READINESS-CHAIN: PRESENT-L1-L5` there, `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `PHOTO-CURRENT` there — no gate flip asserted by this snapshot. Flash STOP unchanged.

SHAFIX84 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — `SHAFIX84-AUDIT.md` PRESENT 7583 B 142 lines there, `HEALTH192 FAIL already resolved, no edit` there, `scripts/test-release174.py` there untouched there, closure words only, health verdicts not folded beyond closure words — no gate flip asserted by this snapshot. Flash STOP unchanged.

HEALTH192 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — `HEALTH192-AUDIT.md` PRESENT 24728 B 294 lines there, `STATUS158/RELEASE174/HANGSYNTH145/ASSETS198/TMPIMAGE204/PHOTOREC33/PUSH251` in-flight there, `TRANSIENT-RACE` there, `PHOTO-CURRENT` there, closure words only, health verdicts not folded beyond closure words — no gate flip asserted by this snapshot. Flash STOP unchanged.

PITGATE31-carried effect (D141-02 folded v141, carried here, closure/gate words only): `PITGATE31-AUDIT.md` PRESENT 8761 B 177 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE31-carried): count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there.
Version folded: PHOTOREC33 at v146 (PITGATE31 folded v141 D141-02 carried here, not folded anew at v146).

DEVSESS34-carried effect (D142-01 folded v142, carried here, closure words only): `DEVSESS34-AUDIT.md` PRESENT 19588 B 160 lines there, `SPEC-CURRENT` there @`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` there, `0 stale DEVSESS1 core tokens` there, `67108864` there, `1517568` there, `1488896` there, `1533952` there, `1542144` there, `1564672` there, `size=389` there, `mtime_ns=1797012606081462440` there, `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS34-carried): count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there.
Version folded: PHOTOREC33 at v146 (DEVSESS34 folded v142 D142-01 carried here, not folded anew at v146).

STOCKREADY37-carried effect (D144-01 folded v144, carried here, closure words only): `STOCKREADY37-AUDIT.md` PRESENT 11402 B 158 lines there, `RUNBOOK-CURRENT` there, `STALE: 0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKREADY37-carried): count 11 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: PHOTOREC33 at v146 (STOCKREADY37 folded v144 D144-01 carried here, not folded anew at v146).

STOCKSESS35-carried effect (D144-02 folded v144, carried here, closure words only): `STOCKSESS35-AUDIT.md` PRESENT 13435 B 168 lines there, `SPEC-CURRENT` there, `STALE: 0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS35-carried): count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: PHOTOREC33 at v146 (STOCKSESS35 folded v144 D144-02 carried here, not folded anew at v146).

PHOTOREC32-carried effect (D143-01 folded v143, carried here, closure words only): `PHOTOREC32-AUDIT.md` PRESENT 12253 B 133 lines there, `PHOTO-CURRENT` there, 48 lines sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, `0 stale tokens` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PHOTOREC32-carried): count 7 `STALE` there, count 12 `stale` there, quoted verbatim there — No STALE item live against `PHOTO-INTAKE.md` there.
Version folded: PHOTOREC33 at v146 (PHOTOREC32 folded v143 D143-01 carried here, not folded anew at v146).

PHONEREADY34-carried effect (D143-02 folded v143, carried here, closure words only): `PHONEREADY34-AUDIT.md` PRESENT 10640 B 129 lines there, `RUNBOOK-CURRENT` there @`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PHONEREADY34-carried): count 10 `STALE` there, count 3 `stale` there, quoted verbatim there — `no STALE token found` there.
Version folded: PHOTOREC33 at v146 (PHONEREADY34 folded v143 D143-02 carried here, not folded anew at v146).

Carried gate words unchanged in substance (v145 §3 carried):
live dump still 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
`BOOT_bytes` unknown → STOP all, `67108864` arithmetic clears
all, measured-dump-governs. Measured dump governs:
web PIT is not a device dump (`16384×4096`, `BOOT_bytes=67108864`,
`16384 × 4096 = 67108864`, `APPLICABLE-4096`); gate line verbatim
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`
Flash STOP unchanged; rollback STOP unchanged in substance
(STOP-until-CP/CSC-supplied, 2/4: `CP-PRESENT: NO`, `CSC-PRESENT: NO`,
`HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, `slot readiness 2/4`,
`SUPPLY-SOURCE-FOUND` additive only, `STOP until supplied`, Odin on Windows
only, heimdall `.lz4` issue #502 `NO-EVIDENCE`, `≤ BOOT` gates bisect
1517568 B + stock boot live). Photo discriminators (form fields,
verbatim): `MemoryBaseAddress=` line visible ⇒ both GCD stages passed;
1-line `Exception at` only = SEC era, ~47-line dump ending ASSERT = DXE era.
Photo blocker token: no device photo evidence on host at snapshot, photo-gated.
Parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`.

## 4. Live residuals v146 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V146: 4 (was LIVE-RESIDUALS-V145: 4 at v145) — order CONFIRMED same as v145 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v146
statement is a closure-words fact (PHOTOREC33-folded at v146 D146-01, DELTA-ROWS: 1; PITGATE32-carried predecessor D145-01; DEVSESS35-carried predecessor D145-02; PHOTOREC32-carried predecessor D143-01; STOCKREADY37-carried predecessor D144-01; STOCKSESS35-carried predecessor D144-02; PITGATE31-carried predecessor D141-02; DEVSESS34-carried predecessor D142-01), with
boot-cause NONE and device effect none; carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v145 row supplies photo text; PHOTOREC33-folded words are closure words only (`PHOTO-CURRENT` there, `0 stale tokens` there, 48 lines sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there), PITGATE32-carried words are closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there), DEVSESS35-carried words are closure words only (`SPEC-CURRENT` there @`159c2d4`, `0 stale DEVSESS1 core tokens` there), STOCKREADY37-carried words are closure words only (`RUNBOOK-CURRENT` there), STOCKSESS35-carried words are closure words only (`SPEC-CURRENT` there), PITGATE31-carried words are closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there), DEVSESS34-carried words are closure words only (`SPEC-CURRENT` there @`ceb62d3`, `0 stale DEVSESS1 core tokens` there), RELEASE174 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v145 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PHOTOREC33-folded closure words at v146 (D146-01) plus PITGATE32-carried closure/gate words at v145 (D145-01) plus DEVSESS35-carried closure words at v145 (D145-02) plus STOCKREADY37-carried closure words (D144-01 folded v144) plus STOCKSESS35-carried closure words (D144-02 folded v144) plus PITGATE31-carried closure/gate words at v141 (D141-02) plus DEVSESS34-carried closure words (D142-01 folded v142) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v145 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V145: 4.

## 5. Decision tree v146 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v145 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH145-AUDIT.md` §5 (noted verbatim-or-noted: identical to v145 §5 leaf text). PHOTOREC33-folded-v146 + PITGATE32-carried-v145 + DEVSESS35-carried-v145 words add no leaf and reword no leaf; STOCKREADY37-carried-v144 + STOCKSESS35-carried-v144 words likewise; earlier carried words likewise;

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
14 leaves unchanged, tree 14 verbatim-or-noted). PHOTOREC33-folded-v146 + PITGATE32-carried-v145 + DEVSESS35-carried-v145 words add no new asset; STOCKREADY37-carried-v144 + STOCKSESS35-carried-v144 words likewise add no new asset and reword no leaf; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v145 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v145 §6 unchanged
(PHOTOREC33 D146-01 folded closure words at v146 (`PHOTO-CURRENT` there, `0 stale tokens` there, 48 lines sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, version folded PHOTOREC33-at-v146); PITGATE32 D145-01 folded closure/gate words at v145 carried (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, version folded PITGATE32-at-v145); DEVSESS35 D145-02 folded closure words at v145 carried (`SPEC-CURRENT` @`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there, `0 stale DEVSESS1 core tokens` there, `67108864` there, `1517568` there, version folded DEVSESS35-at-v145); STOCKREADY37 D144-01 folded closure words at v144 carried (`RUNBOOK-CURRENT` there, version folded STOCKREADY37-at-v144); STOCKSESS35 D144-02 folded closure words at v144 carried (`SPEC-CURRENT` there, version folded STOCKSESS35-at-v144);
rollback STOP-until-CP/CSC-supplied 2/4, Odin on Windows only, #502 `NO-EVIDENCE`).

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

D146 effects on this whole sequence: PHOTOREC33 (D146-01 folded v146) closure words only (`PHOTO-CURRENT` there, version folded PHOTOREC33-at-v146);
PITGATE32 (D145-01 folded v145 carried) closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, version folded PITGATE32-at-v145);
DEVSESS35 (D145-02 folded v145 carried) closure words only (`SPEC-CURRENT` @`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` there, version folded DEVSESS35-at-v145);
STOCKREADY37 (D144-01 folded v144 carried) closure words only (`RUNBOOK-CURRENT` there, version folded STOCKREADY37-at-v144);
STOCKSESS35 (D144-02 folded v144 carried) closure words only (`SPEC-CURRENT` there, version folded STOCKSESS35-at-v144);
RELEASE174 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect; PHONEREADY35 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect; RELEASE175 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect; SHAFIX84 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, health verdicts not folded beyond closure words; HEALTH192 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, health verdicts not folded beyond closure words; version folded PHOTOREC33-at-v146;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth146.py` (stdlib only, `nice -n 10`): delta-row
   count vs `DELTA-ROWS` token (1, PHOTOREC33 folded D146-01) + carried D145-01/D145-02/D144-01/D144-02/D143-01/D143-02/D142-01/D141-01/D141-02/D140-01/D140-02/D139-01/D139-02/D139-03 referenced,
   chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `SPEC-CURRENT` token and `PHOTO-CURRENT` token and `RUNBOOK-CURRENT` token and `BOOT-SIZE-NOT-FOUND` token
   and L1..L5 links and PASS-only-with-FD12BUILD-sha+desc enforced in code
   (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
   PHOTOREC33-folded tokens `PHOTO-CURRENT` + `0 stale tokens in PHOTO-INTAKE.md` + 48 lines sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` + `9e44f179874847c369589714d11e4745a37d5726` (short `9e44f17`) + `OUTCOME-CURRENT` + `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (short `159c2d4`) + `BOOT-SIZE-NOT-FOUND` + `MemoryBaseAddress=` + `Exception at` + `SEC era` + `DXE era` + `47-line` + `67108864` web-only + `gaps-not-stale` + No STALE item live against `PHOTO-INTAKE.md`,
   PITGATE32-carried tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND` + `size=389` + `mtime_ns=1797012606081462440` + `67108864` + `16384 × 4096 = 67108864` + `APPLICABLE-4096` + `measured-dump-governs`,
   DEVSESS35-carried tokens `SPEC-CURRENT` @`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (short `159c2d4`) + `0 stale DEVSESS1 core tokens` + `ceb62d3` + `36925ba`,
   RELEASE174-snapshot tokens `PASS: 0 BLOCKED: 7` + `READINESS-CHAIN: PRESENT-L1-L5`,
   PHONEREADY35-snapshot tokens `RUNBOOK-CURRENT` + `PHOTO-CURRENT`,
   RELEASE175-snapshot tokens `PASS: 0 BLOCKED: 7` + `READINESS-CHAIN: PRESENT-L1-L5`,
   SHAFIX84-snapshot tokens `HEALTH192 FAIL already resolved, no edit`,
   HEALTH192-snapshot tokens `TRANSIENT-RACE` + `SHAFIX83 race verdict`,
   STOCKREADY37-carried tokens `RUNBOOK-CURRENT` + `STALE: 0`,
   PITGATE31-carried tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND`,
   DEVSESS34-carried tokens `SPEC-CURRENT` @`ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (short `ceb62d3`) + `0 stale DEVSESS1 core tokens`,
   PHOTOREC32-carried tokens `PHOTO-CURRENT` + 48 lines sha,
   PHONEREADY34-carried tokens `RUNBOOK-CURRENT` @`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (short `eb4e9d3`) + `no STALE token found`,
   DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
   BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
   (`OBSOLETE-BY-DESIGN`, exact4; PHOTOREC33-folded-v146 / PITGATE32-carried-v145 / DEVSESS35-carried-v145 / PHONEREADY35-snapshot / RELEASE175-snapshot / SHAFIX84-snapshot / HEALTH192-snapshot / RELEASE174-snapshot
   are evidence in §1a, not additions), residual count
   + rank order (confirm/no-reorder vs v145), tree-leaf count
   (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
   `acpi/HANGSYNTH145-AUDIT.md` §5), live bounded checks
   (PHOTOREC33 folded tokens live, PITGATE32/DEVSESS35/PHOTOREC32/PHONEREADY34 carried tokens live, PHONEREADY35/RELEASE175/SHAFIX84/HEALTH192/RELEASE174 snapshot-or-absent printed, dump 389B, parser sha carried). No builds, no img
    hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth146/`, flips
   token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth146/` removed, verified absent;
   harness re-run PASS post-cleanup. Logs:
   `logs/phase-hangsynth146-*.log`.

Deliverables only: this audit (`acpi/HANGSYNTH146-AUDIT.md`), `scripts/test-hangsynth146.py`,
`logs/phase-hangsynth146-*.log`. No git ops, no builds, no QEMU.
