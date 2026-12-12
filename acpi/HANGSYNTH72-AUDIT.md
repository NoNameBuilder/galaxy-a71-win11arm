# HANGSYNTH72-AUDIT — hang ruled-out registry v72 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth72/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth72-*.log`.
Base: `acpi/HANGSYNTH71-AUDIT.md` PRESENT (61454 B, 604 lines at snapshot,
`scripts/test-hangsynth71.py` PRESENT 23177 B, `logs/phase-hangsynth71-*`
count 6, `tmp/phase-hangsynth71` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D71-01 PHONEREADY12
`RUNBOOK-CURRENT` @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale
items live there, execution/gate words there, 389B junk there, parser
`rc=2` `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged there),
29 rows DEAD 27 LIVE 2 (registry carried), DEVICE-GATE BOOT `67108864` B sourced
size-GO thresholds all size-GO flash STOP pending same-session device
print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged at v71 (carried).
This file is a delta vs v71, not a full registry reprint: no v71 verdict
flips on boot-cause; counts carried unchanged.
v72 delta facts: PHOTOREC10 PRESENT at snapshot this lane
(12158 B, 129 lines, `scripts/test-photorec10.py` PRESENT 6951 B,
`logs/phase-photorec10-*` count 5, `tmp/phase-photorec10` ABSENT = lane cleaned,
snapshot-or-absent; sibling at project root, not `acpi/`) — folded §1 D72-01 (closure words only, no edit):
`PHOTO-CURRENT` there (`PHOTO-CURRENT`: 0 stale tokens there, not `PHOTO-STALE` there),
`PHOTO-INTAKE.md` 48 lines there (sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, unchanged since PHOTOREC9/PHOTOREC8/PHOTOREC7/PHOTOREC6/PHOTOREC5/PHOTOREC4 there),
2 MISSING context gaps there remain gaps-not-stale there (no dedicated fd12 §5 field there, no standalone `(A1)` §5 label there),
`67108864` correctly absent there (0× in `PHOTO-INTAKE.md` live there, web-only there, gate stays measured pit-parse there),
HEAD probe `093a3aec29c966d0f660da13fcca2df228e27078` (short `093a3ae`) there, DEVSESS13 cross-check `PHOTO-CURRENT` sha unchanged there @`d658c63bb6397e1021b272e12fea61d62c19354b` (short `d658c63`) there;
gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: no STALE item live there (`No STALE item live against PHOTO-INTAKE.md` there in substance, `0 stale tokens` there),
MISSING gaps quoted verbatim as absent there (`fd12` count 0 there, standalone `(A1)` count 0 there),
nothing live-stale to quote verbatim there;
flash STOP unchanged;
DEVSESS13 PRESENT at snapshot this lane
(19317 B, 151 lines, `scripts/test-devsess13.py` PRESENT 5048 B,
`logs/phase-devsess13-*` count 6, `tmp/phase-devsess13` ABSENT = lane cleaned,
snapshot-or-absent; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a v72 delta row:
`SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` (short `d658c63`) there,
0 stale DEVSESS1 core tokens there (`Stale count: 0 DEVSESS1 core tokens` there),
`Execution stays gated (spec-ready ≠ executed)` there, 389B junk there (`size=389` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there (6666 B there, vs `PITPARSE5-AUDIT.md` there),
`PHOTO-CURRENT` cross-check there (PHOTO-INTAKE 48 lines there, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there);
flash STOP unchanged;
RELEASE73 sibling snapshot-or-absent this lane: PRESENT at probe
(28607 B, 177 lines at probe in `logs/phase-hangsynth72-probe.log`,
`scripts/test-release73.py` PRESENT 15906 B at probe,
`logs/phase-release73-*` count 0 at probe,
`tmp/phase-release73` ABSENT at probe,
snapshot-or-absent stated;
chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there) —
snapshot §0 only, NOT folded as a v72 delta row, flash STOP unchanged;
RELEASE72-carried PRESENT snapshot-or-absent §0 (`RELEASE72-AUDIT.md` 22016 B, 110 lines at v71 later probe, `scripts/test-release72.py` ABSENT at v71 probe, `logs/phase-release72-*` count 0 at v71 probe, `tmp/phase-release72` ABSENT at v71 probe, RELEASE72-snapshot, no RELEASE72 file in set) — carried §0 only, not folded, flash STOP unchanged;
PHONEREADY12-carried PRESENT snapshot-or-absent §0 (9463 B, 114 lines,
`scripts/test-phoneready12.py` PRESENT 10017 B,
`logs/phase-phoneready12-*` count 6, `tmp/phase-phoneready12` ABSENT = lane cleaned) — carried §1 D71-01 (closure words only, no edit):
`RUNBOOK-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale items live there, `PHONE-READY.md` 52 lines there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
OUTCOMERC7-carried PRESENT snapshot-or-absent §0 (6376 B, 91 lines,
`scripts/test-outcomerc7.py` PRESENT 5323 B,
`logs/phase-outcomerc7-*` count 5, `tmp/phase-outcomerc7` ABSENT = lane cleaned) — carried §1 D70-01 (closure words only, no edit):
`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there, `67108864` absent-and-correctly-absent there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
DEVSESS12-carried PRESENT snapshot-or-absent §0 (19183 B, 148 lines,
`scripts/test-devsess12.py` PRESENT 4930 B,
`logs/phase-devsess12-*` count 6, `tmp/phase-devsess12` ABSENT = lane cleaned) — carried §1 D69-01 (closure words only, no edit):
`SPEC-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale DEVSESS1 core tokens there (`Stale count: 0 DEVSESS1 core tokens` there),
`Execution stays gated (spec-ready ≠ executed)` there, 389B junk there (`size=389` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, flash STOP unchanged;
PITGATE10-carried PRESENT snapshot-or-absent §0 (8626 B, 179 lines,
`scripts/test-pitgate10.py` PRESENT 7727 B,
`logs/phase-pitgate10-*` count 6, `tmp/phase-pitgate10` ABSENT = lane cleaned) — carried §1 D68-01 (gate words only, no edit):
`Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there;
boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V72: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth72-probe.log`):
`acpi/HANGSYNTH71-AUDIT.md` is PRESENT at snapshot (61454 B, 604 lines,
`scripts/test-hangsynth71.py` PRESENT 23177 B, `logs/phase-hangsynth71-*`
count 6, `tmp/phase-hangsynth71` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D71-01 PHONEREADY12-FOLDED,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PHOTOREC10-AUDIT.md` is PRESENT at snapshot (12158 B, 129 lines,
`scripts/test-photorec10.py` PRESENT 6951 B, `logs/phase-photorec10-*`
count 5, `tmp/phase-photorec10` ABSENT = lane cleaned, snapshot-or-absent;
folded here D72-01; sibling at project root, not `acpi/`) — `PHOTO-CURRENT` there, 0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, 2 MISSING gaps-not-stale there (no fd12 §5 field there, no standalone `(A1)` label there), `67108864` correctly absent there; stale quoted if any: no STALE item live there (`No STALE item live against PHOTO-INTAKE.md` there), nothing live-stale to quote verbatim there; flash STOP unchanged.
`DEVSESS13-AUDIT.md` is PRESENT at snapshot (19317 B, 151 lines,
`scripts/test-devsess13.py` PRESENT 5048 B, `logs/phase-devsess13-*`
count 6, `tmp/phase-devsess13` ABSENT = lane cleaned, snapshot-or-absent;
snapshot only here, NOT folded as a v72 delta row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` (short `d658c63`) there, 0 stale DEVSESS1 core tokens there, `PHOTO-CURRENT` cross-check there; flash STOP unchanged.
`RELEASE73-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe (28607 B, 177 lines at probe, `scripts/test-release73.py` PRESENT 15906 B at probe, `logs/phase-release73-*` count 0 at probe, `tmp/phase-release73` ABSENT at probe, snapshot-or-absent stated; snapshot only here, NOT folded as a v72 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`PHONEREADY12-AUDIT.md` is PRESENT at snapshot (9463 B, 114 lines,
`scripts/test-phoneready12.py` PRESENT 10017 B, `logs/phase-phoneready12-*`
count 6, `tmp/phase-phoneready12` ABSENT = lane cleaned, snapshot-or-absent;
carried here D71-01; sibling at project root, not `acpi/`) — `RUNBOOK-CURRENT` there @`093a3ae` there, STALE list empty there, `PHONE-READY.md` 52 lines there, closure words only, flash STOP unchanged.
`OUTCOMERC7-AUDIT.md` is PRESENT at snapshot (6376 B, 91 lines,
`scripts/test-outcomerc7.py` PRESENT 5323 B, `logs/phase-outcomerc7-*`
count 5, `tmp/phase-outcomerc7` ABSENT = lane cleaned, snapshot-or-absent;
carried here D70-01; sibling at project root, not `acpi/`) — `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there, closure words only, flash STOP unchanged.
`DEVSESS12-AUDIT.md` is PRESENT at snapshot (19183 B, 148 lines,
`scripts/test-devsess12.py` PRESENT 4930 B, `logs/phase-devsess12-*`
count 6, `tmp/phase-devsess12` ABSENT = lane cleaned, snapshot-or-absent;
carried here D69-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`093a3ae` there, 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged.
`PITGATE10-AUDIT.md` is PRESENT at snapshot (8626 B, 179 lines,
`scripts/test-pitgate10.py` PRESENT 7727 B, `logs/phase-pitgate10-*`
count 6, `tmp/phase-pitgate10` ABSENT = lane cleaned, snapshot-or-absent;
carried here D68-01; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, 389B `size=389` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged.
All other v71 §0 siblings (STOCKREADY10-carried (`STOCKREADY10-AUDIT.md` 8720 B, 118 lines, `RUNBOOK-CURRENT` @`e2f0f37` there)/STOCKSESS11-carried (`STOCKSESS11-AUDIT.md` 11201 B, 131 lines, `SPEC-CURRENT` @`833de04` there)/PHONEREADY11-carried (`PHONEREADY11-AUDIT.md` 8472 B, 106 lines, `RUNBOOK-CURRENT` @`e2f0f37` there)/OUTCOMERC6-carried/DEVSESS11-carried/PITGATE9-carried/HANGRC1/RELEASE72-carried/RELEASE69-carried/RELEASE68-carried/RELEASE66-carried/RELEASE65-carried/OUTCOMERC5/RELEASE61 and earlier carried rows) are carried here §0 unchanged from
v71 — snapshot tokens as in v71 `acpi/HANGSYNTH71-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE. Carried §0 details verbatim there:
`STOCKREADY10-AUDIT.md` 8720 B 118 lines, `scripts/test-stockready10.py` PRESENT 9494 B,
`logs/phase-stockready10-*` count 5, `tmp/phase-stockready10` ABSENT, `RUNBOOK-CURRENT` @`e2f0f378e48cb02227fdeff5a667e41b9a825358` (short `e2f0f37`), `STALE: 0`, STALE list none, `STOCK-READY.md` 42 lines, `SUPPLY-SOURCE-FOUND`, `slot readiness 2/4`, `CP-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, `≤ BOOT` gates (`Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash.`, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash.`);
`STOCKSESS11-AUDIT.md` 11201 B 131 lines, `scripts/test-stocksess11.py` PRESENT 8989 B,
`logs/phase-stocksess11-*` count 5, `tmp/phase-stocksess11` ABSENT, `SPEC-CURRENT` @`833de04f4028ba68b1c5e0a9177dd7489f63cb5b` (short `833de04`), `STALE: 0`, STALE list none, `STOP until supplied` accurate, `GUIDE42 L40 current` noted there as provenance, not a STALE operational token there;
`RELEASE66-AUDIT.md` 30199 B 277 lines, `scripts/test-release66.py` PRESENT at snapshot, `RELEASE66-snapshot`, `no RELEASE66 file in set`, chain `READINESS-CHAIN: PRESENT-L1-L5` there.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH71
itself (base, `acpi/`); PHOTOREC10-AUDIT.md is at project root (`PHOTOREC10-AUDIT.md`), not `acpi/PHOTOREC10-AUDIT.md`; DEVSESS13-AUDIT.md likewise at project root. Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH71-AUDIT.md` (base, `acpi/`) | PRESENT (61454 B, 604 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D71-01 PHONEREADY12-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no PHOTOREC10 fold row at v71 freeze in v71 (PHOTOREC10 snapshot-only at v71) |
| `PHOTOREC10-AUDIT.md` (sibling, root, not `acpi/`) | PRESENT (12158 B, 129 lines) at snapshot (`scripts/test-photorec10.py` PRESENT 6951 B, `logs/phase-photorec10-*` count 5, `tmp/phase-photorec10` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D72-01 — `PHOTO-CURRENT` there, 0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, gaps-not-stale there, closure words only, flash STOP unchanged |
| `DEVSESS13-AUDIT.md` (sibling, root) | PRESENT (19317 B, 151 lines) at snapshot (`scripts/test-devsess13.py` PRESENT 5048 B, `logs/phase-devsess13-*` count 6, `tmp/phase-devsess13` ABSENT = lane cleaned, snapshot-or-absent; snapshot only, NOT folded §1; `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there), flash STOP unchanged |
| `RELEASE73-AUDIT.md` (sibling, root) | PRESENT (28607 B, 177 lines) at probe (`scripts/test-release73.py` PRESENT 15906 B at probe, `logs/phase-release73-*` count 0 at probe, `tmp/phase-release73` ABSENT at probe, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `PHONEREADY12-AUDIT.md` (sibling, root) | PRESENT (9463 B, 114 lines) at snapshot (`scripts/test-phoneready12.py` PRESENT 10017 B, `logs/phase-phoneready12-*` count 6, `tmp/phase-phoneready12` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D71-01 — `RUNBOOK-CURRENT` there, STALE list empty there, `PHONE-READY.md` 52 lines there, closure words only, flash STOP unchanged |
| `OUTCOMERC7-AUDIT.md` (sibling, root) | PRESENT (6376 B, 91 lines) at snapshot (`scripts/test-outcomerc7.py` PRESENT 5323 B, `logs/phase-outcomerc7-*` count 5, `tmp/phase-outcomerc7` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D70-01 — `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there, closure words only, flash STOP unchanged |
| `DEVSESS12-AUDIT.md` (sibling, root) | PRESENT (19183 B, 148 lines) at snapshot (`scripts/test-devsess12.py` PRESENT 4930 B, `logs/phase-devsess12-*` count 6, `tmp/phase-devsess12` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D69-01 — `SPEC-CURRENT` there @`093a3ae` there, 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `PITGATE10-AUDIT.md` (sibling, root) | PRESENT (8626 B, 179 lines) at snapshot (`scripts/test-pitgate10.py` PRESENT 7727 B, `logs/phase-pitgate10-*` count 6, `tmp/phase-pitgate10` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D68-01 — `Flash STOP unchanged:` there, 389B `size=389` there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |

## 1. Delta table vs v71

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v71; the v72 delta rows add no v71 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; PHOTOREC10 effect is closure words
only (D72-01, flash STOP unchanged all candidates); PHONEREADY12 carried effect is closure words
only (D71-01 carried, flash STOP unchanged all candidates); OUTCOMERC7 carried effect is closure words
only (D70-01 carried, flash STOP unchanged all candidates); DEVSESS12 carried effect is closure words
only (D69-01 carried, flash STOP unchanged all candidates); PITGATE10 carried effect is gate words
only (D68-01 carried, flash STOP unchanged all candidates);
D66-01/D65-01 carried rows are closure/gate words only there; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D72-01 | PHOTOREC10 PHOTO-INTAKE.md re-validation at probe HEAD (closure words only, flash STOP unchanged all) | PHOTOREC10 snapshot-only at v71, no PHOTOREC10 delta row at v71 | PHOTOREC10-FOLDED-PHOTO-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | `PHOTOREC10-AUDIT.md` PRESENT (12158 B, 129 lines at snapshot, `scripts/test-photorec10.py` PRESENT 6951 B, `logs/phase-photorec10-*` count 5 at snapshot, `tmp/phase-photorec10` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `PHOTO-CURRENT` there (`PHOTO-CURRENT`: 0 stale tokens there, not `PHOTO-STALE` there), `PHOTO-INTAKE.md` 48 lines there (sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, unchanged since PHOTOREC9/PHOTOREC8/PHOTOREC7/PHOTOREC6/PHOTOREC5/PHOTOREC4 there, `PRESENT (landed, 48 lines)` there), HEAD probe `093a3aec29c966d0f660da13fcca2df228e27078` (short `093a3ae`) there, DEVSESS13 `SPEC-CURRENT` @`d658c63bb6397e1021b272e12fea61d62c19354b` (short `d658c63`) there cross-check (PHOTO sha unchanged there, `PHOTO-CURRENT` there), §5 labels `(A2)`/`(A1a)`/`(A1b)`/`(B1)`/`(B2)` there, r08rev/r11rev/r09rev rows there (`10cd638f…99dd0d` there), `MemoryBaseAddress=` / `Exception at` SEC era / DXE era / 47-line discriminators there; gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there (`BOOT-SIZE-NOT-FOUND` there, `67108864` correctly absent there 0× in `PHOTO-INTAKE.md` live there, web-only there, `measured-dump-governs` there); stale quoted if any: no STALE item live there (`No STALE item live against PHOTO-INTAKE.md` there, `0 stale tokens` there), 2 MISSING gaps-not-stale there quoted verbatim as absent — no dedicated fd12 §5 field there (`fd12` count 0 there, `boot12-fd12` count 0 there), no standalone `(A1)` §5 label there (standalone `(A1)` count 0 there, `(A1a)`/`(A1b)` fields presuppose upstream A1 there), nothing live-stale to quote verbatim there, no verdict flip there; PHOTOREC10 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by PHOTOREC10 lane there (`scripts/test-photorec10.py` added by PHOTOREC10 lane, corroborates D72-01), no obsolete-4/fixed-3 addition (§1a) — `test-photorec10.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D71-01 | PHONEREADY12 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY12 snapshot-only at v70, no PHONEREADY12 delta row at v70 | PHONEREADY12-FOLDED-RUNBOOK-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D71-01 from v71 unchanged (see v71 §1 D71-01 verbatim there): `RUNBOOK-CURRENT` there @`093a3ae` there (`RUNBOOK-CURRENT — no STALE token found` there), STALE list empty there, `PHONE-READY.md` 52 lines there, `SUPPLY-SOURCE-FOUND` there, `AP-PRESENT: YES` there, `5853721210` there, `It is present locally now (5853721210 B)` there, non-meta AP name count 0 there, PHONEREADY11 `RUNBOOK-CURRENT` @`e2f0f37` there still holds there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D70-01 | OUTCOMERC7 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC7 snapshot-only at v69, no OUTCOMERC7 delta row at v69 | OUTCOMERC7-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D70-01 from v71 unchanged (see v71 §1 D70-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there, `67108864` absent-and-correctly-absent there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D69-01 | DEVSESS12 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS12 snapshot-only at v68, no DEVSESS12 delta row at v68 | DEVSESS12-FOLDED-SPEC-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D69-01 from v71 unchanged (see v71 §1 D69-01 verbatim there): `SPEC-CURRENT` there @`093a3ae` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there, 389B junk there (`size=389` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, `67108864` web-only there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D68-01 | PITGATE10 PIT dump gate refresh (gate words only, flash STOP unchanged all) | PITGATE10 not folded at v67, no PITGATE10 delta row at v67 (PITGATE9 carried there) | PITGATE10-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D68-01 from v71 unchanged (see v71 §1 D68-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there (`size=389` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D67-01 | STOCKREADY10 STOCK-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKREADY10 not folded at v66, no STOCKREADY10 delta row at v66 | STOCKREADY10-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | carried §1 D67-01 from v71 unchanged (see v71 §1 D67-01 verbatim there): `RUNBOOK-CURRENT` there @`e2f0f37` there, `STALE: 0` there, STALE list none there, `STOCK-READY.md` 42 lines there, `slot readiness 2/4` there, `CP-PRESENT: NO` there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D67-02 | STOCKSESS11 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS11 not folded at v66, no STOCKSESS11 delta row at v66 | STOCKSESS11-FOLDED-SPEC-CURRENT-833DE04-STALE0-FLASH-STOP-UNCHANGED | carried §1 D67-02 from v71 unchanged (see v71 §1 D67-02 verbatim there): `SPEC-CURRENT` there @`833de04` there, `STALE: 0` there, STALE list none there, `STOCK-READY.md` 42 lines there, `STOP until supplied` remains accurate there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D66-01 | PHONEREADY11 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY11 not folded at v65, no PHONEREADY11 delta row at v65 | PHONEREADY11-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | carried §1 D66-01 from v71 unchanged (see v71 §1 D66-01 verbatim there): `RUNBOOK-CURRENT` there @`e2f0f37` there, STALE list empty there, `PHONE-READY.md` 52 lines there, gate STOP rc2 `BOOT-SIZE-NOT-FOUND` there, `67108864` web-only there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |
| D65-01 | OUTCOMERC6 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC6 carried §0/§6 at v64 (OUTCOMERC5 folded predecessor carried there), no OUTCOMERC6 delta row at v64 | OUTCOMERC6-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D65-01 from v71 unchanged (see v71 §1 D65-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there, `67108864` absent-and-correctly-absent there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; superseded as v72 delta wording by D72-01 closure row above, substance unchanged |

Notes: PHOTOREC10 (D72-01) is the closure successor to PHOTOREC9
carried at earlier versions: `PHOTO-CURRENT` @`093a3ae` probe,
48 lines, 0 stale tokens, 2 MISSING gaps-not-stale — closure words only, not a fresh dump, not flash-GO.
PHONEREADY12 (D71-01 carried) is the closure successor to PHONEREADY11
carried at v66 (D66-01 carried): `RUNBOOK-CURRENT` @`093a3ae`,
52 lines (got 52), `SUPPLY-SOURCE-FOUND`, `AP-PRESENT: YES`,
0 stale tokens — closure words only, not a fresh dump, not flash-GO.
OUTCOMERC7 (D70-01 carried) is the closure successor to OUTCOMERC6
carried at v65/v71 (D65-01 carried): `OUTCOME-CURRENT`, `DECISION-ROWS: 27`,
0 stale items live, `67108864` absent-and-correctly-absent, gate stays
measured pit-parse `BOOT-SIZE-NOT-FOUND` — closure words only, not a fresh
dump, not flash-GO.
DEVSESS12 (D69-01 carried) is the closure successor to DEVSESS11
carried at v68: `SPEC-CURRENT` @`093a3ae`, 0 stale DEVSESS1 core tokens,
execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE10 (D68-01 carried) is the gate-words successor to PITGATE9
carried at v67: `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
Flash STOP unchanged on the D72-01 row (measured pit-parse
gate governs, not doc/harness wording) and on D71-01/D70-01/D69-01/D68-01 carried rows, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D68-01 carried; closure/stale words only on D72-01/D71-01/D70-01/D69-01; stale quoted if any: no STALE item live in PHOTOREC10 (`No STALE item live against PHOTO-INTAKE.md` there), 2 MISSING gaps-not-stale quoted verbatim as absent in PHOTO-INTAKE (`fd12` count 0 there, standalone `(A1)` count 0 there), prior resolved stale in OUTCOMERC7 (`PRESENT (landed, 37 lines)` → `PRESENT (landed, 48 lines)` there) carried, nothing live-stale to quote verbatim in PHOTOREC10; stale-search verbatim candidates ABSENT live in DEVSESS12 (`is **not` + `present locally yet` there, `It is not present locally yet` there), none live in PITGATE10 (no `STALE` token there).
DEVSESS13 (§0 snapshot only, PRESENT at snapshot, `tmp/phase-devsess13` ABSENT
at snapshot, `logs/phase-devsess13-*` count 6 at snapshot, `SPEC-CURRENT` @`d658c63` there) folds no v72
row here; RELEASE73 (§0 snapshot only, PRESENT at probe, `tmp/phase-release73` ABSENT at probe, `scripts/test-release73.py` PRESENT at probe) folds no v72
row here; successor lanes recheck.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
PHOTOREC10-folded-v72 (§1 D72-01) / DEVSESS13-snapshot (§0, not folded) / RELEASE73-snapshot (§0, not folded) / PHONEREADY12-folded-v71 (§1 D71-01 carried) / OUTCOMERC7-folded-v70 (§1 D70-01 carried) / DEVSESS12-folded-v69 (§1 D69-01 carried) / PITGATE10-folded-v68 (§1 D68-01 carried) / STOCKREADY10-folded-v67 (§1 D67-01 carried) / STOCKSESS11-folded-v67 (§1 D67-02 carried) / RELEASE70-snapshot (§0, carried) / RELEASE69-snapshot (§0, carried) / RELEASE68-snapshot (§0, carried) / PHONEREADY11-folded-v66 (§1 D66-01 carried) / OUTCOMERC6-folded-v65 (§1 D65-01 carried) / DEVSESS11-folded-v64 (§1 D64-01 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v72 health sweeps (carried
from v71/v70 §1a, no change — PHOTOREC10-folded-v72 (D72-01) /
DEVSESS13-snapshot (§0) / RELEASE73-snapshot (§0) /
PHONEREADY12-folded-v71 (D71-01 carried) /
OUTCOMERC7-folded-v70 (D70-01 carried) /
DEVSESS12-folded-v69 (D69-01 carried) /
PITGATE10-folded-v68 (D68-01 carried) /
STOCKREADY10-folded-v67 (D67-01 carried) /
STOCKSESS11-folded-v67 (D67-02 carried) / RELEASE70-snapshot (§0 carried) /
RELEASE69-snapshot (§0 carried) /
RELEASE68-snapshot (§0 carried) /
PHONEREADY11-folded-v66 (D66-01 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PHOTOREC10 disposition (D72-01) likewise adds no harness to either set
(`scripts/test-photorec10.py` is its own lane corroboration, `PHOTO-CURRENT` there, closure words only).
DEVSESS13 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-devsess13.py` PRESENT at snapshot).
RELEASE73 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at probe this lane, snapshot-or-absent; `scripts/test-release73.py` PRESENT at probe).
PHONEREADY12-folded-v71 (D71-01) disposition (carried) likewise adds no harness to either set
(`scripts/test-phoneready12.py` is its own lane corroboration, `RUNBOOK-CURRENT` there, closure words only).
OUTCOMERC7 disposition (D70-01 carried) likewise adds no harness to either set
(`scripts/test-outcomerc7.py` is its own lane corroboration, `OUTCOME-CURRENT` there, closure words only).
DEVSESS12 disposition (D69-01 carried) likewise adds no harness to either set
(`scripts/test-devsess12.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only).
PITGATE10 disposition (D68-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate10.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only).
RELEASE69 disposition (§0 snapshot carried) likewise adds no harness to either set
(PRESENT at snapshot carried; `scripts/test-release69.py` PRESENT at snapshot carried).
RELEASE70 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at later probe this lane, snapshot-or-absent; `scripts/test-release70.py` PRESENT at later probe).
Obsolete set updated exact list (v72):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no PHOTOREC10 file in set, no DEVSESS13 file in set, no RELEASE73 file in set, no PHONEREADY12 file in set, no OUTCOMERC7 file in set, no RELEASE70 file in set, no DEVSESS12 file in set, no RELEASE69 file in set,
no PITGATE10 file in set, no STOCKREADY10 file in set, no STOCKSESS11 file in set, no RELEASE68 file in set, no PHONEREADY11 file in set, no RELEASE65 file in set, no OUTCOMERC6 file in set, no PHOTOREC9 file in set, no RELEASE64 file in set, no DEVSESS11 file in set, no PITGATE9 file in set, no DEVSESS10 file in set, no STOCKSESS8 file in set, no HANGRC1 file in set) — unchanged by PHOTOREC10-folded-v72 / DEVSESS13-snapshot / RELEASE73-snapshot / PHONEREADY12-folded-v71 (carried) / OUTCOMERC7-folded-v70 (carried) / DEVSESS12-folded-v69 (carried) / PITGATE10-folded-v68 (carried) / STOCKREADY10-folded-v67 (carried) / STOCKSESS11-folded-v67 (carried) / RELEASE70-snapshot (carried) / RELEASE69-snapshot (carried) / RELEASE68-snapshot (carried) / PHONEREADY11-folded-v66 (carried) / OUTCOMERC6-folded-v65 (carried) / DEVSESS11-folded-v64 (carried) / PITGATE9-folded-v63 (carried).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v71 (`READINESS-CHAIN: PASS-L5`, v71 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PHOTOREC10 (D72-01, closure words only) folds no chain link; DEVSESS13 (§0 snapshot only) folds no chain link here; RELEASE73 (§0 snapshot only) folds no chain link here; PHONEREADY12 (D71-01 carried, closure words only) folds no chain link; OUTCOMERC7 (D70-01 carried, closure words only) folds no chain link; DEVSESS12 (D69-01 carried, closure words only) folds no chain link; PITGATE10 (D68-01 carried, gate words only) folds no chain link; RELEASE70 (§0 snapshot carried) folds no chain link here; RELEASE69 (§0 snapshot carried) folds no chain link here; STOCKREADY10 (D67-01 carried, closure words only) folds no chain link; STOCKSESS11 (D67-02 carried, closure words only) folds no chain link; RELEASE68 (§0 snapshot carried) folds no chain link here; PHONEREADY11 (D66-01 carried) likewise folds no chain link; OUTCOMERC6 (D65-01 carried) likewise folds no chain link;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v71), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D72-01 is closure words; D71-01/D70-01/D69-01/D68-01 carried are closure/gate words).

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

DEVSESS12 effect on this gate (D69-01 carried, closure words only):
`SPEC-CURRENT` there @`093a3ae` there, 0 stale DEVSESS1 core tokens there,
`Execution stays gated (spec-ready ≠ executed)` there, PITGATE10 live
`size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there,
`BOOT_bytes` unknown there → STOP all there, `67108864` web-only there,
`measured-dump-governs` there —
evidence words only, no gate flip there. Flash STOP unchanged.

PITGATE10 effect on this gate (D68-01 carried, gate words only):
`Flash STOP unchanged:` there, live dump still 389B junk there
(`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes`
unknown there, web BOOT `67108864` there, `measured-dump-governs`
there, parser MATCH `d3ed18c8…271b572` there —
gate words only, no gate flip there. Flash STOP unchanged.

STOCKREADY10 effect on this gate (D67-01 carried, closure words only):
`RUNBOOK-CURRENT` there @`e2f0f37` there, `STALE: 0` there,
`STOCK-READY.md` 42 lines there, both `≤ BOOT` gates intact there,
PITGATE9 live `size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there,
`67108864` web-only there, `measured-dump-governs` there —
evidence words only, no gate flip there. Flash STOP unchanged.

STOCKSESS11 effect on this gate (D67-02 carried, closure words only):
`SPEC-CURRENT` there @`833de04` there, `STALE: 0` there,
`STOCK-READY.md` 42 lines there, cross-check `STOCKREADY10-AUDIT.md`
`RUNBOOK-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4`
there, `STOP until supplied` accurate there, `≤ BOOT` gates preserved
there, PITGATE9 live `size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`
there, `67108864` web-only there, `measured-dump-governs` there —
evidence words only, no gate flip there. Flash STOP unchanged.

PHONEREADY11 effect on this gate (D66-01 carried, closure words only):
`RUNBOOK-CURRENT` there @`e2f0f37` there, STALE list empty there,
gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there — evidence
words only, no gate flip there. Flash STOP unchanged.

OUTCOMERC7 effect on this gate (D70-01 carried, closure words only):
`OUTCOME-CURRENT` there, 0 stale items live there, `DECISION-ROWS: 27` there,
R01–R27 intact there, §0 48-line token live there, §2 boot12-fd12 row live there
(`out/Mu-a71-boot12-fd12.img` there, `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` there,
`Stage 3 late flash candidate, device-gated; pit gate still required` there),
`67108864` absent-and-correctly-absent there, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.

PHONEREADY12 effect on this gate (D71-01 carried, closure words only):
`PHONEREADY12-AUDIT.md` PRESENT at snapshot (9463 B, 114 lines), `RUNBOOK-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` (short `093a3ae`) there, STALE list empty there,
`PHONE-READY.md` 52 lines there, sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
`lines <=52 (got 52)` there, `SUPPLY-SOURCE-FOUND` there, `AP-PRESENT: YES` there,
gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there (`size=389` there, parser `rc=2` there, `67108864` web-only there, `measured-dump-governs` there) — evidence words only, no gate flip there. Flash STOP unchanged.

PHOTOREC10 effect on this gate (D72-01 folded, closure words only):
`PHOTOREC10-AUDIT.md` PRESENT at snapshot (12158 B, 129 lines), `PHOTO-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` (short `093a3ae`) there,
0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there,
2 MISSING gaps-not-stale there (no dedicated fd12 §5 field there, no standalone `(A1)` label there),
`67108864` correctly absent there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.

DEVSESS13 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at snapshot here (19317 B, 151 lines),
`scripts/test-devsess13.py` PRESENT at snapshot, `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` (short `d658c63`) there,
0 stale DEVSESS1 core tokens there, `PHOTO-CURRENT` cross-check there, PIT dump 389B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE73 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at probe here (28607 B, 177 lines at probe),
`scripts/test-release73.py` PRESENT at probe, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE72 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at later probe at v71 (22016 B, 110 lines at later probe),
`scripts/test-release72.py` ABSENT at probe at v71, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE70 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — `RELEASE70-AUDIT.md` PRESENT at later probe at v71 (32889 B, 313 lines at later probe),
`scripts/test-release70.py` PRESENT at later probe, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, no gate flip asserted by this fold. Flash STOP unchanged.

RELEASE69 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — `RELEASE69-AUDIT.md` PRESENT at snapshot carried here (30970 B, 294 lines),
`scripts/test-release69.py` PRESENT at snapshot carried, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), no gate flip asserted by this fold. Flash STOP unchanged.

RELEASE68 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at snapshot here (29982 B, 279 lines per RELEASE69 §0 there),
`scripts/test-release68.py` PRESENT at snapshot carried, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), no gate flip asserted by this fold. Flash STOP unchanged.

RELEASE66 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at snapshot here (30199 B, 277 lines),
`scripts/test-release66.py` PRESENT at snapshot, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), no gate flip asserted by this fold. Flash STOP unchanged.

Carried gate words unchanged in substance (v71 §3 carried + D72-01): PHOTOREC10
D72-01 (`PHOTO-CURRENT` there @`093a3ae` there, gate stays measured pit-parse there) /
DEVSESS13-snapshot (`SPEC-CURRENT` there @`d658c63` there, PIT 389B rc2 there) /
RELEASE73-snapshot (`PRESENT-L1-L5` there, PIT 389B rc2 there) /
PHONEREADY12
D71-01 carried (`RUNBOOK-CURRENT` there @`093a3ae` there, gate stays measured pit-parse there) /
OUTCOMERC7
D70-01 carried (`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, gate stays measured pit-parse there) /
DEVSESS12
D69-01 carried (`SPEC-CURRENT` there @`093a3ae` there, execution gated there, gate stays measured pit-parse there) /
PITGATE10
D68-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, gate stays measured pit-parse there) /
STOCKREADY10
D67-01 carried (`RUNBOOK-CURRENT` there @`e2f0f37` there, gate stays measured
pit-parse there) / STOCKSESS11 D67-02 (carried here, `SPEC-CURRENT`
there @`833de04` there, gate stays measured pit-parse there) /
PHONEREADY11 D66-01 (carried, `RUNBOOK-CURRENT` there @`e2f0f37` there) /
OUTCOMERC6 D65-01 (carried, `OUTCOME-CURRENT` there, `DECISION-ROWS: 27`
there, gate stays measured pit-parse there) / DEVSESS11 D64-01 (carried,
closure words only) / PITGATE9 D63-01 (carried, gate words only) — live
dump still 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
`BOOT_bytes` unknown → STOP all candidates, `67108864` arithmetic clears
all, measured-dump-governs. Measured dump governs:
web PIT is not a device dump (`16384×4096`, `BOOT_bytes=67108864`,
`16384 × 4096 = 67108864`, `APPLICABLE-4096`); gate line verbatim
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`
Flash STOP unchanged; rollback STOP unchanged in substance
(STOP-until-CP/CSC-supplied, 2/4: `CP-PRESENT: NO`, `CSC-PRESENT: NO`,
`HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, `slot readiness 2/4`,
`SUPPLY-SOURCE-FOUND` additive only, `STOP until supplied`, Odin on Windows
only, heimdall `.lz4` issue #502 `NO-EVIDENCE`, `≤ BOOT` gates `:10` bisect
1517568 B + `:37` stock boot live). Photo discriminators (form fields,
verbatim): `MemoryBaseAddress=` line visible ⇒ both GCD stages passed;
1-line `Exception at` only = SEC era, ~47-line dump ending ASSERT = DXE era.
Photo blocker token: no device photo evidence on host at snapshot, photo-gated.
Parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 4. Live residuals v72 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V72: 4 (was LIVE-RESIDUALS-V71: 4 at v71) — order CONFIRMED same as v71 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v72
delta row is a closure-words fact (D72-01 PHOTOREC10), with
boot-cause NONE and device effect none; D71-01/D70-01/D69-01/D68-01/D67-01/D67-02/D66-01/D65-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v72 row supplies photo text; PHOTOREC10 words are wording only (48-line form re-validated there, gaps-not-stale there), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v72 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PHOTOREC10 closure words (D72-01) plus PHONEREADY12 closure words (D71-01 carried) plus OUTCOMERC7 closure words (D70-01 carried) plus DEVSESS12 closure words (D69-01 carried) plus PITGATE10 gate words (D68-01 carried) plus STOCKREADY10 revalidated closure (D67-01 carried) plus STOCKSESS11 closure (D67-02 carried) plus PHONEREADY11 D66-01 carried closure plus OUTCOMERC6 D65-01 carried closure words prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v72 row adds margin evidence, no rank change without photo.

## 5. Decision tree v72 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v71 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH71-AUDIT.md` §5. PHOTOREC10 D72-01 words add no leaf and reword no leaf; PHONEREADY12 D71-01 carried words likewise; OUTCOMERC7 D70-01 carried words likewise; DEVSESS12 D69-01 carried words likewise; PITGATE10 D68-01 carried words likewise; STOCKREADY10 D67-01 carried and STOCKSESS11 D67-02 carried words likewise.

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
14 leaves unchanged). D72-01 words add no new asset and reword no
leaf; D71-01 carried words likewise;
leaf; D70-01 carried words likewise; D69-01 carried words likewise; D68-01 carried words likewise; D67-01/D67-02 carried words likewise; D66-01/D65-01 carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (PHOTO-INTAKE.md re-validated PHOTOREC10 (D72-01 folded) + PHONE-READY.md re-validated PHONEREADY12 (D71-01 carried) + OUTCOME-AUDIT re-validated OUTCOMERC7 (D70-01 carried) + DEVSESS1 §§0-6 re-validated DEVSESS12 (D69-01 carried) + PITGATE10-gatewords (D68-01 carried) + STOCK-READY.md re-validated STOCKREADY10 (D67-01 carried) + STOCKSESS1 §§0-5 re-validated STOCKSESS11 (D67-02 carried) + PHONE-READY.md re-validated PHONEREADY11 (D66-01 carried) + OUTCOME-AUDIT re-validated OUTCOMERC6 (D65-01 carried) + DEVSESS1 §§0-6 re-validated DEVSESS11 (D64-01 carried) + PITGATE9-gatewords (D63-01 carried) + carried v71 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v71 §6 unchanged
(`PHOTO-INTAKE.md` `PHOTO-CURRENT` @`093a3ae` there (D72-01 folded §1, successor recheck),
`PHONE-READY.md` `RUNBOOK-CURRENT` @`093a3ae` there (D71-01 carried §1, successor recheck),
`OUTCOME-AUDIT.md` `OUTCOME-CURRENT` there (D70-01 carried §1, successor recheck),
`STOCK-READY.md` `RUNBOOK-CURRENT` @`e2f0f37` there (D67-01 carried §1, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`833de04` there (D67-02 carried §1, successor recheck),
PITGATE10 gate `Flash STOP unchanged:` there (D68-01 carried §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`093a3ae` there (D69-01 carried §1, successor recheck),
`PHONE-READY.md` `RUNBOOK-CURRENT` @`e2f0f37` there (D66-01 carried §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT`, DEVSESS11
D64-01 `SPEC-CURRENT` there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there,
0 stale DEVSESS1 core tokens there (folded §1, successor recheck),
DEVSESS10 carried D61-01 `SPEC-CURRENT` there
@cfdbd53255a7923924e467483b7e52ccb9d1950f (`cfdbd53`) there,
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

D72 effects on this whole sequence: PHOTOREC10 (D72-01) closure words
only (`PHOTO-CURRENT` @`093a3ae`, 0 stale tokens, `No STALE item live against PHOTO-INTAKE.md`,
`PHOTO-INTAKE.md` 48 lines, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`,
2 MISSING gaps-not-stale, `fd12` count 0, standalone `(A1)` count 0, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND`, `67108864` correctly absent, `measured-dump-governs`);
DEVSESS13 (§0 snapshot only, `SPEC-CURRENT` @`d658c63` there) words only there;
RELEASE73 (§0 snapshot only, PRESENT at probe, `PRESENT-L1-L5` there) words only there;
PHONEREADY12 (D71-01 carried) closure words
only (`RUNBOOK-CURRENT` @`093a3ae`, STALE list empty, `No STALE verbatim token to list`,
`PHONE-READY.md` 52 lines, sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
`lines <=52 (got 52)`, `SUPPLY-SOURCE-FOUND`, `AP-PRESENT: YES`,
stale candidates `It is not present locally yet` ABSENT, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs`);
OUTCOMERC7 (D70-01 carried) closure words
only (`OUTCOME-CURRENT`, `DECISION-ROWS: 27`, 0 stale items live, R01–R27 intact,
`PRESENT (landed, 48 lines)`, boot12-fd12 row live, `Stage 3 late flash candidate, device-gated; pit gate still required`,
`67108864` absent-and-correctly-absent, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND`);
DEVSESS12 (D69-01 carried) closure words
only (`SPEC-CURRENT` @`093a3ae`, 0 stale DEVSESS1 core tokens,
`Execution stays gated (spec-ready ≠ executed)`, 389B junk, `size=389`, `mtime_ns=1797012606081462440`, parser rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`, `BOOT_bytes` unknown, `67108864` web-only,
`measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
PITGATE10 (D68-01 carried) gate words
only (`Flash STOP unchanged:`, 389B junk, `size=389`, `mtime_ns=1797012606081462440`, parser rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`, `BOOT_bytes` unknown, `67108864` web-only,
`measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
STOCKREADY10 (D67-01 carried) closure words
only (`RUNBOOK-CURRENT` @`e2f0f37`, `STALE: 0`, STALE list none,
`STOCK-READY.md` 42 lines, GUIDE43 L40 intact, `SUPPLY-SOURCE-FOUND` live,
`slot readiness 2/4`, `CP-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, both
`≤ BOOT` gates intact, gate STOP rc2 `BOOT-SIZE-NOT-FOUND`,
`67108864` web-only, `measured-dump-governs`);
STOCKSESS11 (D67-02 carried) closure words only (`SPEC-CURRENT` @`833de04`,
`STALE: 0`, STALE list none, `STOCK-READY.md` 42 lines,
cross-check `STOCKREADY10-AUDIT.md` `RUNBOOK-CURRENT`,
`CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied` accurate,
`≤ BOOT` gates preserved, gate STOP rc2 `BOOT-SIZE-NOT-FOUND`,
`67108864` web-only, `measured-dump-governs`);
PHONEREADY11 carried (D66-01) closure words
only (`RUNBOOK-CURRENT` @`e2f0f37`, STALE list empty,
`PHONE-READY.md` 52 lines, S1 `SUPPLY-SOURCE-FOUND` live, S2 `AP-PRESENT: YES` live,
cap `lines <=52 (got 52)`, gate STOP rc2 `BOOT-SIZE-NOT-FOUND`);
OUTCOMERC6 carried (D65-01) closure words
only (`OUTCOME-CURRENT`, `DECISION-ROWS: 27`, 0 stale items live,
`67108864` absent-and-correctly-absent, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND`, `Stage 3 late flash candidate, device-gated; pit gate still required`);
DEVSESS11 carried D64-01 closure words only (`SPEC-CURRENT`
@9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`), 0 stale DEVSESS1
core tokens, 389B junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser
MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
`67108864` size-GO only, measured-dump-governs, spec-ready ≠ executed);
PITGATE9 carried D63-01 gate words only (`Flash STOP unchanged:`, 389B junk,
parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
DEVSESS13 (§0 snapshot only, PRESENT at snapshot, `SPEC-CURRENT` @`d658c63` there) words only there;
RELEASE73 (§0 snapshot only, PRESENT at probe, `PRESENT-L1-L5` there) words only there;
RELEASE72 (§0 snapshot carried, PRESENT at snapshot, `PRESENT-L1-L5` there) words only there;
RELEASE70 (§0 snapshot carried, PRESENT at snapshot, `PRESENT-L1-L5` there) words only there;
RELEASE69 (§0 snapshot carried, PRESENT at snapshot, `PRESENT-L1-L5` there) words only there;
RELEASE68 (§0 snapshot carried, PRESENT at snapshot, `PRESENT-L1-L5` there) words only there;
RELEASE66 (§0 snapshot carried, PRESENT at snapshot, `PRESENT-L1-L5` there) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth72.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D72 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D72-01 PHOTOREC10 `PHOTO-CURRENT` +
  `093a3aec29c966d0f660da13fcca2df228e27078` +
  `0 stale tokens` +
  `No STALE item live against PHOTO-INTAKE.md` +
  `PHOTO-INTAKE.md` 48 lines +
  `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` +
  `gaps-not-stale` +
  `no dedicated fd12 §5 field` +
  `no standalone (A1)` +
  `BOOT-SIZE-NOT-FOUND` +
  `67108864` correctly absent + `measured-dump-governs` +
  `test-photorec10.py` present + measured pit-parse gate;
  D71-01/D70-01/D69-01/D68-01/D67-01/D67-02 carried rows referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87ce…` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; PHOTOREC10 fold / DEVSESS13+RELEASE73 snapshots
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v71), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH71-AUDIT.md` §5), live bounded checks
  (PHOTOREC10 folded tokens live, DEVSESS13/RELEASE73 snapshot-or-absent printed,
  PHONEREADY12 carried tokens live, dump 389B, parser sha + rc2, PHONE/STOCK forms carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth72/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth72/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth72-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth72.py`,
`logs/phase-hangsynth72-*.log`. No git ops, no builds, no QEMU.
