# HANGSYNTH102-AUDIT — hang ruled-out registry v102 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth102/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth102-*.log`.
Base: `acpi/HANGSYNTH101-AUDIT.md` PRESENT at snapshot (65945 B, 443 lines,
`scripts/test-hangsynth101.py` PRESENT 14651 B, `logs/phase-hangsynth101-*`
count 6, `tmp/phase-hangsynth101` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D101-01 DEVSESS21-carried
no-new-devsess stated there, DEVSESS22 ABSENT there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v101
(carried).
This file is a delta vs v101, not a full registry reprint: no v101 verdict
flips on boot-cause; counts carried unchanged.
v102 delta facts: STOCKSESS22 sibling snapshot-or-absent this lane: `STOCKSESS22-AUDIT.md` PRESENT at snapshot (14218 B, 184 lines, `scripts/test-stocksess22.py` PRESENT 11799 B, `logs/phase-stocksess22-*` count 5, `tmp/phase-stocksess22` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — newest stocksess folded §1 D102-01 (closure words only, no edit), version folded STOCKSESS22:
`SPEC-CURRENT` there @`7239865004e928306c729bdf495ce47e1eb37e12` there (short `7239865` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `DL_CP_CSC_DXB1_COUNT=0` there, `DL_CP_CSC_ANY_COUNT=0` there, `1517568` there, `RUNBOOK-CURRENT` there, `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there;
stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
STOCKSESS21-carried cross-check §0 (13906 B, 178 lines, `scripts/test-stocksess21.py` PRESENT 10862 B,
`logs/phase-stocksess21-*` count 5, `tmp/phase-stocksess21` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`; predecessor cross-check here, NOT folded as a separate v102 row) — `SPEC-CURRENT` there @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there (short `96d31c0` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `RUNBOOK-CURRENT` there;
stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
DEVSESS21-carried cross-check §0 (17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B,
`logs/phase-devsess21-*` count 6, `tmp/phase-devsess21` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`; folded v98 D98-01, carried here; D101-01 stated v101) — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there, closure words only; flash STOP unchanged; version folded DEVSESS21-carried.
PITGATE19-carried cross-check (folded v100 D100-01, carried here):
`Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, `1517568` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
RELEASE109 sibling snapshot-or-absent this lane: PRESENT at snapshot
(27745 B, 168 lines, `scripts/test-release109.py` PRESENT 15587 B at snapshot, `logs/phase-release109-*` count 1 at snapshot, `tmp/phase-release109` PRESENT at snapshot, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v102 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
RELEASE108-carried cross-check: PRESENT at snapshot (27718 B, 169 lines, `scripts/test-release108.py` PRESENT 15286 B at snapshot, `logs/phase-release108-*` count 5 at snapshot, `tmp/phase-release108` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`): chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V102: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth102-probe.log`):
`acpi/HANGSYNTH101-AUDIT.md` is PRESENT at snapshot (65945 B, 443 lines,
`scripts/test-hangsynth101.py` PRESENT 14651 B, `logs/phase-hangsynth101-*`
count 6, `tmp/phase-hangsynth101` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D101-01 DEVSESS21-carried no-new-devsess,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`STOCKSESS22-AUDIT.md` is PRESENT at snapshot (14218 B, 184 lines, `scripts/test-stocksess22.py` PRESENT 11799 B, `logs/phase-stocksess22-*` count 5, `tmp/phase-stocksess22` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`; newest stocksess present, folded here §1 D102-01, version folded STOCKSESS22) — `SPEC-CURRENT` there @`7239865004e928306c729bdf495ce47e1eb37e12` there (short `7239865` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, closure words only; stale quoted if any: that phrase verbatim, `STALE: 0` verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKSESS21-AUDIT.md` is PRESENT at snapshot (13906 B, 178 lines, `scripts/test-stocksess21.py` PRESENT 10862 B, `logs/phase-stocksess21-*` count 5, `tmp/phase-stocksess21` ABSENT = lane cleaned, snapshot-or-absent; carried cross-check here, NOT folded as a separate v102 row; sibling at project root, not `acpi/`; version folded STOCKSESS22 at v102) — `SPEC-CURRENT` there @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there (short `96d31c0` there), `STALE: 0` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKSESS20-AUDIT.md` is PRESENT at snapshot (13762 B, 175 lines, `scripts/test-stocksess20.py` PRESENT 10680 B, `logs/phase-stocksess20-*` count 5, `tmp/phase-stocksess20` ABSENT = lane cleaned, snapshot-or-absent; carried cross-check here D99-01, NOT folded as new v102 row; sibling at project root, not `acpi/`; version folded STOCKSESS20-carried) — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `STALE: 0` there, closure words only; flash STOP unchanged.
`RELEASE109-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27745 B, 168 lines, `scripts/test-release109.py` PRESENT 15587 B at snapshot, `logs/phase-release109-*` count 1 at snapshot, `tmp/phase-release109` PRESENT at snapshot, snapshot-or-absent stated; snapshot only here, NOT folded as a v102 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE108-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27718 B, 169 lines, `scripts/test-release108.py` PRESENT 15286 B at snapshot, `logs/phase-release108-*` count 5 at snapshot, `tmp/phase-release108` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried cross-check here, NOT folded as a v102 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`DEVSESS21-AUDIT.md` is PRESENT at snapshot (17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B, `logs/phase-devsess21-*` count 6, `tmp/phase-devsess21` ABSENT = lane cleaned, snapshot-or-absent; carried cross-check here D98-01 / D101-01 stated, NOT folded as new v102 row; sibling at project root, not `acpi/`; version folded DEVSESS21-carried) — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there; flash STOP unchanged.
`PITGATE19-AUDIT.md` is PRESENT at snapshot (8670 B, 177 lines, `scripts/test-pitgate19.py` PRESENT 7511 B, `logs/phase-pitgate19-*` count 6, `tmp/phase-pitgate19` ABSENT = lane cleaned, snapshot-or-absent; carried cross-check here D100-01, NOT folded as new v102 row; sibling at project root, not `acpi/`; version folded PITGATE19-carried) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale there; flash STOP unchanged.
All other v101 §0 siblings are carried here §0 unchanged from
v101 — snapshot tokens as in v101 `acpi/HANGSYNTH101-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH101
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH101-AUDIT.md` (base, `acpi/`) | PRESENT (65945 B, 443 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D101-01 DEVSESS21-carried, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded STOCKSESS22 at v102 |
| `STOCKSESS22-AUDIT.md` (sibling, root) | PRESENT (14218 B, 184 lines, `scripts/test-stocksess22.py` PRESENT 11799 B) at snapshot (`logs/phase-stocksess22-*` count 5, `tmp/phase-stocksess22` ABSENT = lane cleaned, snapshot-or-absent): newest stocksess folded §1 D102-01, version folded STOCKSESS22 — `SPEC-CURRENT` there @`7239865004e928306c729bdf495ce47e1eb37e12` there (short `7239865` there), closure words only, flash STOP unchanged |
| `STOCKSESS21-AUDIT.md` (sibling, root) | PRESENT (13906 B, 178 lines, `scripts/test-stocksess21.py` PRESENT 10862 B) at snapshot (`logs/phase-stocksess21-*` count 5, `tmp/phase-stocksess21` ABSENT = lane cleaned, snapshot-or-absent): carried cross-check, NOT folded as a separate v102 row — `SPEC-CURRENT` there @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there (short `96d31c0` there), closure words only, flash STOP unchanged |
| `STOCKSESS20-AUDIT.md` (sibling, root) | PRESENT (13762 B, 175 lines, `scripts/test-stocksess20.py` PRESENT 10680 B) at snapshot (`logs/phase-stocksess20-*` count 5, `tmp/phase-stocksess20` ABSENT = lane cleaned, snapshot-or-absent): carried cross-check §1 D99-01, NOT folded as new v102 row — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), closure words only, flash STOP unchanged |
| `RELEASE109-AUDIT.md` (sibling, root) | PRESENT audit (27745 B, 168 lines, `scripts/test-release109.py` PRESENT 15587 B at snapshot) at snapshot (`logs/phase-release109-*` count 1 at snapshot, `tmp/phase-release109` PRESENT at snapshot, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE108-AUDIT.md` (sibling, root) | PRESENT audit (27718 B, 169 lines, `scripts/test-release108.py` PRESENT 15286 B at snapshot) at snapshot (`logs/phase-release108-*` count 5 at snapshot, `tmp/phase-release108` ABSENT at snapshot, snapshot-or-absent stated; carried cross-check, NOT folded §1), flash STOP unchanged |
| `DEVSESS21-AUDIT.md` (sibling, root) | PRESENT (17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B) at snapshot (`logs/phase-devsess21-*` count 6, `tmp/phase-devsess21` ABSENT = lane cleaned, snapshot-or-absent): carried cross-check §1 D98-01/D101-01, version folded DEVSESS21-carried — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), closure words only, flash STOP unchanged |
| `PITGATE19-AUDIT.md` (sibling, root) | PRESENT (8670 B, 177 lines, `scripts/test-pitgate19.py` PRESENT 7511 B) at snapshot (`logs/phase-pitgate19-*` count 6, `tmp/phase-pitgate19` ABSENT = lane cleaned, snapshot-or-absent): carried cross-check §1 D100-01, NOT folded as new v102 row — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |

## 1. Delta table vs v101

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v101; the v102 delta row adds no v101 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; STOCKSESS22-folded effect is closure words
only (D102-01 folded, flash STOP unchanged); STOCKSESS21-carried predecessor likewise closure words only; DEVSESS21-carried (D101-01) likewise closure words only; PITGATE19-carried (D100-01) likewise gate words only; STOCKSESS20-carried (D99-01) likewise closure words only; DEVSESS21-carried (D98-01) likewise closure words only; earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D102-01 | STOCKSESS22 STOCKSESS1 §§0-5 re-validation at 7239865 (closure words only, flash STOP unchanged all); newest stocksess, folded v102 | STOCKSESS22 absent at v101 snapshot, no STOCKSESS22 delta row at v101; STOCKSESS21 predecessor cross-check here, STOCKSESS20 folded at v99 D99-01, carried at v100-v101 | STOCKSESS22-FOLDED-SPEC-CURRENT-7239865-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS22-AUDIT.md` PRESENT at snapshot (14218 B, 184 lines, `scripts/test-stocksess22.py` PRESENT 11799 B, `logs/phase-stocksess22-*` count 5, `tmp/phase-stocksess22` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`7239865004e928306c729bdf495ce47e1eb37e12` there (short `7239865` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `DL_CP_CSC_DXB1_COUNT=0` there, `DL_CP_CSC_ANY_COUNT=0` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `RUNBOOK-CURRENT` there, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; version folded STOCKSESS22; STOCKSESS21-carried cross-check there (`STOCKSESS21-AUDIT.md` PRESENT 13906 B 178 lines there at snapshot here, `SPEC-CURRENT` @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there (short `96d31c0` there), `STALE: 0` there, closure words only, cross-check here, NOT folded separate v102 row there); DEVSESS21-carried cross-check there (`DEVSESS21-AUDIT.md` PRESENT 17763 B 140 lines there at snapshot here, `SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, carried D101-01/D98-01, NOT folded separate v102 row there); PITGATE19-carried cross-check there (`PITGATE19-AUDIT.md` PRESENT 8670 B 177 lines there at snapshot here, `Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, carried D100-01, NOT folded separate v102 row there); RELEASE109 snapshot-or-absent words there (`RELEASE109-AUDIT.md` PRESENT 27745 B 168 lines there at snapshot here, `scripts/test-release109.py` PRESENT 15587 B, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v102 row there); STOCKSESS22-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by STOCKSESS22 lane there (`scripts/test-stocksess22.py` added by STOCKSESS22 lane, corroborates D102-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess22.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D101-01 | DEVSESS21-carried no-new-devsess (DEVSESS22 ABSENT at v101 snapshot; closure words only, flash STOP unchanged all); carried here | DEVSESS22 absent at v100 snapshot, no DEVSESS22 delta row at v100; DEVSESS21 folded at v98 D98-01, carried at v99-v102 | DEVSESS21-CARRIED-NO-NEW-DEVSPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED | carried §1 D101-01 from v101 unchanged (see v101 §1 D101-01 there): `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D100-01 | PITGATE19 PIT dump gate refresh STOP rc2 (gate words only, flash STOP unchanged all); folded v100, carried here | PITGATE19 cross-check §0 only at v99, folded v100 D100-01; PITGATE18 folded at v94 D94-01, carried D97-01 at v97-v101 | PITGATE19-CARRIED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D100-01 from v101 unchanged (see v101 §1 D100-01 there): `Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D99-01 | STOCKSESS20 STOCKSESS1 §§0-5 re-validation at 329b31e (closure words only, flash STOP unchanged all); newest stocksess at v99, carried here | STOCKSESS20 absent at v98, no STOCKSESS20 delta row at v98; STOCKSESS19 folded at v93 D93-01, carried at v94-v101 | STOCKSESS20-CARRIED-SPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED | carried §1 D99-01 from v101 unchanged (see v101 §1 D99-01 there): `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `RUNBOOK-CURRENT` there @`2833b38d51106d1894d5cb548f5fa50b9e0f9c24` there (short `2833b38` there), `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D98-01 | DEVSESS21 DEVSESS1 §§0-6 re-validation at 329b31e (closure words only, flash STOP unchanged all); newest devsess at v98, carried here | DEVSESS21 absent at v97, no DEVSESS21 delta row at v97 | DEVSESS21-CARRIED-SPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED | carried §1 D98-01 from v101 unchanged (see v101 §1 D98-01 there): `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there; boot-cause NONE; flash STOP unchanged; device effect: none |

Notes: STOCKSESS22 PRESENT at snapshot — newest stocksess folded at v102 (D102-01; version folded STOCKSESS22).
STOCKSESS22 (D102-01 folded) is the newest stocksess present:
`SPEC-CURRENT` @`7239865004e928306c729bdf495ce47e1eb37e12` there (short `7239865` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `DL_CP_CSC_ANY_COUNT=0` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS22.
STOCKSESS21 (carried cross-check here) is the predecessor stocksess present: `SPEC-CURRENT` @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there (short `96d31c0` there), `STALE: 0` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS22 (v102).
DEVSESS21 (D101-01 stated v101, D98-01 folded v98, carried here) is the newest devsess present:
`SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there — closure words only, not a fresh dump, not flash-GO. Version folded: DEVSESS21-carried.
PITGATE19 (D100-01 folded v100, carried here) is the newest pitgate present:
`Flash STOP unchanged:` there, live dump 389B junk `size=389` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — gate words only, not a fresh dump, not flash-GO. Version folded: PITGATE19-carried (folded v100, not re-folded at v102).
Flash STOP unchanged on the D102-01 row (closure words, STOCKSESS22-folded) and on the D101-01 carried row (closure words) and on the D100-01 carried row (gate words) and on the D99-01 carried row (closure words) and on the D98-01 carried row (closure words) and on every earlier carried row, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Closure words only on D102-01 STOCKSESS22-folded; closure words only on D101-01 DEVSESS21-carried; gate words only on D100-01 PITGATE19-carried; closure words only on D99-01 STOCKSESS20-carried; closure words only on D98-01 DEVSESS21-carried; stale quoted if any (STOCKSESS22): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (STOCKSESS21): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS21): `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there; stale quoted if any (PITGATE19): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS20): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
STOCKSESS22-folded-v102 (§1 D102-01) / DEVSESS21-carried-v101 (§1 D101-01 carried) / PITGATE19-carried-v100 (§1 D100-01 carried) / STOCKSESS20-carried-v99 (§1 D99-01 carried) / DEVSESS21-carried-v98 (§1 D98-01 carried) / PITGATE18-carried-v97 (§1 D97-01 carried) / RELEASE109-snapshot (§0) / RELEASE108-snapshot (§0 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v102 health sweeps (carried
from v101/v100/v99 §1a, no change — STOCKSESS22-folded-v102 (D102-01) / DEVSESS21-carried-v101 (D101-01 carried) / PITGATE19-carried-v100 (D100-01 carried) / STOCKSESS20-carried-v99 (D99-01 carried) / DEVSESS21-carried (D98-01 carried) / PITGATE18-carried-v97 (D97-01 carried) / RELEASE109-snapshot (§0) / RELEASE108-snapshot (§0 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
STOCKSESS22 disposition (folded D102-01, v102) likewise adds no harness to either set
(`scripts/test-stocksess22.py` is its own lane corroboration, `SPEC-CURRENT` there @`7239865004e928306c729bdf495ce47e1eb37e12` there, closure words only, `test-stocksess22.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS21 disposition (carried cross-check) likewise adds no harness to either set
(`scripts/test-stocksess21.py` is its own lane corroboration, `SPEC-CURRENT` there @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there, closure words only, `test-stocksess21.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS21-carried disposition (D101-01 stated, D98-01 carried) likewise adds no harness to either set
(`scripts/test-devsess21.py` is its own lane corroboration, `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there, closure words only, `test-devsess21.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE109 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release109.py` PRESENT 15587 B at snapshot, `test-release109.py` is not in the obsolete-4 set).
RELEASE108 disposition (§0 carried snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release108.py` PRESENT 15286 B at snapshot, `test-release108.py` is not in the obsolete-4 set).
PITGATE19 disposition (D100-01 folded, v100, carried here) likewise adds no harness to either set
(`scripts/test-pitgate19.py` is its own lane corroboration, `Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, gate words only, `test-pitgate19.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS20 disposition (D99-01 carried, folded v99) likewise adds no harness to either set
(`scripts/test-stocksess20.py` is its own lane corroboration, `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there, closure words only, `test-stocksess20.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
Obsolete set updated exact list (v102):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no STOCKSESS22 file in set, no STOCKSESS21 file in set, no DEVSESS21 file in set, no STOCKSESS20 file in set, no PITGATE19 file in set, no RELEASE109 file in set, no RELEASE108 file in set) — unchanged by STOCKSESS22-folded-v102 / DEVSESS21-carried-v101 / PITGATE19-carried-v100 / STOCKSESS20-carried-v99 / DEVSESS21-carried-v98 / PITGATE18-carried-v97 / RELEASE109-snapshot-or-absent / RELEASE108-carried.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v101 (`READINESS-CHAIN: PASS-L5`, v101 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. STOCKSESS22-folded (D102-01, closure words only) folds no chain link; DEVSESS21-carried (D101-01 carried, closure words only) folds no chain link; PITGATE19-carried (D100-01 carried, gate words only) folds no chain link; STOCKSESS20-carried (D99-01 carried, closure words only) folds no chain link; DEVSESS21-carried (D98-01 carried, closure words only) folds no chain link; PITGATE18-carried (D97-01 carried, gate words only) folds no chain link; STOCKSESS19-carried (closure words only) folds no chain link; RELEASE109 (§0 snapshot only) folds no chain link here; RELEASE108 (§0 carried snapshot only) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v101), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D102-01 is closure words STOCKSESS22-folded; D101-01 carried is closure words).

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

STOCKSESS22 effect on this gate (D102-01 folded, closure words only; folded v102):
`STOCKSESS22-AUDIT.md` PRESENT at snapshot here (14218 B, 184 lines, `scripts/test-stocksess22.py` PRESENT 11799 B),
`SPEC-CURRENT` there @`7239865004e928306c729bdf495ce47e1eb37e12` (short `7239865`) there, `STALE: 0` there,
`No STALE token found — nothing to quote verbatim as stale` there verbatim,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `DL_CP_CSC_ANY_COUNT=0` there, `1517568` there, `RUNBOOK-CURRENT` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS22): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: STOCKSESS22 (folded v102 D102-01; STOCKSESS21-carried predecessor cross-check here @`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` there, not a separate v102 row; STOCKSESS20-carried predecessor already folded v99).

DEVSESS21-carried effect (D101-01 carried, closure words only): `DEVSESS21-AUDIT.md` PRESENT 17763 B 140 lines there, `SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` (short `329b31e`) there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, flash STOP unchanged.
Stale quoted if any (DEVSESS21-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there.
Version folded: DEVSESS21-carried (folded v98 D98-01, carried; stated D101-01 at v101).

PITGATE19 effect on this gate (D100-01 carried, gate words only; PITGATE19 STOP rc2 folded at v100, carried here):
`PITGATE19-AUDIT.md` PRESENT at snapshot here (8670 B, 177 lines, `scripts/test-pitgate19.py` PRESENT 7511 B),
`Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
`Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there.
Stale quoted if any (PITGATE19): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: PITGATE19-carried (folded v100 D100-01, carried here; PITGATE18-carried predecessor already folded v94 at D94-01, carried D97-01, not re-folded at v102).

RELEASE109 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (27745 B, 168 lines, `scripts/test-release109.py` PRESENT 15587 B at snapshot, `logs/phase-release109-*` count 1 at snapshot, `tmp/phase-release109` PRESENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE108-carried effect on this gate (§0 carried snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (27718 B, 169 lines, `scripts/test-release108.py` PRESENT 15286 B at snapshot, `logs/phase-release108-*` count 5 at snapshot, `tmp/phase-release108` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v101 §3 carried + D102-01 STOCKSESS22-folded + D101-01 DEVSESS21-carried + D100-01 PITGATE19-carried + D99-01/D98-01/D97-01): STOCKSESS22
D102-01 folded (`SPEC-CURRENT` @`7239865004e928306c729bdf495ce47e1eb37e12` there, `STALE: 0` there) /
DEVSESS21
D101-01 carried (`SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) /
PITGATE19
D100-01 carried (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
DEVSESS21
D98-01 carried (`SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) —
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

## 4. Live residuals v102 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V102: 4 (was LIVE-RESIDUALS-V101: 4 at v101) — order CONFIRMED same as v101 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v102
delta row is a closure-words fact (D102-01 STOCKSESS22-folded), with
boot-cause NONE and device effect none; D101-01/D100-01/D99-01/D98-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v102 row supplies photo text; STOCKSESS22-folded words are closure words only (`SPEC-CURRENT` there, `STOP until supplied` there), DEVSESS21-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), PITGATE19 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS20-carried words are closure words only (`SPEC-CURRENT` there, `STOP until supplied` there), RELEASE109 snapshot words are snapshot words only, RELEASE108 carried snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v102 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: STOCKSESS22 closure words (D102-01 folded) plus DEVSESS21 closure words (D101-01 carried) plus PITGATE19 gate words (D100-01 carried) plus STOCKSESS20 closure words (D99-01 carried) plus DEVSESS21 closure words (D98-01 carried) plus RELEASE109 snapshot words (§0) plus RELEASE108 carried snapshot words (§0) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v102 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V102: 4.

## 5. Decision tree v102 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v101 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH101-AUDIT.md` §5 (noted verbatim-or-noted: identical to v101 §5 leaf text). STOCKSESS22-folded D102-01 words add no leaf and reword no leaf; DEVSESS21-carried D101-01 words likewise; PITGATE19-carried D100-01 words likewise; STOCKSESS20-carried D99-01 words likewise; DEVSESS21-carried D98-01 words likewise; RELEASE109 §0 snapshot words likewise; RELEASE108 §0 carried snapshot words likewise; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). D102-01 words add no new asset and reword no leaf; D101-01 carried words likewise; D100-01 carried words likewise; D99-01 carried words add no new asset and reword no leaf; D98-01 carried words add no new asset and reword no leaf; D97-01 carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (STOCKSESS22-folded-closurewords (D102-01) + DEVSESS21-carried-closurewords (D101-01 carried) + PITGATE19-carried-gatewords (D100-01 carried) + STOCKSESS20-carried-closurewords (D99-01 carried) + DEVSESS21-carried-closurewords (D98-01 carried) + RELEASE109-snapshot (§0) + RELEASE108-carried (§0) + carried v101 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v101 §6 unchanged
(STOCKSESS1 §§0-5 `SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (D99-01 carried §1, successor recheck; STOCKSESS22-folded D102-01 @`7239865004e928306c729bdf495ce47e1eb37e12` there governs the stocksess spec at v102, version folded STOCKSESS22; STOCKSESS20-carried predecessor @`329b31ec857478b29510eb0e336f76d547dc5f0b` there),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (D98-01 carried §1, successor recheck; DEVSESS20-carried predecessor @`67566c6d297be3c4ddb700d1294692d533bcf411` there) — DEVSESS21-carried D101-01 carried §1 closure words govern the devsess spec, successor recheck; PITGATE19 D100-01 carried §1 gate words (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there) govern the PIT gate, successor recheck; version folded PITGATE19-carried,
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

D102 effects on this whole sequence: STOCKSESS22 (D102-01 folded) closure words only (`SPEC-CURRENT` @7239865004e928306c729bdf495ce47e1eb37e12, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS22);
STOCKSESS21 (carried cross-check) closure words only (`SPEC-CURRENT` @96d31c0a3fe152080698bc9cd83d2ee00f9a65d2, `STALE: 0`);
DEVSESS21 (D101-01 carried) closure words only (`SPEC-CURRENT` @329b31ec857478b29510eb0e336f76d547dc5f0b, `Stale count: 0 DEVSESS1 core tokens`, version folded DEVSESS21-carried);
PITGATE19 (D100-01 carried) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded PITGATE19-carried);
STOCKSESS20 (D99-01 carried) closure words only (`SPEC-CURRENT` @329b31ec857478b29510eb0e336f76d547dc5f0b, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS20-carried);
DEVSESS21 (D98-01 carried) closure words only (`SPEC-CURRENT` @329b31ec857478b29510eb0e336f76d547dc5f0b, `Stale count: 0 DEVSESS1 core tokens`, version folded DEVSESS21-carried);
RELEASE109 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE108 (§0 carried snapshot only, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth102.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + D102-01 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D102-01 STOCKSESS22-folded `SPEC-CURRENT` @7239865004e928306c729bdf495ce47e1eb37e12 + `STALE: 0` + `DL_CP_CSC_ANY_COUNT=0` + version folded STOCKSESS22;
  D101-01/D100-01/D99-01/D98-01 carried rows referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; STOCKSESS22-folded / STOCKSESS21-carried / DEVSESS21-carried / PITGATE19-carried / STOCKSESS20-carried / RELEASE109-snapshot
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v101), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH101-AUDIT.md` §5), live bounded checks
  (STOCKSESS22 tokens live at 7239865, STOCKSESS21-carried tokens live, DEVSESS21-carried tokens live, PITGATE19-carried tokens live, STOCKSESS20-carried tokens live,
  RELEASE109 snapshot-or-absent printed, RELEASE108 carried tokens live,
  dump 389B, parser sha + PHOTO form carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth102/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth102/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth102-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth102.py`,
`logs/phase-hangsynth102-*.log`. No git ops, no builds, no QEMU.
