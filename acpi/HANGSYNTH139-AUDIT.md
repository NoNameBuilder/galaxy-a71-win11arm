# HANGSYNTH139-AUDIT — hang ruled-out registry v139 delta update (host-only docs, DEVSESS33+PITGATE30+STOCKSESS33 folded)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth139/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth139-*.log`.
Base: `acpi/HANGSYNTH138-AUDIT.md` PRESENT at snapshot (50690 B, 346 lines, `scripts/test-hangsynth138.py` PRESENT 14154 B, `logs/phase-hangsynth138-*` count 6, `tmp/phase-hangsynth138` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 0 (DEVSESS33-ABSENT-at-v138-snapshot, DEVSESS32-carried-no-new-fold there, PITGATE30-present-§0-not-folded-v138 there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v138
(carried, DEVSESS32-carried folded v135 D135-01 there).
This file is a delta vs v138, not a full registry reprint: no v138 verdict
flips on boot-cause; counts carried unchanged.
v139 delta facts: DEVSESS33 + PITGATE30 now present landed post-v138 snapshot; fold newest devsess/pitgate closure words;
versions folded (DEVSESS33 / PITGATE30 / STOCKSESS33 as present; flash STOP unchanged; stale quoted if any);
DEVSESS33 sibling snapshot-or-absent this lane: `DEVSESS33-AUDIT.md` PRESENT at snapshot (19296 B, 155 lines, `scripts/test-devsess33.py` PRESENT 6757 B, `logs/phase-devsess33-*` count 7, `tmp/phase-devsess33` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`), folded v139 D139-01 (newest devsess present at v139 snapshot; DEVSESS33 ABSENT at v138 snapshot there, DEVSESS32-carried there, so this is a new fold at v139):
`SPEC-CURRENT` there @`d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, closure words only;
stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there;
flash STOP unchanged;
version folded DEVSESS33 at v139; DEVSESS32-carried predecessor stated (folded v135 D135-01, carried here, not folded anew at v139);
PITGATE30 sibling snapshot-or-absent this lane: `PITGATE30-AUDIT.md` PRESENT at snapshot (8782 B, 177 lines, `scripts/test-pitgate30.py` PRESENT 7672 B, `logs/phase-pitgate30-*` count 6, `tmp/phase-pitgate30` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`), folded v139 D139-02 (newest pitgate present at v139 snapshot; PITGATE30 present-§0-not-folded at v138 there, so this is a new fold at v139):
`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, closure/gate words only;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there;
flash STOP unchanged;
version folded PITGATE30 at v139; PITGATE29-carried predecessor stated (folded v134 D134-01, carried here, not folded anew at v139);
STOCKSESS33 sibling snapshot-or-absent this lane: `STOCKSESS33-AUDIT.md` PRESENT at snapshot (14610 B, 188 lines, `scripts/test-stocksess33.py` PRESENT 11186 B, `logs/phase-stocksess33-*` count 6, `tmp/phase-stocksess33` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`), folded v139 D139-03 (newest stocksess present at v139 snapshot; STOCKSESS32-carried at v138 there, so this is a new fold at v139):
`SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), `STALE: 0` there, closure words only;
stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there;
flash STOP unchanged;
version folded STOCKSESS33 at v139; STOCKSESS32-carried predecessor stated (folded v136 D136-01, carried here, not folded anew at v139);
RELEASE164 sibling snapshot-or-absent this lane: `RELEASE164-AUDIT.md` PRESENT at snapshot (29170 B, 155 lines, `scripts/test-release164.py` PRESENT 15692 B, `logs/phase-release164-*` count 6, `tmp/phase-release164` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v139 delta row (RELEASE164 effect §0 snapshot only, no gate flip);
flash STOP unchanged.
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V139: 4
LIVE-RESIDUALS-V138: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth139-probe.log`):
`acpi/HANGSYNTH138-AUDIT.md` PRESENT (50690 B, 346 lines, `scripts/test-hangsynth138.py` PRESENT 14154 B, `logs/phase-hangsynth138-*` count 6, `tmp/phase-hangsynth138` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 0, DEVSESS32-carried-no-new-fold there, PITGATE30-present-§0-not-folded-v138 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS33-AUDIT.md` PRESENT at snapshot (19296 B, 155 lines, `scripts/test-devsess33.py` PRESENT 6757 B, `logs/phase-devsess33-*` count 7, `tmp/phase-devsess33` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, closure words only, folded v139 (newest devsess present, D139-01); stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there; flash STOP unchanged.
`PITGATE30-AUDIT.md` PRESENT at snapshot (8782 B, 177 lines, `scripts/test-pitgate30.py` PRESENT 7672 B, `logs/phase-pitgate30-*` count 6, `tmp/phase-pitgate30` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, closure/gate words only, folded v139 (newest pitgate present, D139-02; PITGATE30 now present landed post-v138 snapshot); stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there; flash STOP unchanged.
`STOCKSESS33-AUDIT.md` PRESENT at snapshot (14610 B, 188 lines, `scripts/test-stocksess33.py` PRESENT 11186 B, `logs/phase-stocksess33-*` count 6, `tmp/phase-stocksess33` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), `STALE: 0` there, closure words only, folded v139 (newest stocksess present, D139-03); stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there; flash STOP unchanged.
`RELEASE164-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (29170 B, 155 lines, `scripts/test-release164.py` PRESENT 15692 B, `logs/phase-release164-*` count 6, `tmp/phase-release164` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v139 delta row; flash STOP unchanged.
`DEVSESS32-AUDIT.md` PRESENT at snapshot (19237 B, 155 lines, `scripts/test-devsess32.py` PRESENT 6757 B, `logs/phase-devsess32-*` count 6, `tmp/phase-devsess32` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` there (short `7d53cd4` there), closure words only, folded v135 D135-01 carried here (not folded anew at v139); flash STOP unchanged.
`PITGATE29-AUDIT.md` PRESENT at snapshot (8704 B, 176 lines, `scripts/test-pitgate29.py` PRESENT 7672 B, `logs/phase-pitgate29-*` count 6, `tmp/phase-pitgate29` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, folded v134 D134-01 carried here (not folded anew at v139); flash STOP unchanged.
`STOCKSESS32-AUDIT.md` PRESENT at snapshot (15777 B, 209 lines, `scripts/test-stocksess32.py` PRESENT 11572 B, `logs/phase-stocksess32-*` count 5, `tmp/phase-stocksess32` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), `STALE: 0` there, closure words only, folded v136 D136-01 carried here (not folded anew at v139); flash STOP unchanged.
`RELEASE163-AUDIT.md` PRESENT at snapshot (27744 B, 151 lines, `scripts/test-release163.py` PRESENT 15315 B, `logs/phase-release163-*` count 6, `tmp/phase-release163` ABSENT = lane cleaned, snapshot-or-absent) — snapshot §0 only here, NOT folded as a v139 delta row; flash STOP unchanged.
All other v138 §0 siblings are carried here §0 by reference to v138 `acpi/HANGSYNTH138-AUDIT.md` §0 — successor recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH138
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH138-AUDIT.md` (base, `acpi/`) | PRESENT (50690 B, 346 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 0, DEVSESS32-carried-no-new-fold there, PITGATE30-present-§0-not-folded-v138 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, versions folded DEVSESS33/PITGATE30/STOCKSESS33 at v139 |
| `DEVSESS33-AUDIT.md` (sibling, root) | PRESENT (19296 B, 155 lines, `scripts/test-devsess33.py` PRESENT 6757 B) at snapshot (`logs/phase-devsess33-*` count 7, `tmp/phase-devsess33` ABSENT = lane cleaned, snapshot-or-absent): folded v139 — `SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), closure words only, flash STOP unchanged, version folded DEVSESS33 at v139 |
| `PITGATE30-AUDIT.md` (sibling, root) | PRESENT (8782 B, 177 lines, `scripts/test-pitgate30.py` PRESENT 7672 B) at snapshot (`logs/phase-pitgate30-*` count 6, `tmp/phase-pitgate30` ABSENT = lane cleaned, snapshot-or-absent): folded v139 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `389B` there, closure/gate words only, flash STOP unchanged, version folded PITGATE30 at v139 |
| `STOCKSESS33-AUDIT.md` (sibling, root) | PRESENT (14610 B, 188 lines, `scripts/test-stocksess33.py` PRESENT 11186 B) at snapshot (`logs/phase-stocksess33-*` count 6, `tmp/phase-stocksess33` ABSENT = lane cleaned, snapshot-or-absent): folded v139 — `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded STOCKSESS33 at v139 |
| `RELEASE164-AUDIT.md` (sibling, root) | PRESENT at snapshot (29170 B, 155 lines, `scripts/test-release164.py` PRESENT 15692 B, `logs/phase-release164-*` count 6, `tmp/phase-release164` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, versions folded DEVSESS33/PITGATE30/STOCKSESS33 at v139 |
| `DEVSESS32-AUDIT.md` (sibling, root) | PRESENT (19237 B, 155 lines, `scripts/test-devsess32.py` PRESENT 6757 B) at snapshot (`logs/phase-devsess32-*` count 6, `tmp/phase-devsess32` ABSENT = lane cleaned, snapshot-or-absent): folded v135 D135-01 carried here, NOT folded anew at v139 — `SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` there (short `7d53cd4` there), closure words only, flash STOP unchanged |
| `PITGATE29-AUDIT.md` (sibling, root) | PRESENT (8704 B, 176 lines, `scripts/test-pitgate29.py` PRESENT 7672 B) at snapshot (`logs/phase-pitgate29-*` count 6, `tmp/phase-pitgate29` ABSENT = lane cleaned, snapshot-or-absent): folded v134 D134-01 carried here, NOT folded anew at v139 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, flash STOP unchanged |
| `STOCKSESS32-AUDIT.md` (sibling, root) | PRESENT (15777 B, 209 lines, `scripts/test-stocksess32.py` PRESENT 11572 B) at snapshot (`logs/phase-stocksess32-*` count 5, `tmp/phase-stocksess32` ABSENT = lane cleaned, snapshot-or-absent): folded v136 D136-01 carried here, NOT folded anew at v139 — `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), `STALE: 0` there, closure words only, flash STOP unchanged |
| `RELEASE163-AUDIT.md` (sibling, root) | PRESENT at snapshot (27744 B, 151 lines, `scripts/test-release163.py` PRESENT 15315 B, `logs/phase-release163-*` count 6, `tmp/phase-release163` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot only); flash STOP unchanged, versions folded DEVSESS33/PITGATE30/STOCKSESS33 at v139 |

## 1. Delta table vs v138

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v138; the v139 delta adds 3 new registry rows (DEVSESS33 folded, DELTA-ROWS: 3), so carried counts above do not change; there is no D138-01 row (v138 DELTA-ROWS 0, DEVSESS32-carried-no-new-fold there, PITGATE30 present-§0-not-folded there), D136-01 is carried here (STOCKSESS32 folded v136), D135-01 is carried here (DEVSESS32 folded v135), D134-01 is carried here (PITGATE29 folded v134), D133-01 is carried here (STOCKSESS31 folded v133), D132-01 is carried here (DEVSESS31 folded v132), D131-01 is carried here (PITGATE28 folded v131), D130-01 is carried here (STOCKSESS30 folded v130), D129-01 is carried here (DEVSESS30 folded v129), D128-01 is carried here (PITGATE27 folded v128), D127-01 is carried here (STOCKSESS30 prior fold v127 @`6718728`), D126-01 is carried here (DEVSESS29 folded v126), D125-01 carried here (PITGATE26 folded v125), D124-01 carried here (STOCKSESS29 folded v124), D123-01 carried here (DEVSESS28 folded v123), D122-01 carried here (PITGATE25 folded v122), D121-01 carried here (STOCKSESS28 folded v121), D119-01..D112-01 carried here unchanged in substance (see v138 §1 rows). Every row states boot-cause effect explicitly: NONE on every row; DEVSESS33-folded effect is closure words only (flash STOP unchanged, version folded DEVSESS33 at v139); PITGATE30-folded effect is closure/gate words only (flash STOP unchanged, version folded PITGATE30 at v139); STOCKSESS33-folded effect is closure words only (flash STOP unchanged, version folded STOCKSESS33 at v139); earlier carried rows likewise closure/gate words only; residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D139-01 | DEVSESS33 present / DEVSESS33 folded closure words only at v139 (flash STOP unchanged all); DEVSESS32-carried predecessor (D135-01 folded v135) | DEVSESS33 ABSENT at v138 snapshot (DEVSESS32-carried no-new-fold there, DELTA-ROWS 0 at v138) | DEVSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `DEVSESS33-AUDIT.md` PRESENT (19296 B, 155 lines) there, `SPEC-CURRENT` there @`d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there, closure words only, version folded DEVSESS33 at v139; boot-cause NONE; flash STOP unchanged; device effect: none |
| D139-02 | PITGATE30 present / PITGATE30 folded closure/gate words only at v139 (flash STOP unchanged all); PITGATE29-carried predecessor (D134-01 folded v134) | PITGATE30 present-§0-not-folded-v138 at v138 (§0 only there, no D138-01 row) | PITGATE30-FOLDED-V139-CLOSURE-GATE-WORDS-FLASH-STOP-UNCHANGED | `PITGATE30-AUDIT.md` PRESENT (8782 B, 177 lines) there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `67108864` there, `1517568` there, stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there, closure/gate words only, version folded PITGATE30 at v139; boot-cause NONE; flash STOP unchanged; device effect: none |
| D139-03 | STOCKSESS33 present / STOCKSESS33 folded closure words only at v139 (flash STOP unchanged all); STOCKSESS32-carried predecessor (D136-01 folded v136) | STOCKSESS32-carried at v138, STOCKSESS33 not folded at v138 | STOCKSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `STOCKSESS33-AUDIT.md` PRESENT (14610 B, 188 lines) there, `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there, `nothing to quote verbatim as stale` there, closure words only, version folded STOCKSESS33 at v139; boot-cause NONE; flash STOP unchanged; device effect: none |

Notes (v139): DEVSESS33 PRESENT at snapshot — newest devsess present is DEVSESS33, folded at v139 (D139-01; version folded DEVSESS33 at v139). DEVSESS32-carried predecessor (folded v135 D135-01). PITGATE30 PRESENT at snapshot — newest pitgate present is PITGATE30, folded at v139 (D139-02; PITGATE30 now present landed post-v138 snapshot, §0-only at v138; version folded PITGATE30 at v139; PITGATE29-carried predecessor D134-01 folded v134). STOCKSESS33 PRESENT at snapshot — newest stocksess present is STOCKSESS33, folded at v139 (D139-03; version folded STOCKSESS33 at v139; STOCKSESS32-carried predecessor D136-01 folded v136). RELEASE164 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v139. RELEASE163 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v139. Flash STOP unchanged on every folded statement (closure/gate words only).
Notes (v138, carried): DEVSESS33 ABSENT at v138 snapshot, DEVSESS32-carried-no-new-fold at v138 (no D138-01 row there, DELTA-ROWS 0 there); PITGATE30-present-§0-not-folded-v138 there; PITGATE29-FOLDED-V134-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-CARRIED (D134-01 there, carried). Earlier carried rows D136-01..D112-01 likewise closure/gate words only, boot-cause NONE, flash STOP unchanged.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS33-folded-v139 (D139-01) / PITGATE30-folded-v139 (D139-02) / STOCKSESS33-folded-v139 (D139-03) / DEVSESS32-carried-v135 (D135-01 carried) / PITGATE29-carried-v134 (D134-01 carried) / STOCKSESS32-carried-v136 (D136-01 carried) / RELEASE164-snapshot (§0) / RELEASE163-snapshot (§0) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v139 health sweeps (carried
from v138 §1a, no change — DEVSESS33-folded-v139 (D139-01) / PITGATE30-folded-v139 (D139-02) / STOCKSESS33-folded-v139 (D139-03) / DEVSESS32-carried-v135 (D135-01 carried) / PITGATE29-carried-v134 (D134-01 carried) / STOCKSESS32-carried-v136 (D136-01 carried) / RELEASE164-snapshot (§0) / RELEASE163-snapshot (§0) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
Obsolete set updated exact list (v139):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no DEVSESS33 file in set, no PITGATE30 file in set, no STOCKSESS33 file in set, no DEVSESS32 file in set, no PITGATE29 file in set, no STOCKSESS32 file in set, no RELEASE164 file in set, no RELEASE163 file in set) — unchanged by DEVSESS33-folded-v139 / PITGATE30-folded-v139 / STOCKSESS33-folded-v139 / DEVSESS32-carried-v135 / PITGATE29-carried-v134 / STOCKSESS32-carried-v136 / RELEASE164-snapshot / RELEASE163-snapshot.
DEVSESS33 disposition (D139-01 folded v139) likewise adds no harness to either set
(`SPEC-CURRENT` there @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, closure words only, `test-devsess33.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded DEVSESS33 at v139; stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there).
PITGATE30 disposition (D139-02 folded v139) likewise adds no harness to either set
(`Flash STOP unchanged:` there, closure/gate words only, `test-pitgate30.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PITGATE30 at v139; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing to quote verbatim as stale there).
STOCKSESS33 disposition (D139-03 folded v139) likewise adds no harness to either set
(`scripts/test-stocksess33.py` is its own lane corroboration, `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, closure words only, `test-stocksess33.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded STOCKSESS33 at v139; stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there).
DEVSESS32 disposition (D135-01 folded v135 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` there, closure words only, `test-devsess32.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there).
PITGATE29 disposition (D134-01 folded v134 carried) likewise adds no harness to either set
(`Flash STOP unchanged:` there, closure/gate words only, `test-pitgate29.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS32 disposition (D136-01 folded v136 carried) likewise adds no harness to either set
(`scripts/test-stocksess32.py` is its own lane corroboration, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there, closure words only, `test-stocksess32.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 9 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there).
RELEASE164 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release164.py` PRESENT 15692 B at snapshot, `test-release164.py` is not in the obsolete-4 set).
RELEASE163 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release163.py` PRESENT 15315 B at snapshot, `test-release163.py` is not in the obsolete-4 set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v138 (`READINESS-CHAIN: PASS-L5`, v138 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS33-folded-v139 (D139-01 folded v139, closure words only) folds no chain link; PITGATE30-folded-v139 (D139-02 folded v139, closure/gate words only) folds no chain link; STOCKSESS33-folded-v139 (D139-03 folded v139, closure words only) folds no chain link; DEVSESS32-carried-v135 (D135-01 folded v135, closure words only) folds no chain link; PITGATE29-carried-v134 (D134-01 folded v134, closure/gate words only) folds no chain link; STOCKSESS32-carried-v136 (D136-01 folded v136, closure words only) folds no chain link; all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v138), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (DEVSESS33-folded-v139 is closure words D139-01 folded; PITGATE30-folded-v139 is closure/gate words D139-02 folded; STOCKSESS33-folded-v139 is closure words D139-03 folded; DEVSESS32-carried-v135 is closure words D135-01 carried; PITGATE29-carried-v134 is closure/gate words D134-01 carried; STOCKSESS32-carried-v136 is closure words D136-01 carried).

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

DEVSESS33-folded effect (D139-01 folded v139, closure words only; DEVSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `DEVSESS33-AUDIT.md` PRESENT 19296 B 155 lines there, `SPEC-CURRENT` there @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, `0 stale DEVSESS1 core tokens` there, `Stale count: 0 DEVSESS1 core tokens` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser rc2 `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `1517568` there, stock `≤ BOOT` gates there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS33-folded): count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there.
Version folded: DEVSESS33 at v139 (DEVSESS33 folded v139 D139-01 subject here; DEVSESS32 folded v135 D135-01 carried predecessor here, not folded anew at v139).

PITGATE30-folded effect (D139-02 folded v139, closure/gate words only; PITGATE30-FOLDED-V139-CLOSURE-GATE-WORDS-FLASH-STOP-UNCHANGED): `PITGATE30-AUDIT.md` PRESENT 8782 B 177 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `67108864` there, `1517568` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `PIT-BOOT-OVERSIZE` there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE30-folded): count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there.
Version folded: PITGATE30 at v139 (PITGATE30 folded v139 D139-02 subject here; PITGATE29 folded v134 D134-01 carried predecessor here, not folded anew at v139).

STOCKSESS33-folded effect (D139-03 folded v139, closure words only; STOCKSESS33-FOLDED-V139-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `STOCKSESS33-AUDIT.md` PRESENT 14610 B 188 lines there, `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `≤ BOOT` there, `1517568` there, `50958440` there, `5853721210` there, `42 lines` there, `STOCK-READY.md` sha `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS33-folded): count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: STOCKSESS33 at v139 (STOCKSESS33 folded v139 D139-03 subject here; STOCKSESS32 folded v136 D136-01 carried predecessor here, not folded anew at v139).

PITGATE29-carried effect (D134-01 folded v134, carried here, closure/gate words only; PITGATE29-CARRIED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `PITGATE29-AUDIT.md` PRESENT 8704 B 176 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE29-carried): count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there.
Version folded: PITGATE30 at v139 (PITGATE29 folded v134 D134-01 carried here, not folded anew at v139; prior version folded STOCKSESS32 at v136, D136-01 carried).

STOCKSESS32-carried effect (D136-01 folded v136, carried here, closure words only): `STOCKSESS32-AUDIT.md` PRESENT 15777 B 209 lines there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `≤ BOOT` there, `1517568` there, `50958440` there, `5853721210` there, `42 lines` there, `STOCK-READY.md` sha `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS32-carried): count 9 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: STOCKSESS33 at v139 (STOCKSESS32 folded v136 D136-01 carried predecessor here, not folded anew at v139).

DEVSESS32-carried effect (D135-01 folded v135, carried here, closure words only; DEVSESS32-CARRIED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `DEVSESS32-AUDIT.md` PRESENT 19237 B 155 lines there, `SPEC-CURRENT` there @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` there, `0 stale DEVSESS1 core tokens` there, `Stale count: 0 DEVSESS1 core tokens` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser rc2 `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `1517568` there, stock `≤ BOOT` gates there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS32-carried): count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there.
Version folded: DEVSESS33 at v139 (DEVSESS32 folded v135 D135-01 carried predecessor here, not folded anew at v139).

RELEASE164 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (29170 B, 155 lines, `scripts/test-release164.py` PRESENT 15692 B at snapshot, `logs/phase-release164-*` count 6 at snapshot, `tmp/phase-release164` ABSENT at snapshot = lane cleaned), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE163 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (27744 B, 151 lines, `scripts/test-release163.py` PRESENT 15315 B at snapshot, `logs/phase-release163-*` count 6 at snapshot, `tmp/phase-release163` ABSENT at snapshot = lane cleaned), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v138 §3 carried):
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

## 4. Live residuals v139 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V139: 4 (was LIVE-RESIDUALS-V138: 4 at v138) — order CONFIRMED same as v138 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v139
statement is a closure-words fact (DEVSESS33-folded at v139 D139-01, DELTA-ROWS: 3; PITGATE30-folded at v139 D139-02; STOCKSESS33-folded at v139 D139-03; DEVSESS32-carried predecessor D135-01; PITGATE29-carried predecessor D134-01; STOCKSESS32-carried predecessor D136-01), with
boot-cause NONE and device effect none; carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v138 row supplies photo text; DEVSESS33-folded words are closure words only (`SPEC-CURRENT` there @`d7cae82`), PITGATE30-folded words are closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there), STOCKSESS33-folded words are closure words only (`SPEC-CURRENT` there @`1697f04`, `STALE: 0` there), DEVSESS32-carried words are closure words only (`SPEC-CURRENT` there @`7d53cd4`), PITGATE29-carried words are closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there), STOCKSESS32-carried words are closure words only (`SPEC-CURRENT` there @`a3078cf`, `STALE: 0` there), RELEASE164 snapshot words are snapshot words only, RELEASE163 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v138 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS33-folded closure words at v139 (D139-01) plus PITGATE30-folded closure/gate words at v139 (D139-02) plus STOCKSESS33-folded closure words at v139 (D139-03) plus DEVSESS32-carried closure words (D135-01 folded v135) plus PITGATE29-carried closure/gate words at v134 (D134-01) plus STOCKSESS32-carried closure words at v136 (D136-01) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v138 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V138: 4.

## 5. Decision tree v139 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v138 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH138-AUDIT.md` §5 (noted verbatim-or-noted: identical to v138 §5 leaf text). DEVSESS33-folded-v139 words add no leaf and reword no leaf; PITGATE30-folded-v139 words add no leaf; STOCKSESS33-folded-v139 words add no leaf and reword no leaf; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). DEVSESS33-folded-v139 words add no new asset and reword no leaf; PITGATE30-folded-v139 words add no new asset and reword no leaf; STOCKSESS33-folded-v139 words add no new asset and reword no leaf; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v138 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v138 §6 unchanged
(DEVSESS33 D139-01 folded closure words at v139 (`SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, `0 stale DEVSESS1 core tokens` there, `Stale count: 0 DEVSESS1 core tokens` there, version folded DEVSESS33-at-v139) govern the devsess sequence, version folded DEVSESS33-at-v139;
PITGATE30 D139-02 folded closure/gate words at v139 (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, version folded PITGATE30-at-v139) govern the PIT gate, version folded PITGATE30-at-v139;
STOCKSESS33 D139-03 folded closure words at v139 (`SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `BOOT_bytes` unknown → STOP all there, version folded STOCKSESS33-at-v139) govern the stocksess sequence, version folded STOCKSESS33-at-v139;
DEVSESS32 D135-01 folded closure words carried (`SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` there, `0 stale DEVSESS1 core tokens` there, version folded DEVSESS33-at-v139);
PITGATE29 D134-01 folded closure/gate words carried (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, version folded PITGATE30-at-v139);
STOCKSESS32 D136-01 folded closure words carried (`SPEC-CURRENT` @`a3078cf82f89862211c657b8a780f5773d711774` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, version folded STOCKSESS33-at-v139);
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

D139 effects on this whole sequence: DEVSESS33 (D139-01 folded v139) closure words only (`SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, `0 stale DEVSESS1 core tokens` there, version folded DEVSESS33-at-v139);
PITGATE30 (D139-02 folded v139) closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, version folded PITGATE30-at-v139);
STOCKSESS33 (D139-03 folded v139) closure words only (`SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, `STALE: 0` there, version folded STOCKSESS33-at-v139);
DEVSESS32 (D135-01 folded v135 carried) closure words only (`SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` there, version folded DEVSESS33-at-v139);
PITGATE29 (D134-01 folded v134 carried) closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, version folded PITGATE30-at-v139);
STOCKSESS32 (D136-01 folded v136 carried) closure words only (`SPEC-CURRENT` @`a3078cf82f89862211c657b8a780f5773d711774` there, `STALE: 0` there, version folded STOCKSESS33-at-v139);
RELEASE164 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, versions folded DEVSESS33/PITGATE30/STOCKSESS33-at-v139;
RELEASE163 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, versions folded DEVSESS33/PITGATE30/STOCKSESS33-at-v139;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth139.py` (stdlib only, `nice -n 10`): delta-row
   count vs `DELTA-ROWS` token (3, DEVSESS33 folded D139-01 + PITGATE30 folded D139-02 + STOCKSESS33 folded D139-03) + carried D136-01/D135-01/D134-01 referenced,
   chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `SPEC-CURRENT` token and `BOOT-SIZE-NOT-FOUND` token
   and L1..L5 links and PASS-only-with-FD12BUILD-sha+desc enforced in code
   (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
   DEVSESS33-folded tokens `SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` (short `d7cae82`) + `size=389` + `mtime_ns=1797012606081462440` + `389B` + `Stale count: 0 DEVSESS1 core tokens` + `0 stale DEVSESS1 core tokens` + `67108864` + `1517568` + `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
   PITGATE30-folded tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND` + `size=389` + `mtime_ns=1797012606081462440` + `389B` + `67108864` + `1517568`,
   STOCKSESS33-folded tokens `SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (short `1697f04`) + `STALE: 0` + `CP-PRESENT: NO` + `slot readiness 2/4` + `STOP until supplied` + `SUPPLY-SOURCE-FOUND` + `≤ BOOT` + `1517568` + `50958440` + `5853721210` + `42 lines` + `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
   DEVSESS32-carried tokens `SPEC-CURRENT` @`7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (short `7d53cd4`),
   PITGATE29-carried tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND`,
   STOCKSESS32-carried tokens `SPEC-CURRENT` @`a3078cf82f89862211c657b8a780f5773d711774` (short `a3078cf`) + `STALE: 0`,
   DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
   BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
   (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS33-folded-v139 / PITGATE30-folded-v139 / STOCKSESS33-folded-v139 / DEVSESS32-carried-v135 / PITGATE29-carried-v134 / STOCKSESS32-carried-v136 / RELEASE164-snapshot / RELEASE163-snapshot
   are evidence in §1a, not additions), residual count
   + rank order (confirm/no-reorder vs v138), tree-leaf count
   (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
   `acpi/HANGSYNTH138-AUDIT.md` §5), live bounded checks
   (DEVSESS33-folded tokens live, PITGATE30-folded tokens live, STOCKSESS33-folded tokens live, DEVSESS32/PITGATE29/STOCKSESS32 carried tokens live, RELEASE164/RELEASE163 snapshot-or-absent PRESENT printed, dump 389B, parser sha carried). No builds, no img
    hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth139/`, flips
   token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth139/` removed, verified absent;
   harness re-run PASS post-cleanup. Logs:
   `logs/phase-hangsynth139-*.log`.

Deliverables only: this audit (`acpi/HANGSYNTH139-AUDIT.md`), `scripts/test-hangsynth139.py`,
`logs/phase-hangsynth139-*.log`. No git ops, no builds, no QEMU.
