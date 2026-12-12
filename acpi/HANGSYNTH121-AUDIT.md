# HANGSYNTH121-AUDIT — hang ruled-out registry v120 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth121/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth121-*.log`.
Base: `acpi/HANGSYNTH120-AUDIT.md` PRESENT at snapshot (74780 B, 404 lines, `scripts/test-hangsynth120.py` PRESENT 14654 B, `logs/phase-hangsynth120-*` count 5, `tmp/phase-hangsynth120` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 0 (STOCKSESS27-carried there, no D120-01 row),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v120
(carried).
This file is a delta vs v120, not a full registry reprint: no v120 verdict
flips on boot-cause; counts carried unchanged.
v121 delta facts: STOCKSESS29 sibling snapshot-or-absent this lane: `STOCKSESS29-AUDIT.md` ABSENT at snapshot (no `STOCKSESS29-AUDIT.md` at project root, `scripts/test-stocksess29.py` ABSENT at snapshot, `logs/phase-stocksess29-*` count 0 at snapshot, `tmp/phase-stocksess29` ABSENT at snapshot, snapshot-or-absent stated) — STOCKSESS28 is therefore the newest stocksess present, STOCKSESS28 folded here at v121 (D121-01, first fold; absent at v120 snapshot, no STOCKSESS28 fold at v120), version folded STOCKSESS28:
`SPEC-CURRENT` @`e4a84422b318396791844ca5145c050a64f6d06d` there (short `e4a8442` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there;
stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
STOCKSESS28-folded statement: STOCKSESS29 ABSENT at snapshot, so STOCKSESS28-folded at v121 (STOCKSESS28-carried if STOCKSESS29 absent stated), version folded STOCKSESS28, STOCKSESS27-carried predecessor statement (STOCKSESS27 folded v117 D117-01, carried predecessor here);
flash STOP unchanged;
DEVSESS27-carried cross-check (D119-01 folded v119, carried here, NOT folded as a separate v121 row): `SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only;
flash STOP unchanged;
PITGATE24-carried cross-check (D118-01 folded v118, carried here, NOT folded as a separate v121 row): `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only;
flash STOP unchanged;
RELEASE139 sibling snapshot-or-absent this lane: ABSENT at snapshot
(no `RELEASE139-AUDIT.md` at project root, `scripts/test-release139.py` ABSENT at snapshot, `logs/phase-release139-*` count 0 at snapshot, `tmp/phase-release139` ABSENT at snapshot, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a v121 delta row (absent):
RELEASE139 concurrent-landing note: ABSENT at initial snapshot this lane, PRESENT at harness recheck (27097 B, 150 lines, `scripts/test-release139.py` PRESENT 14888 B, `logs/phase-release139-*` count 5, `tmp/phase-release139` ABSENT, snapshot-or-absent recheck stated) — snapshot §0 only here, NOT folded as a v121 delta row; flash STOP unchanged.
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V121: 4
LIVE-RESIDUALS-V120: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth121-probe.log`):
`acpi/HANGSYNTH120-AUDIT.md` PRESENT (74780 B, 404 lines, `scripts/test-hangsynth120.py` PRESENT 14654 B, `logs/phase-hangsynth121-*` — see log, `logs/phase-hangsynth120-*` count 5, `tmp/phase-hangsynth120` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 0, STOCKSESS27-carried there (no D120-01 row), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`STOCKSESS29-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (no `STOCKSESS29-AUDIT.md` at project root, `scripts/test-stocksess29.py` ABSENT at snapshot, `logs/phase-stocksess29-*` count 0 at snapshot, `tmp/phase-stocksess29` ABSENT at snapshot, snapshot-or-absent stated; therefore STOCKSESS28-folded here, version folded STOCKSESS28; STOCKSESS27-carried predecessor); flash STOP unchanged.
`STOCKSESS28-AUDIT.md` PRESENT at snapshot (13664 B, 174 lines, `scripts/test-stocksess28.py` PRESENT 10064 B, `logs/phase-stocksess28-*` count 5, `tmp/phase-stocksess28` ABSENT = lane cleaned, snapshot-or-absent) — `SPEC-CURRENT` @`e4a84422b318396791844ca5145c050a64f6d06d` there (short `e4a8442` there), `STALE: 0` there, closure words only, folded v121 D121-01 here; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKSESS27-AUDIT.md` PRESENT at snapshot (12591 B, 155 lines, `scripts/test-stocksess27.py` PRESENT 9729 B) — `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, closure words only, folded v117 D117-01 carried predecessor; snapshot-or-absent, version folded STOCKSESS28 at v121; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`RELEASE139-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (no `RELEASE139-AUDIT.md` at project root, `scripts/test-release139.py` ABSENT at snapshot, `logs/phase-release139-*` count 0 at snapshot, `tmp/phase-release139` ABSENT at snapshot, snapshot-or-absent stated; snapshot only here, NOT folded as a v121 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
`RELEASE138-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (27071 B, 149 lines, `scripts/test-release138.py` PRESENT 14842 B at snapshot, `logs/phase-release138-*` count 6 at snapshot, `tmp/phase-release138` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v121 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`DEVSESS27-AUDIT.md` PRESENT at snapshot (18843 B, 149 lines, `scripts/test-devsess27.py` PRESENT 6532 B) — `SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v119 D119-01 carried here; snapshot-or-absent.
`DEVSESS28-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (18853 B, 147 lines, `scripts/test-devsess28.py` PRESENT 6477 B, `logs/phase-devsess28-*` count 7, `tmp/phase-devsess28` ABSENT = lane cleaned, snapshot-or-absent stated) — snapshot §0 only here, NOT folded as a v121 delta row (fold newest stocksess closure words only this lane); DEVSESS27 folded v119 D119-01 carried here; flash STOP unchanged.
`PITGATE24-AUDIT.md` PRESENT at snapshot (8711 B, 175 lines, `scripts/test-pitgate24.py` PRESENT 7511 B) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v118 D118-01 carried; snapshot-or-absent.
`PITGATE25-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (8526 B, 173 lines, `scripts/test-pitgate25.py` PRESENT 7511 B, `logs/phase-pitgate25-*` count 6, `tmp/phase-pitgate25` ABSENT = lane cleaned, snapshot-or-absent stated) — snapshot §0 only here, NOT folded as a v121 delta row (fold newest stocksess closure words only this lane); PITGATE24 folded v118 D118-01 carried here; flash STOP unchanged.
`RELEASE136-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (27084 B, 147 lines, `scripts/test-release136.py` PRESENT 14956 B at snapshot, `logs/phase-release136-*` count 6 at snapshot, `tmp/phase-release136` ABSENT at snapshot, snapshot-or-absent stated; snapshot only here, NOT folded as a v121 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
All other v120 §0 siblings are carried here §0 unchanged from
v119 — snapshot tokens as in v119 `acpi/HANGSYNTH120-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH120
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH120-AUDIT.md` (base, `acpi/`) | PRESENT (74780 B, 404 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 0, STOCKSESS27-carried there, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded STOCKSESS28 at v121 |
| `STOCKSESS29-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, `scripts/test-stocksess29.py` ABSENT, `logs/phase-stocksess29-*` count 0, `tmp/phase-stocksess29` ABSENT, snapshot-or-absent stated): NOT folded (absent); therefore STOCKSESS28-folded here, version folded STOCKSESS28, STOCKSESS28-carried if STOCKSESS29 absent stated, flash STOP unchanged |
| `STOCKSESS28-AUDIT.md` (sibling, root) | PRESENT (13664 B, 174 lines), `scripts/test-stocksess28.py` PRESENT 10064 B) at snapshot (`logs/phase-stocksess28-*` count 5, `tmp/phase-stocksess28` ABSENT = lane cleaned, snapshot-or-absent): folded v121 D121-01 here — `SPEC-CURRENT` @`e4a84422b318396791844ca5145c050a64f6d06d` there (short `e4a8442` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded STOCKSESS28 at v121 (STOCKSESS28 folded v121 D121-01) |
| `STOCKSESS27-AUDIT.md` (sibling, root) | PRESENT (12591 B, 155 lines), `scripts/test-stocksess27.py` PRESENT 9729 B) at snapshot (`logs/phase-stocksess27-*` count 5, `tmp/phase-stocksess27` ABSENT = lane cleaned, snapshot-or-absent): folded v117 D117-01, carried predecessor here, NOT folded §1 new row at v121 — `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there (short `e276c21` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded STOCKSESS28 at v121 (STOCKSESS27 folded v117 D117-01) |
| `RELEASE139-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, `scripts/test-release139.py` ABSENT, `logs/phase-release139-*` count 0, `tmp/phase-release139` ABSENT, snapshot-or-absent stated): NOT folded (absent); snapshot only, NOT folded §1, flash STOP unchanged, version folded STOCKSESS28 at v121 |
| `RELEASE138-AUDIT.md` (sibling, root) | PRESENT audit (27071 B, 149 lines, `scripts/test-release138.py` PRESENT 14842 B at snapshot) at snapshot (`logs/phase-release138-*` count 6 at snapshot, `tmp/phase-release138` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there), flash STOP unchanged |
| `DEVSESS27-AUDIT.md` (sibling, root) | PRESENT (18843 B, 149 lines), `scripts/test-devsess27.py` PRESENT 6532 B) at snapshot (`logs/phase-devsess27-*` count 7, `tmp/phase-devsess27` ABSENT = lane cleaned, snapshot-or-absent): folded v119 D119-01, carried here, NOT folded §1 new row at v121 — `SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there (short `debe2b9` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, flash STOP unchanged, version folded STOCKSESS28 at v121 (DEVSESS27 folded v119 D119-01) |
| `PITGATE24-AUDIT.md` (sibling, root) | PRESENT (8711 B, 175 lines), `scripts/test-pitgate24.py` PRESENT 7511 B) at snapshot (`logs/phase-pitgate24-*` count 6, `tmp/phase-pitgate24` ABSENT = lane cleaned, snapshot-or-absent): folded v118 D118-01, carried here, NOT folded §1 new row at v121 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged, version folded STOCKSESS28 at v121 (PITGATE24 folded v118 D118-01) |

## 1. Delta table vs v120

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v120; the v121 delta adds exactly one new registry row (STOCKSESS29 ABSENT at snapshot, STOCKSESS28 folded D121-01), so carried counts above do not change; there is no D120-01 row (v120 DELTA-ROWS 0, STOCKSESS27-carried). Every row states boot-cause effect explicitly: NONE on every row; STOCKSESS28-folded effect is closure words only (STOCKSESS28 first folded v121 D121-01 here, flash STOP unchanged, version folded STOCKSESS28); STOCKSESS27-carried (D117-01 folded v117) likewise closure words only, predecessor here; DEVSESS27-carried (D119-01 folded v119) likewise closure words only; PITGATE24-carried (D118-01 folded v118) likewise gate words only; DEVSESS26-carried (D116-01 folded v116) likewise closure words only; PITGATE23-carried (D115-01 folded v115) likewise gate words only; earlier carried rows likewise closure/gate words only; residuals/tree NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D121-01 | STOCKSESS28 present / STOCKSESS28 folded closure words only at v121 (flash STOP unchanged all); STOCKSESS27 present not folded anew at v121 (folded v117 D117-01 carried predecessor); STOCKSESS28 ABSENT at v120 snapshot, STOCKSESS29 ABSENT at v121 snapshot, STOCKSESS28 not folded at v120 | STOCKSESS27 folded at v117 D117-01, carried at v118-v120 (STOCKSESS28 absent at v120 snapshot, STOCKSESS27-carried, DELTA-ROWS 0, no D120-01 row); STOCKSESS28 present not folded at v120 (ABSENT at v120 snapshot) | STOCKSESS28-FOLDED-V121-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `STOCKSESS29-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, `scripts/test-stocksess29.py` ABSENT at snapshot, `logs/phase-stocksess29-*` count 0, `tmp/phase-stocksess29` ABSENT, snapshot-or-absent), so newest stocksess present is STOCKSESS28 to fold, STOCKSESS28-carried if STOCKSESS29 absent stated (STOCKSESS29 absent here, STOCKSESS28 folded-current at v121), STOCKSESS27-carried predecessor stated; version folded STOCKSESS28 at v121 (STOCKSESS28 folded v121 D121-01); `STOCKSESS28-AUDIT.md` PRESENT at snapshot (13664 B, 174 lines, `scripts/test-stocksess28.py` PRESENT 10064 B, `logs/phase-stocksess28-*` count 5, `tmp/phase-stocksess28` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` @`e4a84422b318396791844ca5145c050a64f6d06d` there (short `e4a8442` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, live `STOCK-READY.md` sha `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; version folded STOCKSESS28 at v121 (STOCKSESS28 folded here v121 D121-01, not STOCKSESS27-carried); DEVSESS27-carried cross-check there (`DEVSESS27-AUDIT.md` PRESENT (18843 B, 149 lines) there at snapshot here, `SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v119 D119-01 carried, NOT folded separate v121 row there); PITGATE24-carried cross-check there (`PITGATE24-AUDIT.md` PRESENT (8711 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v118 D118-01 carried, NOT folded separate v121 row there); STOCKSESS27-carried cross-check there (`STOCKSESS27-AUDIT.md` PRESENT (12591 B, 155 lines) there at snapshot here, `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, closure words only, folded v117 D117-01 carried predecessor, NOT folded separate v121 row there); RELEASE139 snapshot-or-absent words there (`RELEASE139-AUDIT.md` ABSENT there at snapshot here, `scripts/test-release139.py` ABSENT at snapshot, `logs/phase-release139-*` count 0 there, snapshot §0 only here, NOT folded separate v121 row there); RELEASE138 snapshot-or-absent words there (`RELEASE138-AUDIT.md` PRESENT (27071 B, 149 lines) there at snapshot here, `scripts/test-release138.py` PRESENT 14842 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v121 row there); STOCKSESS28-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by STOCKSESS28 lane there (corroboration is STOCKSESS28 harness `scripts/test-stocksess28.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess28.py` is not in the obsolete-4 set, `test-stocksess27.py` is not in the obsolete-4 set, `test-devsess27.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D119-01 | DEVSESS27 present / DEVSESS27 carried closure words only at v119 (flash STOP unchanged all); STOCKSESS27-carried at v120 folded-v121 statement; DEVSESS27 PRESENT at v119 snapshot, DEVSESS28 ABSENT at v119 snapshot, DEVSESS27 folded v119 D119-01, DEVSESS26 originally folded v116 D116-01 carried predecessor | DEVSESS26 folded at v116 D116-01, carried at v117-v118; DEVSESS27 present not folded at v118, folded v119 D119-01; DEVSESS28 absent at v119 snapshot; STOCKSESS28 absent at v120 snapshot, STOCKSESS27-carried | DEVSESS27-CARRIED-V119-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `DEVSESS28-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, `scripts/test-devsess28.py` ABSENT at snapshot, `logs/phase-devsess28-*` count 0, `tmp/phase-devsess28` ABSENT, snapshot-or-absent), so newest devsess present was DEVSESS27 to fold at v119, DEVSESS27-carried at v120 stated (DEVSESS28 absent here, DEVSESS27 folded-current at v119, carried here at v120), DEVSESS26-carried predecessor stated; version folded STOCKSESS28 at v121 (DEVSESS27 folded v119 D119-01 carried here); `STOCKSESS28-AUDIT.md` ABSENT at v120 snapshot (no audit at project root, `scripts/test-stocksess28.py` ABSENT at snapshot, `logs/phase-stocksess28-*` count 0, `tmp/phase-stocksess28` ABSENT, snapshot-or-absent), so newest stocksess present is STOCKSESS27, STOCKSESS27-carried at v120 stated, no new stocksess fold at v120, version folded STOCKSESS28 at v121; `DEVSESS27-AUDIT.md` PRESENT at snapshot (18843 B, 149 lines, `scripts/test-devsess27.py` PRESENT 6532 B, `logs/phase-devsess27-*` count 7, `tmp/phase-devsess27` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there (short `debe2b9` there), `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, `Execution stays gated` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there, no verdict flip there; version folded STOCKSESS28 at v121 (DEVSESS27 folded here v119 D119-01 carried here, not DEVSESS26-carried); PITGATE24-carried cross-check there (`PITGATE24-AUDIT.md` PRESENT (8711 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v118 D118-01 carried, NOT folded separate v119 row there); STOCKSESS27-carried cross-check there (`STOCKSESS27-AUDIT.md` PRESENT (12591 B, 155 lines) there at snapshot here, `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, closure words only, folded v117 D117-01 carried, NOT folded separate v119 row there); DEVSESS26-carried cross-check there (`DEVSESS26-AUDIT.md` PRESENT (18685 B, 146 lines) there at snapshot here, `SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v116 D116-01 carried, NOT folded separate v119 row there); PITGATE23-carried cross-check there (`PITGATE23-AUDIT.md` PRESENT (8625 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v115 D115-01 carried, NOT folded separate v119 row there); RELEASE134 snapshot-or-absent words there (`RELEASE134-AUDIT.md` PRESENT (27160 B, 148 lines) there at snapshot here, `scripts/test-release134.py` PRESENT 14684 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v120 row there); RELEASE136 snapshot-or-absent words there (`RELEASE136-AUDIT.md` PRESENT (27084 B, 147 lines) there at snapshot here, `scripts/test-release136.py` PRESENT 14956 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v120 row there); DEVSESS27-carried effect closure words only, boot-cause NONE; STOCKSESS27-carried effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by DEVSESS27 lane there (corroboration is DEVSESS27 harness `scripts/test-devsess27.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess27.py` is not in the obsolete-4 set, `test-devsess27.py` is not in the obsolete-4 set, `test-devsess26.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D118-01 | PITGATE24 present / PITGATE24 folded gate words only at v118 (flash STOP unchanged all); DEVSESS27-folded-v119-carried at v120; PITGATE24 PRESENT at v118 snapshot, PITGATE25 ABSENT at v118 snapshot, PITGATE24 not folded at v117, PITGATE23 originally folded v115 D115-01 carried predecessor | PITGATE23 folded at v115 D115-01, carried at v116-v117; PITGATE24 present not folded at v117 (ABSENT at v117 snapshot); PITGATE25 absent at v118 snapshot; DEVSESS27 present not folded at v118, DEVSESS27 folded v119 D119-01 carried at v120 | PITGATE24-CARRIED-V118-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED | `PITGATE25-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, `scripts/test-pitgate25.py` ABSENT at snapshot, `logs/phase-pitgate25-*` count 0, `tmp/phase-pitgate25` ABSENT, snapshot-or-absent), so newest pitgate present is PITGATE24 to fold, PITGATE24-carried if PITGATE25 absent stated (PITGATE25 absent here, PITGATE24 folded-current at v118), PITGATE23-carried predecessor stated; version folded STOCKSESS28 at v121 (PITGATE24 folded v118 D118-01); `PITGATE24-AUDIT.md` PRESENT at snapshot (8711 B, 175 lines, `scripts/test-pitgate24.py` PRESENT 7511 B, `logs/phase-pitgate24-*` count 6, `tmp/phase-pitgate24` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there, no verdict flip there; version folded STOCKSESS28 at v121 (PITGATE24 folded v118 D118-01 carried here, not folded separate v119 row); STOCKSESS27-carried cross-check there (`STOCKSESS27-AUDIT.md` PRESENT (12591 B, 155 lines) there at snapshot here, `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, closure words only, folded v117 D117-01 carried, NOT folded separate v118 row there); DEVSESS26-carried cross-check there (`DEVSESS26-AUDIT.md` PRESENT (18685 B, 146 lines) there at snapshot here, `SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v116 D116-01 carried, NOT folded separate v118 row there); PITGATE23-carried cross-check there (`PITGATE23-AUDIT.md` PRESENT (8625 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v115 D115-01 carried, NOT folded separate v118 row there); RELEASE133 snapshot-or-absent words there (`RELEASE133-AUDIT.md` PRESENT (27890 B, 149 lines) there at snapshot here, `scripts/test-release133.py` PRESENT 15098 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v118 row there); PITGATE24-folded effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by PITGATE24 lane there (corroboration is PITGATE24 harness `scripts/test-pitgate24.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate24.py` is not in the obsolete-4 set, `test-pitgate23.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D117-01 | STOCKSESS27 present / STOCKSESS27 folded closure words only at v117 (flash STOP unchanged all); PITGATE24-folded v118 successor; STOCKSESS27 PRESENT at v117 snapshot, STOCKSESS28 ABSENT at v117 snapshot, STOCKSESS27 not folded at v116 | STOCKSESS26 folded at v114 D114-01, carried at v115-v116; STOCKSESS27 present not folded at v116; STOCKSESS28 absent at v117 snapshot | STOCKSESS27-CARRIED-V117-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D117-01 from v117 unchanged in substance (see v118 §1 D117-01 there): `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there (short `e276c21` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; version folded STOCKSESS28 at v121 (STOCKSESS27 folded v117 D117-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |
| D116-01 | DEVSESS26 present / DEVSESS26 folded closure words only at v116 (flash STOP unchanged all); STOCKSESS27-folded v117 carried successor, PITGATE24-folded v118 successor; DEVSESS26 PRESENT at v116 snapshot, DEVSESS27 ABSENT at v116 snapshot, DEVSESS26 not folded at v115 | DEVSESS25 folded at v113 D113-01, carried at v114-v115; DEVSESS26 present not folded at v115; DEVSESS27 absent at v116 snapshot | DEVSESS26-CARRIED-V116-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D116-01 from v116 unchanged in substance (see v118 §1 D116-01 there): `SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` there (short `21075aa` there), `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; version folded STOCKSESS28 at v121 (DEVSESS26 folded v116 D116-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |
| D115-01 | PITGATE23 present / PITGATE23 folded gate words only at v115 (flash STOP unchanged all); DEVSESS26-folded v116 carried successor, STOCKSESS27-folded v117 carried successor, PITGATE24-folded v118 successor; PITGATE23 PRESENT at v115 snapshot, PITGATE24 ABSENT at v115 snapshot, PITGATE23 not folded at v114 | PITGATE22 folded at v112 D112-01, carried at v113-v114; PITGATE23 present not folded at v114; PITGATE24 absent at v115 snapshot | PITGATE23-CARRIED-V115-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D115-01 from v115 unchanged in substance (see v118 §1 D115-01 there): `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; version folded STOCKSESS28 at v121 (PITGATE23 folded v115 D115-01 carried here, PITGATE24 folded v118 D118-01 successor); boot-cause NONE; flash STOP unchanged; device effect: none |
| D114-01 | STOCKSESS26 present / STOCKSESS26 folded closure words only at v114 (flash STOP unchanged all); PITGATE23-folded v115 carried successor, DEVSESS26-folded v116 carried successor, STOCKSESS27-folded v117 carried successor, PITGATE24-folded v118 successor; STOCKSESS26 PRESENT at v114 snapshot, STOCKSESS27 ABSENT at v114 snapshot, STOCKSESS26 not folded at v113 | STOCKSESS25 folded at v111 D111-01, carried at v112-v113; STOCKSESS26 present not folded at v113; STOCKSESS27 absent at v114 snapshot | STOCKSESS26-CARRIED-V114-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D114-01 from v114 unchanged in substance (see v118 §1 D114-01 there): `SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there (short `9f1a63b` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; version folded STOCKSESS28 at v121 (STOCKSESS26 folded v114 D114-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |
| D113-01 | DEVSESS25 present / DEVSESS25 folded closure words only at v113 (flash STOP unchanged all); DEVSESS26-folded v116 successor; DEVSESS25 PRESENT at v113 snapshot, DEVSESS24 folded v110 D110-01 carried predecessor | DEVSESS25 folded at v113, carried here; DEVSESS24 folded at v110 D110-01, carried at v111-v113 | DEVSESS25-CARRIED-V113-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D113-01 from v113 unchanged in substance (see v118 §1 D113-01 there): `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there (short `009c477` there), `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; version folded STOCKSESS28 at v121 (DEVSESS25 folded v113 D113-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |
| D112-01 | PITGATE22 present / PITGATE22 folded gate words only at v112 (flash STOP unchanged all); PITGATE23-folded v115 successor, DEVSESS26-folded v116 successor; PITGATE22 PRESENT at v112 snapshot, PITGATE21 folded v109 D109-01 carried predecessor | PITGATE22 folded at v112, carried here; PITGATE21 folded at v109 D109-01, carried at v110-v113 | PITGATE22-CARRIED-V112-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D112-01 from v112 unchanged in substance (see v118 §1 D112-01 there): `Flash STOP unchanged:` there, live dump 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; version folded STOCKSESS28 at v121 (PITGATE22 folded v112 D112-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |

Notes: STOCKSESS28 ABSENT at snapshot — newest stocksess present is therefore STOCKSESS27, STOCKSESS27 already folded at v117 (D117-01 carried here; version folded STOCKSESS28 at v121; STOCKSESS27-carried if STOCKSESS28 absent stated, STOCKSESS28 absent here so STOCKSESS27-carried at v120, no new fold, DELTA-ROWS: 0). DEVSESS28 ABSENT at snapshot — newest devsess present is therefore DEVSESS27, DEVSESS27 folded at v119 (D119-01 carried here; version folded STOCKSESS28 at v121; DEVSESS27-carried if DEVSESS28 absent stated, DEVSESS28 absent here so DEVSESS27-carried at v120).
DEVSESS27-carried (D119-01 folded v119, carried here) is the predecessor devsess present:
`SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there (short `debe2b9` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS27 at v120 (DEVSESS27 folded v119 D119-01 carried here, not DEVSESS26-carried; STOCKSESS27-carried here).
PITGATE25 ABSENT at snapshot — newest pitgate present is PITGATE24, PITGATE24 folded at v118 (D118-01 carried here; version folded STOCKSESS28 at v121).
STOCKSESS28 ABSENT at snapshot — newest stocksess present is STOCKSESS27, STOCKSESS27 folded at v117 (D117-01 carried here; version folded STOCKSESS28 at v121).
DEVSESS26-carried (D116-01 folded v116, carried here) is the predecessor devsess present:
`SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS27 at v120 (DEVSESS26-carried here, DEVSESS26 folded v116 D116-01; DEVSESS27 folded v119 D119-01).
PITGATE24-carried (D118-01 folded v118, carried here) is the predecessor pitgate present:
`Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there — gate words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS27 at v120 (PITGATE24-carried here, PITGATE24 folded v118 D118-01; DEVSESS27 folded v119 D119-01 carried at v120).
STOCKSESS27-carried (D117-01 folded v117, carried here) is the predecessor stocksess present:
`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS27 at v120 (STOCKSESS27-carried here, STOCKSESS27 folded v117 D117-01; DEVSESS27 folded v119 D119-01).
DEVSESS25-carried (D113-01 folded v113, carried here) is the predecessor devsess present:
`SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS27 at v120 (DEVSESS25-carried here, DEVSESS25 folded v113 D113-01).
Flash STOP unchanged on the D119-01 row (closure words, DEVSESS27-carried-v119-folded) and on the STOCKSESS27-carried statement at v120 (closure words, no new fold) and on the D118-01 row (gate words, PITGATE24-folded v118 carried) and on the D117-01 row (closure words, STOCKSESS27-folded v117 carried) and on the D116-01 row (closure words, DEVSESS26-folded v116 carried) and on the D115-01 row (gate words, PITGATE23-folded v115 carried) and on the D114-01 row (closure words, STOCKSESS26-folded v114 carried) and on the D113-01 carried row (closure words, DEVSESS25-folded v113) and on the D112-01 carried row (gate words, PITGATE22-folded v112), and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D118-01 PITGATE24-carried-v118-folded; closure words only on D119-01 DEVSESS27-carried-v119-folded; closure words only on STOCKSESS27-carried-v117-folded at v120 (no new fold, version folded STOCKSESS28 at v121); closure words only on D117-01 STOCKSESS27-carried-v117-folded; closure words only on D116-01 DEVSESS26-carried-v116-folded; gate words only on D115-01 PITGATE23-carried-v115-folded; closure words only on D114-01 STOCKSESS26-carried; closure words only on D113-01 DEVSESS25-carried; gate words only on D112-01 PITGATE22-carried; stale quoted if any (DEVSESS27-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; stale quoted if any (PITGATE24-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS27-carried): `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS26-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; stale quoted if any (PITGATE23-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Earlier carried rows likewise: D111-01, D110-01, D109-01, D108-01, D107-01, D106-01, D105-01, D104-01, D103-01, D102-01, D101-01, D100-01 (closure/gate words only, boot-cause NONE, flash STOP unchanged). Live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there. This file `acpi/HANGSYNTH121-AUDIT.md`.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
STOCKSESS28-folded-v121 (§1 STOCKSESS27-carried statement, D117-01 carried) / RELEASE136-snapshot (§0) / DEVSESS27-carried-v119 (§1 D119-01 carried) / PITGATE24-carried-v118 (§1 D118-01 carried) / STOCKSESS27-carried-v117 (§1 D117-01 carried) / DEVSESS26-carried-v116 (§1 D116-01 carried) / PITGATE23-carried-v115 (§1 D115-01 carried) / STOCKSESS26-carried-v114 (§1 D114-01 carried) / DEVSESS25-carried-v113 (§1 D113-01 carried) / PITGATE22-carried-v112 (§1 D112-01 carried) / RELEASE134-snapshot (§0) / RELEASE133-snapshot (§0 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v120 health sweeps (carried
from v119/v118/v117/v116/v115/v114/v113/v112/v111/v110/v109/v108/v107/v106/v105/v104/v103/v102/v101/v100 §1a, no change — STOCKSESS27-carried-v120-folded-v121 (D117-01 carried) / RELEASE136-snapshot (§0) / DEVSESS27-carried-v119 (D119-01 carried) / PITGATE24-carried-v118 (D118-01 carried) / STOCKSESS27-carried-v117 (D117-01 carried) / DEVSESS26-carried-v116 (D116-01 carried) / PITGATE23-carried-v115 (D115-01 carried) / STOCKSESS26-carried-v114 (D114-01 carried) / DEVSESS25-carried-v113 (D113-01 carried) / PITGATE22-carried-v112 (D112-01 carried) / RELEASE134-snapshot (§0) / RELEASE133-snapshot (§0 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
DEVSESS27 disposition (D119-01 folded v119, carried here at v120) likewise adds no harness to either set
(`scripts/test-devsess27.py` is its own lane corroboration, `SPEC-CURRENT` there @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there, closure words only, `test-devsess27.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent; version folded STOCKSESS28 at v121).
DEVSESS28 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-devsess28.py` at snapshot; DEVSESS27-carried if DEVSESS28 absent stated).
RELEASE134 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release134.py` PRESENT 14684 B at snapshot, `test-release134.py` is not in the obsolete-4 set).
RELEASE136 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release136.py` PRESENT 14956 B at snapshot, `test-release136.py` is not in the obsolete-4 set).
STOCKSESS28 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-stocksess28.py` at snapshot; STOCKSESS27-carried if STOCKSESS28 absent stated, version folded STOCKSESS28 at v121).
PITGATE24 disposition (D118-01 folded v118, carried here) likewise adds no harness to either set
(`scripts/test-pitgate24.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate24.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE25 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-pitgate25.py` at snapshot; PITGATE24-carried if PITGATE25 absent stated).
RELEASE133 disposition (§0 snapshot-or-absent carried) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release133.py` PRESENT 15098 B at snapshot, `test-release133.py` is not in the obsolete-4 set).
STOCKSESS27 disposition (D117-01 folded v117, carried here) likewise adds no harness to either set
(`scripts/test-stocksess27.py` is its own lane corroboration, `SPEC-CURRENT` there @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, closure words only, `test-stocksess27.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS29 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-stocksess29.py` at snapshot; STOCKSESS28-carried if STOCKSESS29 absent stated, version folded STOCKSESS28).
RELEASE139 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-release139.py` at snapshot; `test-release139.py` is not in the obsolete-4 set).
RELEASE138 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release138.py` PRESENT 14842 B at snapshot, `test-release138.py` is not in the obsolete-4 set).
STOCKSESS28 disposition (D121-01 folded v121 here) likewise adds no harness to either set
(`scripts/test-stocksess28.py` is its own lane corroboration, `SPEC-CURRENT` there @`e4a84422b318396791844ca5145c050a64f6d06d` there, closure words only, `test-stocksess28.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS26 disposition (D116-01 folded v116, carried here) likewise adds no harness to either set
(`scripts/test-devsess26.py` is its own lane corroboration, `SPEC-CURRENT` there @`21075aadaf61351bb5a35ae4a086986483411e1b` there, closure words only, `test-devsess26.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE23 disposition (D115-01 folded v115, carried here) likewise adds no harness to either set
(`scripts/test-pitgate23.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate23.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS25 disposition (D113-01 folded v113, carried here) likewise adds no harness to either set
(`scripts/test-devsess25.py` is its own lane corroboration, `SPEC-CURRENT` there @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, closure words only, `test-devsess25.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
Obsolete set updated exact list (v121):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no STOCKSESS27 file in set, no STOCKSESS28 file in set, no STOCKSESS29 file in set, no RELEASE139 file in set, no RELEASE138 file in set, no RELEASE136 file in set, no DEVSESS27 file in set, no DEVSESS28 file in set, no RELEASE134 file in set, no PITGATE24 file in set, no PITGATE25 file in set, no RELEASE133 file in set, no STOCKSESS27 file in set, no DEVSESS26 file in set, no PITGATE23 file in set, no DEVSESS25 file in set, no PITGATE22 file in set, no STOCKSESS26 file in set, no RELEASE132 file in set, no RELEASE131 file in set) — unchanged by STOCKSESS28-folded-v121 / STOCKSESS29-ABSENT / RELEASE139-ABSENT / RELEASE138-snapshot-or-absent / RELEASE136-snapshot-or-absent / DEVSESS27-carried-v119 / DEVSESS28-ABSENT / RELEASE134-snapshot-or-absent / PITGATE24-carried-v118 / PITGATE25-ABSENT / RELEASE133-snapshot-or-absent / STOCKSESS27-carried-v117 / DEVSESS26-carried-v116 / PITGATE23-carried-v115 / DEVSESS25-carried-v113 / PITGATE22-carried-v112.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v120 (`READINESS-CHAIN: PASS-L5`, v120 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. STOCKSESS27-carried at v120 (no new fold, closure words only) folds no chain link; DEVSESS27-carried (D119-01 folded v119 carried, closure words only) folds no chain link; PITGATE24-carried (D118-01 carried from v118, gate words only) folds no chain link; STOCKSESS27-carried (D117-01 carried from v117, closure words only) folds no chain link; DEVSESS26-carried (D116-01 carried from v116, closure words only) folds no chain link; PITGATE23-carried (D115-01 carried from v115, gate words only) folds no chain link; STOCKSESS26-carried (D114-01 carried, closure words only) folds no chain link; DEVSESS25-carried (D113-01 carried, closure words only) folds no chain link; PITGATE22-carried (D112-01 carried, gate words only) folds no chain link; RELEASE136 (§0 snapshot-or-absent) folds no chain link here; RELEASE134 (§0 snapshot-or-absent carried) folds no chain link here; RELEASE133 (§0 snapshot-or-absent carried) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v120), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (STOCKSESS27-carried at v120 is closure words folded-v121; D119-01 carried is closure words DEVSESS27-folded-v119; D118-01 carried is gate words PITGATE24-folded v118; D117-01 carried is closure words STOCKSESS27-folded v117; D116-01 carried is closure words DEVSESS26-folded v116; D115-01 carried is gate words PITGATE23-folded v115; D114-01 carried is closure words STOCKSESS26-folded v114; D113-01 carried is closure words DEVSESS25-folded v113; D112-01 carried is gate words PITGATE22-folded v112).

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

STOCKSESS27-carried effect at v120 (D117-01 folded v117, carried here, no new fold at v120, closure words only): `STOCKSESS28-AUDIT.md` ABSENT at snapshot there (no audit at project root, `scripts/test-stocksess28.py` ABSENT at snapshot, `logs/phase-stocksess28-*` count 0, `tmp/phase-stocksess28` ABSENT, snapshot-or-absent), so newest stocksess present is STOCKSESS27 to carry, STOCKSESS27-carried if STOCKSESS28 absent stated; `STOCKSESS27-AUDIT.md` PRESENT 12591 B 155 lines there, `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` (short `e276c21`) there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS27-carried at v120): `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: STOCKSESS28 at v121 (STOCKSESS27-carried predecessor here, folded v117 D117-01; STOCKSESS28 folded v121 D121-01).

DEVSESS27-carried effect (D119-01 folded v119, carried here, closure words only): `DEVSESS27-AUDIT.md` PRESENT 18843 B 149 lines there, `SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` (short `debe2b9`) there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS27-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there.
Version folded: STOCKSESS27 at v120 (DEVSESS27 folded v119 D119-01 carried here, not DEVSESS26-carried; DEVSESS28 ABSENT at snapshot, DEVSESS27-carried if DEVSESS28 absent stated).

PITGATE24-carried effect (D118-01 folded v118, carried here, gate words only): `PITGATE24-AUDIT.md` PRESENT 8711 B 175 lines there, `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE24-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: STOCKSESS27 at v120 (PITGATE24-carried here, folded v118 D118-01, DEVSESS27 folded v119 D119-01; PITGATE25 ABSENT at snapshot, PITGATE24-carried if PITGATE25 absent stated).

STOCKSESS27-carried effect (D117-01 folded v117, carried here, closure words only): `STOCKSESS27-AUDIT.md` PRESENT 12591 B 155 lines there, `SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` (short `e276c21`) there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS27-carried): `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: STOCKSESS27 at v120 (STOCKSESS27-carried here, folded v117 D117-01, PITGATE24 folded v118 D118-01, DEVSESS27 folded v119 D119-01).

DEVSESS26-carried effect (D116-01 folded v116, carried here, closure words only): `DEVSESS26-AUDIT.md` PRESENT 18685 B 146 lines there, `SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` (short `21075aa`) there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Execution stays gated` there in substance, `Stale count: 0 DEVSESS1 core tokens` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS26-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there.
Version folded: STOCKSESS27 at v120 (DEVSESS26-carried here, folded v116 D116-01, PITGATE24 folded v118 D118-01, DEVSESS27 folded v119 D119-01).

PITGATE23-carried effect (D115-01 folded v115, carried here, gate words only): `PITGATE23-AUDIT.md` PRESENT 8625 B 175 lines there, `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE23-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: STOCKSESS27 at v120 (PITGATE23-carried here, folded v115 D115-01, PITGATE24 folded v118 D118-01, DEVSESS27 folded v119 D119-01).

DEVSESS25-carried effect (D113-01 folded v113, carried here, closure words only): `DEVSESS25-AUDIT.md` PRESENT 18638 B 145 lines there, `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` (short `009c477`) there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS25-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there.
Version folded: STOCKSESS27 at v120 (DEVSESS25-carried here, folded v113 D113-01, PITGATE24 folded v118 D118-01, DEVSESS27 folded v119 D119-01).

RELEASE139 effect on this gate (§0 snapshot-or-absent ABSENT, not folded):
snapshot words only — ABSENT audit at snapshot here (no `RELEASE139-AUDIT.md` at project root, `scripts/test-release139.py` ABSENT at snapshot, `logs/phase-release139-*` count 0 at snapshot, `tmp/phase-release139` ABSENT at snapshot, snapshot-or-absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE138 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (27071 B, 149 lines, `scripts/test-release138.py` PRESENT 14842 B at snapshot, `logs/phase-release138-*` count 6 at snapshot, `tmp/phase-release138` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE136 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (27084 B, 147 lines, `scripts/test-release136.py` PRESENT 14956 B at snapshot, `logs/phase-release136-*` count 6 at snapshot, `tmp/phase-release136` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE134 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (27160 B, 148 lines, `scripts/test-release134.py` PRESENT 14684 B at snapshot, `logs/phase-release134-*` count 6 at snapshot, `tmp/phase-release134` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE133 effect on this gate (§0 snapshot-or-absent carried, not folded):
snapshot words only — PRESENT audit at snapshot here (27890 B, 149 lines, `scripts/test-release133.py` PRESENT 15098 B at snapshot, `logs/phase-release133-*` count 5 at snapshot, `tmp/phase-release133` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE132 effect on this gate (§0 snapshot-or-absent carried, not folded):
snapshot words only — PRESENT audit at snapshot here (29451 B, 155 lines, `scripts/test-release132.py` PRESENT 15889 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE131 effect on this gate (§0 snapshot-or-absent carried, not folded):
snapshot words only — PRESENT audit at snapshot here (30343 B, 161 lines, `scripts/test-release131.py` PRESENT 15919 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE129 effect on this gate (§0 snapshot-or-absent carried, not folded):
snapshot words only — PRESENT audit at snapshot here (30781 B, 164 lines, `scripts/test-release129.py` PRESENT 17387 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v119 §3 carried + STOCKSESS27-carried-at-v120-folded-v121 + D119-01 DEVSESS27-carried-v119-folded + D118-01 PITGATE24-carried + D117-01 STOCKSESS27-carried + D116-01 DEVSESS26-carried + D115-01 PITGATE23-carried + D113-01 DEVSESS25-carried):
STOCKSESS27 D117-01 carried folded-v117 (`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, `1517568` there, version folded STOCKSESS28-at-v121) / DEVSESS27 D119-01 carried folded-v119 (`SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, version folded STOCKSESS28-at-v121) /
PITGATE24 D118-01 carried folded-v118 (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, version folded STOCKSESS28-at-v121) /
STOCKSESS27 D117-01 carried folded-v117 (`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, `1517568` there, version folded STOCKSESS28-at-v121) /
DEVSESS26 D116-01 carried folded-v116 (`SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, version folded STOCKSESS28-at-v121) /
PITGATE23 D115-01 carried folded-v115 (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) —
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

## 4. Live residuals v121 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V121: 4 (was LIVE-RESIDUALS-V120: 4 at v120) — order CONFIRMED same as v120 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v121
statement is a closure-words fact (STOCKSESS28-folded at v121 D121-01, DELTA-ROWS: 1; STOCKSESS27-carried predecessor; D119-01 DEVSESS27-carried-v119-folded; D118-01 PITGATE24-carried; D117-01 STOCKSESS27-carried; D116-01 DEVSESS26-carried; D115-01 PITGATE23-carried; D114-01 STOCKSESS26-carried; D113-01 DEVSESS25-carried; D112-01 PITGATE22-carried), with
boot-cause NONE and device effect none; carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v119 row supplies photo text; STOCKSESS27-carried-at-v120 words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), DEVSESS27-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), PITGATE24-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS27-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), DEVSESS26-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), PITGATE23-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), DEVSESS25-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), RELEASE136 snapshot words are snapshot words only, RELEASE134 snapshot words are snapshot words only (carried), RELEASE133 snapshot words are snapshot words only (carried), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v118 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: STOCKSESS27-carried closure words at v120 (no new fold) plus DEVSESS27-carried closure words (D119-01 folded v119) plus PITGATE24 gate words (D118-01 carried) plus STOCKSESS27-carried closure words (D117-01 carried) plus DEVSESS26-carried closure words (D116-01 carried) plus PITGATE23-carried gate words (D115-01 carried) plus DEVSESS25-carried closure words (D113-01 carried) plus RELEASE136 snapshot words (§0) plus RELEASE134 snapshot words (§0 carried) plus RELEASE133 snapshot words (§0 carried) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v120 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V120: 4.

## 5. Decision tree v121 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v120 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH120-AUDIT.md` §5 (noted verbatim-or-noted: identical to v120 §5 leaf text). STOCKSESS27-carried-at-v120 words add no leaf and reword no leaf; DEVSESS27-carried D119-01 words add no leaf and reword no leaf; PITGATE24-carried D118-01 words add no leaf and reword no leaf; STOCKSESS27-carried D117-01 words add no leaf and reword no leaf; RELEASE136 §0 snapshot-or-absent words likewise; RELEASE134 §0 snapshot-or-absent carried words likewise; RELEASE133 §0 snapshot-or-absent carried words likewise; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). STOCKSESS27-carried-at-v120 words add no new asset and reword no leaf; D119-01 DEVSESS27-carried words add no new asset and reword no leaf; D118-01 PITGATE24-carried words add no new asset and reword no leaf; D117-01 STOCKSESS27-carried words add no new asset and reword no leaf; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v120 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v120 §6 unchanged
(STOCKSESS28 D121-01 folded closure words (`SPEC-CURRENT` @`e4a84422b318396791844ca5145c050a64f6d06d` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) govern the stock gate, version folded STOCKSESS28-v121; STOCKSESS27 D117-01 carried closure words (`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) govern the stock gate, version folded STOCKSESS28-v121; DEVSESS27 D119-01 carried closure words (`SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) govern the devsess gate, version folded STOCKSESS28-at-v121;
PITGATE24 D118-01 carried gate words (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) govern the PIT gate predecessor, version folded STOCKSESS28-at-v121;
STOCKSESS27 D117-01 carried closure words (`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) govern the stock gate predecessor, version folded STOCKSESS28 at v121;
DEVSESS26 D116-01 carried closure words (`SPEC-CURRENT` @`21075aadaf61351bb5a35ae4a086986483411e1b` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) govern the devsess gate predecessor, version folded STOCKSESS28 at v121;
PITGATE23 D115-01 carried gate words (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there) govern the PIT gate predecessor, version folded STOCKSESS28 at v121;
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

D121 effects on this whole sequence: STOCKSESS27 (carried at v120, folded v117 D117-01) closure words only (`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9`, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS28 at v121); STOCKSESS28 (§0 snapshot-or-absent ABSENT) no words, no effect, version folded STOCKSESS28 at v121; DEVSESS27 (D119-01 carried, folded v119) closure words only (`SPEC-CURRENT` @`debe2b90149ce9f3cb9ed2e55775b64c36700bc6`, `Stale count: 0 DEVSESS1 core tokens`, `Execution stays gated`, version folded STOCKSESS28-at-v121);
DEVSESS28 (§0 snapshot-or-absent ABSENT) no words, no effect, version folded STOCKSESS28-at-v121;
PITGATE24 (D118-01 carried, folded v118) gate words only (`Flash STOP unchanged:`, parser rc2 `BOOT-SIZE-NOT-FOUND`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded STOCKSESS28-at-v121);
PITGATE25 (§0 snapshot-or-absent ABSENT) no words, no effect, version folded STOCKSESS28-at-v121;
STOCKSESS27 (D117-01 carried, folded v117) closure words only (`SPEC-CURRENT` @`e276c21e949809d542cccb3b30e7c306f558fbc9`, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS28-at-v121);
RELEASE136 (§0 snapshot-or-absent, PRESENT audit at snapshot) words only there; RELEASE134 (§0 snapshot-or-absent carried, PRESENT audit at snapshot) words only there;
RELEASE133 (§0 snapshot-or-absent carried, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth121.py` (stdlib only, `nice -n 10`): delta-row
   count vs `DELTA-ROWS` token (1, STOCKSESS29 ABSENT / STOCKSESS28 folded D121-01, no D120-01 row) + D121-01/D119-01..D112-01 carried row numbering,
   old/new verdict pair for carried rows, per-row boot-cause NONE + harness/device-gate/device
   effect tokens (STOCKSESS28-folded `SPEC-CURRENT` + @`e4a84422b318396791844ca5145c050a64f6d06d` + short `e4a8442` + `STALE: 0` + `No STALE token found — nothing to quote verbatim as stale` + no live-stale STOCKSESS1 token + `CP-PRESENT: NO` + `slot readiness 2/4` + `STOP until supplied` + `SUPPLY-SOURCE-FOUND` + live `STOCK-READY.md` sha `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` + `1517568` + version folded STOCKSESS28 + STOCKSESS29-ABSENT snapshot-or-absent + STOCKSESS28-carried if STOCKSESS29 absent stated + STOCKSESS27-carried predecessor + DEVSESS27-carried-v119 + `debe2b90149ce9f3cb9ed2e55775b64c36700bc6` + `Stale count: 0 DEVSESS1 core tokens` + PITGATE24-carried snapshot-or-absent + RELEASE139 snapshot-or-absent ABSENT + RELEASE138 snapshot-or-absent);
   D121-01/D119-01/D118-01/D117-01/D116-01/D115-01/D114-01/D113-01/D112-01 carried rows referenced),
   chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
   `SPEC-CURRENT` token with L1..L5
   links and PASS-only-with-FD12BUILD-sha+desc enforced in code
   (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
   DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
   BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
   (`OBSOLETE-BY-DESIGN`, exact4; STOCKSESS28-folded-v121 / STOCKSESS29-ABSENT / RELEASE139-ABSENT / RELEASE138-snapshot-or-absent / RELEASE136-snapshot-or-absent / DEVSESS27-carried-v119 / RELEASE134-snapshot-or-absent / PITGATE24-carried / RELEASE133-snapshot-or-absent / DEVSESS26-carried / PITGATE23-carried / DEVSESS25-carried / PITGATE22-carried
   are evidence in §1a, not additions), residual count
   + rank order (confirm/no-reorder vs v120), tree-leaf count
   (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
   `acpi/HANGSYNTH120-AUDIT.md` §5), live bounded checks
   (STOCKSESS28-folded tokens live, STOCKSESS29 snapshot-or-absent ABSENT printed, STOCKSESS27-carried tokens live, RELEASE139 snapshot-or-absent ABSENT printed, RELEASE138 snapshot-or-absent printed, DEVSESS27-carried tokens live, PITGATE24-carried tokens live, STOCKSESS26-carried tokens live, DEVSESS26-carried tokens live, PITGATE23-carried tokens live, DEVSESS25-carried tokens live, PITGATE22-carried tokens live, dump 389B, parser sha + PHOTO form carried). No builds, no img
    hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth121/`, flips
   token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth121/` removed, verified absent;
   harness re-run PASS post-cleanup. Logs:
   `logs/phase-hangsynth121-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth121.py`,
`logs/phase-hangsynth121-*.log`. No git ops, no builds, no QEMU.
