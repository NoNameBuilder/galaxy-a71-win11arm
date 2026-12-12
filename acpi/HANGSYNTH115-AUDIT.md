# HANGSYNTH115-AUDIT — hang ruled-out registry v115 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth115/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth115-*.log`.
Base: `acpi/HANGSYNTH114-AUDIT.md` PRESENT at snapshot (56335 B, 387 lines, `scripts/test-hangsynth114.py` PRESENT 10852 B, `logs/phase-hangsynth114-*` count 5, `tmp/phase-hangsynth114` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D114-01 STOCKSESS26-folded there),
29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v114
(carried).
This file is a delta vs v114, not a full registry reprint: no v114 verdict
flips on boot-cause; counts carried unchanged.
v115 delta facts: PITGATE24 sibling snapshot-or-absent this lane: `PITGATE24-AUDIT.md` ABSENT at snapshot (no `PITGATE24-AUDIT.md` at project root, `scripts/test-pitgate24.py` ABSENT at snapshot, `logs/phase-pitgate24-*` count 0 at snapshot, `tmp/phase-pitgate24` ABSENT at snapshot, snapshot-or-absent stated) — PITGATE23 is therefore the newest pitgate present, PITGATE23 was not folded at v114 (PITGATE22-carried cross-check there), so PITGATE23 folded here §1 D115-01 (gate words only, no edit), version folded PITGATE23:
`Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
PITGATE23-carried if PITGATE24 absent: PITGATE23-carried state stated here (PITGATE24 ABSENT at snapshot), PITGATE23 folded-current at v115 (not merely carried), version folded PITGATE23;
flash STOP unchanged;
STOCKSESS26-carried cross-check (D114-01 folded v114, carried here, NOT folded as a separate v115 row): `SPEC-CURRENT` there @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there (short `9f1a63b` there), `STALE: 0` there, closure words only;
flash STOP unchanged;
PITGATE22-carried cross-check (D112-01 folded v112, carried here, NOT folded as a separate v115 row): `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only;
flash STOP unchanged;
RELEASE129 sibling snapshot-or-absent this lane: PRESENT at snapshot
(30601 B, 164 lines, `scripts/test-release129.py` PRESENT 17387 B at snapshot, `logs/phase-release129-*` count 2 at snapshot, `tmp/phase-release129` PRESENT at snapshot = sibling lane in progress, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v115 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V115: 4
LIVE-RESIDUALS-V114: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth115-probe.log`):
`acpi/HANGSYNTH114-AUDIT.md` PRESENT (56335 B, 387 lines, `scripts/test-hangsynth114.py` PRESENT 10852 B, `logs/phase-hangsynth114-*` count 5, `tmp/phase-hangsynth114` ABSENT = lane cleaned, snapshot-or-absent) — base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D114-01 STOCKSESS26-folded, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PITGATE23-AUDIT.md` PRESENT at snapshot (PRESENT (8625 B, 175 lines), `scripts/test-pitgate23.py` PRESENT 7574 B, `logs/phase-pitgate23-*` count 6, `tmp/phase-pitgate23` ABSENT = lane cleaned, snapshot-or-absent; folded here §1 D115-01, version folded PITGATE23; sibling at project root, not `acpi/`; not folded at v114) — `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`PITGATE24-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (no `PITGATE24-AUDIT.md` at project root, `scripts/test-pitgate24.py` ABSENT at snapshot, `logs/phase-pitgate24-*` count 0 at snapshot, `tmp/phase-pitgate24` ABSENT at snapshot, snapshot-or-absent stated; therefore PITGATE23 folded here, version folded PITGATE23; PITGATE23-carried if PITGATE24 absent stated); flash STOP unchanged.
`RELEASE129-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (30601 B, 164 lines, `scripts/test-release129.py` PRESENT 17387 B at snapshot, `logs/phase-release129-*` count 2 at snapshot, `tmp/phase-release129` PRESENT at snapshot = sibling lane in progress, snapshot-or-absent stated; snapshot only here, NOT folded as a v115 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`STOCKSESS26-AUDIT.md` PRESENT at snapshot (PRESENT (12145 B, 148 lines), `scripts/test-stocksess26.py` PRESENT 9574 B, `logs/phase-stocksess26-*` count 5, `tmp/phase-stocksess26` ABSENT = lane cleaned, snapshot-or-absent; folded v114 §1 D114-01 carried here, version folded PITGATE23 at v115; sibling at project root, not `acpi/`; not folded-current at v115) — `SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there (short `9f1a63b` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, closure words only; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKSESS27-AUDIT.md` sibling snapshot-or-absent: ABSENT at snapshot (no `STOCKSESS27-AUDIT.md` at project root, `scripts/test-stocksess27.py` ABSENT at snapshot, `logs/phase-stocksess27-*` count 0 at snapshot, `tmp/phase-stocksess27` ABSENT at snapshot, snapshot-or-absent stated; therefore STOCKSESS26 folded v114 carried here, version folded PITGATE23 at v115); flash STOP unchanged.
`RELEASE127-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (29125 B, 154 lines, `scripts/test-release127.py` ABSENT at snapshot, `logs/phase-release127-*` count 1 at snapshot, `tmp/phase-release127` ABSENT at snapshot, snapshot-or-absent stated; snapshot only here, NOT folded as a v115 delta row (carried snapshot, RELEASE129 snapshot §0 above is newest release snapshot); sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE126-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (28794 B, 156 lines, `scripts/test-release126.py` PRESENT 15458 B at snapshot, `logs/phase-release126-*` count 5 at snapshot, `tmp/phase-release126` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v115 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
`DEVSESS25-AUDIT.md` PRESENT at snapshot (18638 B, 145 lines, `scripts/test-devsess25.py` PRESENT 4025 B) — `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, closure words only, folded v113 D113-01 carried; snapshot-or-absent.
`PITGATE22-AUDIT.md` PRESENT at snapshot (8601 B, 175 lines, `scripts/test-pitgate22.py` PRESENT 7574 B) — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v112 D112-01 carried; snapshot-or-absent.
`STOCKSESS25-AUDIT.md` PRESENT at snapshot (11644 B, 138 lines, `scripts/test-stocksess25.py` PRESENT 9440 B) — `SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, closure words only, folded v111 D111-01 carried; snapshot-or-absent.
`DEVSESS24-AUDIT.md` PRESENT at snapshot (18622 B, 144 lines, `scripts/test-devsess24.py` PRESENT 3915 B) — `SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, closure words only, folded v110 D110-01 carried; snapshot-or-absent.
`RELEASE125-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (28731 B, 149 lines, `scripts/test-release125.py` PRESENT 14730 B at snapshot, `logs/phase-release125-*` count 5 at snapshot, `tmp/phase-release125` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v115 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
`RELEASE124-AUDIT.md` sibling snapshot-or-absent carried: PRESENT at snapshot (28617 B, 158 lines, `scripts/test-release124.py` PRESENT 15983 B at snapshot, `logs/phase-release124-*` count 5 at snapshot, `tmp/phase-release124` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v115 delta row; sibling at project root, not `acpi/`); flash STOP unchanged.
All other v114 §0 siblings are carried here §0 unchanged from
v114 — snapshot tokens as in v114 `acpi/HANGSYNTH114-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH114
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH114-AUDIT.md` (base, `acpi/`) | PRESENT (56335 B, 387 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D114-01 STOCKSESS26-folded, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; carried here, version folded PITGATE23 at v115 |
| `PITGATE23-AUDIT.md` (sibling, root) | PRESENT (8625 B, 175 lines), `scripts/test-pitgate23.py` PRESENT 7574 B) at snapshot (`logs/phase-pitgate23-*` count 6, `tmp/phase-pitgate23` ABSENT = lane cleaned, snapshot-or-absent): folded here D115-01 — `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged, version folded PITGATE23 |
| `PITGATE24-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, `scripts/test-pitgate24.py` ABSENT, `logs/phase-pitgate24-*` count 0, `tmp/phase-pitgate24` ABSENT, snapshot-or-absent stated): NOT folded (absent); therefore PITGATE23 folded here D115-01, version folded PITGATE23, PITGATE23-carried if PITGATE24 absent stated, flash STOP unchanged |
| `RELEASE129-AUDIT.md` (sibling, root) | PRESENT audit (30601 B, 164 lines, `scripts/test-release129.py` PRESENT 17387 B at snapshot) at snapshot (`logs/phase-release129-*` count 2 at snapshot, `tmp/phase-release129` PRESENT at snapshot = sibling lane in progress, snapshot-or-absent stated; snapshot only, NOT folded §1; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there), flash STOP unchanged |
| `STOCKSESS26-AUDIT.md` (sibling, root) | PRESENT (12145 B, 148 lines), `scripts/test-stocksess26.py` PRESENT 9574 B) at snapshot (`logs/phase-stocksess26-*` count 5, `tmp/phase-stocksess26` ABSENT = lane cleaned, snapshot-or-absent): folded v114 D114-01, carried here, NOT folded §1 new row at v115 — `SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there (short `9f1a63b` there), `STALE: 0` there, closure words only, flash STOP unchanged, version folded PITGATE23 at v115 (STOCKSESS26 folded v114 D114-01) |
| `STOCKSESS27-AUDIT.md` (sibling, root) | ABSENT at snapshot (no audit at project root, `scripts/test-stocksess27.py` ABSENT, `logs/phase-stocksess27-*` count 0, `tmp/phase-stocksess27` ABSENT, snapshot-or-absent stated): NOT folded (absent); therefore STOCKSESS26 folded v114 D114-01 carried here, version folded PITGATE23 at v115, flash STOP unchanged |
| `RELEASE127-AUDIT.md` (sibling, root) | PRESENT audit (29125 B, 154 lines, `scripts/test-release127.py` ABSENT at snapshot) at snapshot (`logs/phase-release127-*` count 1 at snapshot, `tmp/phase-release127` ABSENT at snapshot, snapshot-or-absent stated; snapshot only, NOT folded §1; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there), flash STOP unchanged |
| `RELEASE126-AUDIT.md` (sibling, root) | PRESENT audit (28794 B, 156 lines, `scripts/test-release126.py` PRESENT 15458 B at snapshot) at snapshot (`logs/phase-release126-*` count 5 at snapshot, `tmp/phase-release126` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried cross-check, snapshot only, NOT folded §1), flash STOP unchanged |
| `DEVSESS25-AUDIT.md` (sibling, root) | PRESENT (18638 B, 145 lines), `scripts/test-devsess25.py` PRESENT 4025 B) at snapshot (`logs/phase-devsess25-*` count 7, `tmp/phase-devsess25` ABSENT = lane cleaned, snapshot-or-absent): folded v113 D113-01, carried cross-check, NOT folded §1 new row at v115 — `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, closure words only, flash STOP unchanged |
| `PITGATE22-AUDIT.md` (sibling, root) | PRESENT (8601 B, 175 lines), `scripts/test-pitgate22.py` PRESENT 7574 B) at snapshot (`logs/phase-pitgate22-*` count 6, `tmp/phase-pitgate22` ABSENT = lane cleaned, snapshot-or-absent): folded v112 D112-01, carried cross-check, NOT folded §1 new row at v115 — `Flash STOP unchanged:` there, gate words only, flash STOP unchanged |

## 1. Delta table vs v114

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v114; the v115 delta row adds no v114 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; PITGATE23-folded effect is gate words
only (D115-01 folded here, PITGATE22-carried predecessor, flash STOP unchanged); STOCKSESS26-carried (D114-01 folded v114) likewise closure words
only; DEVSESS25-carried (D113-01 folded v113) likewise closure words
only; PITGATE22-carried (D112-01 folded v112) likewise gate words
only; STOCKSESS25-carried (D111-01 folded v111) likewise closure words
only; DEVSESS24-carried (D110-01 folded v110) likewise closure words
only; PITGATE21-carried (D109-01) likewise gate words
only; earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D115-01 | PITGATE23 present / PITGATE23 folded gate words only (flash STOP unchanged all); PITGATE23 PRESENT at v115 snapshot, PITGATE24 ABSENT at v115 snapshot, PITGATE23 not folded at v114, PITGATE22 originally folded v112 D112-01 carried predecessor | PITGATE22 folded at v112 D112-01, carried at v113-v114; PITGATE23 present not folded at v114; PITGATE24 absent at v115 snapshot | PITGATE23-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED | `PITGATE24-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, `scripts/test-pitgate24.py` ABSENT at snapshot, `logs/phase-pitgate24-*` count 0, `tmp/phase-pitgate24` ABSENT, snapshot-or-absent), so newest pitgate present is PITGATE23 to fold, PITGATE23-carried if PITGATE24 absent stated (PITGATE24 absent here, PITGATE23 folded-current at v115); version folded PITGATE23; `PITGATE23-AUDIT.md` PRESENT at snapshot (8625 B, 175 lines, `scripts/test-pitgate23.py` PRESENT 7574 B, `logs/phase-pitgate23-*` count 6, `tmp/phase-pitgate23` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there, no verdict flip there; version folded PITGATE23 (folded here v115 D115-01, not PITGATE22-carried); STOCKSESS26-carried cross-check there (`STOCKSESS26-AUDIT.md` PRESENT (12145 B, 148 lines) there at snapshot here, `SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there, `STALE: 0` there, closure words only, folded v114 D114-01 carried, NOT folded separate v115 row there); DEVSESS25-carried cross-check there (`DEVSESS25-AUDIT.md` PRESENT (18638 B, 145 lines) there at snapshot here, `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v113 D113-01 carried, NOT folded separate v115 row there); PITGATE22-carried cross-check there (`PITGATE22-AUDIT.md` PRESENT (8601 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v112 D112-01 carried, NOT folded separate v115 row there); RELEASE129 snapshot-or-absent words there (`RELEASE129-AUDIT.md` PRESENT (30601 B, 164 lines) there at snapshot here, `scripts/test-release129.py` PRESENT 17387 B at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v115 row there); PITGATE23-folded effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by PITGATE23 lane there (corroboration is PITGATE23 harness `scripts/test-pitgate23.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate23.py` is not in the obsolete-4 set, `test-pitgate22.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D114-01 | STOCKSESS26 present / STOCKSESS26 folded closure words only at v114 (flash STOP unchanged all); PITGATE23-folded v115 successor; STOCKSESS26 PRESENT at v114 snapshot, STOCKSESS27 ABSENT at v114 snapshot, STOCKSESS26 not folded at v113 | STOCKSESS25 folded at v111 D111-01, carried at v112-v113; STOCKSESS26 present not folded at v113; STOCKSESS27 absent at v114 snapshot | STOCKSESS26-CARRIED-V114-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | `STOCKSESS27-AUDIT.md` ABSENT at snapshot (sibling snapshot-or-absent: no audit at project root, `scripts/test-stocksess27.py` ABSENT at snapshot, `logs/phase-stocksess27-*` count 0, `tmp/phase-stocksess27` ABSENT, snapshot-or-absent), so newest stocksess present is STOCKSESS26 to fold; version folded STOCKSESS26; `STOCKSESS26-AUDIT.md` PRESENT at snapshot (12145 B, 148 lines, `scripts/test-stocksess26.py` PRESENT 9574 B, `logs/phase-stocksess26-*` count 5, `tmp/phase-stocksess26` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` there @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there (short `9f1a63b` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there, live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there; stale quoted if any: `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; version folded PITGATE23 at v115 (STOCKSESS26 folded v114 D114-01 carried here, not STOCKSESS25-carried, not folded-current at v115); DEVSESS25-carried cross-check there (`DEVSESS25-AUDIT.md` PRESENT (18638 B, 145 lines) there at snapshot here, `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, `Stale count: 0 DEVSESS1 core tokens` there, closure words only, folded v113 D113-01 carried, NOT folded separate v114 row there); PITGATE22-carried cross-check there (`PITGATE22-AUDIT.md` PRESENT (8601 B, 175 lines) there at snapshot here, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, folded v112 D112-01 carried, NOT folded separate v114 row there); STOCKSESS25-carried cross-check there (`STOCKSESS25-AUDIT.md` PRESENT (11644 B, 138 lines) there at snapshot here, `SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, `STALE: 0` there, closure words only, folded v111 D111-01 carried, NOT folded separate v114 row there); RELEASE127 snapshot-or-absent words there (`RELEASE127-AUDIT.md` PRESENT (29125 B, 154 lines) there at snapshot here, `scripts/test-release127.py` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v114 row there); STOCKSESS26-folded effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's statement and no doc edit by STOCKSESS26 lane there (corroboration is STOCKSESS26 harness `scripts/test-stocksess26.py` PRESENT at snapshot), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess26.py` is not in the obsolete-4 set, `test-stocksess25.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D113-01 | DEVSESS25 present / DEVSESS25 folded closure words only at v113 (flash STOP unchanged all); STOCKSESS26-folded v114 carried, PITGATE23-folded v115 successor; DEVSESS25 PRESENT at v113 snapshot, DEVSESS24 folded v110 D110-01 carried predecessor | DEVSESS25 folded at v113, carried here; DEVSESS24 folded at v110 D110-01, carried at v111-v113 | DEVSESS25-CARRIED-V113-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D113-01 from v113 unchanged in substance (see v113 §1 D113-01 there): `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there (short `009c477` there), `Stale count: 0 DEVSESS1 core tokens` there, `0 stale DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, live dump still 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; version folded PITGATE23 at v115 (DEVSESS25 folded v113 D113-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |
| D112-01 | PITGATE22 present / PITGATE22 folded gate words only at v112 (flash STOP unchanged all); PITGATE23-folded v115 successor, STOCKSESS26-folded v114 carried successor, DEVSESS25-folded v113 successor; PITGATE22 PRESENT at v112 snapshot, PITGATE21 folded v109 D109-01 carried predecessor | PITGATE22 folded at v112, carried here; PITGATE21 folded at v109 D109-01, carried at v110-v113 | PITGATE22-CARRIED-V112-FOLDED-GATE-WORDS-FLASH-STOP-UNCHANGED | carried §1 D112-01 from v112 unchanged in substance (see v113 §1 D112-01 there): `Flash STOP unchanged:` there, live dump 389B junk `size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `67108864` there, `1517568` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; version folded PITGATE23 at v115 (PITGATE22 folded v112 D112-01 carried here); boot-cause NONE; flash STOP unchanged; device effect: none |

Notes: PITGATE24 ABSENT at snapshot — newest pitgate present is therefore PITGATE23, PITGATE23 folded at v115 (D115-01; version folded PITGATE23; PITGATE23-carried if PITGATE24 absent stated, PITGATE24 absent here so PITGATE23 folded-current).
PITGATE23-folded (D115-01 folded here) is the newest pitgate present:
`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — gate words only, not a fresh dump, not flash-GO. Version folded: PITGATE23 (folded v115, not PITGATE22-carried).
STOCKSESS27 ABSENT at snapshot — newest stocksess present is therefore STOCKSESS26, STOCKSESS26 folded at v114 (D114-01; version folded PITGATE23 at v115, STOCKSESS26 carried here).
STOCKSESS26-folded (D114-01 folded here) is the newest stocksess present:
`SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there (short `9f1a63b` there), `STALE: 0` there, `CP-PRESENT: NO` there — closure words only, not a fresh dump, not flash-GO. Version folded: PITGATE23 at v115 (STOCKSESS26 folded v114 D114-01 carried here, not STOCKSESS25-carried).
STOCKSESS25-carried (STOCKSESS25-CARRIED-V111-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED, cross-check here, D111-01 folded v111, carried here) is the predecessor stocksess present:
`SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, `STALE: 0` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS26 at v114 (STOCKSESS25-carried here, STOCKSESS25 folded v111).
DEVSESS25-carried (D113-01 folded v113, carried here) is the newest devsess present:
`SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS26 at v114 (DEVSESS25-carried here, DEVSESS25 folded v113 D113-01).
DEVSESS24-carried (DEVSESS24-CARRIED-V110-FOLDED-CLOSURE-WORDS-FLASH-STOP-UNCHANGED, cross-check here, D110-01 folded v110, carried here) is the predecessor devsess present:
`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, not a fresh dump, not flash-GO. Version folded: STOCKSESS26 at v114 (DEVSESS24-carried here, DEVSESS24 folded v110).
PITGATE22-carried (D112-01 folded v112, carried here) is the newest pitgate present:
`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — gate words only, not a fresh dump, not flash-GO. Version folded: PITGATE23 at v115 (PITGATE22-carried here, PITGATE22 folded v112 D112-01).
Flash STOP unchanged on the D115-01 row (gate words, PITGATE23-folded) and on the D114-01 row (closure words, STOCKSESS26-folded v114 carried) and on the D113-01 carried row (closure words, DEVSESS25-folded v113) and on the D112-01 carried row (gate words, PITGATE22-folded v112) and on the D111-01 carried row (closure words, STOCKSESS25-folded v111) and on the D110-01 carried row (closure words, DEVSESS24-folded v110) and on every earlier carried row (D109-01 PITGATE21 gate words, D108-01 STOCKSESS24 closure words, D107-01 DEVSESS23 closure words, D106-01 PITGATE20 gate words, D105-01 STOCKSESS23 closure words, D104-01 DEVSESS22 closure words, D103-01 PITGATE19 gate words, D102-01 STOCKSESS22 closure words, D101-01 DEVSESS21 closure words, D100-01 PITGATE19 gate words), and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D115-01 PITGATE23-folded; closure words only on D114-01 STOCKSESS26-carried-v114-folded; closure words only on D113-01 DEVSESS25-carried-v113-folded; gate words only on D112-01 PITGATE22-carried-v112-folded; closure words only on D111-01 STOCKSESS25-carried-v111-folded; closure words only on D110-01 DEVSESS24-carried-v110-folded; gate words only on D109-01 PITGATE21-carried; closure words only on D108-01 STOCKSESS24-carried; closure words only on D107-01 DEVSESS23-carried; gate words only on D106-01 PITGATE20-carried; stale quoted if any (PITGATE23-folded): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS26-folded): `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS25-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there; stale quoted if any (PITGATE22-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS25-carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
PITGATE23-folded-v115 (§1 D115-01) / STOCKSESS26-carried-v114 (§1 D114-01 carried) / DEVSESS25-carried-v113 (§1 D113-01 carried) / PITGATE22-carried-v112 (§1 D112-01 carried) / STOCKSESS25-carried-v111 (§1 D111-01 carried) / DEVSESS24-carried-v110 (§1 D110-01 carried) / PITGATE21-carried-v109 (§1 D109-01 carried) / RELEASE127-snapshot (§0) / RELEASE126-snapshot (§0) / RELEASE125-snapshot (§0 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v114 health sweeps (carried
from v114/v113/v112/v111/v110/v109/v108/v107/v106/v105/v104/v103/v102/v101/v100 §1a, no change — PITGATE23-folded-v115 (D115-01) / STOCKSESS26-carried-v114 (D114-01 carried) / DEVSESS25-carried-v113 (D113-01 carried) / PITGATE22-carried-v112 (D112-01 carried) / STOCKSESS25-carried-v111 (D111-01 carried) / DEVSESS24-carried-v110 (D110-01 carried) / PITGATE21-carried-v109 (D109-01 carried) / RELEASE127-snapshot (§0) / RELEASE126-snapshot (§0) / RELEASE125-snapshot (§0 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PITGATE23 disposition (D115-01 folded v115) likewise adds no harness to either set
(`scripts/test-pitgate23.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate23.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE24 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-pitgate24.py` at snapshot; PITGATE23-carried if PITGATE24 absent stated).
RELEASE129 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release129.py` PRESENT 17387 B at snapshot, `test-release129.py` is not in the obsolete-4 set).
STOCKSESS26 disposition (D114-01 folded v114, carried here) likewise adds no harness to either set
(`scripts/test-stocksess26.py` is its own lane corroboration, `SPEC-CURRENT` there @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there, closure words only, `test-stocksess26.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS27 disposition (§0 snapshot-or-absent ABSENT) likewise adds no harness to either set
(ABSENT at snapshot this lane, snapshot-or-absent; no `scripts/test-stocksess27.py` at snapshot).
DEVSESS25 disposition (D113-01 folded v113, carried here) likewise adds no harness to either set
(`scripts/test-devsess25.py` is its own lane corroboration, `SPEC-CURRENT` there @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, closure words only, `test-devsess25.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE22 disposition (D112-01 folded v112, carried here) likewise adds no harness to either set
(`scripts/test-pitgate22.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate22.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS25 disposition (D111-01 folded v111, carried here) likewise adds no harness to either set
(`scripts/test-stocksess25.py` is its own lane corroboration, `SPEC-CURRENT` there @`9b82943028066302ccad63b343d586807c9932da` there, closure words only, `test-stocksess25.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE127 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release127.py` ABSENT at snapshot, `test-release127.py` is not in the obsolete-4 set).
RELEASE126 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release126.py` PRESENT 15458 B at snapshot, `test-release126.py` is not in the obsolete-4 set).
RELEASE125 disposition (§0 carried snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release125.py` PRESENT 14730 B at snapshot, `test-release125.py` is not in the obsolete-4 set).
Obsolete set updated exact list (v115):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no PITGATE23 file in set, no PITGATE24 file in set, no RELEASE129 file in set, no STOCKSESS26 file in set, no STOCKSESS27 file in set, no DEVSESS25 file in set, no PITGATE22 file in set, no STOCKSESS25 file in set, no DEVSESS24 file in set, no RELEASE127 file in set, no RELEASE126 file in set, no RELEASE125 file in set, no RELEASE124 file in set) — unchanged by PITGATE23-folded-v115 / PITGATE24-ABSENT / RELEASE129-snapshot-or-absent / STOCKSESS26-carried-v114 / STOCKSESS27-ABSENT / DEVSESS25-carried-v113 / PITGATE22-carried-v112 / STOCKSESS25-carried-v111 / DEVSESS24-carried-v110 / PITGATE21-carried-v109 / RELEASE127-snapshot-or-absent / RELEASE126-snapshot-or-absent / RELEASE125-carried.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v114 (`READINESS-CHAIN: PASS-L5`, v114 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PITGATE23-folded (D115-01, gate words only) folds no chain link; STOCKSESS26-carried (D114-01 carried from v114, closure words only) folds no chain link; DEVSESS25-carried (D113-01 carried, closure words only) folds no chain link; PITGATE22-carried (D112-01 carried, gate words only) folds no chain link; STOCKSESS25-carried (D111-01 carried, closure words only) folds no chain link; DEVSESS24-carried (D110-01 carried, closure words only) folds no chain link; PITGATE21-carried (D109-01 carried, gate words only) folds no chain link; RELEASE127 (§0 snapshot-or-absent) folds no chain link here; RELEASE126 (§0 snapshot-or-absent) folds no chain link here; RELEASE125 (§0 carried snapshot only) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v114), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D115-01 is gate words PITGATE23-folded; D114-01 carried is closure words STOCKSESS26-folded v114; D113-01 carried is closure words DEVSESS25-folded v113; D112-01 carried is gate words PITGATE22-folded v112; D111-01 carried is closure words STOCKSESS25-folded v111; D110-01 carried is closure words DEVSESS24-folded v110; D109-01 carried is gate words PITGATE21-folded v109).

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

PITGATE23-folded effect (D115-01 folded here, gate words only): `PITGATE23-AUDIT.md` PRESENT 8625 B 175 lines there, `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE23-folded): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: PITGATE23 (folded v115 D115-01 here, not PITGATE22-carried; PITGATE24 ABSENT at snapshot, PITGATE23-carried if PITGATE24 absent stated).

STOCKSESS26-carried effect (D114-01 folded v114, carried here, closure words only): `STOCKSESS26-AUDIT.md` PRESENT 12145 B 148 lines there, `SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` (short `9f1a63b`) there, live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS26-folded): `STALE: 0` there verbatim, `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: PITGATE23 at v115 (STOCKSESS26 folded v114 D114-01 carried here, not STOCKSESS25-carried; STOCKSESS27 ABSENT at snapshot).

DEVSESS25-carried effect (D113-01 folded v113, carried here, closure words only): `DEVSESS25-AUDIT.md` PRESENT 18638 B 145 lines there, `SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` (short `009c477`) there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there (PITGATE22 rc=2 verbatim there), parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Execution stays gated` there in substance (spec-ready ≠ executed there), `BOOT_bytes` unknown → STOP all there in substance, `Stale count: 0 DEVSESS1 core tokens` there, `67108864` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS25-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `0 stale DEVSESS1 core tokens` there verbatim, `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 token there.
Version folded: PITGATE23 at v115 (DEVSESS25-carried here, folded v113 D113-01, PITGATE23 folded v115 D115-01).

PITGATE22-carried effect (D112-01 folded v112, carried here, gate words only): `PITGATE22-AUDIT.md` PRESENT (8601 B, 175 lines) there, `Flash STOP unchanged:` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE22-carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: PITGATE23 at v115 (PITGATE22-carried here, folded v112 D112-01, PITGATE23 folded-current at v115).

STOCKSESS25-carried effect (D111-01 folded v111, carried here, closure words only): `STOCKSESS25-AUDIT.md` PRESENT 11644 B 138 lines there, `SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` (short `9b82943`) there, live `STOCK-READY.md` sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS25-carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: PITGATE23 at v115 (STOCKSESS25-carried here, folded v111 D111-01, PITGATE23 folded v115 D115-01).

DEVSESS24-carried effect (D110-01 folded v110, carried here, closure words only): `DEVSESS24-AUDIT.md` PRESENT (18622 B, 144 lines) there, `SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS24-carried): `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there.
Version folded: PITGATE23 at v115 (DEVSESS24-carried here, folded v110 D110-01, PITGATE23 folded v115 D115-01).

RELEASE129 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (30601 B, 164 lines, `scripts/test-release129.py` PRESENT 17387 B at snapshot, `logs/phase-release129-*` count 2 at snapshot, `tmp/phase-release129` PRESENT at snapshot = sibling lane in progress, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE127 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (29125 B, 154 lines, `scripts/test-release127.py` ABSENT at snapshot, `logs/phase-release127-*` count 1 at snapshot, `tmp/phase-release127` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE126 effect on this gate (§0 snapshot-or-absent, not folded):
snapshot words only — PRESENT audit at snapshot here (28794 B, 156 lines, `scripts/test-release126.py` PRESENT 15458 B at snapshot, `logs/phase-release126-*` count 5 at snapshot, `tmp/phase-release126` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE125 effect on this gate (§0 carried snapshot, not folded):
snapshot words only — PRESENT audit at snapshot here (28731 B, 149 lines, `scripts/test-release125.py` PRESENT 14730 B at snapshot, `logs/phase-release125-*` count 5 at snapshot, `tmp/phase-release125` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE124 effect on this gate (§0 snapshot-or-absent carried, not folded):
snapshot words only — PRESENT audit at snapshot here (28617 B, 158 lines, `scripts/test-release124.py` PRESENT 15983 B at snapshot, `logs/phase-release124-*` count 5 at snapshot, `tmp/phase-release124` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v114 §3 carried + D115-01 PITGATE23-folded + D114-01 STOCKSESS26-carried + D113-01 DEVSESS25-carried + D112-01 PITGATE22-carried + D111-01 STOCKSESS25-carried + D110-01 DEVSESS24-carried):
PITGATE23 D115-01 folded (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, version folded PITGATE23) /
STOCKSESS26 D114-01 carried folded-v114 (`SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there, `STALE: 0` there, `CP-PRESENT: NO` there, version folded PITGATE23 at v115) /
DEVSESS25 D113-01 carried folded-v113 (`SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
PITGATE22 D112-01 carried folded-v112 (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
STOCKSESS25 D111-01 carried folded-v111 (`SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, `STALE: 0` there, `CP-PRESENT: NO` there) /
DEVSESS24 D110-01 carried folded-v110 (`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) —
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

## 4. Live residuals v115 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V115: 4 (was LIVE-RESIDUALS-V114: 4 at v114) — order CONFIRMED same as v114 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v115
delta row is a gate-words fact (D115-01 PITGATE23-folded; D114-01 STOCKSESS26-carried; D113-01 DEVSESS25-carried; D112-01 PITGATE22-carried; D111-01 STOCKSESS25-carried), with
boot-cause NONE and device effect none; D110-01/D109-01/D108-01/D107-01/D106-01/D105-01/D104-01/D103-01/D102-01/D101-01/D100-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v115 row supplies photo text; PITGATE23-folded words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS26-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), DEVSESS25-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), PITGATE22-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS25-carried words are closure words only (`SPEC-CURRENT` there, `STALE: 0` there), DEVSESS24-carried words are closure words only (`SPEC-CURRENT` there, `Stale count: 0 DEVSESS1 core tokens` there), PITGATE21-carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), RELEASE129 snapshot words are snapshot words only, RELEASE127 snapshot words are snapshot words only, RELEASE126 snapshot words are snapshot words only, RELEASE125 snapshot words are snapshot words only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v115 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE23 gate words (D115-01 folded) plus STOCKSESS26-carried closure words (D114-01 carried) plus DEVSESS25-carried closure words (D113-01 carried) plus PITGATE22-carried gate words (D112-01 carried) plus STOCKSESS25-carried closure words (D111-01 carried) plus DEVSESS24-carried closure words (D110-01 carried) plus PITGATE21-carried gate words (D109-01 carried) plus RELEASE129 snapshot words (§0) plus RELEASE127 snapshot words (§0) plus RELEASE126 snapshot words (§0) plus RELEASE125 snapshot words (§0) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v115 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V115: 4.

## 5. Decision tree v115 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v114 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH114-AUDIT.md` §5 (noted verbatim-or-noted: identical to v114 §5 leaf text). PITGATE23-folded D115-01 words add no leaf and reword no leaf; STOCKSESS26-carried D114-01 words add no leaf and reword no leaf; DEVSESS25-carried D113-01 words likewise; PITGATE22-carried D112-01 words likewise; STOCKSESS25-carried D111-01 words likewise; DEVSESS24-carried D110-01 words likewise; PITGATE21-carried D109-01 words likewise; RELEASE129 §0 snapshot-or-absent words likewise; RELEASE127 §0 snapshot-or-absent words likewise; RELEASE126 §0 snapshot-or-absent words likewise; RELEASE125 §0 carried snapshot words likewise; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). D115-01 PITGATE23-folded words add no new asset and reword no leaf; D114-01 STOCKSESS26-carried words add no new asset and reword no leaf; D113-01 DEVSESS25-carried words likewise; D112-01 PITGATE22-carried words likewise; D111-01 STOCKSESS25-carried words likewise; D110-01 DEVSESS24-carried words likewise; D109-01 PITGATE21-carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (carried v114 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v114 §6 unchanged
(PITGATE23 D115-01 folded gate words (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) govern the PIT gate, version folded PITGATE23-v115;
STOCKSESS26 D114-01 carried closure words (`SPEC-CURRENT` @`9f1a63bbc616fb0cc4f5dc882052480826226c56` there, `STALE: 0` there, `CP-PRESENT: NO` there, `STOP until supplied` there) govern the stocksess gate predecessor, version folded PITGATE23-at-v115; DEVSESS25 D113-01 carried closure words (`SPEC-CURRENT` @`009c477a449a1fbaadc9e71482cc885f16ab98ff` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) govern the devsess gate predecessor, version folded PITGATE23 at v115; PITGATE22 D112-01 carried gate words (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there) govern the PIT gate predecessor, version folded PITGATE23 at v115;
STOCKSESS25 D111-01 carried closure words (`SPEC-CURRENT` @`9b82943028066302ccad63b343d586807c9932da` there, `STALE: 0` there, `CP-PRESENT: NO` there, `STOP until supplied` there) govern the stocksess gate predecessor, version folded PITGATE23 at v115; DEVSESS24 D110-01 carried closure words (`SPEC-CURRENT` @`a978ebad7b1bcfffa6ca84c35cf84f5949951e99` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) govern the devsess gate predecessor, version folded PITGATE23 at v115;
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

D115 effects on this whole sequence: PITGATE23 (D115-01 folded) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded PITGATE23);
STOCKSESS26 (D114-01 carried, folded v114) closure words only (`SPEC-CURRENT` @9f1a63bbc616fb0cc4f5dc882052480826226c56, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded PITGATE23-at-v115);
STOCKSESS27 (§0 snapshot-or-absent ABSENT) no words, no effect, version folded PITGATE23-at-v115;
DEVSESS25 (D113-01 carried, folded v113) closure words only (`SPEC-CURRENT` @009c477a449a1fbaadc9e71482cc885f16ab98ff, `Stale count: 0 DEVSESS1 core tokens`, `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded PITGATE23-at-v115);
PITGATE22 (D112-01 carried, folded v112) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded PITGATE23-at-v115);
STOCKSESS25 (D111-01 carried, folded v111) closure words only (`SPEC-CURRENT` @9b82943028066302ccad63b343d586807c9932da, `STALE: 0`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, version folded PITGATE23-at-v115);
DEVSESS24 (D110-01 carried, folded v110) closure words only (`SPEC-CURRENT` @a978ebad7b1bcfffa6ca84c35cf84f5949951e99, `Stale count: 0 DEVSESS1 core tokens`, `BOOT-SIZE-NOT-FOUND`, version folded PITGATE23-at-v115);
PITGATE21 (D109-01 carried, folded v109) gate words only (`Flash STOP unchanged:`, parser rc2 `BOOT-SIZE-NOT-FOUND`, version folded PITGATE23-at-v115);
RELEASE129 (§0 snapshot-or-absent, PRESENT audit at snapshot) words only there;
RELEASE127 (§0 snapshot-or-absent, PRESENT audit at snapshot) words only there;
RELEASE126 (§0 snapshot-or-absent, PRESENT audit at snapshot) words only there;
RELEASE125 (§0 carried snapshot only, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth115.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + D115-01 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D115-01 PITGATE23-folded `Flash STOP unchanged:` + `size=389` + `mtime_ns=1797012606081462440` + parser `rc=2` `BOOT-SIZE-NOT-FOUND` + parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` + `16384 × 4096 = 67108864` + `APPLICABLE-4096` + `measured-dump-governs` + `67108864` + `1517568` + version folded PITGATE23 + PITGATE24-ABSENT snapshot-or-absent + PITGATE23-carried if PITGATE24 absent stated + STOCKSESS26-carried snapshot-or-absent + RELEASE129 snapshot-or-absent;
  D114-01/D113-01/D112-01/D111-01/D110-01/D109-01 carried rows referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; PITGATE23-folded / PITGATE24-ABSENT / RELEASE129-snapshot-or-absent / STOCKSESS26-carried / DEVSESS25-carried / PITGATE22-carried / STOCKSESS25-carried / DEVSESS24-carried / RELEASE127-snapshot-or-absent / RELEASE126-snapshot-or-absent
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v114), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH114-AUDIT.md` §5), live bounded checks
  (PITGATE23-folded tokens live, PITGATE24 snapshot-or-absent ABSENT printed, STOCKSESS26-carried tokens live, DEVSESS25-carried tokens live, PITGATE22-carried tokens live, RELEASE129 snapshot-or-absent printed, RELEASE127 snapshot-or-absent printed, RELEASE126 snapshot-or-absent printed, STOCKSESS25-carried tokens live, DEVSESS24-carried tokens live, dump 389B, parser sha + PHOTO form carried). No builds, no img
   hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth115/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
   seeded verify must FAIL rc1; production audit untouched (sha256
   before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth115/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth115-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth115.py`,
`logs/phase-hangsynth115-*.log`. No git ops, no builds, no QEMU.
