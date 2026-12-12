# HANGSYNTH129-AUDIT — hang ruled-out registry v128 delta update (host-only docs, DEVSESS30 folded)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth129/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth129-*.log`.
Base: `acpi/HANGSYNTH128-AUDIT.md` PRESENT at snapshot (58471 B, 354 lines, `scripts/test-hangsynth128.py` PRESENT 13704 B, `logs/phase-hangsynth128-*` count 6, `tmp/phase-hangsynth128` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (PITGATE27-folded D128-01 there, STOCKSESS30-carried D127-01 cross-check there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v128
(carried, PITGATE27 folded v128 D128-01 there).
This file is a delta vs v128, not a full registry reprint: no v128 verdict
flips on boot-cause; counts carried unchanged.
v129 delta facts: DEVSESS31 sibling snapshot-or-absent this lane: `DEVSESS31-AUDIT.md` ABSENT at snapshot (no `DEVSESS31-AUDIT.md` at project root, no `acpi/DEVSESS31-AUDIT.md`, `scripts/test-devsess31.py` ABSENT at snapshot, `logs/phase-devsess31-*` count 0 at snapshot, `tmp/phase-devsess31` ABSENT at snapshot, snapshot-or-absent stated) — DEVSESS30 is therefore the newest devsess present, DEVSESS30 folded here at v129 (D129-01, first fold), version folded DEVSESS30:
`SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there (short `0c07af9` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only;
stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there;
flash STOP unchanged;
DEVSESS30-carried if DEVSESS31 absent stated (DEVSESS31 ABSENT here, DEVSESS30 folded-current at v129); DEVSESS29-carried predecessor stated (D126-01 folded v126, carried here, not folded anew at v129); version folded DEVSESS30 at v129;
flash STOP unchanged;
PITGATE27-carried cross-check (D128-01 folded v128, carried here, NOT folded as a separate v129 row): `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only;
flash STOP unchanged;
STOCKSESS30-carried cross-check (D127-01 folded v127, carried here, NOT folded as a separate v129 row): `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there (short `6718728` there), `STALE: 0` there, closure words only;
flash STOP unchanged;
RELEASE149 sibling snapshot-or-absent this lane: PRESENT at snapshot (28038 B, 149 lines, `scripts/test-release149.py` PRESENT 14932 B, `logs/phase-release149-*` count 6 at snapshot, `tmp/phase-release149` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a v129 delta row (fold newest devsess words only this lane):
flash STOP unchanged.
RELEASE148 sibling snapshot-or-absent this lane: PRESENT at snapshot (28521 B, 149 lines, `scripts/test-release148.py` PRESENT 15088 B, `logs/phase-release148-*` count 5, `tmp/phase-release148` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a v129 delta row (fold newest devsess words only this lane):
flash STOP unchanged.
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V129: 4
LIVE-RESIDUALS-V128: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth129-probe.log`):
`acpi/HANGSYNTH128-AUDIT.md` PRESENT (58471 B, 354 lines, `scripts/test-hangsynth128.py` PRESENT 13704 B, `logs/phase-hangsynth128-*` count 6, `tmp/phase-hangsynth128` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (PITGATE27-folded D128-01 there), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS31-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (no `DEVSESS31-AUDIT.md` at project root, no `acpi/DEVSESS31-AUDIT.md`, `scripts/test-devsess31.py` ABSENT at snapshot, `logs/phase-devsess31-*` count 0 at snapshot, `tmp/phase-devsess31` ABSENT at snapshot, snapshot-or-absent stated; therefore DEVSESS30-folded here, version folded DEVSESS30 at v129, DEVSESS30-carried if DEVSESS31 absent stated; DEVSESS29-carried predecessor); flash STOP unchanged.
`DEVSESS30-AUDIT.md` PRESENT at snapshot (19125 B, 152 lines, `scripts/test-devsess30.py` PRESENT 6838 B, `logs/phase-devsess30-*` count 7 at snapshot, `tmp/phase-devsess30` ABSENT at snapshot = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there (short `0c07af9` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v129 D129-01 here (first fold); stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; flash STOP unchanged.
`DEVSESS29-AUDIT.md` PRESENT at snapshot (19081 B, 152 lines, `scripts/test-devsess29.py` PRESENT 6587 B, `logs/phase-devsess29-*` count 7, `tmp/phase-devsess29` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there (short `74dc6b1` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v126 D126-01 carried here (not folded anew at v129); flash STOP unchanged.
`PITGATE27-AUDIT.md` PRESENT at snapshot (8489 B, 173 lines, `scripts/test-pitgate27.py` PRESENT 7511 B, `logs/phase-pitgate27-*` count 6, `tmp/phase-pitgate27` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v128 D128-01 carried here (not folded anew at v129); stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`PITGATE26-AUDIT.md` PRESENT at snapshot (8526 B, 173 lines, `scripts/test-pitgate26.py` PRESENT 7511 B, `logs/phase-pitgate26-*` count 6, `tmp/phase-pitgate26` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v125 D125-01 carried here (not folded anew at v129); stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`STOCKSESS30-AUDIT.md` PRESENT at snapshot (14774 B, 196 lines, `scripts/test-stocksess30.py` PRESENT 11336 B, `logs/phase-stocksess30-*` count 5, `tmp/phase-stocksess30` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there (short `6718728` there), `STALE: 0` there, closure words only, folded v127 D127-01 carried here (not folded anew at v129); stale quoted if any: `STALE: 0` there verbatim, `No STALE token found` there verbatim, `nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKSESS29-AUDIT.md` PRESENT at snapshot (14054 B, 182 lines, `scripts/test-stocksess29.py` PRESENT 10198 B, `logs/phase-stocksess29-*` count 5, `tmp/phase-stocksess29` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` there (short `ec580bf` there), `STALE: 0` there, closure words only, folded v124 D124-01 carried here (not folded anew at v129); stale quoted if any: `STALE: 0` there verbatim, `No STALE token found` there verbatim, `nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`RELEASE149-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28038 B, 149 lines, `scripts/test-release149.py` PRESENT 14932 B, `logs/phase-release149-*` count 6 at snapshot, `tmp/phase-release149` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v129 delta row; sibling at project root, not `acpi/`; no `acpi/RELEASE149-AUDIT.md`); flash STOP unchanged.
`RELEASE148-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28521 B, 149 lines, `scripts/test-release148.py` PRESENT 15088 B, `logs/phase-release148-*` count 5, `tmp/phase-release148` ABSENT = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v129 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
`PITGATE28-AUDIT.md` sibling snapshot-or-absent (carried): ABSENT at snapshot (no `PITGATE28-AUDIT.md` at project root, no `acpi/PITGATE28-AUDIT.md`, `scripts/test-pitgate28.py` ABSENT at snapshot, `logs/phase-pitgate28-*` count 0 at snapshot, `tmp/phase-pitgate28` ABSENT at snapshot, snapshot-or-absent stated; PITGATE27-folded v128 D128-01 carried here, not folded anew at v129); flash STOP unchanged.
All other v128 §0 siblings are carried here §0 by reference to v128 `acpi/HANGSYNTH128-AUDIT.md` §0 — successor recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH128
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH128-AUDIT.md` (base, `acpi/`) | PRESENT (58471 B, 354 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, PITGATE27-folded D128-01 there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded DEVSESS30 at v129 |
| `DEVSESS31-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, no `acpi/DEVSESS31-AUDIT.md`, `scripts/test-devsess31.py` ABSENT, `logs/phase-devsess31-*` count 0, `tmp/phase-devsess31` ABSENT, snapshot-or-absent stated): NOT folded (absent); therefore DEVSESS30-folded here, version folded DEVSESS30 at v129, DEVSESS30-carried if DEVSESS31 absent stated, flash STOP unchanged |
| `DEVSESS30-AUDIT.md` (sibling, root) | PRESENT (19125 B, 152 lines, `scripts/test-devsess30.py` PRESENT 6838 B) at snapshot (`logs/phase-devsess30-*` count 7, `tmp/phase-devsess30` ABSENT = lane cleaned, snapshot-or-absent): folded v129 D129-01 here — `SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there (short `0c07af9` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, flash STOP unchanged, version folded DEVSESS30 at v129 (DEVSESS30 folded v129 D129-01) |
| `DEVSESS29-AUDIT.md` (sibling, root) | PRESENT (19081 B, 152 lines, `scripts/test-devsess29.py` PRESENT 6587 B) at snapshot (`logs/phase-devsess29-*` count 7, `tmp/phase-devsess29` ABSENT = lane cleaned, snapshot-or-absent): folded v126 D126-01 carried here, NOT folded anew at v129 — `SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there (short `74dc6b1` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, flash STOP unchanged, version folded DEVSESS30 at v129 (DEVSESS29 folded v126 D126-01) |
| `PITGATE27-AUDIT.md` (sibling, root) | PRESENT (8489 B, 173 lines, `scripts/test-pitgate27.py` PRESENT 7511 B) at snapshot (`logs/phase-pitgate27-*` count 6, `tmp/phase-pitgate27` ABSENT = lane cleaned, snapshot-or-absent): folded v128 D128-01 carried here, NOT folded anew at v129 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged, version folded DEVSESS30 at v129 (PITGATE27 folded v128 D128-01) |
| `PITGATE26-AUDIT.md` (sibling, root) | PRESENT (8526 B, 173 lines, `scripts/test-pitgate26.py` PRESENT 7511 B) at snapshot (`logs/phase-pitgate26-*` count 6, `tmp/phase-pitgate26` ABSENT = lane cleaned, snapshot-or-absent): folded v125 D125-01 carried here, NOT folded anew at v129 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged, version folded DEVSESS30 at v129 (PITGATE26 folded v125 D125-01) |
| `STOCKSESS30-AUDIT.md` (sibling, root) | PRESENT (14774 B, 196 lines, `scripts/test-stocksess30.py` PRESENT 11336 B) at snapshot (`logs/phase-stocksess30-*` count 5, `tmp/phase-stocksess30` ABSENT = lane cleaned, snapshot-or-absent): folded v127 D127-01 carried here, NOT folded anew at v129 — `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there (short `6718728` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded DEVSESS30 at v129 (STOCKSESS30 folded v127 D127-01) |
| `STOCKSESS29-AUDIT.md` (sibling, root) | PRESENT (14054 B, 182 lines, `scripts/test-stocksess29.py` PRESENT 10198 B) at snapshot (`logs/phase-stocksess29-*` count 5, `tmp/phase-stocksess29` ABSENT = lane cleaned, snapshot-or-absent): folded v124 D124-01 carried here, NOT folded anew at v129 — `SPEC-CURRENT` @`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` there (short `ec580bf` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded DEVSESS30 at v129 (STOCKSESS29 folded v124 D124-01) |
| `RELEASE149-AUDIT.md` (sibling, root) | PRESENT (28038 B, 149 lines, `scripts/test-release149.py` PRESENT 14932 B at snapshot, `logs/phase-release149-*` count 6 at snapshot, `tmp/phase-release149` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot only); flash STOP unchanged, version folded DEVSESS30 at v129 |
| `RELEASE148-AUDIT.md` (sibling, root) | PRESENT (28521 B, 149 lines, `scripts/test-release148.py` PRESENT 15088 B at snapshot, `logs/phase-release148-*` count 5 at snapshot, `tmp/phase-release148` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated): NOT folded §1 (snapshot only); flash STOP unchanged, version folded DEVSESS30 at v129 |
| `PITGATE28-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, no `acpi/PITGATE28-AUDIT.md`, `scripts/test-pitgate28.py` ABSENT, `logs/phase-pitgate28-*` count 0, `tmp/phase-pitgate28` ABSENT, snapshot-or-absent stated): NOT folded (absent), carried snapshot only; flash STOP unchanged, version folded DEVSESS30 at v129 |

## 1. Delta table vs v128

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v128; the v129 delta adds exactly one new registry row (DEVSESS31 ABSENT at snapshot, DEVSESS30 folded D129-01), so carried counts above do not change; there is no D120-01 row (v120 DELTA-ROWS 0, STOCKSESS27-carried), D128-01 is carried here (PITGATE27 folded v128), D127-01 is carried here (STOCKSESS30 folded v127), D126-01 is carried here (DEVSESS29 folded v126), D125-01 carried here (PITGATE26 folded v125, no new fold at v129), D124-01 carried here (STOCKSESS29 folded v124, predecessor), D123-01 carried here (DEVSESS28 folded v123), D122-01 carried here (PITGATE25 folded v122), D121-01 carried here (STOCKSESS28 folded v121), D119-01..D112-01 carried here unchanged in substance (see v128 §1 rows). Every row states boot-cause effect explicitly: NONE on every row; DEVSESS30-folded effect is closure words only (DEVSESS30 first folded v129 D129-01 here, DEVSESS31 ABSENT at v129 snapshot, flash STOP unchanged, version folded DEVSESS30); PITGATE27-carried effect is gate words only (D128-01 folded v128); DEVSESS29-carried effect is closure words only (D126-01 folded v126); STOCKSESS30-carried effect is closure words only (D127-01 folded v127); STOCKSESS29-carried effect is closure words only (D124-01 folded v124); earlier carried rows likewise closure/gate words only; residuals/tree NO-CHANGE on every row; harness/device effect per row.


| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D129-01 | DEVSESS30 present / DEVSESS30 folded closure words only at v129 (flash STOP unchanged all); DEVSESS29 present not folded anew at v129 (folded v126 D126-01 carried predecessor); DEVSESS31 ABSENT at v129 snapshot, DEVSESS30 not folded at v128 | DEVSESS29 folded at v126 D126-01, carried at v127-v128 (DEVSESS30 absent/not folded at v128 §0 via DEVSESS29-carried cross-check there, DELTA-ROWS 1, no D120-01 row); DEVSESS30 absent not folded at v128 (carried cross-check there); DEVSESS31 absent at v129 snapshot | DEVSESS30-FOLDED-V129-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `DEVSESS31-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, no `acpi/DEVSESS31-AUDIT.md`, `scripts/test-devsess31.py` ABSENT at snapshot, `logs/phase-devsess31-*` count 0, `tmp/phase-devsess31` ABSENT, snapshot-or-absent), so newest devsess present is DEVSESS30 to fold, DEVSESS30-carried if DEVSESS31 absent stated (DEVSESS31 absent here, DEVSESS30 folded-current at v129), DEVSESS29-carried predecessor stated; version folded DEVSESS30 at v129 (DEVSESS30 folded v129 D129-01); `DEVSESS30-AUDIT.md` PRESENT at snapshot (19125 B, 152 lines, `scripts/test-devsess30.py` PRESENT 6838 B, `logs/phase-devsess30-*` count 7 at snapshot, `tmp/phase-devsess30` ABSENT at snapshot = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there (short `0c07af9` there), `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, commits `178e774` `9a483df` `6718728` `40d5771` `fb043f0` `0c07af9` there, diff vs `fb043f043a1b461c2142c02deaaffe4ab57be320` (`fb043f0`) empty over core sources there, `Execution stays gated` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there (PITGATE27 rc=2 verbatim there), parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there, no verdict flip there; version folded DEVSESS30 at v129 (DEVSESS30 folded here v129 D129-01, not DEVSESS29-carried); DEVSESS29-carried cross-check there (`DEVSESS29-AUDIT.md` PRESENT (19081 B, 152 lines) there at snapshot here, `SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v126 D126-01 carried, NOT folded separate v129 row there, not folded anew at v129 there); PITGATE27-carried cross-check there (`PITGATE27-AUDIT.md` PRESENT (8489 B, 173 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v128 D128-01 carried, NOT folded separate v129 row there); STOCKSESS30-carried cross-check there (`STOCKSESS30-AUDIT.md` PRESENT (14774 B, 196 lines) there at snapshot here, `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there, `STALE: 0` there, closure words only, folded v127 D127-01 carried, NOT folded separate v129 row there); RELEASE149 snapshot-or-absent words there (`RELEASE149-AUDIT.md` PRESENT (28038 B, 149 lines) there at snapshot here, `scripts/test-release149.py` PRESENT 14932 B at snapshot, `logs/phase-release149-*` count 6 there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v129 row there); RELEASE148 snapshot-or-absent words there (`RELEASE148-AUDIT.md` PRESENT (28521 B, 149 lines) there at snapshot here, `scripts/test-release148.py` PRESENT 15088 B at snapshot, `logs/phase-release148-*` count 5 there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v129 row there); DEVSESS30-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by DEVSESS30 lane there (corroboration is DEVSESS30 harness `scripts/test-devsess30.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-devsess30.py` is not in the obsolete-4 set, `test-devsess29.py` is not in the obsolete-4 set, `test-pitgate27.py` is not in the obsolete-4 set, `test-stocksess30.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D128-01 | PITGATE27 present / PITGATE27 folded gate words only at v128 (flash STOP unchanged all); PITGATE26 present not folded anew at v128 (folded v125 D125-01 carried predecessor); PITGATE27 ABSENT at first probe this lane, PRESENT at snapshot recheck, PITGATE28 ABSENT at v128 snapshot, PITGATE27 not folded at v127 | PITGATE26 folded at v125 D125-01, carried at v126-v127 (PITGATE27 ABSENT snapshot §0 only at v125-v127, not folded; STOCKSESS30 folded v127 D127-01 there, DELTA-ROWS 1, no D120-01 row); PITGATE27 absent not folded at v127 (snapshot §0 only); PITGATE28 absent at v128 snapshot | PITGATE27-FOLDED-V128-GATE-WORDS-FLASH-STOP-UNCHANGED | `PITGATE28-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, no `acpi/PITGATE28-AUDIT.md`, `scripts/test-pitgate28.py` ABSENT at snapshot, `logs/phase-pitgate28-*` count 0, `tmp/phase-pitgate28` ABSENT, snapshot-or-absent), so newest pitgate present is PITGATE27 to fold, PITGATE27-carried if PITGATE28 absent stated (PITGATE28 absent here, PITGATE27 folded-current at v128), PITGATE26-carried predecessor stated; version folded DEVSESS30 at v129 (PITGATE27 folded v128 D128-01); `PITGATE27-AUDIT.md` PRESENT at snapshot recheck (8489 B, 173 lines, `scripts/test-pitgate27.py` PRESENT 7511 B, `logs/phase-pitgate27-*` count 6 at snapshot recheck, `tmp/phase-pitgate27` ABSENT at snapshot recheck = lane cleaned, snapshot-or-absent, concurrent-landing this lane: ABSENT at first probe, PRESENT at snapshot recheck): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there, no verdict flip there; version folded DEVSESS30 at v129 (PITGATE27 folded here v128 D128-01, not PITGATE26-carried); PITGATE26-carried cross-check there (`PITGATE26-AUDIT.md` PRESENT (8526 B, 173 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v125 D125-01 carried, NOT folded separate v128 row there, not folded anew at v128 there); STOCKSESS30-carried cross-check there (`STOCKSESS30-AUDIT.md` PRESENT (14774 B, 196 lines) there at snapshot here, `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there, `STALE: 0` there, closure words only, folded v127 D127-01 carried, NOT folded separate v128 row there); DEVSESS29-carried cross-check there (`DEVSESS29-AUDIT.md` PRESENT (19081 B, 152 lines) there at snapshot here, `SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v126 D126-01 carried, NOT folded separate v128 row there); RELEASE147 snapshot-or-absent words there (`RELEASE147-AUDIT.md` PRESENT (27835 B, 147 lines) there at snapshot here, `scripts/test-release147.py` PRESENT 14974 B at snapshot, `logs/phase-release147-*` count 6 there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v128 row there); RELEASE146 snapshot-or-absent words there (`RELEASE146-AUDIT.md` PRESENT (26897 B, 147 lines) there at snapshot here, `scripts/test-release146.py` PRESENT 14700 B at snapshot, `logs/phase-release146-*` count 5 there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v128 row there); PITGATE27-folded effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by PITGATE27 lane there (corroboration is PITGATE27 harness `scripts/test-pitgate27.py` PRESENT at snapshot recheck), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate27.py` is not in the obsolete-4 set, `test-pitgate26.py` is not in the obsolete-4 set, `test-stocksess30.py` is not in the obsolete-4 set, `test-devsess29.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D127-01 | STOCKSESS30 present / STOCKSESS30 folded closure words only at v127 (flash STOP unchanged all); STOCKSESS29 present not folded anew at v127 (folded v124 D124-01 carried predecessor); STOCKSESS30 ABSENT at first probe this lane, PRESENT at snapshot recheck, STOCKSESS31 ABSENT at v127 snapshot, STOCKSESS30 not folded at v126 | STOCKSESS29 folded at v124 D124-01, carried at v125-v126 (STOCKSESS30 ABSENT snapshot §0 only at v126 via DEVSESS lane, not folded; DEVSESS29 folded v126 D126-01 there, DELTA-ROWS 1, no D120-01 row); STOCKSESS30 absent not folded at v126 (snapshot §0 only); STOCKSESS31 absent at v127 snapshot | STOCKSESS30-FOLDED-V127-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `STOCKSESS31-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, no `acpi/STOCKSESS31-AUDIT.md`, `scripts/test-stocksess31.py` ABSENT at snapshot, `logs/phase-stocksess31-*` count 0, `tmp/phase-stocksess31` ABSENT, snapshot-or-absent), so newest stocksess present is STOCKSESS30 to fold, STOCKSESS30-carried if STOCKSESS31 absent stated (STOCKSESS31 absent here, STOCKSESS30 folded-current at v127), STOCKSESS29-carried predecessor stated; version folded DEVSESS30 at v129 (STOCKSESS30 folded v127 D127-01); `STOCKSESS30-AUDIT.md` PRESENT at snapshot recheck (14774 B, 196 lines, `scripts/test-stocksess30.py` PRESENT 11269 B, `logs/phase-stocksess30-*` count 1 at snapshot recheck, `tmp/phase-stocksess30` PRESENT at snapshot recheck (concurrent lane in flight, snapshot-or-absent), concurrent-landing this lane: ABSENT at first probe, PRESENT at snapshot recheck): verdict quoted — `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there (short `6718728` there), `STALE: 0` there, prior heads `9a483df` `178e774` `ec580bf` `b0ba53a` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` there, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found` there verbatim, `nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; version folded DEVSESS30 at v129 (STOCKSESS30 folded here v127 D127-01, not STOCKSESS29-carried); STOCKSESS29-carried cross-check there (`STOCKSESS29-AUDIT.md` PRESENT (14054 B, 182 lines) there at snapshot here, `SPEC-CURRENT` @`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` there, `STALE: 0` there, closure words only, folded v124 D124-01 carried, NOT folded separate v127 row there, not folded anew at v127 there); DEVSESS29-carried cross-check there (`DEVSESS29-AUDIT.md` PRESENT (19081 B, 152 lines) there at snapshot here, `SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v126 D126-01 carried, NOT folded separate v127 row there); PITGATE26-carried cross-check there (`PITGATE26-AUDIT.md` PRESENT (8526 B, 173 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v125 D125-01 carried, NOT folded separate v127 row there); RELEASE147 snapshot-or-absent words there (`RELEASE147-AUDIT.md` PRESENT (27843 B, 147 lines) there at snapshot recheck here, `scripts/test-release147.py` PRESENT at snapshot recheck, `logs/phase-release147-*` count 0 there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v127 row there); RELEASE146 snapshot-or-absent words there (`RELEASE146-AUDIT.md` PRESENT (26897 B, 147 lines) there at snapshot here, `scripts/test-release146.py` PRESENT 14700 B at snapshot, `logs/phase-release146-*` count 5 there, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v127 row there); STOCKSESS30-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by STOCKSESS30 lane there (corroboration is STOCKSESS30 harness `scripts/test-stocksess30.py` PRESENT at snapshot recheck), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess30.py` is not in the obsolete-4 set, `test-stocksess29.py` is not in the obsolete-4 set, `test-devsess29.py` is not in the obsolete-4 set, `test-pitgate26.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |

Notes (v129): DEVSESS31 ABSENT at snapshot — newest devsess present is DEVSESS30, DEVSESS30 folded at v129 (D129-01 here; version folded DEVSESS30 at v129; DEVSESS30-carried if DEVSESS31 absent stated). DEVSESS29-carried predecessor (D126-01 folded v126). PITGATE27-carried (D128-01 folded v128). STOCKSESS30-carried (D127-01 folded v127). RELEASE149 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v129. RELEASE148 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v129. Flash STOP unchanged on the D129-01 row (closure words, DEVSESS30-folded-v129).
Notes (v128, carried): PITGATE28 ABSENT at snapshot — newest pitgate present is PITGATE27, PITGATE27 folded at v128 (D128-01 here; version folded DEVSESS30 at v129; PITGATE27-carried if PITGATE28 absent stated). PITGATE27 concurrent-landing this lane: ABSENT at first probe, PRESENT at snapshot recheck. PITGATE26-carried predecessor (D125-01 folded v125). STOCKSESS30-carried (D127-01 folded v127). DEVSESS29-carried (D126-01 folded v126). RELEASE147 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v128. RELEASE146 snapshot-or-absent PRESENT, snapshot §0 only, NOT folded v128. Flash STOP unchanged on the D128-01 row (gate words, PITGATE27-folded-v128).
Notes (v127, carried): STOCKSESS31 ABSENT at v127 snapshot — newest stocksess present was STOCKSESS30, STOCKSESS30 folded at v127 (D127-01 there; version folded DEVSESS30 at v129; STOCKSESS30-carried if STOCKSESS31 absent stated there). STOCKSESS29-carried predecessor (D124-01 folded v124). DEVSESS29-carried (D126-01 folded v126). PITGATE26-carried (D125-01 folded v125). RELEASE147 snapshot-or-absent PRESENT at v127 snapshot, snapshot §0 only there, NOT folded v127 there. RELEASE146 snapshot-or-absent PRESENT there, snapshot §0 only there, NOT folded v127 there. Flash STOP unchanged on the D127-01 row (closure words, STOCKSESS30-folded-v127).
Notes (v126, carried): DEVSESS29 folded at v126 (D126-01 there; version folded DEVSESS30 at v129). Earlier carried rows D125-01, D124-01, D123-01, D122-01, D121-01, D119-01, D118-01, D117-01, D116-01, D115-01, D114-01, D113-01, D112-01 likewise closure/gate words only, boot-cause NONE, flash STOP unchanged. Live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there (v127-carried quote).

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS30-folded-v129 (DEVSESS31-ABSENT, D129-01) / DEVSESS31-ABSENT / PITGATE27-carried-v128 (D128-01 carried) / PITGATE28-ABSENT / STOCKSESS30-carried-v127 (D127-01 carried) / RELEASE149-snapshot (§0) / RELEASE148-snapshot (§0) / RELEASE147-snapshot (§0) / RELEASE146-snapshot (§0) / DEVSESS29-carried-v126 (D126-01 carried) / PITGATE26-carried-v125 (D125-01 carried) / STOCKSESS29-carried-v124 (D124-01 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v129 health sweeps (carried
from v128 §1a, no change — DEVSESS30-folded-v129 (DEVSESS31-ABSENT, D129-01) / DEVSESS31-ABSENT / PITGATE27-carried-v128 (D128-01 carried) / PITGATE28-ABSENT / STOCKSESS30-carried-v127 (D127-01 carried) / RELEASE149-snapshot (§0) / RELEASE148-snapshot (§0) / RELEASE147-snapshot (§0) / RELEASE146-snapshot (§0) / DEVSESS29-carried-v126 (D126-01 carried) / PITGATE26-carried-v125 (D125-01 carried) / STOCKSESS29-carried-v124 (D124-01 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
STOCKSESS30 disposition (D127-01 folded v127, carried here at v128) likewise adds no harness to either set
(`scripts/test-stocksess30.py` is its own lane corroboration, `SPEC-CURRENT` there @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there, closure words only, `test-stocksess30.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded DEVSESS30 at v129; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found` there verbatim, `nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there).
STOCKSESS31 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-stocksess31.py` at snapshot; STOCKSESS30-carried if STOCKSESS31 absent stated, version folded DEVSESS30 at v129).
STOCKSESS29 disposition (D124-01 folded v124, carried here) likewise adds no harness to either set
(`scripts/test-stocksess29.py` is its own lane corroboration, `SPEC-CURRENT` there @`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` there, closure words only, `test-stocksess29.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded DEVSESS30 at v129; not folded anew at v128).
RELEASE147 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release147.py` PRESENT 14974 B at snapshot, `test-release147.py` is not in the obsolete-4 set).
RELEASE146 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release146.py` PRESENT 14700 B at snapshot, `test-release146.py` is not in the obsolete-4 set).
DEVSESS29 disposition (D126-01 folded v126, carried here) likewise adds no harness to either set
(`scripts/test-devsess29.py` is its own lane corroboration, `SPEC-CURRENT` there @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there, closure words only, `test-devsess29.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded DEVSESS30 at v129).
DEVSESS30 disposition (D129-01 folded v129 here) likewise adds no harness to either set
(`scripts/test-devsess30.py` is its own lane corroboration, `SPEC-CURRENT` there @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there, closure words only, `test-devsess30.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded DEVSESS30 at v129; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there).
DEVSESS31 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-devsess31.py` at snapshot; DEVSESS30-carried if DEVSESS31 absent stated, version folded DEVSESS30 at v129).
RELEASE149 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release149.py` PRESENT 14932 B at snapshot, `test-release149.py` is not in the obsolete-4 set).
RELEASE148 disposition (§0 snapshot-or-absent PRESENT) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release148.py` PRESENT 15088 B at snapshot, `test-release148.py` is not in the obsolete-4 set).
PITGATE28 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-pitgate28.py` at snapshot; PITGATE27-carried if PITGATE28 absent stated, version folded DEVSESS30 at v129).
PITGATE27 disposition (D128-01 folded v128 here) likewise adds no harness to either set
(`scripts/test-pitgate27.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate27.py` is not in the obsolete-4 set; PRESENT at snapshot recheck, snapshot-or-absent; version folded DEVSESS30 at v129; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there).
PITGATE26 disposition (D125-01 folded v125, carried here) likewise adds no harness to either set
(`scripts/test-pitgate26.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate26.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded PITGATE26 at v125; version folded DEVSESS30 at v129; not folded anew at v128).
Obsolete set updated exact list (v129):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no DEVSESS31 file in set, no DEVSESS30 file in set, no DEVSESS29 file in set, no PITGATE28 file in set, no PITGATE27 file in set, no PITGATE26 file in set, no STOCKSESS30 file in set, no STOCKSESS31 file in set, no STOCKSESS29 file in set, no RELEASE149 file in set, no RELEASE148 file in set, no RELEASE147 file in set, no RELEASE146 file in set, no DEVSESS28 file in set) — unchanged by DEVSESS30-folded-v129 / DEVSESS31-ABSENT / PITGATE27-carried-v128 / PITGATE28-ABSENT / STOCKSESS30-carried-v127 / RELEASE149-snapshot / RELEASE148-snapshot / RELEASE147-snapshot / RELEASE146-snapshot / DEVSESS29-carried-v126 / PITGATE26-carried-v125 / STOCKSESS29-carried-v124.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v128 (`READINESS-CHAIN: PASS-L5`, v128 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS30-folded-v129 (DEVSESS31-ABSENT, D129-01, closure words only) folds no chain link; PITGATE27-carried-v128 (D128-01 folded v128, gate words only) folds no chain link; PITGATE27-folded-v128 (PITGATE28-ABSENT, D128-01, gate words only) folds no chain link; PITGATE26-carried-v125 (D125-01 folded v125, gate words only) folds no chain link; STOCKSESS30-carried-v127 (D127-01, closure words only) folds no chain link; STOCKSESS29-carried-v124 (D124-01, closure words only) folds no chain link; DEVSESS29-carried-v126 (D126-01, closure words only) folds no chain link; PITGATE26-carried-v125 (D125-01, gate words only) folds no chain link;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v128), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (DEVSESS30-folded-v129 is closure words D129-01, DEVSESS31 ABSENT; PITGATE27-carried-v128 is gate words D128-01, PITGATE28 ABSENT; PITGATE26-carried-v125 is gate words D125-01; STOCKSESS30-carried-v127 is closure words D127-01; STOCKSESS29-carried-v124 is closure words D124-01; DEVSESS29-carried-v126 is closure words D126-01; PITGATE26-carried-v125 is gate words D125-01).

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

STOCKSESS30-carried effect (D127-01 folded v127, carried here at v128, closure words only): `STOCKSESS30-AUDIT.md` PRESENT at snapshot there, `SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` (short `6718728`) there, prior `9a483df` `178e774` `ec580bf` there, `STALE: 0` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS30-carried): `STALE: 0` there verbatim, `No STALE token found` there verbatim, `nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: DEVSESS30 at v129 (STOCKSESS30 folded v127 D127-01 here, not STOCKSESS29-carried; STOCKSESS31 ABSENT at snapshot, STOCKSESS30-carried if STOCKSESS31 absent stated).

STOCKSESS29-carried effect (D124-01 folded v124, carried here, not folded anew at v128, closure words only): `STOCKSESS29-AUDIT.md` PRESENT 14054 B 182 lines there, `SPEC-CURRENT` @`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8` (short `ec580bf`) there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS29-carried): `STALE: 0` there verbatim, `No STALE token found` there verbatim, `nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: DEVSESS30 at v129 (STOCKSESS29 folded v124 D124-01 carried predecessor here; STOCKSESS30 folded v127 D127-01).

DEVSESS30-folded effect (D129-01 folded v129 here, closure words only): `DEVSESS30-AUDIT.md` PRESENT 19125 B 152 lines there, `SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` (short `0c07af9`) there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS30-folded): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there.
Version folded: DEVSESS30 at v129 (DEVSESS30 folded v129 D129-01 here, not DEVSESS29-carried; DEVSESS31 ABSENT at snapshot, DEVSESS30-carried if DEVSESS31 absent stated; prior version folded PITGATE27 at v128, D128-01 carried).

DEVSESS29-carried effect (D126-01 folded v126, carried here, closure words only): `DEVSESS29-AUDIT.md` PRESENT 19081 B 152 lines there, `SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` (short `74dc6b1`) there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS29-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there.
Version folded: DEVSESS30 at v129 (DEVSESS29 folded v126 D126-01 carried here; STOCKSESS30 folded v127 D127-01).

PITGATE26-carried effect (D125-01 folded v125, carried here, not folded anew at v128, gate words only): `PITGATE26-AUDIT.md` PRESENT 8526 B 173 lines there, `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE26-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: DEVSESS30 at v129 (PITGATE26 folded v125 D125-01 carried here, not folded anew at v128; PITGATE27 folded v128 D128-01).

RELEASE147 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (27835 B, 147 lines, `scripts/test-release147.py` PRESENT 14974 B at snapshot, `logs/phase-release147-*` count 6 at snapshot, `tmp/phase-release147` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE149 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (28038 B, 149 lines, `scripts/test-release149.py` PRESENT 14932 B at snapshot, `logs/phase-release149-*` count 6 at snapshot, `tmp/phase-release149` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE148 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (28521 B, 149 lines, `scripts/test-release148.py` PRESENT 15088 B at snapshot, `logs/phase-release148-*` count 5 at snapshot, `tmp/phase-release148` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

PITGATE27-carried effect (D128-01 folded v128, carried here, gate words only; PITGATE27-folded effect at v128 in substance): `PITGATE27-AUDIT.md` PRESENT at snapshot recheck there, `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE27-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: DEVSESS30 at v129 (PITGATE27 folded v128 D128-01 carried, not PITGATE26-carried; PITGATE28 ABSENT at snapshot, PITGATE27-carried if PITGATE28 absent stated; prior version folded STOCKSESS30 at v127, D127-01 carried).
PITGATE28 effect on this gate (§0 snapshot-or-absent ABSENT, not folded): snapshot words only — ABSENT at snapshot here (no `PITGATE28-AUDIT.md` at project root, no `acpi/PITGATE28-AUDIT.md`, `scripts/test-pitgate28.py` ABSENT at snapshot, `logs/phase-pitgate28-*` count 0 at snapshot, `tmp/phase-pitgate28` ABSENT at snapshot, snapshot-or-absent stated; therefore PITGATE27-folded here, version folded DEVSESS30 at v129, PITGATE27-carried if PITGATE28 absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

DEVSESS31 effect on this gate (§0 snapshot-or-absent ABSENT, not folded): snapshot words only — ABSENT at snapshot here (no `DEVSESS31-AUDIT.md` at project root, no `acpi/DEVSESS31-AUDIT.md`, `scripts/test-devsess31.py` ABSENT at snapshot, `logs/phase-devsess31-*` count 0 at snapshot, `tmp/phase-devsess31` ABSENT at snapshot, snapshot-or-absent stated; therefore DEVSESS30-folded here, version folded DEVSESS30 at v129, DEVSESS30-carried if DEVSESS31 absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE146 effect on this gate (§0 snapshot-or-absent PRESENT, not folded):
snapshot words only — PRESENT audit at snapshot here (26897 B, 147 lines, `scripts/test-release146.py` PRESENT 14700 B at snapshot, `logs/phase-release146-*` count 5 at snapshot, `tmp/phase-release146` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v128 §3 carried):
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

## 4. Live residuals v129 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V129: 4 (was LIVE-RESIDUALS-V128: 4 at v128) — order CONFIRMED same as v128 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v129
statement is a closure-words fact (DEVSESS30-folded at v129 D129-01, DELTA-ROWS: 1; DEVSESS31 ABSENT; DEVSESS29-carried predecessor D126-01; PITGATE27-carried at v128 D128-01; PITGATE26-carried predecessor D125-01; STOCKSESS30-carried at v127 D127-01; STOCKSESS29-carried predecessor D124-01), with
boot-cause NONE and device effect none; carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v128 row supplies photo text; DEVSESS30-folded words are closure words only (`SPEC-CURRENT` there @`0c07af9`, `Stale count: 0 DEVSESS1 core tokens` there, DEVSESS31 ABSENT at snapshot), PITGATE27-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, PITGATE28 ABSENT at snapshot), PITGATE26-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS30-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there, `CP-PRESENT: NO` there), STOCKSESS29-folded words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), DEVSESS29-folded words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), RELEASE149 snapshot words are snapshot words only, RELEASE148 snapshot words are snapshot words only, RELEASE147 snapshot words are snapshot words only, RELEASE146 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v129 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS30-folded closure words at v129 (D129-01) plus PITGATE27-carried gate words at v128 (D128-01) plus PITGATE26-carried gate words at v125 (D125-01) plus STOCKSESS30-carried closure words at v127 (D127-01) plus STOCKSESS29-carried closure words at v124 (D124-01) plus DEVSESS29-carried closure words at v126 (D126-01) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v129 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V128: 4.

## 5. Decision tree v129 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v128 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH128-AUDIT.md` §5 (noted verbatim-or-noted: identical to v128 §5 leaf text). DEVSESS30-folded-v129 words add no leaf and reword no leaf; DEVSESS31-ABSENT adds no leaf; PITGATE27-carried-v128 words add no leaf and reword no leaf; PITGATE27-folded-v128 words add no leaf and reword no leaf; PITGATE28-ABSENT adds no leaf; PITGATE26-carried-v125 words add no leaf and reword no leaf; STOCKSESS30-carried-v127 words add no leaf and reword no leaf; STOCKSESS29-carried-v124 words add no leaf and reword no leaf; DEVSESS29-carried-v126 words add no leaf and reword no leaf; PITGATE26-carried-v125 words add no leaf and reword no leaf; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). DEVSESS30-folded-v129 words add no new asset and reword no leaf; PITGATE27-carried-v128 words add no new asset and reword no leaf; PITGATE27-folded-v128 words add no new asset and reword no leaf; PITGATE26-carried-v125 words add no new asset and reword no leaf; STOCKSESS30-carried-v127 words add no new asset and reword no leaf; STOCKSESS29-carried-v124 words add no new asset and reword no leaf; DEVSESS29-carried-v126 words add no new asset and reword no leaf; PITGATE26-carried-v125 words add no new asset and reword no leaf; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v128 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v128 §6 unchanged
(DEVSESS30 D129-01 folded closure words (`SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac` there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated` there, `BOOT-SIZE-NOT-FOUND` there, DEVSESS31 ABSENT at snapshot, version folded DEVSESS30-at-v129) govern the devsess gate, version folded DEVSESS30-at-v129;
PITGATE27 D128-01 folded gate words carried (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, PITGATE28 ABSENT at snapshot, version folded DEVSESS30-at-v129) govern the PIT gate, version folded DEVSESS30-at-v129;
PITGATE26 D125-01 folded gate words carried (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there) govern the PIT-gate predecessor, version folded DEVSESS30-at-v129;
STOCKSESS30 D127-01 folded closure words carried (`SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, version folded DEVSESS30-at-v129) govern the stock gate, version folded DEVSESS30-at-v129;
DEVSESS29 D126-01 folded closure words (`SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807` there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated` there, `BOOT-SIZE-NOT-FOUND` there, version folded DEVSESS30-at-v129) govern the devsess gate, version folded DEVSESS30-at-v129;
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

D129 effects on this whole sequence: DEVSESS31 (§0 snapshot-or-absent ABSENT) no words, no effect, version folded DEVSESS30-at-v129;
DEVSESS30 (D129-01 folded v129 here) closure words only (`SPEC-CURRENT` @`0c07af97866a1133a8acaa23a5c8ae37c56579ac`, `Stale count: 0 DEVSESS1 core tokens`, `Execution stays gated`, version folded DEVSESS30-at-v129);
DEVSESS29 (D126-01 folded v126 carried) closure words only (`SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`, `Stale count: 0 DEVSESS1 core tokens`, `Execution stays gated`, version folded DEVSESS30-at-v129);
RELEASE149 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, version folded DEVSESS30-at-v129;
RELEASE148 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, version folded DEVSESS30-at-v129;
PITGATE28 (§0 snapshot-or-absent ABSENT) no words, no effect, version folded DEVSESS30-at-v129;
PITGATE27 (D128-01 folded v128 carried) gate words only (`Flash STOP unchanged:`, parser rc2 `BOOT-SIZE-NOT-FOUND`, PITGATE27-carried if PITGATE28 absent stated, version folded DEVSESS30-at-v129);
PITGATE26 (D125-01 folded v125 carried) gate words only (`Flash STOP unchanged:`, parser rc2 `BOOT-SIZE-NOT-FOUND`, version folded DEVSESS30-at-v129);
STOCKSESS30 (D127-01 folded v127 carried) closure words only (`SPEC-CURRENT` @`67187280a58b5349dda8b4e67b6e7c73b024ab10`, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded DEVSESS30-at-v129);
STOCKSESS29 (D124-01 folded v124 carried predecessor) closure words only (`SPEC-CURRENT` @`ec580bf31f4f7f1ee5c1ca159e530644e26a2ec8`, `STALE: 0`, version folded DEVSESS30-at-v129);
DEVSESS29 (D126-01 folded v126 carried) closure words only (`SPEC-CURRENT` @`74dc6b17baab25dfb168ef098eaaa00c2b8c5807`, `Stale count: 0 DEVSESS1 core tokens`, `Execution stays gated`, version folded DEVSESS30-at-v129);
RELEASE147 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, version folded DEVSESS30-at-v129;
RELEASE146 (§0 snapshot-or-absent PRESENT) snapshot words only there, no effect, version folded DEVSESS30-at-v129;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth129.py` (stdlib only, `nice -n 10`): delta-row
   count vs `DELTA-ROWS` token (1, DEVSESS31 ABSENT / DEVSESS30 folded D129-01, D128-01 carried, no D120-01 row) + carried D128-01..D112-01 referenced,
   chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
   `SPEC-CURRENT` token with `@0c07af97866a1133a8acaa23a5c8ae37c56579ac` (short `0c07af9`) and L1..L5
   links and PASS-only-with-FD12BUILD-sha+desc enforced in code
   (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
   DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
   BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
   (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS30-folded-v129 / DEVSESS31-ABSENT / PITGATE27-carried-v128 / PITGATE28-ABSENT / STOCKSESS30-carried-v127 / RELEASE149-snapshot / RELEASE148-snapshot / RELEASE147-snapshot / RELEASE146-snapshot / DEVSESS29-carried-v126 / PITGATE26-carried-v125 / STOCKSESS29-carried-v124
   are evidence in §1a, not additions), residual count
   + rank order (confirm/no-reorder vs v128), tree-leaf count
   (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
   `acpi/HANGSYNTH128-AUDIT.md` §5), live bounded checks
   (DEVSESS30-folded tokens live, DEVSESS31 snapshot-or-absent ABSENT printed, DEVSESS29-carried tokens live, PITGATE27-carried tokens live, PITGATE26-carried tokens live, STOCKSESS30-carried tokens live, STOCKSESS29-carried tokens live, RELEASE149 snapshot-or-absent PRESENT printed, RELEASE148 snapshot-or-absent PRESENT printed, dump 389B, parser sha carried). No builds, no img
    hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth129/`, flips
   token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth129/` removed, verified absent;
   harness re-run PASS post-cleanup. Logs:
   `logs/phase-hangsynth129-*.log`.

Deliverables only: this audit (`acpi/HANGSYNTH129-AUDIT.md`), `scripts/test-hangsynth129.py`,
`logs/phase-hangsynth129-*.log`. No git ops, no builds, no QEMU.
