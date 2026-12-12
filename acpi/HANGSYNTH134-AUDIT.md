# HANGSYNTH134-AUDIT — hang ruled-out registry v134 delta update (host-only docs, PITGATE29 folded)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth134/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth134-*.log`.
Base: `acpi/HANGSYNTH133-AUDIT.md` PRESENT at snapshot (48222 B, 327 lines, `scripts/test-hangsynth133.py` PRESENT 11534 B, `logs/phase-hangsynth133-*` count 5, `tmp/phase-hangsynth133` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (STOCKSESS31-folded D133-01 there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v133
(carried, STOCKSESS31 folded v133 D133-01 there).
This file is a delta vs v133, not a full registry reprint: no v133 verdict
flips on boot-cause; counts carried unchanged.
v134 delta facts: PITGATE30 sibling snapshot-or-absent this lane: `PITGATE30-AUDIT.md` ABSENT at first probe (no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at first probe, `logs/phase-pitgate30-*` count 0 at first probe, `tmp/phase-pitgate30` ABSENT at first probe; ABSENT at recheck (no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at recheck, `logs/phase-pitgate30-*` count 0 at recheck, `tmp/phase-pitgate30` ABSENT at recheck), snapshot §0 only here, NOT folded, snapshot-or-absent stated) — PITGATE29 is therefore the newest pitgate present at snapshot and the fold target of this lane (PITGATE29 folded here at v134, D134-01, first fold; at v133 PITGATE29 was not folded there — v133 folded STOCKSESS31 D133-01 there, PITGATE28-carried D131-01 there):
`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, closure/gate words only;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there — no STALE token found in PITGATE29, nothing to quote verbatim as stale;
flash STOP unchanged;
PITGATE29-carried if PITGATE30 absent stated (PITGATE30 ABSENT here, PITGATE29 folded-current at v134); PITGATE28-carried predecessor stated (D131-01 folded v131, carried here, not folded anew at v134); version folded PITGATE29 at v134;
flash STOP unchanged;
STOCKSESS31-carried cross-check (D133-01 folded v133, carried here, NOT folded as a separate v134 row): `SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there (short `2e7d736` there), `STALE: 0` there, closure words only;
flash STOP unchanged;
DEVSESS31-carried cross-check (D132-01 folded v132, carried here, NOT folded as a separate v134 row): `SPEC-CURRENT` @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there (short `106f87e` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only;
flash STOP unchanged;
PITGATE28-carried cross-check (D131-01 folded v131, carried here, NOT folded as a separate v134 row): `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only;
flash STOP unchanged;
RELEASE158 sibling snapshot-or-absent this lane: `RELEASE158-AUDIT.md` ABSENT at first probe (no audit at project root, no `acpi/RELEASE158-AUDIT.md`, `scripts/test-release158.py` ABSENT at first probe, `logs/phase-release158-*` count 1 at first probe, `tmp/phase-release158` ABSENT at first probe; PRESENT at recheck concurrent-landing (29112 B, 157 lines, `scripts/test-release158.py` PRESENT 15430 B at recheck, `logs/phase-release158-*` count 6 at recheck, `tmp/phase-release158` ABSENT at recheck = lane cleaned), snapshot §0 only here, NOT folded as a v134 delta row) — snapshot §0 only, NOT folded as a v134 delta row (fold newest pitgate words only this lane):
flash STOP unchanged.
RELEASE157 sibling snapshot-or-absent this lane: PRESENT at snapshot (29806 B, 156 lines, `scripts/test-release157.py` PRESENT 15655 B, `logs/phase-release157-*` count 5 at snapshot, `tmp/phase-release157` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a v134 delta row (fold newest pitgate words only this lane):
flash STOP unchanged.
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V134: 4
LIVE-RESIDUALS-V133: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth134-probe.log`):
`acpi/HANGSYNTH133-AUDIT.md` PRESENT (48222 B, 327 lines, `scripts/test-hangsynth133.py` PRESENT 11534 B, `logs/phase-hangsynth133-*` count 5, `tmp/phase-hangsynth133` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (STOCKSESS31-folded D133-01 there), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PITGATE30-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at first probe, `logs/phase-pitgate30-*` count 0 at first probe, `tmp/phase-pitgate30` ABSENT at first probe; ABSENT at recheck (no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at recheck, `logs/phase-pitgate30-*` count 0 at recheck, `tmp/phase-pitgate30` ABSENT at recheck), snapshot §0 only here, NOT folded, snapshot-or-absent stated) — therefore PITGATE29-folded here, version folded PITGATE29 at v134, PITGATE29-carried if PITGATE30 absent stated, PITGATE28-carried predecessor (D131-01 folded v131); flash STOP unchanged.
`PITGATE29-AUDIT.md` PRESENT at snapshot (8704 B, 176 lines, `scripts/test-pitgate29.py` PRESENT 7672 B, `logs/phase-pitgate29-*` count 6 at snapshot, `tmp/phase-pitgate29` ABSENT at snapshot = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), `SPEC-CURRENT` there @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there (short `106f87e` there), closure/gate words only, folded v134 D134-01 here (first fold; PITGATE29 not folded at v133 there); stale quoted if any: count 0 `STALE` there, count 0 `stale` there, no STALE token found in PITGATE29, nothing to quote verbatim as stale; flash STOP unchanged.
`PITGATE28-AUDIT.md` PRESENT at snapshot (8743 B, 176 lines, `scripts/test-pitgate28.py` PRESENT 7549 B, `logs/phase-pitgate28-*` count 6, `tmp/phase-pitgate28` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v131 D131-01 carried here (not folded anew at v134); flash STOP unchanged.
`STOCKSESS31-AUDIT.md` PRESENT at snapshot (15150 B, 202 lines, `scripts/test-stocksess31.py` PRESENT 10600 B, `logs/phase-stocksess31-*` count 5 at snapshot, `tmp/phase-stocksess31` ABSENT at snapshot = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there (short `2e7d736` there), `STALE: 0` there, closure words only, folded v133 D133-01 carried here (first fold v133; not folded anew at v134); stale quoted if any: count 7 `STALE` there, count 1 `stale` there, quoted verbatim there — `No STALE token found — nothing to quote verbatim as stale.` there; flash STOP unchanged.
`STOCKSESS30-AUDIT.md` PRESENT at snapshot (14774 B, 196 lines, `scripts/test-stocksess30.py` PRESENT 11336 B, `logs/phase-stocksess30-*` count 5, `tmp/phase-stocksess30` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`40d57714f1b59f7132a9eba0db8d054095780421` there (short `40d5771` there), `STALE: 0` there, closure words only, folded v130 D130-01 carried here (not folded anew at v134); flash STOP unchanged.
`DEVSESS31-AUDIT.md` PRESENT at snapshot (19202 B, 154 lines, `scripts/test-devsess31.py` PRESENT 6808 B, `logs/phase-devsess31-*` count 7, `tmp/phase-devsess31` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there (short `106f87e` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v132 D132-01 carried here (not folded anew at v134); flash STOP unchanged.
`DEVSESS30-AUDIT.md` PRESENT at snapshot (19125 B, 152 lines, `scripts/test-devsess30.py` PRESENT 6838 B, `logs/phase-devsess30-*` count 7, `tmp/phase-devsess30` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there (short `0c07af9` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v129 D129-01 carried here, DEVSESS30-carried (not folded anew at v134); flash STOP unchanged.
`RELEASE158-AUDIT.md` sibling snapshot-or-absent: ABSENT at first probe, PRESENT at recheck concurrent-landing this lane (29112 B, 157 lines, `scripts/test-release158.py` PRESENT 15430 B at recheck, `logs/phase-release158-*` count 6 at recheck, `tmp/phase-release158` ABSENT at recheck = lane cleaned, snapshot-or-absent stated; no `acpi/RELEASE158-AUDIT.md`) — snapshot §0 only here, NOT folded as a v134 delta row (fold scope this lane is pitgate only); flash STOP unchanged.
`RELEASE157-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (29806 B, 156 lines, `scripts/test-release157.py` PRESENT 15655 B, `logs/phase-release157-*` count 5 at snapshot, `tmp/phase-release157` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v134 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
All other v133 §0 siblings are carried here §0 by reference to v133 `acpi/HANGSYNTH133-AUDIT.md` §0 — successor recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH133
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH133-AUDIT.md` (base, `acpi/`) | PRESENT (48222 B, 327 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, STOCKSESS31-folded D133-01 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded PITGATE29 at v134 |
| `PITGATE30-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at first probe, `logs/phase-pitgate30-*` count 0 at first probe, `tmp/phase-pitgate30` ABSENT at first probe; ABSENT at recheck (no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at recheck, `logs/phase-pitgate30-*` count 0 at recheck, `tmp/phase-pitgate30` ABSENT at recheck), snapshot §0 only here, NOT folded, snapshot-or-absent stated): NOT folded; therefore PITGATE29-folded here, version folded PITGATE29 at v134, PITGATE29-carried if PITGATE30 absent stated, PITGATE28-carried predecessor; flash STOP unchanged |
| `PITGATE29-AUDIT.md` (sibling, root) | PRESENT (8704 B, 176 lines, `scripts/test-pitgate29.py` PRESENT 7672 B) at snapshot (`logs/phase-pitgate29-*` count 6, `tmp/phase-pitgate29` ABSENT = lane cleaned, snapshot-or-absent): folded v134 D134-01 here — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), closure/gate words only, flash STOP unchanged, version folded PITGATE29 at v134 (first fold; not folded at v133) |
| `PITGATE28-AUDIT.md` (sibling, root) | PRESENT (8743 B, 176 lines, `scripts/test-pitgate28.py` PRESENT 7549 B) at snapshot (`logs/phase-pitgate28-*` count 6, `tmp/phase-pitgate28` ABSENT = lane cleaned, snapshot-or-absent): folded v131 D131-01 carried here, NOT folded anew at v134 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged, version folded PITGATE29 at v134 (PITGATE28 folded v131 D131-01) |
| `STOCKSESS31-AUDIT.md` (sibling, root) | PRESENT (15150 B, 202 lines, `scripts/test-stocksess31.py` PRESENT 10600 B) at snapshot (`logs/phase-stocksess31-*` count 5, `tmp/phase-stocksess31` ABSENT = lane cleaned, snapshot-or-absent): folded v133 D133-01 carried here, NOT folded anew at v134 — `SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there (short `2e7d736` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, closure words only, flash STOP unchanged, version folded PITGATE29 at v134 (STOCKSESS31 folded v133 D133-01) |
| `DEVSESS31-AUDIT.md` (sibling, root) | PRESENT (19202 B, 154 lines, `scripts/test-devsess31.py` PRESENT 6808 B) at snapshot (`logs/phase-devsess31-*` count 7, `tmp/phase-devsess31` ABSENT = lane cleaned, snapshot-or-absent): folded v132 D132-01 carried here, NOT folded anew at v134 — `SPEC-CURRENT` @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there (short `106f87e` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, flash STOP unchanged, version folded PITGATE29 at v134 (DEVSESS31 folded v132 D132-01) |
| `RELEASE158-AUDIT.md` (sibling, root) | ABSENT at first probe, PRESENT at recheck concurrent-landing this lane (29112 B, 157 lines, `scripts/test-release158.py` PRESENT 15430 B at recheck, `logs/phase-release158-*` count 6 at recheck, `tmp/phase-release158` ABSENT at recheck = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot only); flash STOP unchanged, version folded PITGATE29 at v134 |
| `RELEASE157-AUDIT.md` (sibling, root) | PRESENT (29806 B, 156 lines, `scripts/test-release157.py` PRESENT 15655 B at snapshot, `logs/phase-release157-*` count 5 at snapshot, `tmp/phase-release157` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot only); flash STOP unchanged, version folded PITGATE29 at v134 |

## 1. Delta table vs v133

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v133; the v134 delta adds exactly one new registry row (PITGATE30 ABSENT at snapshot, PITGATE29 folded D134-01), so carried counts above do not change; there is no D120-01 row (v120 DELTA-ROWS 0, STOCKSESS27-carried), D133-01 is carried here (STOCKSESS31 folded v133), D132-01 is carried here (DEVSESS31 folded v132), D131-01 is carried here (PITGATE28 folded v131), D130-01 is carried here (STOCKSESS30 folded v130), D129-01 is carried here (DEVSESS30 folded v129), D128-01 is carried here (PITGATE27 folded v128), D127-01 is carried here (STOCKSESS30 prior fold v127 @`6718728`), D126-01 is carried here (DEVSESS29 folded v126), D125-01 carried here (PITGATE26 folded v125), D124-01 carried here (STOCKSESS29 folded v124), D123-01 carried here (DEVSESS28 folded v123), D122-01 carried here (PITGATE25 folded v122), D121-01 carried here (STOCKSESS28 folded v121), D119-01..D112-01 carried here unchanged in substance (see v133 §1 rows). Every row states boot-cause effect explicitly: NONE on every row; PITGATE29-folded effect is closure/gate words only (PITGATE29 folded v134 D134-01 here, first fold, PITGATE30 ABSENT at v134 snapshot, flash STOP unchanged, version folded PITGATE29 at v134); STOCKSESS31-carried effect is closure words only (D133-01 folded v133); PITGATE28-carried effect is closure/gate words only (D131-01 folded v131); earlier carried rows likewise closure/gate words only; residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D134-01 | PITGATE29 present / PITGATE29 folded closure/gate words only at v134 (flash STOP unchanged all); PITGATE28 present not folded anew at v134 (folded v131 D131-01 carried predecessor); PITGATE30 ABSENT at v134 snapshot, PITGATE29 not folded at v133 (§0 not folded there, v133 folded STOCKSESS31 D133-01) | PITGATE28 folded at v131 D131-01, carried at v132-v133 (PITGATE29 absent/not-folded at v133, STOCKSESS31 folded v133 D133-01 there, DELTA-ROWS 1, no D120-01 row); PITGATE29 not folded at v133; PITGATE30 absent at v134 snapshot | PITGATE29-FOLDED-V134-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `PITGATE30-AUDIT.md` ABSENT at first probe, ABSENT at recheck (sibling snapshot-or-absent: no audit at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at first probe, `logs/phase-pitgate30-*` count 0 at first probe, `tmp/phase-pitgate30` ABSENT at first probe; ABSENT at recheck, snapshot §0 only here, NOT folded separate v134 row, snapshot-or-absent), so newest pitgate present at probe snapshot is PITGATE29 to fold, PITGATE29-carried if PITGATE30 absent at probe snapshot stated (PITGATE30 absent at probe snapshot here, PITGATE29 folded-current at v134), PITGATE28-carried predecessor stated; version folded PITGATE29 at v134 (PITGATE29 folded v134 D134-01); `PITGATE29-AUDIT.md` PRESENT at snapshot (8704 B, 176 lines, `scripts/test-pitgate29.py` PRESENT 7672 B, `logs/phase-pitgate29-*` count 6 at snapshot, `tmp/phase-pitgate29` ABSENT at snapshot = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, `389B` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there (short `a3078cf` there), `SPEC-CURRENT` there @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there (short `106f87e` there), `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `1517568` there, `measured-dump-governs` there, `PIT-BOOT-OVERSIZE` there, `BOOT_bytes = parsed_int × F` there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, no verdict flip there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, no STALE token found in PITGATE29, nothing to quote verbatim as stale, no verdict flip there; version folded PITGATE29 at v134 (PITGATE29 folded here v134 D134-01, first fold, not PITGATE28-carried); PITGATE28-carried cross-check there (`PITGATE28-AUDIT.md` PRESENT (8743 B, 176 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v131 D131-01 carried, NOT folded separate v134 row there, not folded anew at v134 there); STOCKSESS31-carried cross-check there (`STOCKSESS31-AUDIT.md` PRESENT (15150 B, 202 lines) there at snapshot here, `SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there, `STALE: 0` there, closure words only, folded v133 D133-01 carried, NOT folded separate v134 row there); DEVSESS31-carried cross-check there (`DEVSESS31-AUDIT.md` PRESENT (19202 B, 154 lines) there at snapshot here, `SPEC-CURRENT` @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v132 D132-01 carried, NOT folded separate v134 row there); RELEASE158 snapshot-or-absent words there (`RELEASE158-AUDIT.md` ABSENT there at first probe / PRESENT at recheck there at snapshot here, snapshot §0 only here, NOT folded separate v134 row there); RELEASE157 snapshot-or-absent words there (`RELEASE157-AUDIT.md` PRESENT (29806 B, 156 lines) there at snapshot here, `scripts/test-release157.py` PRESENT 15655 B at snapshot, `logs/phase-release157-*` count 5 there, snapshot §0 only here, NOT folded separate v134 row there); PITGATE29-folded effect closure/gate words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by PITGATE29 lane there (corroboration is PITGATE29 harness `scripts/test-pitgate29.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate29.py` is not in the obsolete-4 set, `test-pitgate28.py` is not in the obsolete-4 set, `test-stocksess31.py` is not in the obsolete-4 set, `test-devsess31.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D133-01 | STOCKSESS31 present / STOCKSESS31 folded closure words only at v133 (flash STOP unchanged all); STOCKSESS30 present not folded anew at v133 (folded v130 D130-01 carried predecessor) | STOCKSESS31 not folded at v132 (§0 not folded there), folded v133 D133-01 | STOCKSESS31-FOLDED-V133-CLOSURE-WORDS-FLASH-STOP-UNCHANGED-CARRIED | Carried here unchanged in substance (see v133 §1 D133-01 row): `STOCKSESS31-AUDIT.md` PRESENT (15150 B, 202 lines) there, `SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there, `STALE: 0` there, closure words only, version folded PITGATE29 at v134 (prior version folded STOCKSESS31 at v133); boot-cause NONE; flash STOP unchanged; device effect: none |

Notes (v134): PITGATE30 ABSENT at snapshot — newest pitgate present is PITGATE29, PITGATE29 folded at v134 (D134-01 here; version folded PITGATE29 at v134; PITGATE29-carried if PITGATE30 absent stated; first fold — PITGATE29 not folded at v133). PITGATE28-carried predecessor (D131-01 folded v131). STOCKSESS31-carried (D133-01 folded v133). DEVSESS31-carried (D132-01 folded v132). RELEASE158 snapshot-or-absent ABSENT at first probe / PRESENT at recheck concurrent-landing, snapshot §0 only, NOT folded v134. RELEASE157 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v134. Flash STOP unchanged on the D134-01 row (closure/gate words, PITGATE29-folded-v134).
Notes (v133, carried): STOCKSESS31 folded at v133 (D133-01 there). Earlier carried rows D132-01..D112-01 likewise closure/gate words only, boot-cause NONE, flash STOP unchanged.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
PITGATE29-folded-v134 (PITGATE30-ABSENT, D134-01) / PITGATE30-ABSENT / STOCKSESS31-carried-v133 (D133-01 carried) / PITGATE28-carried-v131 (D131-01 carried) / STOCKSESS30-carried-v130 (D130-01 carried) / RELEASE158-snapshot (§0) / RELEASE157-snapshot (§0) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v134 health sweeps (carried
from v133 §1a, no change — PITGATE29-folded-v134 (PITGATE30-ABSENT, D134-01) / PITGATE30-ABSENT / STOCKSESS31-carried-v133 (D133-01 carried) / PITGATE28-carried-v131 (D131-01 carried) / STOCKSESS30-carried-v130 (D130-01 carried) / RELEASE158-snapshot (§0) / RELEASE157-snapshot (§0) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
Obsolete set updated exact list (v134):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no PITGATE30 file in set, no PITGATE29 file in set, no PITGATE28 file in set, no STOCKSESS31 file in set, no STOCKSESS30 file in set, no RELEASE158 file in set, no RELEASE157 file in set) — unchanged by PITGATE29-folded-v134 / PITGATE30-ABSENT / STOCKSESS31-carried-v133 / RELEASE158-snapshot / RELEASE157-snapshot.
PITGATE29 disposition (D134-01 folded v134 here, first fold) likewise adds no harness to either set
(`scripts/test-pitgate29.py` is its own lane corroboration, `Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there, closure/gate words only, `test-pitgate29.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PITGATE29 at v134; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, no STALE token found in PITGATE29, nothing to quote verbatim as stale).
PITGATE30 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at first probe and at recheck this lane, snapshot-or-absent; `scripts/test-pitgate30.py` ABSENT at snapshot, `test-pitgate30.py` is not in the obsolete-4 set; PITGATE29-carried if PITGATE30 absent at probe snapshot stated, version folded PITGATE29 at v134).
STOCKSESS31 disposition (D133-01 folded v133 carried) likewise adds no harness to either set
(`SPEC-CURRENT` there, closure words only, `test-stocksess31.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PITGATE29 at v134).
RELEASE158 disposition (§0 snapshot-or-absent ABSENT at first probe, PRESENT at recheck concurrent-landing) likewise adds no harness to either set
(PRESENT at recheck this lane, snapshot-or-absent; `scripts/test-release158.py` PRESENT 15430 B at recheck, `test-release158.py` is not in the obsolete-4 set).
RELEASE157 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release157.py` PRESENT 15655 B at snapshot, `test-release157.py` is not in the obsolete-4 set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v133 (`READINESS-CHAIN: PASS-L5`, v133 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PITGATE29-folded-v134 (PITGATE30-ABSENT, D134-01, closure/gate words only) folds no chain link; STOCKSESS31-carried-v133 (D133-01 folded v133, closure words only) folds no chain link; DEVSESS31-carried-v132 (D132-01 folded v132, closure words only) folds no chain link; PITGATE28-carried-v131 (D131-01 folded v131, closure/gate words only) folds no chain link; all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v133), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (PITGATE29-folded-v134 is closure/gate words D134-01, PITGATE30 ABSENT; STOCKSESS31-carried-v133 is closure words D133-01).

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

PITGATE29-folded effect (D134-01 folded v134 here, first fold, closure/gate words only): `PITGATE29-AUDIT.md` PRESENT 8704 B 176 lines there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `389B` there, `SPEC-CURRENT` there @`a3078cf82f89862211c657b8a780f5773d711774` there, `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `1517568` there, stock `≤ BOOT` gates there, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE29-folded): count 0 `STALE` there, count 0 `stale` there — no STALE token found in PITGATE29, nothing to quote verbatim as stale.
Version folded: PITGATE29 at v134 (PITGATE29 folded v134 D134-01 here, first fold; PITGATE30 ABSENT at snapshot, PITGATE29-carried if PITGATE30 absent stated; prior version folded STOCKSESS31 at v133, D133-01 carried).

STOCKSESS31-carried effect (D133-01 folded v133, carried here, closure words only): `STOCKSESS31-AUDIT.md` PRESENT 15150 B 202 lines there, `SPEC-CURRENT` there @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, stock `≤ BOOT` gates there — evidence words only, no gate flip there. Flash STOP unchanged.
Version folded: PITGATE29 at v134 (STOCKSESS31 folded v133 D133-01 carried predecessor here, not folded anew at v134).

DEVSESS31-carried effect (D132-01 folded v132, carried here, closure words only): `DEVSESS31-AUDIT.md` PRESENT 19202 B 154 lines there, `SPEC-CURRENT` there @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there, `Stale count: 0 DEVSESS1 core tokens` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.
Version folded: PITGATE29 at v134 (DEVSESS31 folded v132 D132-01 carried predecessor here, not folded anew at v134).

PITGATE30 effect on this gate (§0 snapshot-or-absent ABSENT, not folded): snapshot words only — ABSENT at snapshot here (no `PITGATE30-AUDIT.md` at project root, no `acpi/PITGATE30-AUDIT.md`, `scripts/test-pitgate30.py` ABSENT at first probe, `logs/phase-pitgate30-*` count 0 at first probe, `tmp/phase-pitgate30` ABSENT at first probe; ABSENT at recheck, snapshot §0 only here, NOT folded, snapshot-or-absent stated; therefore PITGATE29-folded v134 D134-01 here, version folded PITGATE29 at v134, PITGATE29-carried if PITGATE30 absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE158 effect on this gate (§0 snapshot-or-absent ABSENT at first probe / PRESENT at recheck concurrent-landing, not folded):
snapshot words only — ABSENT at first probe, PRESENT at recheck here (29112 B, 157 lines, `scripts/test-release158.py` PRESENT 15430 B at recheck, `logs/phase-release158-*` count 6 at recheck, `tmp/phase-release158` ABSENT at recheck = lane cleaned, no `acpi/RELEASE158-AUDIT.md`, snapshot-or-absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE157 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (29806 B, 156 lines, `scripts/test-release157.py` PRESENT 15655 B at snapshot, `logs/phase-release157-*` count 5 at snapshot, `tmp/phase-release157` ABSENT at snapshot = lane cleaned), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v133 §3 carried):
live dump still 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
`BOOT_bytes` unknown → STOP all candidates, `67108864` arithmetic clears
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

## 4. Live residuals v134 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V134: 4 (was LIVE-RESIDUALS-V133: 4 at v133) — order CONFIRMED same as v133 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v134
statement is a closure/gate-words fact (PITGATE29-folded at v134 D134-01, DELTA-ROWS: 1; PITGATE30 ABSENT; PITGATE28-carried predecessor D131-01; STOCKSESS31-carried at v133 D133-01; DEVSESS31-carried at v132 D132-01), with
boot-cause NONE and device effect none; carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v133 row supplies photo text; PITGATE29-folded words are closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, PITGATE30 ABSENT at snapshot), STOCKSESS31-carried words are closure words only (`SPEC-CURRENT` there @`2e7d736`, `STALE: 0` there), DEVSESS31-carried words are closure words only (`SPEC-CURRENT` there @`106f87e`), PITGATE28-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), RELEASE158 snapshot words are snapshot words only, RELEASE157 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v133 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE29-folded closure/gate words at v134 (D134-01) plus STOCKSESS31-carried closure words at v133 (D133-01) plus DEVSESS31-carried closure words at v132 (D132-01) plus PITGATE28-carried closure/gate words at v131 (D131-01) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v133 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V133: 4.

## 5. Decision tree v134 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v133 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH133-AUDIT.md` §5 (noted verbatim-or-noted: identical to v133 §5 leaf text). PITGATE29-folded-v134 words add no leaf and reword no leaf; PITGATE30-ABSENT adds no leaf; STOCKSESS31-carried-v133 words add no leaf and reword no leaf; DEVSESS31-carried-v132 words add no leaf and reword no leaf; PITGATE28-carried-v131 words add no leaf and reword no leaf; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). PITGATE29-folded-v134 words add no new asset and reword no leaf; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v133 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v133 §6 unchanged
(PITGATE29 D134-01 folded closure/gate words (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, `mtime_ns=1797012606081462440` there, `67108864` there, PITGATE30 ABSENT at snapshot, version folded PITGATE29-at-v134) govern the PIT gate, version folded PITGATE29-at-v134;
STOCKSESS31 D133-01 folded closure words carried (`SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, version folded PITGATE29-at-v134) govern the stock gate, version folded PITGATE29-at-v134;
DEVSESS31 D132-01 folded closure words carried (`SPEC-CURRENT` @`106f87e2628c54c5cf884cc8444c5c431adb8d8d` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT_bytes` unknown → STOP all there, version folded PITGATE29-at-v134) govern the devsess sequence, version folded PITGATE29-at-v134;
PITGATE28 D131-01 folded gate words carried (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, version folded PITGATE29-at-v134) govern the PIT gate, version folded PITGATE29-at-v134;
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

D134 effects on this whole sequence: PITGATE30 (§0 snapshot-or-absent ABSENT at first probe, ABSENT at recheck) snapshot words only there, no effect, version folded PITGATE29-at-v134;
PITGATE29 (D134-01 folded v134 here) closure/gate words only (`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `size=389` there, PITGATE29-carried if PITGATE30 absent stated, version folded PITGATE29-at-v134);
STOCKSESS31 (D133-01 folded v133 carried) closure words only (`SPEC-CURRENT` @`2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` there, `STALE: 0` there, version folded PITGATE29-at-v134);
DEVSESS31 (D132-01 folded v132 carried) closure words only (version folded PITGATE29-at-v134);
PITGATE28 (D131-01 folded v131 carried) gate words only (version folded PITGATE29-at-v134);
STOCKSESS30 (D130-01 folded v130 carried) closure words only (`SPEC-CURRENT` @`40d57714f1b59f7132a9eba0db8d054095780421`, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded PITGATE29-at-v134);
RELEASE158 (§0 snapshot-or-absent ABSENT at first probe, PRESENT at recheck concurrent-landing) snapshot words only there, no effect, version folded PITGATE29-at-v134;
RELEASE157 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, version folded PITGATE29-at-v134;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth134.py` (stdlib only, `nice -n 10`): delta-row
   count vs `DELTA-ROWS` token (1, PITGATE30 ABSENT / PITGATE29 folded D134-01, D133-01 carried, no D120-01 row) + carried D133-01..D112-01 referenced,
   chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token
   and L1..L5 links and PASS-only-with-FD12BUILD-sha+desc enforced in code
   (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
   PITGATE29 tokens `Flash STOP unchanged:` + parser `rc=2` `BOOT-SIZE-NOT-FOUND` + `size=389` + `mtime_ns=1797012606081462440` + `389B` + `SPEC-CURRENT` @`a3078cf82f89862211c657b8a780f5773d711774` (short `a3078cf`),
   DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
   BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
   (`OBSOLETE-BY-DESIGN`, exact4; PITGATE29-folded-v134 / PITGATE30-ABSENT / STOCKSESS31-carried-v133 / RELEASE158-snapshot / RELEASE157-snapshot
   are evidence in §1a, not additions), residual count
   + rank order (confirm/no-reorder vs v133), tree-leaf count
   (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
   `acpi/HANGSYNTH133-AUDIT.md` §5), live bounded checks
   (PITGATE29-folded tokens live, PITGATE30 snapshot-or-absent state printed (ABSENT first probe / ABSENT recheck), STOCKSESS31-carried tokens live, DEVSESS31-carried tokens live, PITGATE28-carried tokens live, STOCKSESS30-carried tokens live, RELEASE158 snapshot-or-absent state printed (ABSENT first probe / PRESENT recheck), RELEASE157 snapshot-or-absent PRESENT printed, dump 389B, parser sha carried). No builds, no img
    hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth134/`, flips
   token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth134/` removed, verified absent;
   harness re-run PASS post-cleanup. Logs:
   `logs/phase-hangsynth134-*.log`.

Deliverables only: this audit (`acpi/HANGSYNTH134-AUDIT.md`), `scripts/test-hangsynth134.py`,
`logs/phase-hangsynth134-*.log`. No git ops, no builds, no QEMU.
