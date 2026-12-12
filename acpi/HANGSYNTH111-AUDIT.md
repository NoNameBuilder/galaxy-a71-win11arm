# HANGSYNTH111-AUDIT — hang ruled-out registry v111 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth111/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth111-*.log`.
Base: `acpi/HANGSYNTH110-AUDIT.md` PRESENT at snapshot (54322 B, 373 lines, `scripts/test-hangsynth110.py` PRESENT 10436 B, `logs/phase-hangsynth110-*` count 5, `tmp/phase-hangsynth110` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D110-01 DEVSESS24-folded there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v110
(carried).
This file is a delta vs v110, not a full registry reprint: no v110 verdict
flips on boot-cause; counts carried unchanged.
v111 delta facts: STOCKSESS25 sibling snapshot-or-absent this lane: `STOCKSESS25-AUDIT.md` PRESENT at snapshot (sibling at project root, not `acpi/`; `scripts/test-stocksess25.py` PRESENT 9440 B at snapshot, `logs/phase-stocksess25-*` count 5 at snapshot, `tmp/phase-stocksess25` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated) — STOCKSESS25 was not folded at v110 (STOCKSESS24-carried cross-check there), newest stocksess present is STOCKSESS25, so STOCKSESS25 folded here §1 D111-01 (closure words only, no edit), version folded STOCKSESS25:
`SPEC-CURRENT` there @`9b82943028066302ccad63b343d586807c9932da` there (short `9b82943` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there;
stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
STOCKSESS24-carried cross-check (D108-01 folded v108, carried here, NOT folded as a separate v111 row): `SPEC-CURRENT` there @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there (short `ee6509f` there), `STALE: 0` there, closure words only;
flash STOP unchanged;
DEVSESS24-carried cross-check (D110-01 folded v110, carried here, NOT folded as a separate v111 row): `SPEC-CURRENT` there @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there (short `a978eba` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only;
flash STOP unchanged;
PITGATE21-carried cross-check (D109-01 folded v109, carried here, NOT folded as a separate v111 row): `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only;
flash STOP unchanged;
RELEASE121 sibling snapshot-or-absent this lane: PRESENT at snapshot
(PRESENT (28826 B, 164 lines), `scripts/test-release121.py` PRESENT 15784 B at snapshot, `logs/phase-release121-*` count 5 at snapshot, `tmp/phase-release121` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v111 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V111: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth111-probe.log`):
`acpi/HANGSYNTH110-AUDIT.md` PRESENT (54322 B, 373 lines, `scripts/test-hangsynth110.py` PRESENT 10436 B, `logs/phase-hangsynth110-*` count 5, `tmp/phase-hangsynth110` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D110-01 DEVSESS24-folded, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`STOCKSESS25-AUDIT.md` PRESENT at snapshot (PRESENT (11644 B, 138 lines), `scripts/test-stocksess25.py` PRESENT 9440 B, `logs/phase-stocksess25-*` count 5, `tmp/phase-stocksess25` ABSENT = lane cleaned, snapshot-or-absent; folded here §1 D111-01, version folded STOCKSESS25; sibling at project root, not `acpi/`; not folded at v110) — `SPEC-CURRENT` there @`9b82943028066302ccad63b343d586807c9932da` there (short `9b82943` there), `STALE: 0` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKSESS24-AUDIT.md` PRESENT at snapshot (PRESENT (15293 B, 201 lines), `scripts/test-stocksess24.py` PRESENT 13916 B, `logs/phase-stocksess24-*` count 5, `tmp/phase-stocksess24` ABSENT = lane cleaned, snapshot-or-absent; folded v108 D108-01, carried cross-check here, NOT folded as new v111 row; sibling at project root, not `acpi/`; version folded STOCKSESS25 at v111) — `SPEC-CURRENT` there @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there (short `ee6509f` there), `STALE: 0` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`DEVSESS24-AUDIT.md` PRESENT at snapshot (PRESENT (18622 B, 144 lines), `scripts/test-devsess24.py` PRESENT 3915 B, `logs/phase-devsess24-*` count 7, `tmp/phase-devsess24` ABSENT = lane cleaned, snapshot-or-absent; folded v110 D110-01, carried cross-check here, NOT folded as new v111 row; sibling at project root, not `acpi/`; version folded STOCKSESS25 at v111) — `SPEC-CURRENT` there @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there (short `a978eba` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there verbatim, no live-stale DEVSESS1 token there; flash STOP unchanged.
`RELEASE121-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (PRESENT (28826 B, 164 lines), `scripts/test-release121.py` PRESENT 15784 B at snapshot, `logs/phase-release121-*` count 5 at snapshot, `tmp/phase-release121` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v111 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE120-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (PRESENT (28540 B, 163 lines), `scripts/test-release120.py` PRESENT 15663 B at snapshot, `logs/phase-release120-*` count 5 at snapshot, `tmp/phase-release120` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried snapshot cross-check here, NOT folded as a v111 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
`PITGATE21-AUDIT.md` PRESENT at snapshot (8601 B, 175 lines, `scripts/test-pitgate21.py` PRESENT 7574 B, `logs/phase-pitgate21-*` count 6, `tmp/phase-pitgate21` ABSENT = lane cleaned, snapshot-or-absent) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v109 D109-01 carried; `test-stocksess25.py` ABSENT at snapshot, snapshot-or-absent.
`PITGATE20-AUDIT.md` PRESENT at snapshot (8543 B, 174 lines, `scripts/test-pitgate20.py` PRESENT 7511 B) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v106 D106-01 carried; `STOCKSESS23-AUDIT.md` PRESENT at snapshot (14605 B, 191 lines, `scripts/test-stocksess23.py` PRESENT 12870 B, `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` carried token) — `SPEC-CURRENT` @`ae81de85c30e2a5265484745f43c100df4dfb82a` there, closure words only, folded v105 D105-01 carried; `RELEASE119-AUDIT.md` PRESENT at snapshot (27975 B, 160 lines, `scripts/test-release119.py` PRESENT 15558 B, `logs/phase-release119-*` count 5, `tmp/phase-release119` ABSENT = lane cleaned, snapshot-or-absent) — carried snapshot cross-check here, NOT folded as a v111 delta row; flash STOP unchanged.
All other v110 §0 siblings are carried here §0 unchanged from
v110 — snapshot tokens as in v110 `acpi/HANGSYNTH110-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH110
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH110-AUDIT.md` (base, `acpi/`) | PRESENT (54322 B, 373 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D110-01 DEVSESS24-folded, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded STOCKSESS25 at v111 |
| `STOCKSESS25-AUDIT.md` (sibling, root) | PRESENT (11644 B, 138 lines), `scripts/test-stocksess25.py` PRESENT 9440 B) at snapshot (`logs/phase-stocksess25-*` count 5, `tmp/phase-stocksess25` ABSENT = lane cleaned, snapshot-or-absent): folded here D111-01 — `SPEC-CURRENT` there @`9b82943028066302ccad63b343d586807c9932da` there, closure words only, flash STOP unchanged |
| `STOCKSESS24-AUDIT.md` (sibling, root) | PRESENT (15293 B, 201 lines), `scripts/test-stocksess24.py` PRESENT 13916 B) at snapshot (`logs/phase-stocksess24-*` count 5, `tmp/phase-stocksess24` ABSENT = lane cleaned, snapshot-or-absent): folded v108 D108-01, carried cross-check, NOT folded §1 new row at v111 — `SPEC-CURRENT` there @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, closure words only, flash STOP unchanged |
| `DEVSESS24-AUDIT.md` (sibling, root) | PRESENT (18622 B, 144 lines), `scripts/test-devsess24.py` PRESENT 3915 B) at snapshot (`logs/phase-devsess24-*` count 7, `tmp/phase-devsess24` ABSENT = lane cleaned, snapshot-or-absent): folded v110 D110-01, carried cross-check, NOT folded §1 new row at v111 — `SPEC-CURRENT` there @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, closure words only, flash STOP unchanged |
| `RELEASE121-AUDIT.md` (sibling, root) | PRESENT audit (PRESENT (28826 B, 164 lines), `scripts/test-release121.py` PRESENT 15784 B at snapshot) at snapshot (`logs/phase-release121-*` count 5 at snapshot, `tmp/phase-release121` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there), flash STOP unchanged |
| `RELEASE120-AUDIT.md` (sibling, root) | PRESENT audit (PRESENT (28540 B, 163 lines), `scripts/test-release120.py` PRESENT 15663 B at snapshot) at snapshot (`logs/phase-release120-*` count 5 at snapshot, `tmp/phase-release120` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried cross-check, snapshot only, NOT folded §1), flash STOP unchanged |

## 1. Delta table vs v110

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v109; the v110 delta row adds no v109 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; STOCKSESS25-folded effect is closure words
only (D111-01 folded here, STOCKSESS24-carried predecessor, flash STOP unchanged); DEVSESS24-carried (D110-01 folded v110) likewise closure words
only; DEVSESS23-carried (D107-01) likewise closure words
only; PITGATE21-carried (D109-01) likewise gate words
only; STOCKSESS24-carried (D108-01) likewise closure words
only; STOCKSESS23-carried (D105-01) likewise closure words
only; DEVSESS22-carried (D104-01) likewise closure words
only; PITGATE19-carried (D103-01) likewise gate words
only; STOCKSESS22-carried (D102-01) likewise closure words
only; DEVSESS21-carried (D101-01) likewise closure words only; PITGATE19-folded (D100-01) likewise gate words only; earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D111-01 | STOCKSESS25 present / STOCKSESS25 folded closure words only (flash STOP unchanged all); STOCKSESS25 PRESENT at v111 snapshot, STOCKSESS25 not folded at v110, STOCKSESS24 originally folded v108 D108-01 carried predecessor | STOCKSESS24 folded at v108 D108-01, carried at v109-v110; STOCKSESS25 present not folded at v110 | STOCKSESS25-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `STOCKSESS25-AUDIT.md` PRESENT at snapshot (sibling at project root, not `acpi/`, `scripts/test-stocksess25.py` PRESENT 9440 B at snapshot, `logs/phase-stocksess25-*` count 5, `tmp/phase-stocksess25` ABSENT, snapshot-or-absent), so newest stocksess is STOCKSESS25 to fold; version folded STOCKSESS25; `STOCKSESS25-AUDIT.md` PRESENT at snapshot (PRESENT (11644 B, 138 lines), `scripts/test-stocksess25.py` PRESENT 9440 B, `logs/phase-stocksess25-*` count 5, `tmp/phase-stocksess25` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` there @`9b82943028066302ccad63b343d586807c9932da` there (short `9b82943` there), `STALE: 0` there, live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; version folded STOCKSESS25 (folded here v111 D111-01, not STOCKSESS24-carried); STOCKSESS24-carried cross-check there (`STOCKSESS24-AUDIT.md` PRESENT (15293 B, 201 lines) there at snapshot here, `SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, `STALE: 0` there, closure words only, folded v108 D108-01 carried, NOT folded separate v111 row there); DEVSESS24-carried cross-check there (`DEVSESS24-AUDIT.md` PRESENT (18622 B, 144 lines) there at snapshot here, `SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v110 D110-01 carried, NOT folded separate v111 row there); PITGATE21-carried cross-check there (`PITGATE21-AUDIT.md` PRESENT (8601 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v109 D109-01 carried, NOT folded separate v111 row there); RELEASE121 snapshot-or-absent words there (`RELEASE121-AUDIT.md` PRESENT (28826 B, 164 lines) there at snapshot here, `scripts/test-release121.py` PRESENT 15784 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v111 row there); STOCKSESS25-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by STOCKSESS25 lane there (corroboration is STOCKSESS25 harness `scripts/test-stocksess25.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess25.py` is not in the obsolete-4 set, `test-stocksess24.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D110-01 | DEVSESS24 present / DEVSESS25 ABSENT / DEVSESS24 folded closure words only (flash STOP unchanged all); DEVSESS24 PRESENT at v110 snapshot, DEVSESS24 not folded at v109, DEVSESS23 originally folded v107 D107-01 carried predecessor | DEVSESS23 folded at v107 D107-01, carried at v108-v109; DEVSESS24 present not folded at v109; DEVSESS25 ABSENT at v110 snapshot, no DEVSESS25 delta row | DEVSESS24-CARRIED-V110-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `DEVSESS24-AUDIT.md` PRESENT at snapshot (sibling at project root, not `acpi/`, `scripts/test-devsess24.py` PRESENT 3915 B at snapshot, `logs/phase-devsess24-*` count 7, `tmp/phase-devsess24` ABSENT, snapshot-or-absent), so newest devsess is DEVSESS24 to fold (`DEVSESS25-AUDIT.md` ABSENT at snapshot, `scripts/test-devsess25.py` ABSENT at snapshot, `logs/phase-devsess25-*` count 0, `tmp/phase-devsess25` ABSENT, snapshot-or-absent); version folded DEVSESS24; `DEVSESS24-AUDIT.md` PRESENT at snapshot (PRESENT (18622 B, 144 lines), `scripts/test-devsess24.py` PRESENT 3915 B, `logs/phase-devsess24-*` count 7, `tmp/phase-devsess24` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` there @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there (short `a978eba` there), `0 stale DEVSESS1 core tokens` there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there verbatim, `Execution stays gated (spec-ready ≠ executed)` there, live dump 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, `67108864` there, `1517568` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there verbatim, no live-stale DEVSESS1 token there, no verdict flip there; version folded DEVSESS24 (folded here v110 D110-01, not DEVSESS23-carried, not DEVSESS25 ABSENT); DEVSESS23-carried cross-check there (`DEVSESS23-AUDIT.md` PRESENT (18632 B, 144 lines) there at snapshot here, `SPEC-CURRENT` @`455ac0a32fe78e7f2d379f28f5c4575b286f9230` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v107 D107-01 carried, NOT folded separate v110 row there); PITGATE21-carried cross-check there (`PITGATE21-AUDIT.md` PRESENT (8601 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only, folded v109 D109-01 carried, NOT folded separate v110 row there); RELEASE120 snapshot-or-absent words there (`RELEASE120-AUDIT.md` PRESENT (28540 B, 163 lines) there at snapshot here, `scripts/test-release120.py` PRESENT 15663 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v110 row there); DEVSESS24-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by DEVSESS24 lane there (corroboration is DEVSESS24 harness `scripts/test-devsess24.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-devsess24.py` is not in the obsolete-4 set, `test-devsess25.py` ABSENT at snapshot is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D109-01 | PITGATE21-carried / PITGATE21 folded gate words at v109 (flash STOP unchanged all); DEVSESS24-folded v110 successor; PITGATE21 PRESENT at v110 snapshot, PITGATE20 folded v106 D106-01 carried predecessor | PITGATE21 folded at v109, carried here; PITGATE20 folded at v106 D106-01, carried at v107-v109 | PITGATE21-CARRIED-V109-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D109-01 from v109 unchanged in substance (see v109 §1 D109-01 there): `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; version folded STOCKSESS25 at v111 (PITGATE21 folded v109 D109-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |

Notes: STOCKSESS25 PRESENT at snapshot — newest stocksess present, STOCKSESS25 folded at v111 (D111-01; version folded STOCKSESS25).
STOCKSESS25-folded (D111-01 folded here) is the newest stocksess present:
`SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there (short `9b82943` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS25 (folded v111, not STOCKSESS24-carried).
STOCKSESS24-carried (cross-check here, D108-01 folded v108, carried here) is the predecessor stocksess present:
`SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there (short `ee6509f` there), `STALE: 0` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS25 at v111 (STOCKSESS24-carried here, STOCKSESS24 folded v108).
DEVSESS24-carried (D110-01 folded v110, carried here) is the newest devsess present:
`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there (short `a978eba` there), `Stale count: 0 DEVSESS1 core tokens` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS25 at v111 (DEVSESS24-carried here, DEVSESS24 folded v110 D110-01).
DEVSESS24 (D110-01 folded here) is the newest devsess present:
`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there (short `a978eba` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there — closure words only, not a fresh dump, not flash-GO. Version folded: DEVSESS24 (folded v110, not DEVSESS23-carried, not DEVSESS25 ABSENT).
DEVSESS23-carried (cross-check here, D107-01 folded v107, carried here) is the predecessor devsess present:
`SPEC-CURRENT` @`455ac0a32fe78e7f2d379f28f5c4575b286f9230` there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS25 at v111 (DEVSESS23-carried here, DEVSESS23 folded v107).
PITGATE21-carried (cross-check here, D109-01 folded v109, carried here) is the newest pitgate present:
`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — gate words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS25 at v111 (PITGATE21-carried here, PITGATE21 folded v109).
STOCKSESS24-carried (cross-check here, D108-01 folded v108, carried here) is the newest stocksess present:
`SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there (short `ee6509f` there), `STALE: 0` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS25 at v111 (STOCKSESS24-carried here, STOCKSESS24 folded v108).
Flash STOP unchanged on the D111-01 row (closure words, STOCKSESS25-folded) and on the D110-01 carried row (closure words, DEVSESS24-folded v110) and on the D109-01 carried row (gate words, PITGATE21-folded v109) and on every earlier carried row (D108-01 STOCKSESS24 closure words, D107-01 DEVSESS23 closure words, D106-01 PITGATE20 gate words, D105-01 STOCKSESS23 closure words, D104-01 DEVSESS22 closure words, D103-01 PITGATE19 gate words, D102-01 STOCKSESS22 closure words, D101-01 DEVSESS21 closure words, D100-01 PITGATE19 gate words), and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Closure words only on D111-01 STOCKSESS25-folded; closure words only on D108-01 STOCKSESS24-carried; closure words only on D110-01 DEVSESS24-carried-v110-folded; gate words only on D109-01 PITGATE21-carried; closure words only on D108-01 STOCKSESS24-carried; closure words only on D107-01 DEVSESS23-carried; gate words only on D106-01 PITGATE20-carried; closure words only on D105-01 STOCKSESS23-carried; closure words only on D104-01 DEVSESS22-carried; gate words only on D103-01 PITGATE19-carried; closure words only on D102-01 STOCKSESS22-carried; closure words only on D101-01 DEVSESS21-carried; gate words only on D100-01 PITGATE19-folded-v100-carried; stale quoted if any (STOCKSESS25-folded): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (STOCKSESS24-carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS24): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there verbatim, no live-stale DEVSESS1 token there; stale quoted if any (PITGATE21): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS24): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS23): `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
STOCKSESS25-folded-v111 (§1 D111-01) / STOCKSESS24-carried-v108 (§1 D108-01 carried) / DEVSESS24-folded-v110 (§1 D110-01 carried) / PITGATE21-carried-v109 (§1 D109-01 carried) / STOCKSESS24-carried-v108 (§1 D108-01 carried) / DEVSESS23-carried-v107 (§1 D107-01 carried) / PITGATE20-carried-v106 (§1 D106-01 carried) / STOCKSESS23-carried-v105 (§1 D105-01 carried) / DEVSESS22-carried-v104 (§1 D104-01 carried) / PITGATE19-carried-v103 (§1 D103-01 carried) / STOCKSESS22-carried-v102 (§1 D102-01 carried) / DEVSESS21-carried-v101 (§1 D101-01 carried) / PITGATE19-folded-v100 (§1 D100-01 carried) / RELEASE120-snapshot (§0) / RELEASE119-snapshot (§0 carried) / RELEASE118-snapshot (§0 carried) / RELEASE115-snapshot (§0 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v110 health sweeps (carried
from v110/v109/v108/v107/v106/v105/v104/v103/v102/v101/v100 §1a, no change — STOCKSESS25-folded-v111 (D111-01) / STOCKSESS24-carried-v108 (D108-01 carried) / DEVSESS24-folded-v110 (D110-01 carried) / PITGATE21-carried-v109 (D109-01 carried) / STOCKSESS24-carried-v108 (D108-01 carried) / DEVSESS23-carried-v107 (D107-01 carried) / PITGATE20-carried-v106 (D106-01 carried) / STOCKSESS23-carried-v105 (D105-01 carried) / DEVSESS22-carried-v104 (D104-01 carried) / PITGATE19-carried-v103 (D103-01 carried) / STOCKSESS22-carried-v102 (D102-01 carried) / DEVSESS21-carried-v101 (D101-01 carried) / PITGATE19-folded-v100 (D100-01 carried) / RELEASE120-snapshot (§0) / RELEASE119-snapshot (§0 carried) / RELEASE118-snapshot (§0 carried) / RELEASE115-snapshot (§0 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
DEVSESS24 disposition (D110-01 folded v110) likewise adds no harness to either set
(`scripts/test-devsess24.py` is its own lane corroboration, `SPEC-CURRENT` there @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, closure words only, `test-devsess24.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS25 disposition (ABSENT at snapshot) likewise adds no harness to either set
(`scripts/test-devsess25.py` ABSENT at snapshot, `test-devsess25.py` is not in the obsolete-4 set; snapshot-or-absent).
DEVSESS23 disposition (D107-01 folded v107, carried here) likewise adds no harness to either set
(`scripts/test-devsess23.py` is its own lane corroboration, `SPEC-CURRENT` there @`455ac0a32fe78e7f2d379f28f5c4575b286f9230` there, closure words only, `test-devsess23.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE21 disposition (D109-01 folded v109, carried here) likewise adds no harness to either set
(`scripts/test-pitgate21.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate21.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE120 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release120.py` PRESENT 15663 B at snapshot, `test-release120.py` is not in the obsolete-4 set).
RELEASE119 disposition (§0 snapshot-or-absent carried) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release119.py` PRESENT 15558 B at snapshot, `test-release119.py` is not in the obsolete-4 set).
STOCKSESS24 disposition (D108-01 folded v108, carried here) likewise adds no harness to either set
(`scripts/test-stocksess24.py` is its own lane corroboration, `SPEC-CURRENT` there @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, closure words only, `test-stocksess24.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS25 disposition (D111-01 folded v111) likewise adds no harness to either set
(`scripts/test-stocksess25.py` is its own lane corroboration, `SPEC-CURRENT` there @`9b82943028066302ccad63b343d586807c9932da` there, closure words only, `test-stocksess25.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS24 disposition (D108-01 folded v108, carried here) likewise adds no harness to either set
(`scripts/test-stocksess24.py` is its own lane corroboration, `SPEC-CURRENT` there @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, closure words only, `test-stocksess24.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
Obsolete set updated exact list (v111):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no STOCKSESS24-carried file in set, no STOCKSESS25 file in set, no DEVSESS24 file in set, no DEVSESS23 file in set, no RELEASE120 file in set, no RELEASE119 file in set, no RELEASE118 file in set, no RELEASE115 file in set, no PITGATE21 file in set, no PITGATE20 file in set, no STOCKSESS24 file in set, no STOCKSESS25 file in set, no STOCKSESS23 file in set) — unchanged by STOCKSESS25-folded-v111 / STOCKSESS24-carried-v108 / DEVSESS24-folded-v110-carried / PITGATE21-carried-v109 / PITGATE20-carried-v106 / STOCKSESS24-carried-v108 / DEVSESS23-carried-v107 / PITGATE20-original-v106 / STOCKSESS23-carried-v105 / DEVSESS22-carried-v104 / PITGATE19-carried-v103 / STOCKSESS22-carried-v102 / DEVSESS21-carried-v101 / PITGATE19-folded-v100 / RELEASE120-snapshot-or-absent / RELEASE119-carried / RELEASE118-carried / RELEASE115-carried.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v110 (`READINESS-CHAIN: PASS-L5`, v110 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. STOCKSESS25-folded (D111-01, closure words only) folds no chain link; STOCKSESS24-carried (D108-01 carried, closure words only) folds no chain link; DEVSESS24-carried (D110-01 folded v110, closure words only) folds no chain link; DEVSESS25 ABSENT folds no chain link; PITGATE21-carried (D109-01 carried, gate words only) folds no chain link; PITGATE20-carried (D106-01 carried, gate words only) folds no chain link; STOCKSESS24-carried (D108-01 carried, closure words only) folds no chain link; STOCKSESS24-carried folds no chain link; DEVSESS23-carried (D107-01 carried, closure words only) folds no chain link; STOCKSESS23-carried (D105-01 carried, closure words only) folds no chain link; DEVSESS22-carried (D104-01 carried, closure words only) folds no chain link; PITGATE19-carried (D103-01 stated, gate words only) folds no chain link; STOCKSESS22-carried (D102-01 carried, closure words only) folds no chain link; DEVSESS21-carried (D101-01 carried, closure words only) folds no chain link; PITGATE19-folded-v100 (D100-01 carried, gate words only) folds no chain link; RELEASE120 (§0 snapshot-or-absent) folds no chain link here; RELEASE119 (§0 carried snapshot only) folds no chain link here; RELEASE118 (§0 carried snapshot only) folds no chain link here; RELEASE115 (§0 carried snapshot only) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v110), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D111-01 is closure words STOCKSESS25-folded; D110-01 carried is closure words DEVSESS24-folded v110; D108-01 carried is closure words STOCKSESS24-folded v108; D109-01 carried is gate words PITGATE21-folded v109; D108-01 carried is closure words STOCKSESS24-folded v108; D107-01 carried is closure words DEVSESS23-folded v107).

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

DEVSESS24-folded effect (D110-01 folded here, closure words only): `DEVSESS24-AUDIT.md` PRESENT 18622 B 144 lines there, `SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` (short `a978eba`) there, `0 stale DEVSESS1 core tokens` there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there verbatim, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there, `1517568` there, `67108864` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS24-folded): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there verbatim, no live-stale DEVSESS1 token there.
Version folded: DEVSESS24 (folded v110 D110-01 here, not DEVSESS23-carried, not DEVSESS25 ABSENT).

STOCKSESS25-folded effect (D111-01 folded here, closure words only): `STOCKSESS25-AUDIT.md` PRESENT 11644 B 138 lines there, `SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` (short `9b82943`) there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS25-folded): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: STOCKSESS25 (folded v111 D111-01 here, not STOCKSESS24-carried).

STOCKSESS24-carried effect (D108-01 folded v108, carried here, closure words only): `STOCKSESS24-AUDIT.md` PRESENT 15293 B 201 lines there, `SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` (short `ee6509f`) there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS24-folded): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: STOCKSESS25 at v111 (STOCKSESS24-carried here, folded v108 D108-01, STOCKSESS25 folded v111 D111-01).

DEVSESS23-carried effect (D107-01 carried, closure words only): `DEVSESS23-AUDIT.md` PRESENT 18632 B 144 lines there, `SPEC-CURRENT` @`455ac0a32fe78e7f2d379f28f5c4575b286f9230` (short `455ac0a`) there, `Stale count: 0 DEVSESS1 core tokens` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS23-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there.
Version folded: STOCKSESS25 at v111 (DEVSESS23-carried here, folded v107 D107-01).

PITGATE21-carried effect (D109-01 folded v109, carried here, gate words only): `PITGATE21-AUDIT.md` PRESENT (8601 B, 175 lines) there, `Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE21-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: STOCKSESS25 at v111 (PITGATE21-carried here, folded v109 D109-01, not PITGATE22 ABSENT).

RELEASE120 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (28540 B, 163 lines, `scripts/test-release120.py` PRESENT 15663 B at snapshot, `logs/phase-release120-*` count 5 at snapshot, `tmp/phase-release120` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE121 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (28826 B, 164 lines, `scripts/test-release121.py` PRESENT 15784 B at snapshot, `logs/phase-release121-*` count 5 at snapshot, `tmp/phase-release121` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE119 effect on this gate (§0 snapshot only carried, not folded):
snapshot words only — PRESENT audit at snapshot here (27975 B, 160 lines, `scripts/test-release119.py` PRESENT 15558 B at snapshot, `logs/phase-release119-*` count 5 at snapshot, `tmp/phase-release119` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v110 §3 carried + D111-01 STOCKSESS25-folded + D110-01 DEVSESS24-folded-v110-carried + D109-01 PITGATE21-carried + D108-01/D107-01/D106-01/D105-01/D104-01/D103-01/D102-01/D101-01/D100-01):
STOCKSESS25 D111-01 folded (`SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, `STALE: 0` there, `CP-PRESENT: NO` there, version folded STOCKSESS25) /
STOCKSESS24 D108-01 carried (`SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, `STALE: 0` there, `CP-PRESENT: NO` there) /
DEVSESS24 D110-01 folded-v110-carried (`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) /
PITGATE21 D109-01 carried folded-v109 (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
PITGATE20 D106-01 carried folded-v106 (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
STOCKSESS24 D108-01 carried (`SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, `STALE: 0` there, `CP-PRESENT: NO` there) /
DEVSESS23 D107-01 carried (`SPEC-CURRENT` @`455ac0a32fe78e7f2d379f28f5c4575b286f9230` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) /
STOCKSESS23 D105-01 carried (`SPEC-CURRENT` @`ae81de85c30e2a5265484745f43c100df4dfb82a` there, `STALE: 0` there, `CP-PRESENT: NO` there) —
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

## 4. Live residuals v111 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V111: 4 (was LIVE-RESIDUALS-V110: 4 at v110) — order CONFIRMED same as v110 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v111
delta row is a closure-words fact (D111-01 STOCKSESS25-folded; D108-01 STOCKSESS24-carried; D110-01 DEVSESS24-folded-v110 carried), with
boot-cause NONE and device effect none; D109-01/D108-01/D107-01/D106-01/D105-01/D104-01/D103-01/D102-01/D101-01/D100-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v111 row supplies photo text; STOCKSESS25-folded words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), STOCKSESS24-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), DEVSESS24-folded-v110-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), PITGATE21-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS24-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there, `STOP until supplied` there), DEVSESS23-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), STOCKSESS23-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there, `STOP until supplied` there), RELEASE120 snapshot words are snapshot words only, RELEASE119 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v110 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: STOCKSESS25 closure words (D111-01 folded) plus STOCKSESS24-carried closure words (D108-01 carried) plus DEVSESS24 closure words (D110-01 folded v110, carried) plus PITGATE21 gate words (D109-01 carried) plus STOCKSESS24 closure words (D108-01 carried) plus DEVSESS23 closure words (D107-01 carried) plus STOCKSESS23 closure words (D105-01 carried) plus RELEASE120 snapshot words (§0) plus RELEASE119 snapshot words (§0) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v111 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V111: 4.

## 5. Decision tree v111 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v110 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH110-AUDIT.md` §5 (noted verbatim-or-noted: identical to v110 §5 leaf text). STOCKSESS25-folded D111-01 words add no leaf and reword no leaf; STOCKSESS24-carried D108-01 words likewise; DEVSESS24-carried D110-01 words add no leaf and reword no leaf; DEVSESS25 ABSENT words likewise; PITGATE21-carried D109-01 words likewise; STOCKSESS24-carried D108-01 words likewise; DEVSESS23-carried D107-01 words likewise; PITGATE20-original D106-01 words likewise; STOCKSESS23-carried D105-01 words likewise; RELEASE120 §0 snapshot-or-absent words likewise; RELEASE119 §0 carried snapshot words likewise; RELEASE118 §0 carried snapshot words likewise; RELEASE115 §0 carried snapshot words likewise; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). D111-01 STOCKSESS25-folded words add no new asset and reword no leaf; STOCKSESS24-carried D108-01 words likewise; D110-01 DEVSESS24-folded-v110-carried words likewise; DEVSESS25 ABSENT words likewise; D109-01 PITGATE21-carried words likewise; PITGATE20-carried words likewise; D108-01 carried words likewise; D107-01 carried words likewise; D106-01 original words likewise; D105-01 carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v110 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v110 §6 unchanged
(STOCKSESS25 D111-01 folded closure words (`SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, `STALE: 0` there, `CP-PRESENT: NO` there, `STOP until supplied` there) govern the stocksess gate, version folded STOCKSESS25-v111; STOCKSESS24 D108-01 carried closure words (`SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there, `STALE: 0` there) govern the stocksess predecessor, version folded STOCKSESS25 at v111; DEVSESS24 D110-01 folded-v110-carried closure words (`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) govern the devsess gate, version folded STOCKSESS25 at v111; DEVSESS25 ABSENT at snapshot; DEVSESS23 D107-01 carried closure words govern devsess predecessor, version folded STOCKSESS25 at v111;
PITGATE21 D109-01 carried gate words (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) govern the PIT gate predecessor, version folded STOCKSESS25 at v111;
STOCKSESS24 D108-01 carried `SPEC-CURRENT` @`ee6509f2b4ad563c4187b2c5ebf3a6d566f79510` there governs stocksess predecessor, version folded STOCKSESS25 at v111;
STOCKSESS23 D105-01 carried `SPEC-CURRENT` @`ae81de85c30e2a5265484745f43c100df4dfb82a` there is stocksess predecessor;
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

D111 effects on this whole sequence: STOCKSESS25 (D111-01 folded) closure words only (`SPEC-CURRENT` @9b82943028066302ccad63b343d586807c9932da, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS25); STOCKSESS24 (D108-01 carried) closure words only (`SPEC-CURRENT` @ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, `STALE: 0`, version folded STOCKSESS25-at-v111); DEVSESS24 (D110-01 folded v110, carried) closure words only (`SPEC-CURRENT` @a978ebad7b1bcfffa6ca84c35cf84f5949951e99, `Stale count: 0 DEVSESS1 core tokens`, `BOOT-SIZE-NOT-FOUND`, `Execution stays gated (spec-ready ≠ executed)`, version folded DEVSESS24);
DEVSESS25 (ABSENT at snapshot) words only there;
DEVSESS23 (D107-01 carried) closure words only (`SPEC-CURRENT` @455ac0a32fe78e7f2d379f28f5c4575b286f9230, `Stale count: 0 DEVSESS1 core tokens`, version folded STOCKSESS25-at-v111);
PITGATE21 (D109-01 carried, folded v109) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded STOCKSESS25-at-v111);
STOCKSESS24 (D108-01 carried, folded v108) closure words only (`SPEC-CURRENT` @ee6509f2b4ad563c4187b2c5ebf3a6d566f79510, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS25-at-v111);
STOCKSESS23 (D105-01 carried) closure words only (`SPEC-CURRENT` @ae81de85c30e2a5265484745f43c100df4dfb82a, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded STOCKSESS23-carried);
RELEASE120 (§0 snapshot-or-absent, PRESENT audit at snapshot) words only there;
RELEASE119 (§0 carried snapshot only, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth111.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + D111-01 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D111-01 STOCKSESS25-folded `SPEC-CURRENT` + @`9b82943028066302ccad63b343d586807c9932da` + `STALE: 0` + `No STALE token found — nothing to quote verbatim as stale` + version folded STOCKSESS25 + STOCKSESS24-carried snapshot-or-absent;
  D110-01/D109-01/D108-01/D107-01/D106-01/D105-01/D104-01/D103-01/D102-01/D101-01/D100-01 carried rows referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; STOCKSESS25-folded / STOCKSESS24-carried / DEVSESS24-carried / PITGATE21-carried / STOCKSESS23-carried / RELEASE121-snapshot-or-absent
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v110), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH110-AUDIT.md` §5), live bounded checks
  (STOCKSESS25-folded tokens live, STOCKSESS24-carried tokens live, STOCKSESS25 snapshot-or-absent printed, RELEASE121 snapshot-or-absent printed, DEVSESS24-carried tokens live, PITGATE21-carried tokens live, STOCKSESS23-carried tokens live, dump 389B, parser sha + PHOTO form carried). No builds, no img
   hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth111/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth111/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth111-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth111.py`,
`logs/phase-hangsynth111-*.log`. No git ops, no builds, no QEMU.
