# HANGSYNTH141-AUDIT — hang ruled-out registry v141 delta update (host-only docs, STOCKSESS34+PITGATE31 folded)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth141/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth141-*.log`.
Base: `acpi/HANGSYNTH140-AUDIT.md` PRESENT at snapshot (49275 B, 354 lines, `scripts/test-hangsynth140.py` PRESENT 13917 B, `logs/phase-hangsynth140-*` count 6, `tmp/phase-hangsynth140` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (PHONEREADY33 folded D140-01 + STOCKREADY36 folded D140-02 there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v140
(carried, PHONEREADY33+STOCKREADY36 folded v140 there).
This file is a delta vs v140, not a full registry reprint: no v140 verdict
flips on boot-cause; counts carried unchanged.
v141 delta facts: STOCKSESS34 + PITGATE31 now present landed post-v140 snapshot; fold newest stocksess/pitgate closure words;
versions folded (STOCKSESS34 / PITGATE31 as present; flash STOP unchanged; stale quoted if any);
STOCKSESS34 sibling snapshot-or-absent this lane: `STOCKSESS34-AUDIT.md` PRESENT at snapshot (14860 B, 192 lines, `scripts/test-stocksess34.py` PRESENT 12171 B, `logs/phase-stocksess34-*` count 6, `tmp/phase-stocksess34` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`), folded v141 D141-01 (newest stocksess present at v141 snapshot; STOCKSESS34 not folded at v140 there, so this is a new fold at v141):
`SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there (short `49b2ba0` there), `SPEC-CURRENT` there, `STALE: 0` there, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `42 lines` there, `SUPPLY-SOURCE-FOUND` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `slot readiness 2/4` there, `DL_CP_CSC_DXB1_COUNT=0` there, `1517568` there, `50958440` there, `5853721210` there, `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), ≤ BOOT there, closure words only;
stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there, `nothing to quote verbatim as stale` there;
flash STOP unchanged;
version folded STOCKSESS34 at v141; STOCKSESS33-carried predecessor stated (carried here, not folded anew at v141);
PITGATE31 sibling snapshot-or-absent this lane: `PITGATE31-AUDIT.md` PRESENT at snapshot (8761 B, 177 lines, `scripts/test-pitgate31.py` PRESENT 7735 B, `logs/phase-pitgate31-*` count 6, `tmp/phase-pitgate31` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`), folded v141 D141-02 (newest pitgate present at v141 snapshot; PITGATE31 not folded at v140 there, so this is a new fold at v141):
`Flash STOP unchanged:` there, `SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there (short `49b2ba0` there), `d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` there (short `ceb62d3` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `1488896` there, `1517568` there, `1533952` there, `1542144` there, `1564672` there, `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, closure/gate words only;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there;
flash STOP unchanged;
version folded PITGATE31 at v141; PITGATE30-carried predecessor stated (carried here, not folded anew at v141);
RELEASE168 sibling snapshot-or-absent this lane: `RELEASE168-AUDIT.md` ABSENT at snapshot (root ABSENT, `acpi/` ABSENT, `scripts/test-release168.py` ABSENT at snapshot, `logs/phase-release168-*` count 1 at probe, `tmp/phase-release168` PRESENT at probe = lane in-flight, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v141 delta row (RELEASE168 effect §0 snapshot only, no gate flip);
flash STOP unchanged.
RELEASE167 sibling snapshot-or-absent this lane: `RELEASE167-AUDIT.md` PRESENT at snapshot (30526 B, 162 lines, `scripts/test-release167.py` PRESENT 15962 B, `logs/phase-release167-*` count 5, `tmp/phase-release167` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v141 delta row (RELEASE167 effect §0 snapshot only, no gate flip);
flash STOP unchanged.
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V141: 4
LIVE-RESIDUALS-V140: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth141-probe.log`):
`acpi/HANGSYNTH140-AUDIT.md` PRESENT (49275 B, 354 lines, `scripts/test-hangsynth140.py` PRESENT 13917 B, `logs/phase-hangsynth140-*` count 6, `tmp/phase-hangsynth140` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, PHONEREADY33-folded D140-01 + STOCKREADY36-folded D140-02 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`STOCKSESS34-AUDIT.md` PRESENT at snapshot (14860 B, 192 lines, `scripts/test-stocksess34.py` PRESENT 12171 B, `logs/phase-stocksess34-*` count 6, `tmp/phase-stocksess34` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `SPEC-CURRENT` @`49b2ba07352a89f295970abaac9808fe93c69c1d` there (short `49b2ba0` there), `STALE: 0` there, closure words only, folded v141 (newest stocksess present, D141-01); stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there; flash STOP unchanged.
`PITGATE31-AUDIT.md` PRESENT at snapshot (8761 B, 177 lines, `scripts/test-pitgate31.py` PRESENT 7735 B, `logs/phase-pitgate31-*` count 6, `tmp/phase-pitgate31` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `SPEC-CURRENT` there @`49b2ba0` there, closure/gate words only, folded v141 (newest pitgate present, D141-02); stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there; flash STOP unchanged.
`RELEASE168-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (root ABSENT, `acpi/` ABSENT, `scripts/test-release168.py` ABSENT at snapshot, `logs/phase-release168-*` count 1 at probe, `tmp/phase-release168` PRESENT at probe = lane in-flight, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v141 delta row; flash STOP unchanged.
`RELEASE167-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (30526 B, 162 lines, `scripts/test-release167.py` PRESENT 15962 B, `logs/phase-release167-*` count 5, `tmp/phase-release167` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only here, NOT folded as a v141 delta row; flash STOP unchanged.
`STOCKSESS33-AUDIT.md` PRESENT at snapshot (14610 B, 188 lines, `scripts/test-stocksess33.py` PRESENT 11186 B, `logs/phase-stocksess33-*` count 6, `tmp/phase-stocksess33` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), `STALE: 0` there, closure words only, STOCKSESS33-carried predecessor here (not folded anew at v141); flash STOP unchanged.
`PITGATE30-AUDIT.md` PRESENT at snapshot (8782 B, 177 lines, `scripts/test-pitgate30.py` PRESENT 7672 B, `logs/phase-pitgate30-*` count 6, `tmp/phase-pitgate30` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, PITGATE30-carried predecessor here (not folded anew at v141); flash STOP unchanged.
`PHONEREADY33-AUDIT.md` PRESENT at snapshot (10698 B, 130 lines, `scripts/test-phoneready33.py` PRESENT 9536 B, `logs/phase-phoneready33-*` count 7, `tmp/phase-phoneready33` ABSENT = lane cleaned, snapshot-or-absent) — `RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there (short `43511cb` there), closure words only, folded v140 D140-01 carried here (not folded anew at v141); flash STOP unchanged.
`STOCKREADY36-AUDIT.md` PRESENT at snapshot (11127 B, 153 lines, `scripts/test-stockready36.py` PRESENT 9582 B, `logs/phase-stockready36-*` count 6, `tmp/phase-stockready36` ABSENT = lane cleaned, snapshot-or-absent) — `RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there (short `43511cb` there), `STALE: 0` there, closure words only, folded v140 D140-02 carried here (not folded anew at v141); flash STOP unchanged.
`DEVSESS33-AUDIT.md` PRESENT at snapshot (19296 B, 155 lines, `scripts/test-devsess33.py` PRESENT 6757 B, `logs/phase-devsess33-*` count 7, `tmp/phase-devsess33` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), closure words only, folded v139 D139-01 carried here (not folded anew at v141); flash STOP unchanged.
All other v140 §0 siblings are carried here §0 by reference to v140 `acpi/HANGSYNTH140-AUDIT.md` §0 — successor recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH140
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH140-AUDIT.md` (base, `acpi/`) | PRESENT (49275 B, 354 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, PHONEREADY33-folded D140-01 + STOCKREADY36-folded D140-02 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, versions folded STOCKSESS34/PITGATE31 at v141 |
| `STOCKSESS34-AUDIT.md` (sibling, root) | PRESENT (14860 B, 192 lines, `scripts/test-stocksess34.py` PRESENT 12171 B) at snapshot (`logs/phase-stocksess34-*` count 6, `tmp/phase-stocksess34` ABSENT = lane cleaned, snapshot-or-absent): folded v141 — `SPEC-CURRENT` @`49b2ba07352a89f295970abaac9808fe93c69c1d` there (short `49b2ba0` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded STOCKSESS34 at v141 |
| `PITGATE31-AUDIT.md` (sibling, root) | PRESENT (8761 B, 177 lines, `scripts/test-pitgate31.py` PRESENT 7735 B) at snapshot (`logs/phase-pitgate31-*` count 6, `tmp/phase-pitgate31` ABSENT = lane cleaned, snapshot-or-absent): folded v141 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, flash STOP unchanged, version folded PITGATE31 at v141 |
| `RELEASE168-AUDIT.md` (sibling, root) | ABSENT at snapshot (root ABSENT, `acpi/` ABSENT, `scripts/test-release168.py` ABSENT at snapshot, `logs/phase-release168-*` count 1 at probe, `tmp/phase-release168` PRESENT at probe = lane in-flight, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, versions folded STOCKSESS34/PITGATE31 at v141 |
| `RELEASE167-AUDIT.md` (sibling, root) | PRESENT at snapshot (30526 B, 162 lines, `scripts/test-release167.py` PRESENT 15962 B, `logs/phase-release167-*` count 5, `tmp/phase-release167` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot §0 only here); flash STOP unchanged, versions folded STOCKSESS34/PITGATE31 at v141 |
| `STOCKSESS33-AUDIT.md` (sibling, root) | PRESENT (14610 B, 188 lines, `scripts/test-stocksess33.py` PRESENT 11186 B) at snapshot (`logs/phase-stocksess33-*` count 6, `tmp/phase-stocksess33` ABSENT = lane cleaned, snapshot-or-absent): STOCKSESS33-carried predecessor here, NOT folded anew at v141 — `SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there (short `1697f04` there), `STALE: 0` there, closure words only, flash STOP unchanged |
| `PITGATE30-AUDIT.md` (sibling, root) | PRESENT (8782 B, 177 lines, `scripts/test-pitgate30.py` PRESENT 7672 B) at snapshot (`logs/phase-pitgate30-*` count 6, `tmp/phase-pitgate30` ABSENT = lane cleaned, snapshot-or-absent): PITGATE30-carried predecessor here, NOT folded anew at v141 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, closure/gate words only, flash STOP unchanged |
| `PHONEREADY33-AUDIT.md` (sibling, root) | PRESENT (10698 B, 130 lines, `scripts/test-phoneready33.py` PRESENT 9536 B) at snapshot (`logs/phase-phoneready33-*` count 7, `tmp/phase-phoneready33` ABSENT = lane cleaned, snapshot-or-absent): folded v140 D140-01 carried here, NOT folded anew at v141 — `RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there (short `43511cb` there), closure words only, flash STOP unchanged |
| `STOCKREADY36-AUDIT.md` (sibling, root) | PRESENT (11127 B, 153 lines, `scripts/test-stockready36.py` PRESENT 9582 B) at snapshot (`logs/phase-stockready36-*` count 6, `tmp/phase-stockready36` ABSENT = lane cleaned, snapshot-or-absent): folded v140 D140-02 carried here, NOT folded anew at v141 — `RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there (short `43511cb` there), `STALE: 0` there, closure words only, flash STOP unchanged |
| `DEVSESS33-AUDIT.md` (sibling, root) | PRESENT (19296 B, 155 lines, `scripts/test-devsess33.py` PRESENT 6757 B) at snapshot (`logs/phase-devsess33-*` count 7, `tmp/phase-devsess33` ABSENT = lane cleaned, snapshot-or-absent): folded v139 D139-01 carried here, NOT folded anew at v141 — `SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), closure words only, flash STOP unchanged |

## 1. Delta table vs v140

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v140; the v141 delta adds 2 new registry rows (STOCKSESS34 folded, DELTA-ROWS: 2), so carried counts above do not change; D140-01 is carried here (PHONEREADY33 folded v140), D140-02 is carried here (STOCKREADY36 folded v140), D139-01 is carried here (DEVSESS33 folded v139), D139-02 is carried here (PITGATE30 folded v139), D139-03 is carried here (STOCKSESS33 folded v139), D136-01 is carried here (STOCKSESS32 folded v136), D135-01 is carried here (DEVSESS32 folded v135), D134-01 is carried here (PITGATE29 folded v134), D133-01 is carried here (STOCKSESS31 folded v133), D132-01 is carried here (DEVSESS31 folded v132), D131-01 is carried here (PITGATE28 folded v131), D130-01 is carried here (STOCKSESS30 folded v130), D129-01 is carried here (DEVSESS30 folded v129), D128-01 is carried here (PITGATE27 folded v128), D127-01 is carried here (STOCKSESS30 prior fold v127 @`6718728`), D126-01 is carried here (DEVSESS29 folded v126), D125-01 carried here (PITGATE26 folded v125), D124-01 carried here (STOCKSESS29 folded v124), D123-01 carried here (DEVSESS28 folded v123), D122-01 carried here (PITGATE25 folded v122), D121-01 carried here (STOCKSESS28 folded v121), D119-01..D112-01 carried here unchanged in substance (see v140 §1 rows). Every row states boot-cause effect explicitly: NONE on every row; STOCKSESS34-folded effect is closure words only (flash STOP unchanged, version folded STOCKSESS34 at v141); PITGATE31-folded effect is closure/gate words only (flash STOP unchanged, version folded PITGATE31 at v141); earlier carried rows likewise closure/gate words only; residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D141-01 | STOCKSESS34 present / STOCKSESS34 folded closure words only at v141 (flash STOP unchanged all); STOCKSESS33-carried predecessor | STOCKSESS34 not folded at v140 | STOCKSESS34-FOLDED-V141-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `STOCKSESS34-AUDIT.md` PRESENT (14860 B, 192 lines) there, `SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there (short `49b2ba0` there), `STALE: 0` there, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `42 lines` there, `SUPPLY-SOURCE-FOUND` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `slot readiness 2/4` there, `DL_CP_CSC_DXB1_COUNT=0` there, ≤ BOOT there, `1517568` there, `50958440` there, `5853721210` there, `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there, `nothing to quote verbatim as stale` there, closure words only, version folded STOCKSESS34 at v141; boot-cause NONE; flash STOP unchanged; device effect: none |
| D141-02 | PITGATE31 present / PITGATE31 folded closure/gate words only at v141 (flash STOP unchanged all); PITGATE30-carried predecessor | PITGATE31 not folded at v140 | PITGATE31-FOLDED-V141-CLOSURE-GATE-WORDS-FLASH-STOP-UNCHANGED | `PITGATE31-AUDIT.md` PRESENT (8761 B, 177 lines) there, `Flash STOP unchanged:` there, `SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there (short `49b2ba0` there), `d7cae828732e1e0595b637fa171eeadd80a7375a` there (short `d7cae82` there), `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` there (short `ceb62d3` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `1488896` there, `1517568` there, `1533952` there, `1542144` there, `1564672` there, `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there, closure/gate words only, version folded PITGATE31 at v141; boot-cause NONE; flash STOP unchanged; device effect: none |

Notes (v141): STOCKSESS34 PRESENT at snapshot — newest stocksess present is STOCKSESS34, folded at v141 (D141-01; version folded STOCKSESS34 at v141). STOCKSESS33-carried predecessor (carried here, not folded anew at v141). PITGATE31 PRESENT at snapshot — newest pitgate present is PITGATE31, folded at v141 (D141-02; version folded PITGATE31 at v141; PITGATE30-carried predecessor). RELEASE168 snapshot-or-absent ABSENT at snapshot, snapshot §0 only, NOT folded v141. RELEASE167 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v141. Flash STOP unchanged on every folded statement (closure/gate words only).
Notes (v140, carried): PHONEREADY33-folded D140-01 + STOCKREADY36-folded D140-02 carried here, closure words only, boot-cause NONE, flash STOP unchanged. Earlier carried rows D139-01..D112-01 likewise closure/gate words only, boot-cause NONE, flash STOP unchanged.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
STOCKSESS34-folded-v141 (D141-01) / PITGATE31-folded-v141 (D141-02) / PHONEREADY33-carried-v140 (D140-01 carried) / STOCKREADY36-carried-v140 (D140-02 carried) / DEVSESS33-carried-v139 (D139-01 carried) / PITGATE30-carried-v139 (D139-02 carried) / STOCKSESS33-carried-v139 (D139-03 carried) / RELEASE168-snapshot (§0) / RELEASE167-snapshot (§0) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v141 health sweeps (carried
from v140 §1a, no change — STOCKSESS34-folded-v141 (D141-01) / PITGATE31-folded-v141 (D141-02) / PHONEREADY33-carried-v140 (D140-01 carried) / STOCKREADY36-carried-v140 (D140-02 carried) / DEVSESS33-carried-v139 (D139-01 carried) / PITGATE30-carried-v139 (D139-02 carried) / STOCKSESS33-carried-v139 (D139-03 carried) / RELEASE168-snapshot (§0) / RELEASE167-snapshot (§0) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
Obsolete set updated exact list (v141):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no STOCKSESS34 file in set, no PITGATE31 file in set, no PHONEREADY33 file in set, no STOCKREADY36 file in set, no DEVSESS33 file in set, no PITGATE30 file in set, no STOCKSESS33 file in set, no RELEASE168 file in set, no RELEASE167 file in set) — unchanged by STOCKSESS34-folded-v141 / PITGATE31-folded-v141 / PHONEREADY33-carried-v140 / STOCKREADY36-carried-v140 / DEVSESS33-carried-v139 / PITGATE30-carried-v139 / STOCKSESS33-carried-v139 / RELEASE168-snapshot / RELEASE167-snapshot.
STOCKSESS34 disposition (D141-01 folded v141) likewise adds no harness to either set
(`SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there, closure words only, `test-stocksess34.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded STOCKSESS34 at v141; stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there).
PITGATE31 disposition (D141-02 folded v141) likewise adds no harness to either set
(`Flash STOP unchanged:` there, closure/gate words only, `test-pitgate31.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PITGATE31 at v141; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there).
PHONEREADY33 disposition (D140-01 folded v140 carried) likewise adds no harness to either set
(`RUNBOOK-CURRENT` there @`43511cb63f493157bea60e95539d6c957073e8ad` there, closure words only, `test-phoneready33.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 10 `STALE` there, count 3 `stale` there, quoted verbatim there — `No STALE verbatim token to list` there).
STOCKREADY36 disposition (D140-02 folded v140 carried) likewise adds no harness to either set
(`RUNBOOK-CURRENT` there @`43511cb63f493157bea60e95539d6c957073e8ad` there, closure words only, `test-stockready36.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 11 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there).
DEVSESS33 disposition (D139-01 folded v139 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, closure words only, `test-devsess33.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there).
PITGATE30 disposition (D139-02 folded v139 carried) likewise adds no harness to either set
(`Flash STOP unchanged:` there, closure/gate words only, `test-pitgate30.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS33 disposition (D139-03 folded v139 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, closure words only, `test-stocksess33.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there).
RELEASE168 disposition (§0 snapshot-or-absent ABSENT at snapshot) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; `scripts/test-release168.py` ABSENT at snapshot, `test-release168.py` is not in the obsolete-4 set).
RELEASE167 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release167.py` PRESENT 15962 B at snapshot, `test-release167.py` is not in the obsolete-4 set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v140 (`READINESS-CHAIN: PASS-L5`, v140 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. STOCKSESS34-folded-v141 (D141-01 folded v141, closure words only) folds no chain link; PITGATE31-folded-v141 (D141-02 folded v141, closure/gate words only) folds no chain link; PHONEREADY33-carried-v140 (D140-01 folded v140, closure words only) folds no chain link; STOCKREADY36-carried-v140 (D140-02 folded v140, closure words only) folds no chain link; DEVSESS33-carried-v139 (D139-01 folded v139, closure words only) folds no chain link; PITGATE30-carried-v139 (D139-02 folded v139, closure/gate words only) folds no chain link; STOCKSESS33-carried-v139 (D139-03 folded v139, closure words only) folds no chain link; all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v140), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (STOCKSESS34-folded-v141 is closure words D141-01 folded; PITGATE31-folded-v141 is closure/gate words D141-02 folded; PHONEREADY33-carried-v140 is closure words D140-01 carried; STOCKREADY36-carried-v140 is closure words D140-02 carried; DEVSESS33-carried-v139 is closure words D139-01 carried; PITGATE30-carried-v139 is closure/gate words D139-02 carried; STOCKSESS33-carried-v139 is closure words D139-03 carried).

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

STOCKSESS34-folded effect (D141-01 folded v141, closure words only; STOCKSESS34-FOLDED-V141-CLOSURE-WORDS-FLASH-STOP-UNCHANGED): `STOCKSESS34-AUDIT.md` PRESENT 14860 B 192 lines there, `SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there, `STALE: 0` there, `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `42 lines` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `SUPPLY-SOURCE-FOUND` there, `≤ BOOT` there, `1517568` there, `50958440` there, `5853721210` there, `DL_CP_CSC_DXB1_COUNT=0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS34-folded): count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: STOCKSESS34 at v141 (STOCKSESS34 folded v141 D141-01 subject here; STOCKSESS33-carried predecessor here, not folded anew at v141).

PITGATE31-folded effect (D141-02 folded v141, closure/gate words only; PITGATE31-FOLDED-V141-CLOSURE-GATE-WORDS-FLASH-STOP-UNCHANGED): `PITGATE31-AUDIT.md` PRESENT 8761 B 177 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `1517568` there, `SPEC-CURRENT` there @`49b2ba07352a89f295970abaac9808fe93c69c1d` there, `d7cae828732e1e0595b637fa171eeadd80a7375a` there, `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE31-folded): count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there.
Version folded: PITGATE31 at v141 (PITGATE31 folded v141 D141-02 subject here; PITGATE30-carried predecessor here, not folded anew at v141).

PHONEREADY33-carried effect (D140-01 folded v140, carried here, closure words only): `PHONEREADY33-AUDIT.md` PRESENT 10698 B 130 lines there, `RUNBOOK-CURRENT` there @`43511cb63f493157bea60e95539d6c957073e8ad` there, `SUPPLY-SOURCE-FOUND` there, `AP-PRESENT: YES` there, `size=389` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PHONEREADY33-carried): count 10 `STALE` there, count 3 `stale` there, quoted verbatim there — `No STALE verbatim token to list` there.
Version folded: STOCKSESS34 at v141 (PHONEREADY33 folded v140 D140-01 carried here, not folded anew at v141).

STOCKREADY36-carried effect (D140-02 folded v140, carried here, closure words only): `STOCKREADY36-AUDIT.md` PRESENT 11127 B 153 lines there, `RUNBOOK-CURRENT` there @`43511cb63f493157bea60e95539d6c957073e8ad` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `1517568` there, `50958440` there, `5853721210` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKREADY36-carried): count 11 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: PITGATE31 at v141 (STOCKREADY36 folded v140 D140-02 carried here, not folded anew at v141).

DEVSESS33-carried effect (D139-01 folded v139, carried here, closure words only): `DEVSESS33-AUDIT.md` PRESENT 19296 B 155 lines there, `SPEC-CURRENT` there @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, `0 stale DEVSESS1 core tokens` there, `size=389` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS33-carried): count 4 `STALE` there, count 5 `stale` there, quoted verbatim there — `No `STALE` DEVSESS1 token to list` there.
Version folded: STOCKSESS34 at v141 (DEVSESS33 folded v139 D139-01 carried here, not folded anew at v141).

PITGATE30-carried effect (D139-02 folded v139, carried here, closure/gate words only): `PITGATE30-AUDIT.md` PRESENT 8782 B 177 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE30-carried): count 0 `STALE` there, count 0 `stale` there, quoted verbatim there — `nothing to quote verbatim as stale` there.
Version folded: PITGATE31 at v141 (PITGATE30 folded v139 D139-02 carried here, not folded anew at v141).

STOCKSESS33-carried effect (D139-03 folded v139, carried here, closure words only): `STOCKSESS33-AUDIT.md` PRESENT 14610 B 188 lines there, `SPEC-CURRENT` there @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `1517568` there, `50958440` there, `5853721210` there, `42 lines` there, `STOCK-READY.md` sha `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS33-carried): count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found` there.
Version folded: STOCKSESS34 at v141 (STOCKSESS33 folded v139 D139-03 carried here, not folded anew at v141).

RELEASE168 effect on this gate (§0 snapshot-or-absent ABSENT at snapshot, not folded):
snapshot words only — ABSENT audit at snapshot here (root ABSENT, `acpi/` ABSENT, `scripts/test-release168.py` ABSENT at snapshot, `logs/phase-release168-*` count 1 at probe, `tmp/phase-release168` PRESENT at probe = lane in-flight), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE167 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (30526 B, 162 lines, `scripts/test-release167.py` PRESENT 15962 B at snapshot, `logs/phase-release167-*` count 5 at snapshot, `tmp/phase-release167` ABSENT at snapshot = lane cleaned), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v140 §3 carried):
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

## 4. Live residuals v141 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V141: 4 (was LIVE-RESIDUALS-V140: 4 at v140) — order CONFIRMED same as v140 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v141
statement is a closure-words fact (STOCKSESS34-folded at v141 D141-01, DELTA-ROWS: 2; PITGATE31-folded at v141 D141-02; PHONEREADY33-carried predecessor D140-01; STOCKREADY36-carried predecessor D140-02; DEVSESS33-carried predecessor D139-01; PITGATE30-carried predecessor D139-02; STOCKSESS33-carried predecessor D139-03), with
boot-cause NONE and device effect none; carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v140 row supplies photo text; STOCKSESS34-folded words are closure words only (`SPEC-CURRENT` there @`49b2ba0`, `STALE: 0` there), PITGATE31-folded words are closure words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there), PHONEREADY33-carried words are closure words only (`RUNBOOK-CURRENT` there @`43511cb`), STOCKREADY36-carried words are closure words only (`RUNBOOK-CURRENT` there @`43511cb`, `STALE: 0` there), DEVSESS33-carried words are closure words only (`SPEC-CURRENT` there @`d7cae82`), PITGATE30-carried words are closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there), STOCKSESS33-carried words are closure words only (`SPEC-CURRENT` there @`1697f04`, `STALE: 0` there), RELEASE168 snapshot words are snapshot words only, RELEASE167 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v140 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: STOCKSESS34-folded closure words at v141 (D141-01) plus PITGATE31-folded closure/gate words at v141 (D141-02) plus PHONEREADY33-carried closure words (D140-01 folded v140) plus STOCKREADY36-carried closure words at v140 (D140-02) plus DEVSESS33-carried closure words (D139-01 folded v139) plus PITGATE30-carried closure/gate words at v139 (D139-02) plus STOCKSESS33-carried closure words at v139 (D139-03) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v140 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V140: 4.

## 5. Decision tree v141 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v140 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH140-AUDIT.md` §5 (noted verbatim-or-noted: identical to v140 §5 leaf text). STOCKSESS34-folded-v141 words add no leaf and reword no leaf; PITGATE31-folded-v141 words add no leaf; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). STOCKSESS34-folded-v141 words add no new asset and reword no leaf; PITGATE31-folded-v141 words add no new asset and reword no leaf; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v140 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v140 §6 unchanged
(STOCKSESS34 D141-01 folded closure words at v141 (`SPEC-CURRENT` @`49b2ba07352a89f295970abaac9808fe93c69c1d` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, version folded STOCKSESS34-at-v141) govern the stocksess sequence, version folded STOCKSESS34-at-v141;
PITGATE31 D141-02 folded closure/gate words at v141 (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, version folded PITGATE31-at-v141) govern the pitgate sequence, version folded PITGATE31-at-v141;
PHONEREADY33 D140-01 folded closure words carried (`RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there, `SUPPLY-SOURCE-FOUND` there, `AP-PRESENT: YES` there, version folded STOCKSESS34-at-v141);
STOCKREADY36 D140-02 folded closure words carried (`RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `BOOT_bytes` unknown → STOP all there, version folded PITGATE31-at-v141);
DEVSESS33 D139-01 folded closure words carried (`SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, `0 stale DEVSESS1 core tokens` there, version folded STOCKSESS34-at-v141);
PITGATE30 D139-02 folded closure/gate words carried (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, version folded PITGATE31-at-v141);
STOCKSESS33 D139-03 folded closure words carried (`SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, version folded STOCKSESS34-at-v141);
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

D141 effects on this whole sequence: STOCKSESS34 (D141-01 folded v141) closure words only (`SPEC-CURRENT` @`49b2ba07352a89f295970abaac9808fe93c69c1d` there, `STALE: 0` there, version folded STOCKSESS34-at-v141);
PITGATE31 (D141-02 folded v141) closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, version folded PITGATE31-at-v141);
PHONEREADY33 (D140-01 folded v140 carried) closure words only (`RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there, version folded STOCKSESS34-at-v141);
STOCKREADY36 (D140-02 folded v140 carried) closure words only (`RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` there, `STALE: 0` there, version folded PITGATE31-at-v141);
DEVSESS33 (D139-01 folded v139 carried) closure words only (`SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` there, version folded STOCKSESS34-at-v141);
PITGATE30 (D139-02 folded v139 carried) closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, version folded PITGATE31-at-v141);
STOCKSESS33 (D139-03 folded v139 carried) closure words only (`SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` there, `STALE: 0` there, version folded STOCKSESS34-at-v141);
RELEASE168 (§0 snapshot-or-absent ABSENT at snapshot) snapshot words only there, no effect, versions folded STOCKSESS34/PITGATE31-at-v141;
RELEASE167 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, versions folded STOCKSESS34/PITGATE31-at-v141;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth141.py` (stdlib only, `nice -n 10`): delta-row
   count vs `DELTA-ROWS` token (2, STOCKSESS34 folded D141-01 + PITGATE31 folded D141-02) + carried D140-01/D140-02/D139-01/D139-02/D139-03 referenced,
   chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `SPEC-CURRENT` token and `BOOT-SIZE-NOT-FOUND` token
   and L1..L5 links and PASS-only-with-FD12BUILD-sha+desc enforced in code
   (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
   STOCKSESS34-folded tokens `SPEC-CURRENT` @`49b2ba07352a89f295970abaac9808fe93c69c1d` (short `49b2ba0`) + `STALE: 0` + `CP-PRESENT: NO` + `CSC-PRESENT: NO` + `HOME_CSC-PRESENT: NO` + `slot readiness 2/4` + `STOP until supplied` + `SUPPLY-SOURCE-FOUND` + `≤ BOOT` + `1517568` + `50958440` + `5853721210` + `42 lines` + `DL_CP_CSC_DXB1_COUNT=0` + `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0`,
   PITGATE31-folded tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND` + `size=389` + `mtime_ns=1797012606081462440` + `389B` + `67108864` + `16384 × 4096 = 67108864` + `APPLICABLE-4096` + `measured-dump-governs` + `1488896` + `1517568` + `1533952` + `1542144` + `1564672` + `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` + `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4`,
   STOCKSESS33-carried tokens `SPEC-CURRENT` @`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (short `1697f04`) + `STALE: 0`,
   PITGATE30-carried tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND`,
   PHONEREADY33-carried tokens `RUNBOOK-CURRENT` @`43511cb63f493157bea60e95539d6c957073e8ad` (short `43511cb`),
   STOCKREADY36-carried tokens `RUNBOOK-CURRENT` + `STALE: 0` @`43511cb63f493157bea60e95539d6c957073e8ad` (short `43511cb`),
   DEVSESS33-carried tokens `SPEC-CURRENT` @`d7cae828732e1e0595b637fa171eeadd80a7375a` (short `d7cae82`),
   DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
   BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
   (`OBSOLETE-BY-DESIGN`, exact4; STOCKSESS34-folded-v141 / PITGATE31-folded-v141 / PHONEREADY33-carried-v140 / STOCKREADY36-carried-v140 / DEVSESS33-carried-v139 / PITGATE30-carried-v139 / STOCKSESS33-carried-v139 / RELEASE168-snapshot / RELEASE167-snapshot
   are evidence in §1a, not additions), residual count
   + rank order (confirm/no-reorder vs v140), tree-leaf count
   (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
   `acpi/HANGSYNTH140-AUDIT.md` §5), live bounded checks
   (STOCKSESS34-folded tokens live, PITGATE31-folded tokens live, STOCKSESS33/PITGATE30 carried tokens live, PHONEREADY33/STOCKREADY36/DEVSESS33 carried tokens live, RELEASE168 snapshot-or-absent printed, RELEASE167 snapshot-or-absent PRESENT printed, dump 389B, parser sha carried). No builds, no img
    hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth141/`, flips
   token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth141/` removed, verified absent;
   harness re-run PASS post-cleanup. Logs:
   `logs/phase-hangsynth141-*.log`.

Deliverables only: this audit (`acpi/HANGSYNTH141-AUDIT.md`), `scripts/test-hangsynth141.py`,
`logs/phase-hangsynth141-*.log`. No git ops, no builds, no QEMU.
