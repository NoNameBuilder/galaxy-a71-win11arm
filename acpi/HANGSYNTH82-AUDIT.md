# HANGSYNTH82-AUDIT — hang ruled-out registry v82 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth82/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth82-*.log`.
Base: `acpi/HANGSYNTH81-AUDIT.md` PRESENT (94257 B, 690 lines at snapshot,
`scripts/test-hangsynth81.py` PRESENT 23400 B, `logs/phase-hangsynth81-*`
count 6, `tmp/phase-hangsynth81` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D81-01 PITGATE14
`PITGATE14-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND` there, gate words there,
flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v81
(carried).
This file is a delta vs v81, not a full registry reprint: no v81 verdict
flips on boot-cause; counts carried unchanged.
v82 delta facts: DEVSESS16 PRESENT at snapshot this lane
(19898 B, 161 lines, `scripts/test-devsess16.py` PRESENT 5536 B,
`logs/phase-devsess16-*` count 6, `tmp/phase-devsess16` ABSENT = lane cleaned,
snapshot-or-absent; sibling at project root, not `acpi/`) — folded §1 D82-01 (closure words only, no edit):
`SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `measured-dump-governs` there, flash STOP unchanged;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, stale-search candidates `is **not` + `present locally yet` ABSENT there verbatim, `It is not present locally yet` ABSENT there verbatim, no live-stale DEVSESS1 core token there (0 stale core tokens there), nothing live-stale core token to quote verbatim there beyond quoted candidates;
flash STOP unchanged;
PITGATE14-carried PRESENT snapshot-or-absent §0 (8674 B, 178 lines,
`scripts/test-pitgate14.py` PRESENT 7412 B,
`logs/phase-pitgate14-*` count 6, `tmp/phase-pitgate14` ABSENT = lane cleaned) — carried §1 D81-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, scorecard `389B rc2 BOOT-SIZE-NOT-FOUND STOP MATCH` there in substance (389B there, rc2 there, MATCH parser sha there), flash STOP unchanged;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
RELEASE87 sibling snapshot-or-absent this lane: PRESENT at probe
(28775 B, 169 lines at probe in `logs/phase-hangsynth82-probe.log`,
`scripts/test-release87.py` PRESENT 15666 B at probe,
`logs/phase-release87-*` count 0 at probe,
`tmp/phase-release87` PRESENT at probe = lane in-flight,
snapshot-or-absent stated) — snapshot §0 only, NOT folded as a separate v82 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
RELEASE86 sibling snapshot-or-absent this lane: PRESENT at probe
(29186 B, 171 lines at probe in `logs/phase-hangsynth82-probe.log`,
`scripts/test-release86.py` PRESENT 15650 B at probe,
`logs/phase-release86-*` count 6 at probe,
`tmp/phase-release86` ABSENT at probe = lane cleaned,
snapshot-or-absent stated) — snapshot §0 only, NOT folded as a separate v82 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
RELEASE85-carried PRESENT snapshot-or-absent §0 (29693 B, 178 lines at probe, `scripts/test-release85.py` PRESENT 15730 B at probe, `logs/phase-release85-*` count 5 at probe, `tmp/phase-release85` ABSENT at probe, chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there) — carried §0 only, not folded, flash STOP unchanged;
RELEASE84-carried PRESENT snapshot-or-absent §0 (29567 B, 173 lines at probe, `scripts/test-release84.py` PRESENT 15711 B at probe, `logs/phase-release84-*` count 5 at probe, `tmp/phase-release84` ABSENT at probe, chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there) — carried §0 only, not folded, flash STOP unchanged;
DEVSESS15-carried PRESENT snapshot-or-absent §0 (19671 B, 156 lines,
`scripts/test-devsess15.py` PRESENT 5313 B,
`logs/phase-devsess15-*` count 6, `tmp/phase-devsess15` ABSENT = lane cleaned) — carried §1 D80-01 (closure words only, no edit):
`SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there (short `edfd922` there), 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, stale-search candidates `is **not` + `present locally yet` ABSENT there verbatim, `It is not present locally yet` ABSENT there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there;
flash STOP unchanged;
PITGATE13-carried PRESENT snapshot-or-absent §0 (8790 B, 180 lines,
`scripts/test-pitgate13.py` PRESENT 7475 B,
`logs/phase-pitgate13-*` count 6, `tmp/phase-pitgate13` ABSENT = lane cleaned) — carried §1 D79-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, flash STOP unchanged;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
STOCKSESS14-carried PRESENT snapshot-or-absent §0 (11837 B, 142 lines at snapshot,
`scripts/test-stocksess14.py` PRESENT 9955 B,
`logs/phase-stocksess14-*` count 5, `tmp/phase-stocksess14` ABSENT = lane cleaned) — carried §1 D78-01 (closure words only, no edit):
`SPEC-CURRENT` there @`a98e535f2469e7af21b3d5e37414e3c68392b586` there, `STALE: 0` there,
`No STALE token found — nothing to quote verbatim as stale` there,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
DEVSESS14-carried PRESENT snapshot-or-absent §0 (19408 B, 153 lines,
`scripts/test-devsess14.py` PRESENT 5175 B,
`logs/phase-devsess14-*` count 6, `tmp/phase-devsess14` ABSENT = lane cleaned) — carried §1 D76-01 (closure words only, no edit):
`SPEC-CURRENT` there @`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` there, 0 stale DEVSESS1 core tokens there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
PITGATE12-carried PRESENT snapshot-or-absent §0 (8580 B, 177 lines,
`scripts/test-pitgate12.py` PRESENT 7439 B,
`logs/phase-pitgate12-*` count 6, `tmp/phase-pitgate12` ABSENT = lane cleaned) — carried §1 D75-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, stale quoted if any: no STALE token live there (count 0 `STALE` there, count 0 `stale` there), nothing live-stale to quote verbatim there; flash STOP unchanged;
DEVSESS13-carried PRESENT snapshot-or-absent §0 (19317 B, 151 lines,
`scripts/test-devsess13.py` PRESENT 5048 B,
`logs/phase-devsess13-*` count 6, `tmp/phase-devsess13` ABSENT = lane cleaned) — carried §1 D73-01 (closure words only, no edit):
`SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, 0 stale DEVSESS1 core tokens there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
PHOTOREC10-carried PRESENT snapshot-or-absent §0 (12158 B, 129 lines,
`scripts/test-photorec10.py` PRESENT 6951 B,
`logs/phase-photorec10-*` count 5, `tmp/phase-photorec10` ABSENT = lane cleaned) — carried §1 D72-01 (closure words only, no edit):
`PHOTO-CURRENT` there, 0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
PHONEREADY12-carried PRESENT snapshot-or-absent §0 (9463 B, 114 lines,
`scripts/test-phoneready12.py` PRESENT 10017 B,
`logs/phase-phoneready12-*` count 6, `tmp/phase-phoneready12` ABSENT = lane cleaned) — carried §1 D71-01 (closure words only, no edit):
`RUNBOOK-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale items live there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, flash STOP unchanged;
DEVSESS12-carried PRESENT snapshot-or-absent §0 (19183 B, 148 lines,
`scripts/test-devsess12.py` PRESENT 4930 B,
`logs/phase-devsess12-*` count 6, `tmp/phase-devsess12` ABSENT = lane cleaned) — carried §1 D69-01 (closure words only, no edit):
`SPEC-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale DEVSESS1 core tokens there,
`Execution stays gated (spec-ready ≠ executed)` there, flash STOP unchanged;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V82: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth82-probe.log`):
`acpi/HANGSYNTH81-AUDIT.md` is PRESENT at snapshot (94257 B, 690 lines,
`scripts/test-hangsynth81.py` PRESENT 23400 B, `logs/phase-hangsynth81-*`
count 6, `tmp/phase-hangsynth81` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D81-01 PITGATE14-FOLDED,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS16-AUDIT.md` is PRESENT at snapshot (19898 B, 161 lines,
`scripts/test-devsess16.py` PRESENT 5536 B, `logs/phase-devsess16-*`
count 6, `tmp/phase-devsess16` ABSENT = lane cleaned, snapshot-or-absent;
folded here D82-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there; flash STOP unchanged.
`PITGATE14-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (8674 B, 178 lines at snapshot, `scripts/test-pitgate14.py` PRESENT 7412 B at snapshot, `logs/phase-pitgate14-*` count 6 at snapshot, `tmp/phase-pitgate14` ABSENT at snapshot, snapshot-or-absent stated; carried here D81-01, NOT a new v82 delta row; sibling at project root, not `acpi/`); `Flash STOP unchanged:` there, flash STOP unchanged.
`RELEASE87-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe (28775 B, 169 lines at probe, `scripts/test-release87.py` PRESENT 15666 B at probe, `logs/phase-release87-*` count 0 at probe, `tmp/phase-release87` PRESENT at probe = lane in-flight, snapshot-or-absent stated; snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`RELEASE86-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe (29186 B, 171 lines at probe, `scripts/test-release86.py` PRESENT 15650 B at probe, `logs/phase-release86-*` count 6 at probe, `tmp/phase-release86` ABSENT at probe = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`RELEASE85-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe (29693 B, 178 lines at probe, `scripts/test-release85.py` PRESENT 15730 B at probe, `logs/phase-release85-*` count 5 at probe, `tmp/phase-release85` ABSENT at probe = lane cleaned, snapshot-or-absent stated; carried snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there); flash STOP unchanged.
`RELEASE84-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe (29567 B, 173 lines at probe, `scripts/test-release84.py` PRESENT 15711 B at probe, `logs/phase-release84-*` count 5 at probe, `tmp/phase-release84` ABSENT at probe, snapshot-or-absent stated; carried snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there); flash STOP unchanged.
`RELEASE83-AUDIT.md` sibling snapshot-or-absent: PRESENT at RELEASE84 snapshot (29088 B, 170 lines at RELEASE84 snapshot, `scripts/test-release83.py` PRESENT 15557 B at RELEASE84 snapshot, `logs/phase-release83-*` count 5 at probe, `tmp/phase-release83` ABSENT at probe, snapshot-or-absent stated; carried snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there); flash STOP unchanged.
`DEVSESS15-AUDIT.md` is PRESENT at snapshot (19671 B, 156 lines,
`scripts/test-devsess15.py` PRESENT 5313 B, `logs/phase-devsess15-*`
count 6, `tmp/phase-devsess15` ABSENT = lane cleaned, snapshot-or-absent;
carried here D80-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there (short `edfd922` there), 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged.
`PITGATE13-AUDIT.md` is PRESENT at snapshot (8790 B, 180 lines,
`scripts/test-pitgate13.py` PRESENT 7475 B, `logs/phase-pitgate13-*`
count 6, `tmp/phase-pitgate13` ABSENT = lane cleaned, snapshot-or-absent;
carried here D79-01; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE82-AUDIT.md` sibling snapshot-or-absent: PRESENT at probe (28768 B, 169 lines at probe, `scripts/test-release82.py` PRESENT 15439 B at probe, `logs/phase-release82-*` count 5 at probe, `tmp/phase-release82` ABSENT at probe, snapshot-or-absent stated; snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`RELEASE81-AUDIT.md` sibling snapshot-or-absent: PRESENT at RELEASE82 snapshot (28360 B, 168 lines at RELEASE82 snapshot, `scripts/test-release81.py` PRESENT 15420 B at RELEASE82 snapshot, carried snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there); flash STOP unchanged.
`RELEASE80-AUDIT.md` sibling snapshot-or-absent: PRESENT at v78 probe (28846 B, 174 lines at v78 probe, carried snapshot only here, NOT folded as a v82 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there); flash STOP unchanged.
`STOCKSESS14-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (11837 B, 142 lines at snapshot, `scripts/test-stocksess14.py` PRESENT 9955 B at snapshot, `logs/phase-stocksess14-*` count 5 at snapshot, `tmp/phase-stocksess14` ABSENT at snapshot, snapshot-or-absent stated; carried here D78-01, NOT a new v82 delta row; sibling at project root, not `acpi/`); `SPEC-CURRENT` there @a98e535f2469e7af21b3d5e37414e3c68392b586 there, `STALE: 0` there; flash STOP unchanged.
`DEVSESS14-AUDIT.md` is PRESENT at snapshot (19408 B, 153 lines,
`scripts/test-devsess14.py` PRESENT 5175 B, `logs/phase-devsess14-*`
count 6, `tmp/phase-devsess14` ABSENT = lane cleaned, snapshot-or-absent;
carried here D76-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a there, 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged.
`PITGATE12-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (8580 B, 177 lines at snapshot, `scripts/test-pitgate12.py` PRESENT 7439 B at snapshot, `logs/phase-pitgate12-*` count 6 at snapshot, `tmp/phase-pitgate12` ABSENT at snapshot, snapshot-or-absent stated; carried here D75-01, NOT a new v82 delta row; sibling at project root, not `acpi/`); `Flash STOP unchanged:` there, flash STOP unchanged.
`DEVSESS13-AUDIT.md` is PRESENT at snapshot (19317 B, 151 lines,
`scripts/test-devsess13.py` PRESENT 5048 B, `logs/phase-devsess13-*`
count 6, `tmp/phase-devsess13` ABSENT = lane cleaned, snapshot-or-absent;
carried here D73-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged.
`PHOTOREC10-AUDIT.md` is PRESENT at snapshot (12158 B, 129 lines,
`scripts/test-photorec10.py` PRESENT 6951 B, `logs/phase-photorec10-*`
count 5, `tmp/phase-photorec10` ABSENT = lane cleaned, snapshot-or-absent;
carried here D72-01; sibling at project root, not `acpi/`) — `PHOTO-CURRENT` there, 0 stale tokens there, closure words only, flash STOP unchanged.
All other v81 §0 siblings (`PHONEREADY12-AUDIT.md`/`OUTCOMERC7-AUDIT.md`/`DEVSESS12-AUDIT.md`/`PITGATE11-AUDIT.md`/`PITGATE10-AUDIT.md`/`STOCKREADY10-AUDIT.md`/`STOCKSESS11-AUDIT.md`/`PHONEREADY11-AUDIT.md`/`OUTCOMERC6-AUDIT.md`/`DEVSESS11-AUDIT.md`/`RELEASE79-AUDIT.md`/`RELEASE78-AUDIT.md`/`RELEASE77-AUDIT.md`/`RELEASE74-AUDIT.md`/`RELEASE73-AUDIT.md`/`RELEASE72-AUDIT.md`/`RELEASE69-AUDIT.md`/`RELEASE68-AUDIT.md`/`RELEASE66-AUDIT.md`/`RELEASE65-AUDIT.md`/`OUTCOMERC5-AUDIT.md`/`RELEASE61-AUDIT.md` and earlier carried rows) are carried here §0 unchanged from
v81 — snapshot tokens as in v81 `acpi/HANGSYNTH81-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH81
itself (base, `acpi/`); DEVSESS16-AUDIT.md is at project root (`DEVSESS16-AUDIT.md`), not `acpi/DEVSESS16-AUDIT.md`; PITGATE14-AUDIT.md likewise at project root; RELEASE87-AUDIT.md likewise at project root; RELEASE86-AUDIT.md likewise at project root. Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH81-AUDIT.md` (base, `acpi/`) | PRESENT (94257 B, 690 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D81-01 PITGATE14-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS16 fold row at v81 freeze in v81 (DEVSESS16 snapshot-only at v81) |
| `DEVSESS16-AUDIT.md` (sibling, root) | PRESENT (19898 B, 161 lines) at snapshot (`scripts/test-devsess16.py` PRESENT 5536 B, `logs/phase-devsess16-*` count 6, `tmp/phase-devsess16` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D82-01 — `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `PITGATE14-AUDIT.md` (sibling, root) | PRESENT (8674 B, 178 lines) at snapshot (`scripts/test-pitgate14.py` PRESENT 7412 B, `logs/phase-pitgate14-*` count 6, `tmp/phase-pitgate14` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D81-01, NOT folded as new v82 row) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |
| `RELEASE87-AUDIT.md` (sibling, root) | PRESENT (28775 B, 169 lines) at probe (`scripts/test-release87.py` PRESENT 15666 B at probe, `logs/phase-release87-*` count 0 at probe, `tmp/phase-release87` PRESENT at probe = lane in-flight, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE86-AUDIT.md` (sibling, root) | PRESENT (29186 B, 171 lines) at probe (`scripts/test-release86.py` PRESENT 15650 B at probe, `logs/phase-release86-*` count 6 at probe, `tmp/phase-release86` ABSENT at probe = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE85-AUDIT.md` (sibling, root) | PRESENT (29693 B, 178 lines) at probe (`scripts/test-release85.py` PRESENT 15730 B at probe, `logs/phase-release85-*` count 5 at probe, `tmp/phase-release85` ABSENT at probe = lane cleaned, snapshot-or-absent stated; carried snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE84-AUDIT.md` (sibling, root) | PRESENT (29567 B, 173 lines) at probe (`scripts/test-release84.py` PRESENT 15711 B at probe, `logs/phase-release84-*` count 5 at probe, `tmp/phase-release84` ABSENT at probe, snapshot-or-absent stated; carried snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE83-AUDIT.md` (sibling, root) | PRESENT (29088 B, 170 lines) at RELEASE84 snapshot (carried snapshot only, NOT folded §1), flash STOP unchanged |
| `DEVSESS15-AUDIT.md` (sibling, root) | PRESENT (19671 B, 156 lines) at snapshot (`scripts/test-devsess15.py` PRESENT 5313 B, `logs/phase-devsess15-*` count 6, `tmp/phase-devsess15` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D80-01 — `SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there (short `edfd922` there), 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `PITGATE13-AUDIT.md` (sibling, root) | PRESENT (8790 B, 180 lines) at snapshot (`scripts/test-pitgate13.py` PRESENT 7475 B, `logs/phase-pitgate13-*` count 6, `tmp/phase-pitgate13` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D79-01 — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |
| `STOCKSESS14-AUDIT.md` (sibling, root) | PRESENT (11837 B, 142 lines) at snapshot (`scripts/test-stocksess14.py` PRESENT 9955 B, `logs/phase-stocksess14-*` count 5, `tmp/phase-stocksess14` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D78-01, NOT folded as new v82 row), flash STOP unchanged |
| `DEVSESS14-AUDIT.md` (sibling, root) | PRESENT (19408 B, 153 lines) at snapshot (`scripts/test-devsess14.py` PRESENT 5175 B, `logs/phase-devsess14-*` count 6, `tmp/phase-devsess14` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D76-01 — `SPEC-CURRENT` there @ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a there, 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `PITGATE12-AUDIT.md` (sibling, root) | PRESENT (8580 B, 177 lines) at snapshot (`scripts/test-pitgate12.py` PRESENT 7439 B, `logs/phase-pitgate12-*` count 6, `tmp/phase-pitgate12` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D75-01, NOT folded as new v82 row), flash STOP unchanged |
| `DEVSESS13-AUDIT.md` (sibling, root) | PRESENT (19317 B, 151 lines) at snapshot (`scripts/test-devsess13.py` PRESENT 5048 B, `logs/phase-devsess13-*` count 6, `tmp/phase-devsess13` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D73-01 — `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `PHOTOREC10-AUDIT.md` (sibling, root) | PRESENT (12158 B, 129 lines) at snapshot (`scripts/test-photorec10.py` PRESENT 6951 B, `logs/phase-photorec10-*` count 5, `tmp/phase-photorec10` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D72-01 — `PHOTO-CURRENT` there, 0 stale tokens there, closure words only, flash STOP unchanged |

## 1. Delta table vs v81

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v81; the v82 delta rows add no v81 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS16 effect is closure words
only (D82-01, flash STOP unchanged all candidates); PITGATE14 carried effect is gate words
only (D81-01 carried, flash STOP unchanged all candidates); DEVSESS15 carried effect is closure words
only (D80-01 carried, flash STOP unchanged all candidates); PITGATE13 carried effect is gate words
only (D79-01 carried, flash STOP unchanged all candidates); STOCKSESS14 carried effect is closure words
only (D78-01 carried, flash STOP unchanged all candidates); DEVSESS14 carried effect is closure words
only (D76-01 carried, flash STOP unchanged all candidates); PITGATE12 carried effect is gate words
only (D75-01 carried, flash STOP unchanged all candidates); DEVSESS13 carried effect is closure words
only (D73-01 carried, flash STOP unchanged all candidates); PHOTOREC10 carried effect is closure words
only (D72-01 carried, flash STOP unchanged all candidates); PHONEREADY12 carried effect is closure words
only (D71-01 carried, flash STOP unchanged all candidates); DEVSESS12 carried effect is closure words
only (D69-01 carried, flash STOP unchanged all candidates); PITGATE11 carried effect is gate words
only (D74-01 carried, flash STOP unchanged all candidates); PITGATE10 carried effect is gate words
only (D68-01 carried, flash STOP unchanged all candidates);
D66-01/D65-01 carried rows are closure/gate words only there; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D82-01 | DEVSESS16 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS16 snapshot-only at v81, no DEVSESS16 delta row at v81 | DEVSESS16-FOLDED-SPEC-CURRENT-C10D4BC-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS16-AUDIT.md` PRESENT (19898 B, 161 lines at snapshot, `scripts/test-devsess16.py` PRESENT 5536 B, `logs/phase-devsess16-*` count 6 at snapshot, `tmp/phase-devsess16` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, stale-search candidates `is **not` + `present locally yet` ABSENT there verbatim, `It is not present locally yet` ABSENT there verbatim, no live-stale DEVSESS1 core token there, no verdict flip there; PITGATE14 carried words supporting there (`PITGATE14-AUDIT.md` PRESENT 8674 B 178 lines there at snapshot here, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D81-01 here, NOT folded separate v82 row there originally); RELEASE87 snapshot words there (`RELEASE87-AUDIT.md` PRESENT 28775 B 169 lines there at probe here, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v82 row there); RELEASE86 snapshot words there (`RELEASE86-AUDIT.md` PRESENT 29186 B 171 lines there at probe here, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v82 row there); DEVSESS15 carried words supporting there (`DEVSESS15-AUDIT.md` PRESENT 19671 B 156 lines there at snapshot here, `SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there (short `edfd922` there), 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there, carried §1 D80-01 here, NOT folded separate v82 row there originally); PITGATE13 carried words supporting there (`PITGATE13-AUDIT.md` PRESENT 8790 B 180 lines there at snapshot here, `Flash STOP unchanged:` there, snapshot §1 D79-01 carried there, NOT folded separate v82 row there); DEVSESS16 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by DEVSESS16 lane there (`scripts/test-devsess16.py` added by DEVSESS16 lane, corroborates D82-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess16.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D81-01 | PITGATE14 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE14 snapshot-only at v80, no PITGATE14 delta row at v80 | PITGATE14-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D81-01 from v81 unchanged (see v81 §1 D81-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D80-01 | DEVSESS15 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS15 snapshot-only at v79, no DEVSESS15 delta row at v79 | DEVSESS15-FOLDED-SPEC-CURRENT-EDFD922-STALE0-FLASH-STOP-UNCHANGED | carried §1 D80-01 from v81 unchanged (see v81 §1 D80-01 verbatim there): `SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there, not `SPEC-STALE` there, 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D79-01 | PITGATE13 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | no PITGATE13 delta row at v78 | PITGATE13-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D79-01 from v81 unchanged (see v81 §1 D79-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D78-01 | STOCKSESS14 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | no STOCKSESS14 delta row at v77 | STOCKSESS14-FOLDED-SPEC-CURRENT-A98E535-STALE0-FLASH-STOP-UNCHANGED | carried §1 D78-01 from v78 unchanged (see v78 §1 D78-01 verbatim there): `SPEC-CURRENT` there @`a98e535f2469e7af21b3d5e37414e3c68392b586` there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D77-01 | STOCKSESS13 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | no STOCKSESS13 delta row at v76 | STOCKSESS13-FOLDED-SPEC-CURRENT-32C1A8D-STALE0-FLASH-STOP-UNCHANGED | carried §1 D77-01 from v77 unchanged (see v77 §1 D77-01 verbatim there): `SPEC-CURRENT` there @`32c1a8d8a76c0588da8f17704df887df88386cb4` there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D76-01 | DEVSESS14 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS14 snapshot-only at v75, no DEVSESS14 delta row at v75 | DEVSESS14-FOLDED-SPEC-CURRENT-EE07A9B-STALE0-FLASH-STOP-UNCHANGED | carried §1 D76-01 from v77 unchanged (see v77 §1 D76-01 verbatim there): `SPEC-CURRENT` there @`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` there, not `SPEC-STALE` there, 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, `Execution stays gated (spec-ready ≠ executed)` there, stale-search candidates `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there, `PHOTO-CURRENT` cross-check there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D75-01 | PITGATE12 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE12 snapshot-only at v74, no PITGATE12 delta row at v74 | PITGATE12-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D75-01 from v77 unchanged (see v77 §1 D75-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D74-01 | PITGATE11 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE11 snapshot-only at v73, no PITGATE11 delta row at v73 | PITGATE11-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D74-01 from v77 unchanged (see v77 §1 D74-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D73-01 | DEVSESS13 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS13 snapshot-only at v72, no DEVSESS13 delta row at v72 | DEVSESS13-FOLDED-SPEC-CURRENT-D658C63-STALE0-FLASH-STOP-UNCHANGED | carried §1 D73-01 from v77 unchanged (see v77 §1 D73-01 verbatim there): `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, not `SPEC-STALE` there, 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No STALE DEVSESS1 token to list` there, `Execution stays gated (spec-ready ≠ executed)` there, stale-search candidates `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there, `PHOTO-CURRENT` cross-check there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D72-01 | PHOTOREC10 PHOTO-INTAKE.md re-validation at probe HEAD (closure words only, flash STOP unchanged all) | PHOTOREC10 snapshot-only at v71, no PHOTOREC10 delta row at v71 | PHOTOREC10-FOLDED-PHOTO-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D72-01 from v77 unchanged (see v77 §1 D72-01 verbatim there): `PHOTO-CURRENT` there, 0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there, 2 MISSING gaps-not-stale there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D71-01 | PHONEREADY12 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY12 snapshot-only at v70, no PHONEREADY12 delta row at v70 | PHONEREADY12-FOLDED-RUNBOOK-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D71-01 from v77 unchanged (see v77 §1 D71-01 verbatim there): `RUNBOOK-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, STALE list empty there, `PHONE-READY.md` 52 lines there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D70-01 | OUTCOMERC7 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC7 snapshot-only at v69, no OUTCOMERC7 delta row at v69 | OUTCOMERC7-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D70-01 from v77 unchanged (see v77 §1 D70-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D69-01 | DEVSESS12 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS12 snapshot-only at v68, no DEVSESS12 delta row at v68 | DEVSESS12-FOLDED-SPEC-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D69-01 from v77 unchanged (see v77 §1 D69-01 verbatim there): `SPEC-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D68-01 | PITGATE10 PIT dump gate refresh (gate words only, flash STOP unchanged all) | PITGATE10 not folded at v67, no PITGATE10 delta row at v67 (PITGATE9 carried there) | PITGATE10-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D68-01 from v77 unchanged (see v77 §1 D68-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D67-01 | STOCKREADY10 STOCK-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKREADY10 not folded at v66, no STOCKREADY10 delta row at v66 | STOCKREADY10-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | carried §1 D67-01 from v77 unchanged (see v77 §1 D67-01 verbatim there): `RUNBOOK-CURRENT` there @`e2f0f37` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D67-02 | STOCKSESS11 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS11 not folded at v66, no STOCKSESS11 delta row at v66 | STOCKSESS11-FOLDED-SPEC-CURRENT-833DE04-STALE0-FLASH-STOP-UNCHANGED | carried §1 D67-02 from v77 unchanged (see v77 §1 D67-02 verbatim there): `SPEC-CURRENT` there @`833de04` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D66-01 | PHONEREADY11 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY11 not folded at v65, no PHONEREADY11 delta row at v65 | PHONEREADY11-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | carried §1 D66-01 from v77 unchanged (see v77 §1 D66-01 verbatim there): `RUNBOOK-CURRENT` there @`e2f0f37` there, STALE list empty there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |
| D65-01 | OUTCOMERC6 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC6 carried §0/§6 at v64 (OUTCOMERC5 folded predecessor carried there), no OUTCOMERC6 delta row at v64 | OUTCOMERC6-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D65-01 from v77 unchanged (see v77 §1 D65-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v82 delta wording by D82-01 closure row above, substance unchanged |

Notes: DEVSESS16 (D82-01) is the closure-words successor to DEVSESS15
carried at v81 (D80-01 carried): `SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`, 0 stale DEVSESS1 core tokens, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE14 (D81-01 carried) is the gate-words successor to PITGATE13
carried at v81 (D79-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
RELEASE87 (§0 snapshot only, PRESENT at probe, `tmp/phase-release87` PRESENT
at probe = lane in-flight, `logs/phase-release87-*` count 0 at probe, chain `READINESS-CHAIN: PRESENT-L1-L5` there) folds no separate v82
row here; successor lanes recheck.
RELEASE86 (§0 snapshot only, PRESENT at probe, `tmp/phase-release86` ABSENT
at probe = lane cleaned, `logs/phase-release86-*` count 6 at probe, chain `READINESS-CHAIN: PRESENT-L1-L5` there) folds no separate v82
row here; successor lanes recheck.
RELEASE85 (§0 snapshot carried, PRESENT at probe, `scripts/test-release85.py` PRESENT 15730 B at probe, chain `READINESS-CHAIN: PRESENT-L1-L5` there) folds no separate v82 row here; successor lanes recheck.
DEVSESS15 (D80-01 carried) is the closure-words successor to DEVSESS14
carried at v81 (D76-01 carried): `SPEC-CURRENT` @`edfd92234d65c254de5f243a84cb297ac6d8d1f9`, 0 stale DEVSESS1 core tokens, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE13 (D79-01 carried) is the gate-words successor to PITGATE12
carried at v81 (D75-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
STOCKSESS14 (D78-01 carried) is the closure successor to STOCKSESS13
carried at v79 (D77-01 carried): `SPEC-CURRENT` @`a98e535f2469e7af21b3d5e37414e3c68392b586`,
`STALE: 0`, `No STALE token found — nothing to quote verbatim as stale`, `CP-PRESENT: NO`, `slot readiness 2/4` — closure words only, not a fresh dump, not flash-GO.
DEVSESS14 (D76-01 carried) is the closure successor to DEVSESS13
carried at v79 (D73-01 carried): `SPEC-CURRENT` @ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a,
0 stale DEVSESS1 core tokens, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE12 (D75-01 carried) is the gate-words successor to PITGATE11
carried at v79 (D74-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
Flash STOP unchanged on the D82-01 row (measured pit-parse
gate governs, not doc/harness wording) and on D81-01/D80-01/D79-01/D78-01/D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01 carried rows, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D81-01 carried/D79-01 carried/D75-01 carried/D74-01 carried/D68-01 carried; closure/stale words only on D82-01/D80-01 carried/D78-01 carried/D77-01 carried/D76-01 carried/D73-01 carried/D72-01/D71-01/D70-01/D69-01; stale quoted if any (DEVSESS16 D82-01): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there, no live-stale DEVSESS1 core token there; stale quoted if any (PITGATE14 D81-01 carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (DEVSESS15 D80-01 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there, no live-stale DEVSESS1 core token there; no STALE token live in PITGATE13 carried (count 0 `STALE` there, count 0 `stale` there), stale-search candidates quoted verbatim as absent in STOCKSESS14 carried (`No STALE token found — nothing to quote verbatim as stale` there, `STALE: 0` there), stale-search candidates quoted verbatim as absent in STOCKSESS13 carried (`No STALE token found — nothing to quote verbatim as stale` there, `STALE: 0` there), stale-search candidates quoted verbatim as absent in DEVSESS14 carried (`is **not` + `present locally yet` there count 0 live there, `It is not present locally yet` there count 0 live there), `No `STALE` DEVSESS1 token to list` there, no STALE DEVSESS1 token live in DEVSESS13 carried (`No STALE DEVSESS1 token to list` there), no STALE item live in PHOTOREC10 (`No STALE item live against PHOTO-INTAKE.md` there), no STALE token live in PITGATE12 carried (count 0 `STALE` there, count 0 `stale` there), prior resolved stale in OUTCOMERC7 (`PRESENT (landed, 37 lines)` → `PRESENT (landed, 48 lines)` there) carried.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS16-folded-v82 (§1 D82-01) / RELEASE87-snapshot (§0) / RELEASE86-snapshot (§0) / PITGATE14-folded-v81 (§1 D81-01 carried) / RELEASE85-snapshot (§0, carried) / RELEASE84-snapshot (§0, carried) / RELEASE83-snapshot (§0, carried) / DEVSESS15-folded-v80 (§1 D80-01 carried) / PITGATE13-folded-v79 (§1 D79-01 carried) / RELEASE82-snapshot (§0, carried) / STOCKSESS14-folded-v78 (§1 D78-01 carried) / RELEASE81-snapshot (§0, carried) / RELEASE80-snapshot (§0, carried) / STOCKSESS13-folded-v77 (§1 D77-01 carried) / RELEASE79-snapshot (§0, carried) / DEVSESS14-folded-v76 (§1 D76-01 carried) / RELEASE78-snapshot (§0, carried) / PITGATE12-folded-v75 (§1 D75-01 carried) / RELEASE77-snapshot (§0, carried) / PITGATE11-folded-v74 (§1 D74-01 carried) / RELEASE75-snapshot (§0, carried) / DEVSESS13-folded-v73 (§1 D73-01 carried) / PHOTOREC10-folded-v72 (§1 D72-01 carried) / PHONEREADY12-folded-v71 (§1 D71-01 carried) / OUTCOMERC7-folded-v70 (§1 D70-01 carried) / DEVSESS12-folded-v69 (§1 D69-01 carried) / PITGATE10-folded-v68 (§1 D68-01 carried) / STOCKREADY10-folded-v67 (§1 D67-01 carried) / STOCKSESS11-folded-v67 (§1 D67-02 carried) / PHONEREADY11-folded-v66 (§1 D66-01 carried) / OUTCOMERC6-folded-v65 (§1 D65-01 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v82 health sweeps (carried
from v81/v80 §1a, no change — DEVSESS16-folded-v82 (D82-01) /
RELEASE87-snapshot (§0) /
RELEASE86-snapshot (§0) /
PITGATE14-folded-v81 (D81-01 carried) /
RELEASE85-snapshot (§0) /
RELEASE84-snapshot (§0 carried) /
RELEASE83-snapshot (§0 carried) /
DEVSESS15-folded-v80 (D80-01 carried) /
PITGATE13-folded-v79 (D79-01 carried) /
RELEASE82-snapshot (§0 carried) /
STOCKSESS14-folded-v78 (D78-01 carried) /
RELEASE81-snapshot (§0 carried) /
RELEASE80-snapshot (§0 carried) /
STOCKSESS13-folded-v77 (D77-01 carried) /
RELEASE79-snapshot (§0 carried) /
DEVSESS14-folded-v76 (D76-01 carried) / RELEASE78-snapshot (§0 carried) /
PITGATE12-folded-v75 (D75-01 carried) / RELEASE77-snapshot (§0 carried) /
PITGATE11-folded-v74 (D74-01 carried) /
DEVSESS13-folded-v73 (D73-01 carried) /
PHOTOREC10-folded-v72 (D72-01 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PITGATE14 disposition (D81-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate14.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate14.py` is not in the obsolete-4 set).
DEVSESS16 disposition (D82-01 folded) likewise adds no harness to either set
(`scripts/test-devsess16.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-devsess16.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE87 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at probe this lane, snapshot-or-absent; `scripts/test-release87.py` PRESENT 15666 B at probe, `test-release87.py` is not in the obsolete-4 set; `tmp/phase-release87` PRESENT at probe = lane in-flight).
RELEASE86 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at probe this lane, snapshot-or-absent; `scripts/test-release86.py` PRESENT 15650 B at probe, `test-release86.py` is not in the obsolete-4 set).
RELEASE85 disposition (§0 snapshot carried) likewise adds no harness to either set
(PRESENT at probe this lane, snapshot-or-absent; `scripts/test-release85.py` PRESENT at probe, `test-release85.py` is not in the obsolete-4 set).
RELEASE84 disposition (§0 snapshot carried) likewise adds no harness to either set
(PRESENT at probe this lane, snapshot-or-absent; `scripts/test-release84.py` PRESENT at probe, `test-release84.py` is not in the obsolete-4 set at probe).
DEVSESS15 disposition (D80-01 carried) likewise adds no harness to either set
(`scripts/test-devsess15.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-devsess15.py` is not in the obsolete-4 set).
PITGATE13 disposition (D79-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate13.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate13.py` is not in the obsolete-4 set).
RELEASE82 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at probe this lane, snapshot-or-absent; `scripts/test-release82.py` PRESENT at probe, `test-release82.py` is not in the obsolete-4 set).
STOCKSESS14 disposition (D78-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess14.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess14.py` is not in the obsolete-4 set).
RELEASE81 disposition (§0 snapshot carried) likewise adds no harness to either set
(PRESENT at RELEASE82 snapshot this lane lineage, snapshot-or-absent; `scripts/test-release81.py` PRESENT at RELEASE82 snapshot).
DEVSESS14 disposition (D76-01 carried) likewise adds no harness to either set
(`scripts/test-devsess14.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-devsess14.py` is not in the obsolete-4 set).
PITGATE12 disposition (D75-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate12.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate12.py` is not in the obsolete-4 set).
DEVSESS13 disposition (D73-01 carried) likewise adds no harness to either set
(`scripts/test-devsess13.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only).
Obsolete set updated exact list (v82):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no DEVSESS16 file in set, no RELEASE87 file in set, no RELEASE86 file in set, no PITGATE14 file in set, no RELEASE85 file in set, no RELEASE84 file in set, no RELEASE83 file in set, no DEVSESS15 file in set, no PITGATE13 file in set, no RELEASE82 file in set, no STOCKSESS14 file in set, no RELEASE81 file in set, no RELEASE80 file in set, no STOCKSESS13 file in set, no RELEASE79 file in set, no STOCKREADY13 file in set, no DEVSESS14 file in set, no RELEASE78 file in set, no PITGATE12 file in set, no RELEASE77 file in set, no PITGATE11 file in set, no RELEASE75 file in set, no RELEASE74 file in set, no DEVSESS13 file in set, no RELEASE73 file in set, no PHOTOREC10 file in set, no PHONEREADY12 file in set, no OUTCOMERC7 file in set, no DEVSESS12 file in set, no PITGATE10 file in set, no STOCKREADY10 file in set, no STOCKSESS11 file in set, no RELEASE68 file in set, no PHONEREADY11 file in set, no RELEASE65 file in set, no OUTCOMERC6 file in set, no PHOTOREC9 file in set) — unchanged by DEVSESS16-folded-v82 / RELEASE87-snapshot / RELEASE86-snapshot / PITGATE14-folded-v81-carried / RELEASE85-snapshot-carried / RELEASE84-snapshot-carried / RELEASE83-snapshot-carried / DEVSESS15-folded-v80-carried / PITGATE13-folded-v79-carried / RELEASE82-snapshot-carried / STOCKSESS14-folded-v78-carried / RELEASE81-snapshot-carried / RELEASE80-snapshot-carried / DEVSESS13-folded-v73-carried / PHOTOREC10-folded-v72 (carried) / PHONEREADY12-folded-v71 (carried) / OUTCOMERC7-folded-v70 (carried) / DEVSESS12-folded-v69 (carried) / PITGATE10-folded-v68 (carried).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v81 (`READINESS-CHAIN: PASS-L5`, v81 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS16 (D82-01 folded, closure words only) folds no chain link; PITGATE14 (D81-01 carried, gate words only) folds no chain link; RELEASE87 (§0 snapshot only) folds no chain link here; RELEASE86 (§0 snapshot only) folds no chain link here; RELEASE85 (§0 snapshot carried) folds no chain link here; RELEASE84 (§0 snapshot carried) folds no chain link here; RELEASE83 (§0 snapshot carried) folds no chain link here; DEVSESS15 (D80-01 carried, closure words only) folds no chain link; PITGATE13 (D79-01 carried, gate words only) folds no chain link; RELEASE82 (§0 snapshot carried) folds no chain link here; STOCKSESS14 (D78-01 carried, closure words only) folds no chain link; RELEASE80 (§0 snapshot carried) folds no chain link here; STOCKSESS13 (D77-01 carried, closure words only) folds no chain link; RELEASE79 (§0 snapshot only) folds no chain link here; STOCKREADY13 (§0 snapshot supporting) folds no chain link here; DEVSESS14 (D76-01 carried, closure words only) folds no chain link; PITGATE12 (D75-01 carried, gate words only) folds no chain link; RELEASE78 (§0 snapshot carried) folds no chain link here; RELEASE77 (§0 snapshot carried) folds no chain link here; PITGATE11 (D74-01 carried, gate words only) folds no chain link; DEVSESS13 (D73-01 carried, closure words only) folds no chain link; PHOTOREC10 (D72-01 carried, closure words only) folds no chain link; PHONEREADY12 (D71-01 carried, closure words only) folds no chain link; OUTCOMERC7 (D70-01 carried, closure words only) folds no chain link; DEVSESS12 (D69-01 carried, closure words only) folds no chain link; PITGATE10 (D68-01 carried, gate words only) folds no chain link;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v81), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D82-01 is closure words; D81-01 carried is gate words; D80-01/D79-01 carried are closure/gate words; D78-01 is closure words carried; D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01 carried are closure/gate words).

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

PITGATE14 effect on this gate (D81-01 carried, gate words only):
`PITGATE14-AUDIT.md` PRESENT at snapshot (8674 B, 178 lines), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE14): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

DEVSESS16 effect on this gate (D82-01 folded, closure words only):
`DEVSESS16-AUDIT.md` PRESENT at snapshot here (19898 B, 161 lines), `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (short `c10d4bc`) there, 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, stale candidates `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there — evidence words only, no gate flip asserted by this snapshot. Flash STOP unchanged.
Stale quoted if any (DEVSESS16): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `is **not` + `present locally yet` ABSENT there verbatim, `It is not present locally yet` ABSENT there verbatim, not a live-stale DEVSESS1 core token there.

RELEASE87 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at probe here (28775 B, 169 lines at probe),
`scripts/test-release87.py` PRESENT 15666 B at probe, `tmp/phase-release87` PRESENT at probe = lane in-flight,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE86 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at probe here (29186 B, 171 lines at probe),
`scripts/test-release86.py` PRESENT 15650 B at probe, `tmp/phase-release86` ABSENT at probe = lane cleaned,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE85 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at probe here (29693 B, 178 lines at probe),
`scripts/test-release85.py` PRESENT 15730 B at probe, `tmp/phase-release85` ABSENT at probe = lane cleaned,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE84 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at probe here (29567 B, 173 lines at probe),
`scripts/test-release84.py` PRESENT 15711 B at probe, `tmp/phase-release84` ABSENT at probe,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE83 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at RELEASE84 snapshot here (29088 B, 170 lines at RELEASE84 snapshot),
`scripts/test-release83.py` PRESENT 15557 B at RELEASE84 snapshot, `tmp/phase-release83` ABSENT at probe,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

DEVSESS15 effect on this gate (D80-01 carried, closure words only):
`DEVSESS15-AUDIT.md` PRESENT at snapshot here (19671 B, 156 lines), `SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` (short `edfd922`) there, 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, stale candidates `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS15 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `is **not` + `present locally yet` ABSENT there verbatim, `It is not present locally yet` ABSENT there verbatim, not a live-stale DEVSESS1 core token there.

PITGATE13 effect on this gate (D79-01 carried, gate words only):
`PITGATE13-AUDIT.md` PRESENT at snapshot (8790 B, 180 lines), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE13 carried): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

RELEASE82 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at probe here (28768 B, 169 lines at probe),
`scripts/test-release82.py` PRESENT 15439 B at probe, `tmp/phase-release82` ABSENT at probe,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

STOCKSESS14 effect on this gate (D78-01 carried, closure words only):
`STOCKSESS14-AUDIT.md` PRESENT at snapshot (11837 B, 142 lines), `SPEC-CURRENT` there @`a98e535f2469e7af21b3d5e37414e3c68392b586` (short `a98e535`) there,
`STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS14): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, not a live-stale STOCKSESS1 token there.

STOCKSESS13 effect on this gate (D77-01 carried, closure words only):
`STOCKSESS13-AUDIT.md` PRESENT at snapshot (11673 B, 139 lines), `SPEC-CURRENT` there @`32c1a8d8a76c0588da8f17704df887df88386cb4` (short `32c1a8d`) there,
`STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS13): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, not a live-stale STOCKSESS1 token there.

STOCKREADY13 effect on this gate (§0 snapshot supporting, not folded):
snapshot words only — `STOCKREADY13-AUDIT.md` PRESENT at snapshot here (8652 B, 118 lines), `RUNBOOK-CURRENT` there @`a98e535f2469e7af21b3d5e37414e3c68392b586` (short `a98e535`) there, `STALE: 0` there, `SPEC-CURRENT` cross-check there @`32c1a8d8a76c0588da8f17704df887df88386cb4` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE80 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at probe here (28846 B, 174 lines at probe),
`scripts/test-release80.py` PRESENT 15472 B at probe, `tmp/phase-release80` ABSENT at probe,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE79 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at probe here (28373 B, 169 lines at probe),
`scripts/test-release79.py` PRESENT 15388 B at probe, `tmp/phase-release79` ABSENT at probe,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

DEVSESS14 effect on this gate (D76-01 carried, closure words only):
`DEVSESS14-AUDIT.md` PRESENT at snapshot (19408 B, 153 lines), `SPEC-CURRENT` there @`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` (short `ee07a9b`) there,
0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`PHOTO-CURRENT` cross-check there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS14 carried): `is **not` + `present locally yet` ABSENT there verbatim, `It is not present locally yet` ABSENT there verbatim, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there.

PITGATE12 effect on this gate (D75-01 carried, gate words only):
carried gate words — `PITGATE12-AUDIT.md` PRESENT at snapshot here (8580 B, 177 lines),
`scripts/test-pitgate12.py` PRESENT at snapshot, `Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; PITGATE11 agreed there — gate words only, no gate flip there. Flash STOP unchanged.

RELEASE78 effect on this gate (§0 snapshot carried, not folded):
snapshot words only — PRESENT at v76 probe here (28631 B, 172 lines at v76 probe),
`scripts/test-release78.py` PRESENT 15385 B at v76 probe, `tmp/phase-release78` ABSENT at v76 probe,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

DEVSESS13 effect on this gate (D73-01 carried, closure words only):
`SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.

PHOTOREC10 effect on this gate (D72-01 carried, closure words only):
`PHOTO-CURRENT` there @`093a3ae` there, 0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.

Carried gate words unchanged in substance (v81 §3 carried + D82-01): DEVSESS16
D82-01 folded (`SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there, 0 stale DEVSESS1 core tokens there, execution gated there) /
PITGATE14
D81-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
RELEASE87-snapshot (PRESENT at probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
RELEASE86-snapshot (PRESENT at probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
RELEASE85-snapshot-carried (PRESENT at probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
RELEASE84-snapshot-carried (PRESENT at probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
RELEASE83-snapshot-carried (PRESENT at RELEASE84 snapshot there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
DEVSESS15
D80-01 carried (`SPEC-CURRENT` @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there, 0 stale DEVSESS1 core tokens there, execution gated there) /
PITGATE13
D79-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
RELEASE82-snapshot-carried (PRESENT at probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
STOCKSESS14
D78-01 carried (`SPEC-CURRENT` @`a98e535f2469e7af21b3d5e37414e3c68392b586` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) /
RELEASE80-snapshot (PRESENT at probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
STOCKSESS13
D77-01 carried (`SPEC-CURRENT` @`32c1a8d8a76c0588da8f17704df887df88386cb4` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) /
RELEASE79-snapshot-carried (PRESENT at v77 probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
STOCKREADY13-snapshot (PRESENT at snapshot there, `RUNBOOK-CURRENT` @`a98e535f2469e7af21b3d5e37414e3c68392b586` there) /
DEVSESS14
D76-01 carried (`SPEC-CURRENT` @`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` there, 0 stale DEVSESS1 core tokens there, execution gated there) /
RELEASE78-snapshot-carried (PRESENT at v76 probe there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
PITGATE12
D75-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
DEVSESS13
D73-01 carried (`SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, 0 stale DEVSESS1 core tokens there, gate stays measured pit-parse there) /
PHOTOREC10
D72-01 carried (`PHOTO-CURRENT` there @`093a3ae` there, gate stays measured pit-parse there) —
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
only, heimdall `.lz4` issue #502 `NO-EVIDENCE`, `≤ BOOT` gates `:10` bisect
1517568 B + `:37` stock boot live). Photo discriminators (form fields,
verbatim): `MemoryBaseAddress=` line visible ⇒ both GCD stages passed;
1-line `Exception at` only = SEC era, ~47-line dump ending ASSERT = DXE era.
Photo blocker token: no device photo evidence on host at snapshot, photo-gated.
Parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 4. Live residuals v82 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V82: 4 (was LIVE-RESIDUALS-V81: 4 at v81) — order CONFIRMED same as v81 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v82
delta row is a closure-words fact (D82-01 DEVSESS16), with
boot-cause NONE and device effect none; D81-01/D80-01/D79-01/D78-01/D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01/D67-01/D67-02/D66-01/D65-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v82 row supplies photo text; DEVSESS16 words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE14 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), RELEASE87 snapshot words are snapshot words only (chain there), RELEASE86 snapshot words are snapshot words only (chain there), DEVSESS15 carried words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE13 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), STOCKSESS14 carried words are closure words only (supply-source words there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v82 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS16 closure words (D82-01 folded) plus PITGATE14 gate words (D81-01 carried) plus RELEASE87 snapshot words (§0) plus RELEASE86 snapshot words (§0) plus RELEASE85 snapshot words (§0 carried) plus RELEASE84 snapshot words (§0 carried) plus DEVSESS15 closure words (D80-01 carried) plus PITGATE13 gate words (D79-01 carried) plus RELEASE82 snapshot words (§0 carried) plus STOCKSESS14 closure words (D78-01 carried) plus STOCKSESS13 closure words (D77-01 carried) plus DEVSESS14 closure words (D76-01 carried) plus PITGATE12 gate words (D75-01 carried) plus DEVSESS13 closure words (D73-01 carried) plus PHOTOREC10 closure words (D72-01 carried) plus PITGATE11 gate words (D74-01 carried) plus RELEASE80 snapshot words (§0) plus RELEASE79 snapshot words (§0 carried) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v82 row adds margin evidence, no rank change without photo.

## 5. Decision tree v82 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v81 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH81-AUDIT.md` §5 (noted: identical to v80 §5 leaf text). DEVSESS16 D82-01 words add no leaf and reword no leaf; PITGATE14 D81-01 carried words likewise; RELEASE87 §0 snapshot words likewise; RELEASE86 §0 snapshot words likewise; RELEASE85 §0 carried words likewise; RELEASE84 §0 carried words likewise; RELEASE83 §0 carried words likewise; DEVSESS15 D80-01 carried words likewise; PITGATE13 D79-01 carried words likewise; RELEASE82 §0 carried words likewise; STOCKSESS14 D78-01 carried words likewise; RELEASE80 §0 snapshot words likewise; STOCKSESS13 D77-01 carried words likewise; RELEASE79 §0 snapshot words likewise; STOCKREADY13 §0 supporting words likewise; DEVSESS14 D76-01 carried words likewise; PITGATE12 D75-01 carried words likewise; DEVSESS13 D73-01 carried words likewise; PHOTOREC10 D72-01 carried words likewise; PITGATE11 D74-01 carried words likewise.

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
14 leaves unchanged). D82-01 words add no new asset and reword no
leaf; D81-01 carried words likewise; D80-01 carried words likewise; D79-01 carried words likewise; D78-01 carried words likewise; D77-01 carried words likewise; D76-01 carried words likewise; D75-01 carried words likewise; D74-01 carried words likewise; D73-01 carried words likewise; D72-01 carried words likewise; D71-01 carried words likewise; D70-01 carried words likewise; D69-01 carried words likewise; D68-01 carried words likewise; D67-01/D67-02 carried words likewise; D66-01/D65-01 carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (DEVSESS16-closurewords (D82-01 folded) + RELEASE87-snapshot (§0) + RELEASE86-snapshot (§0) + PITGATE14-gatewords (D81-01 carried) + RELEASE85-snapshot (§0 carried) + RELEASE84-snapshot (§0 carried) + RELEASE83-snapshot (§0 carried) + DEVSESS15-closurewords (D80-01 carried) + PITGATE13-gatewords (D79-01 carried) + RELEASE82-snapshot (§0 carried) + STOCKSESS14-closurewords (D78-01 carried) + RELEASE80-snapshot (§0 carried) + STOCKREADY13-snapshot (§0 supporting) + STOCKSESS13-closurewords (D77-01 carried) + RELEASE79-snapshot (§0 carried) + DEVSESS14-closurewords (D76-01 carried) + PITGATE12-gatewords (D75-01 carried) + RELEASE78-snapshot (§0 carried) + DEVSESS1 §§0-6 re-validated DEVSESS13 (D73-01 carried) + PHOTO-INTAKE.md re-validated PHOTOREC10 (D72-01 carried) + PHONE-READY.md re-validated PHONEREADY12 (D71-01 carried) + OUTCOME-AUDIT re-validated OUTCOMERC7 (D70-01 carried) + DEVSESS1 §§0-6 re-validated DEVSESS12 (D69-01 carried) + PITGATE10-gatewords (D68-01 carried) + carried v81 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v81 §6 unchanged
(DEVSESS1 §§0-6 `SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (D82-01 folded §1, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D81-01 carried §1, successor recheck),
RELEASE87 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE86 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there (D80-01 carried §1, successor recheck),
RELEASE85 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE84 snapshot §0 carried (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE83 snapshot §0 carried (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D79-01 carried §1, successor recheck),
RELEASE82 snapshot §0 carried (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`a98e535f2469e7af21b3d5e37414e3c68392b586` there (D78-01 carried §1, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`32c1a8d8a76c0588da8f17704df887df88386cb4` there (D77-01 carried §1, successor recheck),
`STOCK-READY.md` `RUNBOOK-CURRENT` @`a98e535f2469e7af21b3d5e37414e3c68392b586` there (STOCKREADY13 snapshot §0 supporting successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` there (D76-01 carried §1, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D75-01 carried §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`d658c63bb6397e1021b272e12fea61d62c19354b` there (D73-01 carried §1, successor recheck),
`PHOTO-INTAKE.md` `PHOTO-CURRENT` @`093a3ae` there (D72-01 carried §1, successor recheck),
`PHONE-READY.md` `RUNBOOK-CURRENT` @`093a3ae` there (D71-01 carried §1, successor recheck),
`OUTCOME-AUDIT.md` `OUTCOME-CURRENT` there (D70-01 carried §1, successor recheck),
`STOCK-READY.md` `RUNBOOK-CURRENT` @`e2f0f37` there (D67-01 carried §1, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`833de04` there (D67-02 carried §1, successor recheck),
PITGATE10 gate `Flash STOP unchanged:` there (D68-01 carried §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`093a3ae` there (D69-01 carried §1, successor recheck),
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

D82 effects on this whole sequence: DEVSESS16 (D82-01 folded) closure words
only (`SPEC-CURRENT` @c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2, short `c10d4bc`, 0 stale DEVSESS1 core tokens, `Stale count: 0 DEVSESS1 core tokens`,
`No `STALE` DEVSESS1 token to list`, not `SPEC-STALE`, `Execution stays gated (spec-ready ≠ executed)`, stale candidates `is **not` + `present locally yet` ABSENT verbatim, `It is not present locally yet` ABSENT verbatim);
PITGATE14 (D81-01 carried) gate words
only (`Flash STOP unchanged:`, 389B junk, `size=389`, `mtime_ns=1797012606081462440`, parser rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`, `BOOT_bytes` unknown, `67108864` web-only,
`measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there);
RELEASE87 (§0 snapshot only, PRESENT at probe, 28775 B) words only there;
RELEASE86 (§0 snapshot only, PRESENT at probe, 29186 B) words only there;
RELEASE85 (§0 snapshot carried, PRESENT at probe) words only there;
RELEASE84 (§0 snapshot carried, PRESENT at probe) words only there;
RELEASE83 (§0 snapshot carried) words only there;
DEVSESS15 (D80-01 carried) closure words
only (`SPEC-CURRENT` @edfd92234d65c254de5f243a84cb297ac6d8d1f9, short `edfd922`, 0 stale DEVSESS1 core tokens, `Stale count: 0 DEVSESS1 core tokens`,
`No `STALE` DEVSESS1 token to list`, `Execution stays gated (spec-ready ≠ executed)`, stale candidates `is **not` + `present locally yet` ABSENT verbatim, `It is not present locally yet` ABSENT verbatim);
PITGATE13 (D79-01 carried) gate words only there;
RELEASE82 (§0 snapshot carried, PRESENT at probe) words only there;
STOCKSESS14 (D78-01 carried) closure words
only (`SPEC-CURRENT` @a98e535f2469e7af21b3d5e37414e3c68392b586, short `a98e535`, `STALE: 0`, `No STALE token found — nothing to quote verbatim as stale`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):`,
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `need same-package CP+CSC files for 4-slot load`, `user download same-package needed`, `Odin fact (Windows only`, `NO-EVIDENCE`);
RELEASE80 (§0 snapshot carried, PRESENT at v78 probe) words only there;
STOCKREADY13 (§0 snapshot supporting, `RUNBOOK-CURRENT` @a98e535f2469e7af21b3d5e37414e3c68392b586) words only there;
STOCKSESS13 (D77-01 carried) closure words
only (`SPEC-CURRENT` @`32c1a8d8a76c0588da8f17704df887df88386cb4`, short `32c1a8d`, `STALE: 0`, `No STALE token found — nothing to quote verbatim as stale`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`);
RELEASE79 (§0 snapshot carried, PRESENT at v77 probe) words only there;
DEVSESS14 (D76-01 carried) closure words
only (`SPEC-CURRENT` @ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a, 0 stale DEVSESS1 core tokens, `Stale count: 0 DEVSESS1 core tokens`,
`No `STALE` DEVSESS1 token to list`, `Execution stays gated (spec-ready ≠ executed)`, 389B junk,
`size=389`, `mtime_ns=1797012606081462440`, parser rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`, `BOOT_bytes` unknown, `67108864` web-only,
`measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
stale candidates `is **not` + `present locally yet` ABSENT verbatim, `It is not present locally yet` ABSENT verbatim);
PITGATE12 (D75-01 carried) gate words only there;
RELEASE78 (§0 snapshot carried, PRESENT at v76 probe) words only there;
DEVSESS13 (D73-01 carried) closure words
only (`SPEC-CURRENT` @`d658c63bb6397e1021b272e12fea61d62c19354b`, 0 stale DEVSESS1 core tokens, `Stale count: 0 DEVSESS1 core tokens`,
`No STALE DEVSESS1 token to list`, `Execution stays gated (spec-ready ≠ executed)`,
`PHOTO-CURRENT` cross-check, stale candidates `is **not` + `present locally yet` ABSENT live, `It is not present locally yet` ABSENT live);
PHOTOREC10 (D72-01 carried) closure words only (`PHOTO-CURRENT` @`093a3ae`, 0 stale tokens);
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth82.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D82 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D82-01 DEVSESS16 `SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` +
  short `c10d4bc` + 0 stale DEVSESS1 core tokens +
  `Stale count: 0 DEVSESS1 core tokens` +
  `No `STALE` DEVSESS1 token to list` +
  not `SPEC-STALE` +
  `Execution stays gated (spec-ready ≠ executed)` +
  gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` +
  389B junk `size=389` + `mtime_ns=1797012606081462440` + 0 `Entry #` +
  `measured-dump-governs` +
  parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  stale quoted if any `No `STALE` DEVSESS1 token to list` verbatim +
  `## STALE search (verbatim)` +
  `test-devsess16.py` present;
  D81-01/D80-01/D79-01/D78-01/D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01/D67-01/D67-02 carried rows referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS16 fold / RELEASE87 snapshot / RELEASE86 snapshot / PITGATE14 carried
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v81), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH81-AUDIT.md` §5), live bounded checks
  (DEVSESS16 folded tokens live,
  PITGATE14 carried tokens live,
  RELEASE87 snapshot-or-absent printed,
  RELEASE86 snapshot-or-absent printed,
  RELEASE85 snapshot-or-absent printed,
  DEVSESS15 carried tokens live,
  PITGATE13 carried tokens live,
  STOCKSESS14 carried tokens live, DEVSESS14 carried tokens live, PITGATE12 carried tokens live,
  DEVSESS13 carried tokens live, dump 389B, parser sha + rc2, PHOTO form carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth82/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth82/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth82-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth82.py`,
`logs/phase-hangsynth82-*.log`. No git ops, no builds, no QEMU.
