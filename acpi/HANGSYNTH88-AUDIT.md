# HANGSYNTH88-AUDIT — hang ruled-out registry v88 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth88/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth88-*.log`.
Base: `acpi/HANGSYNTH87-AUDIT.md` PRESENT (95427 B, 595 lines at snapshot,
`scripts/test-hangsynth87.py` PRESENT 9520 B, `logs/phase-hangsynth87-*`
count 5, `tmp/phase-hangsynth87` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D87-01 STOCKSESS17
`SPEC-CURRENT` there, closure/gate words there,
flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v87
(carried).
This file is a delta vs v87, not a full registry reprint: no v87 verdict
flips on boot-cause; counts carried unchanged.
v88 delta facts: PITGATE16 PRESENT at snapshot this lane
(8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B,
`logs/phase-pitgate16-*` count 6, `tmp/phase-pitgate16` ABSENT = lane cleaned,
snapshot-or-absent; sibling at project root, not `acpi/`) — folded §1 D88-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
DEVSESS18-carried PRESENT snapshot-or-absent §0 (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B,
`logs/phase-devsess18-*` count 6, `tmp/phase-devsess18` ABSENT = lane cleaned) — carried §0 supporting (closure words only, no edit):
`SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, `Execution stays gated (spec-ready ≠ executed)` there, flash STOP unchanged;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there;
flash STOP unchanged;
RELEASE94 sibling snapshot-or-absent this lane: PRESENT audit at snapshot
(27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B,
`logs/phase-release94-*` count 6 at snapshot,
`tmp/phase-release94` ABSENT at snapshot,
snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v88 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
STOCKSESS17-carried PRESENT snapshot-or-absent §0 (12782 B, 159 lines,
`scripts/test-stocksess17.py` PRESENT 10192 B,
`logs/phase-stocksess17-*` count 5, `tmp/phase-stocksess17` ABSENT = lane cleaned) — carried §1 D87-01 (closure words only, no edit):
`SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
DEVSESS17-carried PRESENT snapshot-or-absent §0 (16921 B, 142 lines,
`scripts/test-devsess17.py` PRESENT 3894 B,
`logs/phase-devsess17-*` count 5, `tmp/phase-devsess17` ABSENT = lane cleaned) — carried §1 D86-01 (closure words only, no edit):
`SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there, `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, flash STOP unchanged;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V88: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5


## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth88-probe.log`):
`acpi/HANGSYNTH87-AUDIT.md` is PRESENT at snapshot (95427 B, 595 lines,
`scripts/test-hangsynth87.py` PRESENT 9520 B, `logs/phase-hangsynth87-*`
count 5, `tmp/phase-hangsynth87` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D87-01 STOCKSESS17-FOLDED,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PITGATE16-AUDIT.md` is PRESENT at snapshot (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B,
`logs/phase-pitgate16-*` count 6, `tmp/phase-pitgate16` ABSENT = lane cleaned, snapshot-or-absent;
folded here D88-01; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`DEVSESS18-AUDIT.md` is PRESENT at snapshot (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B,
`logs/phase-devsess18-*` count 6, `tmp/phase-devsess18` ABSENT = lane cleaned, snapshot-or-absent;
carried here §0 supporting, NOT folded as a new v88 delta row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; flash STOP unchanged.
`RELEASE94-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B at snapshot, `logs/phase-release94-*` count 6 at snapshot, `tmp/phase-release94` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v88 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`DEVSESS17-AUDIT.md` is PRESENT at snapshot (16921 B, 142 lines,
`scripts/test-devsess17.py` PRESENT 3894 B, `logs/phase-devsess17-*`
count 5, `tmp/phase-devsess17` ABSENT = lane cleaned, snapshot-or-absent;
folded here D86-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (short `fd10e1e` there), `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; flash STOP unchanged.
`PITGATE15-AUDIT.md` is PRESENT at snapshot (8795 B, 179 lines,
`scripts/test-pitgate15.py` PRESENT 7412 B, `logs/phase-pitgate15-*`
count 6, `tmp/phase-pitgate15` ABSENT = lane cleaned, snapshot-or-absent;
carried here D85-01, NOT a new v86 delta row; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE91-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27941 B, 176 lines at snapshot, `scripts/test-release91.py` PRESENT 16141 B at snapshot, `logs/phase-release91-*` count 5 at snapshot, `tmp/phase-release91` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v86 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE90-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27835 B, 174 lines at snapshot, `scripts/test-release90.py` PRESENT 16016 B at snapshot, `logs/phase-release90-*` count 5 at snapshot, `tmp/phase-release90` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v86 delta row (carried §0 from v85); chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`STOCKSESS16-AUDIT.md` is PRESENT at snapshot (12951 B, 159 lines,
`scripts/test-stocksess16.py` PRESENT 10676 B, `logs/phase-stocksess16-*`
count 5, `tmp/phase-stocksess16` ABSENT = lane cleaned, snapshot-or-absent;
carried here D84-01, NOT a new v86 delta row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`f126b665e9719c4106ae0d35727b0cf772b92724` there (short `f126b66` there), `STALE: 0` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there; flash STOP unchanged.
`STOCKREADY15-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (9932 B, 137 lines at snapshot, `scripts/test-stockready15.py` PRESENT 9523 B at snapshot, `logs/phase-stockready15-*` count 5 at snapshot, `tmp/phase-stockready15` ABSENT at snapshot, snapshot-or-absent stated; snapshot supporting only here, NOT folded as a v86 delta row (carried §0); verdict `RUNBOOK-CURRENT` there @`81a61ef697866bde912abf4cabe3df993bfe2d26` there (short `81a61ef` there), `STALE: 0` there); flash STOP unchanged.
`RELEASE89-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28834 B, 182 lines at snapshot, `scripts/test-release89.py` PRESENT 16287 B at snapshot, `logs/phase-release89-*` count 3 at snapshot, `tmp/phase-release89` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v86 delta row (carried §0); chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`STOCKSESS15-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (12271 B, 151 lines at snapshot, `scripts/test-stocksess15.py` PRESENT 9605 B at snapshot, `logs/phase-stocksess15-*` count 5 at snapshot, `tmp/phase-stocksess15` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried here D83-01, NOT a new v86 delta row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`de3948362bd730439c2c831342b6714c22606d04` there (short `de39483` there), `STALE: 0` there, closure words only, flash STOP unchanged.
`DEVSESS16-AUDIT.md` is PRESENT at snapshot (19898 B, 161 lines,
`scripts/test-devsess16.py` PRESENT 5536 B, `logs/phase-devsess16-*`
count 6, `tmp/phase-devsess16` ABSENT = lane cleaned, snapshot-or-absent;
carried here D82-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged.
`PITGATE14-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (8674 B, 178 lines at snapshot, `scripts/test-pitgate14.py` PRESENT 7412 B at snapshot, `logs/phase-pitgate14-*` count 6 at snapshot, `tmp/phase-pitgate14` ABSENT at snapshot, snapshot-or-absent stated; carried here D81-01, NOT a new v86 delta row; sibling at project root, not `acpi/`); `Flash STOP unchanged:` there, flash STOP unchanged.
`STOCKSESS17-AUDIT.md` is PRESENT at snapshot (12782 B, 159 lines,
`scripts/test-stocksess17.py` PRESENT 10192 B, `logs/phase-stocksess17-*`
count 5, `tmp/phase-stocksess17` ABSENT = lane cleaned, snapshot-or-absent;
folded here D87-01; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKREADY16-AUDIT.md` is PRESENT at snapshot (8768 B, 118 lines,
`scripts/test-stockready16.py` PRESENT 9051 B, `logs/phase-stockready16-*`
count 5, `tmp/phase-stockready16` ABSENT = lane cleaned, snapshot-or-absent;
carried here §0/§3 supporting, NOT folded as a new v87 delta row; sibling at project root, not `acpi/`) — `RUNBOOK-CURRENT` there @`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` there (short `6ba012e` there), `STALE: 0` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE93-AUDIT.md` sibling snapshot-or-absent: PRESENT audit at snapshot (27452 B, 173 lines at snapshot, `scripts/test-release93.py` ABSENT at snapshot, `logs/phase-release93-*` count 0 at snapshot, `tmp/phase-release93` ABSENT at snapshot, snapshot-or-absent stated; snapshot only here, NOT folded as a v87 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
`RELEASE92-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27897 B, 175 lines at snapshot, `scripts/test-release92.py` PRESENT 16179 B at snapshot, `logs/phase-release92-*` count 5 at snapshot, `tmp/phase-release92` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v87 delta row (carried §0); chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there); flash STOP unchanged.
All other v85 §0 siblings (`RELEASE89-AUDIT.md`/`RELEASE88-AUDIT.md`/`RELEASE87-AUDIT.md`/`RELEASE86-AUDIT.md`/`RELEASE85-AUDIT.md`/`RELEASE84-AUDIT.md`/`RELEASE83-AUDIT.md`/`RELEASE82-AUDIT.md`/`DEVSESS15-AUDIT.md`/`PITGATE13-AUDIT.md`/`STOCKSESS14-AUDIT.md`/`DEVSESS14-AUDIT.md`/`PITGATE12-AUDIT.md`/`DEVSESS13-AUDIT.md`/`PHOTOREC10-AUDIT.md`/`PHONEREADY12-AUDIT.md` and earlier carried rows) are carried here §0 unchanged from
v85 — snapshot tokens as in v85 `acpi/HANGSYNTH85-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH87
itself (base, `acpi/`); DEVSESS18-AUDIT.md is at project root (`DEVSESS18-AUDIT.md`), not `acpi/DEVSESS18-AUDIT.md`; PITGATE16-AUDIT.md likewise at project root; RELEASE94-AUDIT.md likewise at project root; DEVSESS17-AUDIT.md likewise at project root; PITGATE15-AUDIT.md likewise at project root; RELEASE91-AUDIT.md likewise at project root; RELEASE90-AUDIT.md likewise at project root; STOCKSESS16-AUDIT.md likewise at project root. Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH87-AUDIT.md` (base, `acpi/`) | PRESENT (95427 B, 595 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D87-01 STOCKSESS17-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no PITGATE16 fold row at v87 freeze in v87 (PITGATE16 snapshot-only at v87) |
| `PITGATE16-AUDIT.md` (sibling, root) | PRESENT (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B) at snapshot (`logs/phase-pitgate16-*` count 6, `tmp/phase-pitgate16` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D88-01 — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only, flash STOP unchanged |
| `DEVSESS18-AUDIT.md` (sibling, root) | PRESENT (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B) at snapshot (`logs/phase-devsess18-*` count 6, `tmp/phase-devsess18` ABSENT = lane cleaned, snapshot-or-absent; carried §0 supporting, NOT folded as new v88 row) — `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, flash STOP unchanged |
| `RELEASE94-AUDIT.md` (sibling, root) | PRESENT audit (27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B) at snapshot (`logs/phase-release94-*` count 6 at snapshot, `tmp/phase-release94` ABSENT at snapshot, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `STOCKSESS17-AUDIT.md` (sibling, root) | PRESENT (12782 B, 159 lines) at snapshot (`scripts/test-stocksess17.py` PRESENT 10192 B, `logs/phase-stocksess17-*` count 5, `tmp/phase-stocksess17` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D87-01 — `SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, closure words only, flash STOP unchanged |
| `STOCKREADY16-AUDIT.md` (sibling, root) | PRESENT (8768 B, 118 lines) at snapshot (`scripts/test-stockready16.py` PRESENT 9051 B, `logs/phase-stockready16-*` count 5, `tmp/phase-stockready16` ABSENT = lane cleaned, snapshot-or-absent; carried §0/§3 supporting, NOT folded as new v87 row) — `RUNBOOK-CURRENT` there @`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` there (short `6ba012e` there), `STALE: 0` there, flash STOP unchanged |
| `RELEASE93-AUDIT.md` (sibling, root) | PRESENT audit (27452 B, 173 lines) at snapshot (`scripts/test-release93.py` ABSENT at snapshot, `logs/phase-release93-*` count 0 at snapshot, `tmp/phase-release93` ABSENT at snapshot, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE92-AUDIT.md` (sibling, root) | PRESENT (27897 B, 175 lines) at snapshot (`scripts/test-release92.py` PRESENT 16179 B at snapshot, `logs/phase-release92-*` count 5 at snapshot, `tmp/phase-release92` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1 (carried §0)), flash STOP unchanged |
| `DEVSESS17-AUDIT.md` (sibling, root) | PRESENT (16921 B, 142 lines) at snapshot (`scripts/test-devsess17.py` PRESENT 3894 B, `logs/phase-devsess17-*` count 5, `tmp/phase-devsess17` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D86-01 — `SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (short `fd10e1e` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only, flash STOP unchanged |
| `PITGATE15-AUDIT.md` (sibling, root) | PRESENT (8795 B, 179 lines) at snapshot (`scripts/test-pitgate15.py` PRESENT 7412 B, `logs/phase-pitgate15-*` count 6, `tmp/phase-pitgate15` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D85-01, NOT folded as new v86 row) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only, flash STOP unchanged |
| `RELEASE91-AUDIT.md` (sibling, root) | PRESENT (27941 B, 176 lines) at snapshot (`scripts/test-release91.py` PRESENT 16141 B at snapshot, `logs/phase-release91-*` count 5 at snapshot, `tmp/phase-release91` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE90-AUDIT.md` (sibling, root) | PRESENT (27835 B, 174 lines) at snapshot (`scripts/test-release90.py` PRESENT 16016 B at snapshot, `logs/phase-release90-*` count 5 at snapshot, `tmp/phase-release90` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1 (carried §0)), flash STOP unchanged |
| `STOCKSESS16-AUDIT.md` (sibling, root) | PRESENT (12951 B, 159 lines) at snapshot (`scripts/test-stocksess16.py` PRESENT 10676 B, `logs/phase-stocksess16-*` count 5, `tmp/phase-stocksess16` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D84-01, NOT folded as new v86 row) — `SPEC-CURRENT` there @`f126b665e9719c4106ae0d35727b0cf772b92724` there (short `f126b66` there), `STALE: 0` there, closure words only, flash STOP unchanged |
| `STOCKREADY15-AUDIT.md` (sibling, root) | PRESENT (9932 B, 137 lines) at snapshot (`scripts/test-stockready15.py` PRESENT 9523 B, `logs/phase-stockready15-*` count 5, `tmp/phase-stockready15` ABSENT = lane cleaned, snapshot-or-absent; snapshot supporting only here, NOT folded §1) — `RUNBOOK-CURRENT` there @`81a61ef697866bde912abf4cabe3df993bfe2d26` there (short `81a61ef` there), `STALE: 0` there, flash STOP unchanged |
| `RELEASE89-AUDIT.md` (sibling, root) | PRESENT (28834 B, 182 lines) at snapshot (`scripts/test-release89.py` PRESENT 16287 B at snapshot, `logs/phase-release89-*` count 3 at snapshot, `tmp/phase-release89` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `STOCKSESS15-AUDIT.md` (sibling, root) | PRESENT (12271 B, 151 lines) at snapshot (`scripts/test-stocksess15.py` PRESENT 9605 B, `logs/phase-stocksess15-*` count 5, `tmp/phase-stocksess15` ABSENT at snapshot = lane cleaned, snapshot-or-absent; carried §1 D83-01, NOT folded as new v86 row) — `SPEC-CURRENT` there @`de3948362bd730439c2c831342b6714c22606d04` there (short `de39483` there), `STALE: 0` there, closure words only, flash STOP unchanged |
| `DEVSESS16-AUDIT.md` (sibling, root) | PRESENT (19898 B, 161 lines) at snapshot (`scripts/test-devsess16.py` PRESENT 5536 B, `logs/phase-devsess16-*` count 6, `tmp/phase-devsess16` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D82-01 — `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `PITGATE14-AUDIT.md` (sibling, root) | PRESENT (8674 B, 178 lines) at snapshot (`scripts/test-pitgate14.py` PRESENT 7412 B, `logs/phase-pitgate14-*` count 6, `tmp/phase-pitgate14` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D81-01, NOT folded as new v86 row) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |


## 1. Delta table vs v87

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v87; the v88 delta rows add no v87 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; PITGATE16 effect is gate words
only (D88-01, flash STOP unchanged all candidates); STOCKSESS17 carried effect is closure words
only (D87-01 carried, flash STOP unchanged all candidates); DEVSESS17 carried effect is closure words
only (D86-01 carried, flash STOP unchanged all candidates); PITGATE15 carried effect is gate words
only (D85-01 carried, flash STOP unchanged all candidates); STOCKSESS16 carried effect is closure words
only (D84-01 carried, flash STOP unchanged all candidates); STOCKSESS15 carried effect is closure words
only (D83-01 carried, flash STOP unchanged all candidates); DEVSESS16 carried effect is closure words
only (D82-01 carried, flash STOP unchanged all candidates); PITGATE14 carried effect is gate words
only (D81-01 carried, flash STOP unchanged all candidates); earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D88-01 | PITGATE16 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE16 not folded at v87, no PITGATE16 delta row at v87 | PITGATE16-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | `PITGATE16-AUDIT.md` PRESENT (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B, `logs/phase-pitgate16-*` count 6 at snapshot, `tmp/phase-pitgate16` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there, no verdict flip there; DEVSESS18 supporting words there (`DEVSESS18-AUDIT.md` PRESENT 16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B there at snapshot here, `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, snapshot §0 supporting only here, NOT folded separate v88 row there); RELEASE94 snapshot words there (`RELEASE94-AUDIT.md` PRESENT audit 27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B there at snapshot here, `logs/phase-release94-*` count 6 at snapshot, `tmp/phase-release94` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v88 row there); STOCKSESS17 carried words supporting there (`STOCKSESS17-AUDIT.md` PRESENT 12782 B 159 lines there at snapshot here, `SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, carried §1 D87-01 here, NOT folded separate v88 row there originally); DEVSESS17 carried words supporting there (`DEVSESS17-AUDIT.md` PRESENT 16921 B 142 lines there at snapshot here, `SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (short `fd10e1e` there), `Stale count: 0 DEVSESS1 core tokens` there, carried §1 D86-01 here, NOT folded separate v88 row there originally); PITGATE16 effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by PITGATE16 lane there (`scripts/test-pitgate16.py` added by PITGATE16 lane, corroborates D88-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate16.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D87-01 | STOCKSESS17 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS17 not folded at v86, no STOCKSESS17 delta row at v86 | STOCKSESS17-FOLDED-SPEC-CURRENT-D89975F-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS17-AUDIT.md` PRESENT (12782 B, 159 lines at snapshot, `scripts/test-stocksess17.py` PRESENT 10192 B, `logs/phase-stocksess17-*` count 5 at snapshot, `tmp/phase-stocksess17` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, not `SPEC-STALE` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `DL_CP_CSC_DXB1_COUNT=0` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; STOCKREADY16 supporting words there (`STOCKREADY16-AUDIT.md` PRESENT 8768 B 118 lines there at snapshot here, `scripts/test-stockready16.py` PRESENT 9051 B, `RUNBOOK-CURRENT` there @`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` there (short `6ba012e` there), `STALE: 0` there, snapshot §0/§3 supporting only here, NOT folded separate v87 row there); RELEASE93 snapshot words there (`RELEASE93-AUDIT.md` PRESENT audit 27452 B 173 lines there at snapshot here, `scripts/test-release93.py` ABSENT at snapshot, `logs/phase-release93-*` count 0 at snapshot, `tmp/phase-release93` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v87 row there); RELEASE92 carried snapshot words there (`RELEASE92-AUDIT.md` PRESENT 27897 B 175 lines there at snapshot here, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, snapshot §0 only here, NOT folded separate v87 row there); DEVSESS17 carried words supporting there (`DEVSESS17-AUDIT.md` PRESENT 16921 B 142 lines there at snapshot here, `SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (short `fd10e1e` there), `Stale count: 0 DEVSESS1 core tokens` there, carried §1 D86-01 here, NOT folded separate v87 row there originally); STOCKSESS17 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by STOCKSESS17 lane there (`scripts/test-stocksess17.py` added by STOCKSESS17 lane, corroborates D87-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess17.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D86-01 | DEVSESS17 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS17 snapshot-only at v85, no DEVSESS17 delta row at v85 | DEVSESS17-FOLDED-SPEC-CURRENT-FD10E1E-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS17-AUDIT.md` PRESENT (16921 B, 142 lines at snapshot, `scripts/test-devsess17.py` PRESENT 3894 B, `logs/phase-devsess17-*` count 5 at snapshot, `tmp/phase-devsess17` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (short `fd10e1e` there), 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there, no verdict flip there; PITGATE15 carried words supporting there (`PITGATE15-AUDIT.md` PRESENT 8795 B 179 lines there at snapshot here, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, carried §1 D85-01 here, NOT folded separate v86 row there originally); RELEASE91 snapshot words there (`RELEASE91-AUDIT.md` PRESENT 27941 B 176 lines there at snapshot here, `scripts/test-release91.py` PRESENT 16141 B at snapshot, `logs/phase-release91-*` count 5 at snapshot, `tmp/phase-release91` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v86 row there); RELEASE90 carried snapshot words there (`RELEASE90-AUDIT.md` PRESENT 27835 B 174 lines there at snapshot here, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, snapshot §0 only here, NOT folded separate v86 row there); STOCKSESS16 carried words supporting there (`STOCKSESS16-AUDIT.md` PRESENT 12951 B 159 lines there at snapshot here, `SPEC-CURRENT` there @`f126b665e9719c4106ae0d35727b0cf772b92724` there (short `f126b66` there), `STALE: 0` there, carried §1 D84-01 here, NOT folded separate v86 row there originally); DEVSESS17 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by DEVSESS17 lane there (`scripts/test-devsess17.py` added by DEVSESS17 lane, corroborates D86-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess17.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D85-01 | PITGATE15 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE15 not folded at v84, no PITGATE15 delta row at v84 | PITGATE15-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | `PITGATE15-AUDIT.md` PRESENT (8795 B, 179 lines at snapshot, `scripts/test-pitgate15.py` PRESENT 7412 B, `logs/phase-pitgate15-*` count 6 at snapshot, `tmp/phase-pitgate15` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there, no verdict flip there; DEVSESS17 now-folded words supporting there (`DEVSESS17-AUDIT.md` PRESENT 16921 B 142 lines there at snapshot here, `SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (short `fd10e1e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, folded §1 D86-01 here, NOT folded separate v85 row there originally); RELEASE90 snapshot words there (`RELEASE90-AUDIT.md` PRESENT 27835 B 174 lines there at snapshot here, `scripts/test-release90.py` PRESENT 16016 B at snapshot, `logs/phase-release90-*` count 5 at snapshot, `tmp/phase-release90` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v85 row there); STOCKSESS16 carried words supporting there (`STOCKSESS16-AUDIT.md` PRESENT 12951 B 159 lines there at snapshot here, `SPEC-CURRENT` there @`f126b665e9719c4106ae0d35727b0cf772b92724` there (short `f126b66` there), `STALE: 0` there, carried §1 D84-01 here, NOT folded separate v85 row there originally); PITGATE14 carried words supporting there (`PITGATE14-AUDIT.md` PRESENT 8674 B 178 lines there at snapshot here, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D81-01 here, NOT folded separate v85 row there originally); PITGATE15 effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by PITGATE15 lane there (`scripts/test-pitgate15.py` added by PITGATE15 lane, corroborates D85-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate15.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D84-01 | STOCKSESS16 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS16 not folded at v83, no STOCKSESS16 delta row at v83 | STOCKSESS16-FOLDED-SPEC-CURRENT-F126B66-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS16-AUDIT.md` PRESENT (12951 B, 159 lines at snapshot, `scripts/test-stocksess16.py` PRESENT 10676 B, `logs/phase-stocksess16-*` count 5 at snapshot, `tmp/phase-stocksess16` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`f126b665e9719c4106ae0d35727b0cf772b92724` there (short `f126b66` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, not `SPEC-STALE` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `DL_CP_CSC_DXB1_COUNT=0` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; STOCKREADY15 snapshot words supporting there (`STOCKREADY15-AUDIT.md` PRESENT 9932 B 137 lines there at snapshot here, `RUNBOOK-CURRENT` there @`81a61ef697866bde912abf4cabe3df993bfe2d26` there (short `81a61ef` there), `STALE: 0` there, `SPEC-CURRENT` cross-check there @`f126b66` there via STOCKSESS16, snapshot §0 only here, NOT folded separate v84 row there); RELEASE89 snapshot words there (`RELEASE89-AUDIT.md` PRESENT 28834 B 182 lines there at snapshot here, `scripts/test-release89.py` PRESENT 16287 B at snapshot, `logs/phase-release89-*` count 3 at snapshot, `tmp/phase-release89` ABSENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v84 row there); STOCKSESS15 carried words supporting there (`STOCKSESS15-AUDIT.md` PRESENT 12271 B 151 lines there at snapshot here, `SPEC-CURRENT` there @`de3948362bd730439c2c831342b6714c22606d04` there (short `de39483` there), `STALE: 0` there, carried §1 D83-01 here, NOT folded separate v84 row there originally); DEVSESS16 carried words supporting there (`DEVSESS16-AUDIT.md` PRESENT 19898 B 161 lines there at snapshot here, `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there, carried §1 D82-01 here, NOT folded separate v84 row there originally); PITGATE14 carried words supporting there (`PITGATE14-AUDIT.md` PRESENT 8674 B 178 lines there at snapshot here, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D81-01 here, NOT folded separate v84 row there originally); STOCKSESS16 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by STOCKSESS16 lane there (`scripts/test-stocksess16.py` added by STOCKSESS16 lane, corroborates D84-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess16.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D83-01 | STOCKSESS15 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS15 not folded at v82, no STOCKSESS15 delta row at v82 | STOCKSESS15-FOLDED-SPEC-CURRENT-DE39483-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS15-AUDIT.md` PRESENT (12271 B, 151 lines at snapshot, `scripts/test-stocksess15.py` PRESENT 9605 B, `logs/phase-stocksess15-*` count 5 at snapshot, `tmp/phase-stocksess15` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`de3948362bd730439c2c831342b6714c22606d04` there (short `de39483` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, not `SPEC-STALE` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `DL_CP_CSC_DXB1_COUNT=0` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; STOCKREADY15 snapshot words supporting there (`STOCKREADY15-AUDIT.md` PRESENT 9932 B 137 lines there at snapshot here, `RUNBOOK-CURRENT` there @`81a61ef697866bde912abf4cabe3df993bfe2d26` there (short `81a61ef` there), `STALE: 0` there, `SPEC-CURRENT` cross-check there @`de39483` there, snapshot §0 only here, NOT folded separate v83 row there); RELEASE88 snapshot words there (`RELEASE88-AUDIT.md` PRESENT 26886 B 168 lines there at snapshot here, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v83 row there); DEVSESS16 carried words supporting there (`DEVSESS16-AUDIT.md` PRESENT 19898 B 161 lines there at snapshot here, `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (short `c10d4bc` there), 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there, carried §1 D82-01 here, NOT folded separate v83 row there originally); PITGATE14 carried words supporting there (`PITGATE14-AUDIT.md` PRESENT 8674 B 178 lines there at snapshot here, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D81-01 here, NOT folded separate v83 row there originally); STOCKSESS15 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by STOCKSESS15 lane there (`scripts/test-stocksess15.py` added by STOCKSESS15 lane, corroborates D83-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess15.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D82-01 | DEVSESS16 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS16 snapshot-only at v81, no DEVSESS16 delta row at v81 | DEVSESS16-FOLDED-SPEC-CURRENT-C10D4BC-STALE0-FLASH-STOP-UNCHANGED | carried §1 D82-01 from v83 unchanged (see v83 §1 D82-01 verbatim there): `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there, not `SPEC-STALE` there, 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D81-01 | PITGATE14 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE14 snapshot-only at v80, no PITGATE14 delta row at v80 | PITGATE14-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D81-01 from v83 unchanged (see v83 §1 D81-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D80-01 | DEVSESS15 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS15 snapshot-only at v79, no DEVSESS15 delta row at v79 | DEVSESS15-FOLDED-SPEC-CURRENT-EDFD922-STALE0-FLASH-STOP-UNCHANGED | carried §1 D80-01 from v83 unchanged (see v83 §1 D80-01 verbatim there): `SPEC-CURRENT` there @`edfd92234d65c254de5f243a84cb297ac6d8d1f9` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D79-01 | PITGATE13 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | no PITGATE13 delta row at v78 | PITGATE13-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D79-01 from v83 unchanged (see v83 §1 D79-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D78-01 | STOCKSESS14 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | no STOCKSESS14 delta row at v77 | STOCKSESS14-FOLDED-SPEC-CURRENT-A98E535-STALE0-FLASH-STOP-UNCHANGED | carried §1 D78-01 from v83 unchanged (see v83 §1 D78-01 verbatim there): `SPEC-CURRENT` there @`a98e535f2469e7af21b3d5e37414e3c68392b586` there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D77-01 | STOCKSESS13 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | no STOCKSESS13 delta row at v76 | STOCKSESS13-FOLDED-SPEC-CURRENT-32C1A8D-STALE0-FLASH-STOP-UNCHANGED | carried §1 D77-01 from v83 unchanged (see v83 §1 D77-01 verbatim there): `SPEC-CURRENT` there @`32c1a8d8a76c0588da8f17704df887df88386cb4` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D76-01 | DEVSESS14 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS14 snapshot-only at v75, no DEVSESS14 delta row at v75 | DEVSESS14-FOLDED-SPEC-CURRENT-EE07A9B-STALE0-FLASH-STOP-UNCHANGED | carried §1 D76-01 from v83 unchanged (see v83 §1 D76-01 verbatim there): `SPEC-CURRENT` there @`ee07a9ba0b0383d7fccb56ba4f691f6b29c7f25a` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D75-01 | PITGATE12 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE12 snapshot-only at v74, no PITGATE12 delta row at v74 | PITGATE12-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D75-01 from v83 unchanged (see v83 §1 D75-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D74-01 | PITGATE11 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE11 snapshot-only at v73, no PITGATE11 delta row at v73 | PITGATE11-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D74-01 from v83 unchanged (see v83 §1 D74-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D73-01 | DEVSESS13 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS13 snapshot-only at v72, no DEVSESS13 delta row at v72 | DEVSESS13-FOLDED-SPEC-CURRENT-D658C63-STALE0-FLASH-STOP-UNCHANGED | carried §1 D73-01 from v83 unchanged (see v83 §1 D73-01 verbatim there): `SPEC-CURRENT` there @`d658c63bb6397e1021b272e12fea61d62c19354b` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D72-01 | PHOTOREC10 PHOTO-INTAKE.md re-validation at probe HEAD (closure words only, flash STOP unchanged all) | PHOTOREC10 snapshot-only at v71, no PHOTOREC10 delta row at v71 | PHOTOREC10-FOLDED-PHOTO-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D72-01 from v83 unchanged (see v83 §1 D72-01 verbatim there): `PHOTO-CURRENT` there, 0 stale tokens there, `PHOTO-INTAKE.md` 48 lines there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D71-01 | PHONEREADY12 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY12 snapshot-only at v70, no PHONEREADY12 delta row at v70 | PHONEREADY12-FOLDED-RUNBOOK-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D71-01 from v83 unchanged (see v83 §1 D71-01 verbatim there): `RUNBOOK-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, STALE list empty there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D70-01 | OUTCOMERC7 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC7 snapshot-only at v69, no OUTCOMERC7 delta row at v69 | OUTCOMERC7-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D70-01 from v83 unchanged (see v83 §1 D70-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D69-01 | DEVSESS12 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS12 snapshot-only at v68, no DEVSESS12 delta row at v68 | DEVSESS12-FOLDED-SPEC-CURRENT-093A3AE-STALE0-FLASH-STOP-UNCHANGED | carried §1 D69-01 from v83 unchanged (see v83 §1 D69-01 verbatim there): `SPEC-CURRENT` there @`093a3aec29c966d0f660da13fcca2df228e27078` there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D68-01 | PITGATE10 PIT dump gate refresh (gate words only, flash STOP unchanged all) | PITGATE10 not folded at v67, no PITGATE10 delta row at v67 | PITGATE10-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D68-01 from v83 unchanged (see v83 §1 D68-01 verbatim there): `Flash STOP unchanged:` there, 389B junk there, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D67-01 | STOCKREADY10 STOCK-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKREADY10 not folded at v66, no STOCKREADY10 delta row at v66 | STOCKREADY10-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | carried §1 D67-01 from v83 unchanged (see v83 §1 D67-01 verbatim there): `RUNBOOK-CURRENT` there @`e2f0f37` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D67-02 | STOCKSESS11 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS11 not folded at v66, no STOCKSESS11 delta row at v66 | STOCKSESS11-FOLDED-SPEC-CURRENT-833DE04-STALE0-FLASH-STOP-UNCHANGED | carried §1 D67-02 from v83 unchanged (see v83 §1 D67-02 verbatim there): `SPEC-CURRENT` there @`833de04` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D66-01 | PHONEREADY11 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY11 not folded at v65, no PHONEREADY11 delta row at v65 | PHONEREADY11-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | carried §1 D66-01 from v83 unchanged (see v83 §1 D66-01 verbatim there): `RUNBOOK-CURRENT` there @`e2f0f37` there, STALE list empty there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |
| D65-01 | OUTCOMERC6 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC6 carried §0/§6 at v64, no OUTCOMERC6 delta row at v64 | OUTCOMERC6-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D65-01 from v83 unchanged (see v83 §1 D65-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there; boot-cause NONE; flash STOP unchanged; device effect: none; superseded as v86 delta wording by D86-01 closure row above, substance unchanged |

Notes: PITGATE16 (D88-01 folded) is the gate-words successor to PITGATE15
carried at v87 (D85-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
STOCKSESS17 (D87-01 carried) is the closure-words successor to STOCKSESS16 carried at v86 (D84-01 carried): `SPEC-CURRENT` @`d89975f1b3abdb7c7eabf63c33137f122be85991`, `STALE: 0`, CP/CSC absent 2/4, STOP until supplied — closure words only, not a fresh dump, not flash-GO.
DEVSESS17 (D86-01 carried) is the closure-words successor to DEVSESS16 carried at v85 (D82-01 carried): `SPEC-CURRENT` @`fd10e1ea54a120cda0bdddc00d653707e3d911b4`, 0 stale DEVSESS1 core tokens, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE15 (D85-01 carried) is the gate-words successor to PITGATE14
carried at v84 (D81-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
DEVSESS17 (D86-01 folded, `SPEC-CURRENT` @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there) is folded §1 here; RELEASE91 (§0 snapshot only, PRESENT at snapshot, `tmp/phase-release91` ABSENT at snapshot = lane cleaned, `logs/phase-release91-*` count 5 at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there) folds no separate v86
row here; successor lanes recheck.
RELEASE90 (§0 snapshot only, PRESENT at snapshot, `tmp/phase-release90` ABSENT
at snapshot = lane cleaned, `logs/phase-release90-*` count 5 at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there) folds no separate v86
row here; successor lanes recheck.
STOCKSESS16 (D84-01 carried) is the closure-words predecessor carried at v85: `SPEC-CURRENT` @`f126b665e9719c4106ae0d35727b0cf772b92724`, `STALE: 0`, CP/CSC absent 2/4, STOP until supplied — closure words only, not a fresh dump, not flash-GO.
STOCKREADY15 (§0 snapshot supporting, `RUNBOOK-CURRENT` @`81a61ef697866bde912abf4cabe3df993bfe2d26` there) folds no separate v86
row here; successor lanes recheck.
RELEASE89 (§0 snapshot only, PRESENT at snapshot, `tmp/phase-release89` ABSENT
at snapshot = lane cleaned, `logs/phase-release89-*` count 3 at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there) folds no separate v86
row here; successor lanes recheck.
STOCKSESS15 (D83-01 carried) is the closure-words predecessor carried at v84: `SPEC-CURRENT` @`de3948362bd730439c2c831342b6714c22606d04`, `STALE: 0`, CP/CSC absent 2/4, STOP until supplied — closure words only, not a fresh dump, not flash-GO.
DEVSESS16 (D82-01 carried) is the closure-words successor to DEVSESS15
carried at v83 (D80-01 carried): `SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2`, 0 stale DEVSESS1 core tokens, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE14 (D81-01 carried) is the gate-words successor to PITGATE13
carried at v83 (D79-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
Flash STOP unchanged on the D88-01 row (gate words, measured pit-parse gate governs) and on the D87-01 carried row (closure words, measured pit-parse gate governs) and on the D86-01 carried row (closure words, measured pit-parse gate governs) and on the D85-01 carried row (measured pit-parse
gate governs, not doc/harness wording) and on D84-01 carried/D83-01/D82-01/D81-01/D80-01/D79-01/D78-01/D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01 carried rows, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D88-01/D85-01 carried/D81-01 carried/D79-01 carried/D75-01 carried/D74-01 carried/D68-01 carried; closure/stale words only on D86-01/D84-01 carried/D83-01 carried/D82-01 carried/D80-01 carried/D78-01 carried/D77-01 carried/D76-01 carried/D73-01 carried/D72-01/D71-01/D70-01/D69-01; stale quoted if any (DEVSESS17 D86-01): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there; stale quoted if any (STOCKSESS16 D84-01): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (STOCKSESS15 D83-01 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS16 D82-01 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `is **not` + `present locally yet` ABSENT there, `It is not present locally yet` ABSENT there, no live-stale DEVSESS1 core token there; stale quoted if any (PITGATE14 D81-01 carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there. stale quoted if any (PITGATE15 D85-01): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS16 D84-01 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there. stale quoted if any (PITGATE16 D88-01): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (DEVSESS18 §0 supporting): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
PITGATE16-folded-v88 (§1 D88-01) / DEVSESS18-snapshot (§0 supporting) / RELEASE94-snapshot (§0) / STOCKSESS17-folded-v87 (§1 D87-01 carried) / DEVSESS17-folded-v86 (§1 D86-01 carried) / PITGATE15-folded-v85 (§1 D85-01 carried) / RELEASE91-snapshot (§0) / RELEASE90-snapshot (§0) / STOCKSESS16-folded-v84 (§1 D84-01 carried) / STOCKREADY15-snapshot (§0 supporting) / RELEASE89-snapshot (§0) / STOCKSESS15-folded-v83 (§1 D83-01 carried) / DEVSESS16-folded-v82 (§1 D82-01 carried) / PITGATE14-folded-v81 (§1 D81-01 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v88 health sweeps (carried
from v87/v86/v85/v84/v83 §1a, no change — PITGATE16-folded-v88 (D88-01) / DEVSESS18-snapshot (§0 supporting) / RELEASE94-snapshot (§0) / STOCKSESS17-folded-v87 (D87-01 carried) /
DEVSESS17-folded-v86 (D86-01 carried) /
PITGATE15-folded-v85 (D85-01 carried) /
RELEASE91-snapshot (§0) /
RELEASE90-snapshot (§0) /
STOCKSESS16-folded-v84 (D84-01 carried) /
STOCKREADY15-snapshot (§0 supporting) /
RELEASE89-snapshot (§0) /
STOCKSESS15-folded-v83 (D83-01 carried) /
DEVSESS16-folded-v82 (D82-01 carried) /
PITGATE14-folded-v81 (D81-01 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PITGATE16 disposition (D88-01 folded) likewise adds no harness to either set
(`scripts/test-pitgate16.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate16.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS18 disposition (§0 snapshot supporting) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-devsess18.py` PRESENT 3949 B at snapshot, `test-devsess18.py` is not in the obsolete-4 set).
RELEASE94 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release94.py` PRESENT at snapshot, `test-release94.py` is not in the obsolete-4 set).
STOCKSESS17 disposition (D87-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess17.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess17.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKREADY16 disposition (§0 snapshot supporting) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-stockready16.py` PRESENT 9051 B at snapshot, `test-stockready16.py` is not in the obsolete-4 set).
RELEASE93 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release93.py` ABSENT at snapshot, `test-release93.py` is not in the obsolete-4 set).
RELEASE92 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release92.py` PRESENT 16179 B at snapshot, `test-release92.py` is not in the obsolete-4 set).
DEVSESS17 disposition (D86-01 carried) likewise adds no harness to either set
(`scripts/test-devsess17.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-devsess17.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE15 disposition (D85-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate15.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate15.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE91 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release91.py` PRESENT 16141 B at snapshot, `test-release91.py` is not in the obsolete-4 set).
RELEASE90 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release90.py` PRESENT 16016 B at snapshot, `test-release90.py` is not in the obsolete-4 set).
STOCKSESS16 disposition (D84-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess16.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess16.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS15 disposition (D83-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess15.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess15.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKREADY15 disposition (§0 snapshot supporting) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-stockready15.py` PRESENT 9523 B at snapshot, `test-stockready15.py` is not in the obsolete-4 set).
RELEASE89 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release89.py` PRESENT 16287 B at snapshot, `test-release89.py` is not in the obsolete-4 set).
Obsolete set updated exact list (v88):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no PITGATE16 file in set, no DEVSESS18 file in set, no RELEASE94 file in set, no STOCKSESS17 file in set, no RELEASE93 file in set, no RELEASE92 file in set, no STOCKREADY16 file in set, no DEVSESS17 file in set, no RELEASE91 file in set, no PITGATE15 file in set, no RELEASE90 file in set, no STOCKSESS16 file in set, no STOCKSESS15 file in set, no STOCKREADY15 file in set, no RELEASE89 file in set, no DEVSESS16 file in set, no RELEASE87 file in set, no PITGATE14 file in set) — unchanged by PITGATE16-folded-v88 / DEVSESS18-snapshot / RELEASE94-snapshot / STOCKSESS17-folded-v87-carried / DEVSESS17-folded-v86-carried / RELEASE93-snapshot / RELEASE92-snapshot / STOCKREADY16-snapshot / PITGATE15-folded-v85-carried / RELEASE91-snapshot / RELEASE90-snapshot / STOCKSESS16-folded-v84-carried / STOCKREADY15-snapshot / RELEASE89-snapshot / STOCKSESS15-folded-v83-carried / DEVSESS16-folded-v82-carried / PITGATE14-folded-v81-carried.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v87 (`READINESS-CHAIN: PASS-L5`, v87 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PITGATE16 (D88-01 folded, gate words only) folds no chain link; DEVSESS18 (§0 snapshot supporting, closure words only) folds no chain link here; RELEASE94 (§0 snapshot only) folds no chain link here; STOCKSESS17 (D87-01 carried, closure words only) folds no chain link; DEVSESS17 (D86-01 carried, closure words only) folds no chain link; RELEASE93 (§0 snapshot only) folds no chain link here; RELEASE92 (§0 snapshot only) folds no chain link here; STOCKREADY16 (§0 snapshot supporting) folds no chain link here; PITGATE15 (D85-01 carried, gate words only) folds no chain link; RELEASE91 (§0 snapshot only) folds no chain link here; RELEASE90 (§0 snapshot only) folds no chain link here; STOCKSESS16 (D84-01 carried, closure words only) folds no chain link; STOCKREADY15 (§0 snapshot supporting) folds no chain link here; RELEASE89 (§0 snapshot only) folds no chain link here; STOCKSESS15 (D83-01 carried, closure words only) folds no chain link; DEVSESS16 (D82-01 carried, closure words only) folds no chain link; PITGATE14 (D81-01 carried, gate words only) folds no chain link;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v87), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D88-01 is gate words; D87-01/D86-01 carried are closure words; D85-01/D84-01/D83-01/D82-01/D81-01 carried are closure/gate words).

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

PITGATE16 effect on this gate (D88-01 folded, gate words only):
`PITGATE16-AUDIT.md` PRESENT at snapshot here (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE16): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

DEVSESS18 effect on this gate (§0 snapshot supporting, not folded):
snapshot words only — PRESENT at snapshot here (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B),
`scripts/test-devsess18.py` PRESENT 3949 B at snapshot, `tmp/phase-devsess18` ABSENT at snapshot = lane cleaned,
`SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (short `bab4323`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.
Stale quoted if any (DEVSESS18): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there.

RELEASE94 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B at snapshot),
`scripts/test-release94.py` PRESENT at snapshot, `tmp/phase-release94` ABSENT at snapshot, `logs/phase-release94-*` count 6 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

PITGATE15 effect on this gate (D85-01 carried, gate words only):
`PITGATE15-AUDIT.md` PRESENT at snapshot here (8795 B, 179 lines), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE15): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

DEVSESS17 effect on this gate (D86-01 folded, closure words only):
`DEVSESS17-AUDIT.md` PRESENT at snapshot here (16921 B, 142 lines),
`scripts/test-devsess17.py` PRESENT 3894 B at snapshot, `tmp/phase-devsess17` ABSENT at snapshot = lane cleaned,
`SPEC-CURRENT` there @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` (short `fd10e1e`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

STOCKSESS17 effect on this gate (D87-01 folded, closure words only):
`STOCKSESS17-AUDIT.md` PRESENT at snapshot here (12782 B, 159 lines),
`scripts/test-stocksess17.py` PRESENT 10192 B at snapshot, `tmp/phase-stocksess17` ABSENT at snapshot = lane cleaned,
`SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` (short `d89975f`) there, `STALE: 0` there,
`No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS17): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, not a live-stale STOCKSESS1 token there.

STOCKREADY16 effect on this gate (§0 snapshot supporting, not folded):
snapshot words only — PRESENT at snapshot here (8768 B, 118 lines),
`scripts/test-stockready16.py` PRESENT 9051 B at snapshot, `tmp/phase-stockready16` ABSENT at snapshot = lane cleaned,
`RUNBOOK-CURRENT` there @`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (short `6ba012e`) there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, both `≤ BOOT` gates there, no gate flip asserted by this snapshot. Flash STOP unchanged.
Stale quoted if any (STOCKREADY16): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, nothing live-stale to quote verbatim there.

RELEASE93 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (27452 B, 173 lines at snapshot),
`scripts/test-release93.py` ABSENT at snapshot, `tmp/phase-release93` ABSENT at snapshot, `logs/phase-release93-*` count 0 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE92 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at snapshot here (27897 B, 175 lines at snapshot),
`scripts/test-release92.py` PRESENT 16179 B at snapshot, `tmp/phase-release92` ABSENT at snapshot = lane cleaned, `logs/phase-release92-*` count 5 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE91 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at snapshot here (27941 B, 176 lines at snapshot),
`scripts/test-release91.py` PRESENT 16141 B at snapshot, `tmp/phase-release91` ABSENT at snapshot = lane cleaned, `logs/phase-release91-*` count 5 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE90 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at snapshot here (27835 B, 174 lines at snapshot),
`scripts/test-release90.py` PRESENT 16016 B at snapshot, `tmp/phase-release90` ABSENT at snapshot = lane cleaned, `logs/phase-release90-*` count 5 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

STOCKSESS16 effect on this gate (D84-01 carried, closure words only):
`STOCKSESS16-AUDIT.md` PRESENT at snapshot here (12951 B, 159 lines), `SPEC-CURRENT` there @`f126b665e9719c4106ae0d35727b0cf772b92724` (short `f126b66`) there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS16): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, not a live-stale STOCKSESS1 token there.

STOCKSESS15 effect on this gate (D83-01 carried, closure words only):
`STOCKSESS15-AUDIT.md` PRESENT at snapshot here (12271 B, 151 lines), `SPEC-CURRENT` there @`de3948362bd730439c2c831342b6714c22606d04` (short `de39483`) there, `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS15 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there, not a live-stale STOCKSESS1 token there.

STOCKREADY15 effect on this gate (§0 snapshot supporting, not folded):
snapshot words only — PRESENT at snapshot here (9932 B, 137 lines),
`scripts/test-stockready15.py` PRESENT 9523 B at snapshot, `tmp/phase-stockready15` ABSENT at snapshot = lane cleaned,
`RUNBOOK-CURRENT` there @`81a61ef697866bde912abf4cabe3df993bfe2d26` (short `81a61ef`) there, `STALE: 0` there, `SPEC-CURRENT` cross-check there @`de3948362bd730439c2c831342b6714c22606d04` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, both `≤ BOOT` gates there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE89 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at snapshot here (28834 B, 182 lines at snapshot),
`scripts/test-release89.py` PRESENT 16287 B at snapshot, `tmp/phase-release89` ABSENT at snapshot = lane cleaned, `logs/phase-release89-*` count 3 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

DEVSESS16 effect on this gate (D82-01 carried, closure words only):
`DEVSESS16-AUDIT.md` PRESENT at snapshot here (19898 B, 161 lines), `SPEC-CURRENT` there @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` (short `c10d4bc`) there, 0 stale DEVSESS1 core tokens there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS16 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, not a live-stale DEVSESS1 core token there.

PITGATE14 effect on this gate (D81-01 carried, gate words only):
`PITGATE14-AUDIT.md` PRESENT at snapshot (8674 B, 178 lines), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE14 carried): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

Carried gate words unchanged in substance (v87 §3 carried + D88-01/D86-01/D85-01): PITGATE16
D88-01 folded (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
DEVSESS18-snapshot (PRESENT at snapshot there, `SPEC-CURRENT` @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there) /
RELEASE94-snapshot (PRESENT at snapshot there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
DEVSESS17
D86-01 folded (`SPEC-CURRENT` @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there, `Stale count: 0 DEVSESS1 core tokens` there) /
RELEASE91-snapshot (PRESENT at snapshot there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
PITGATE15
D85-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
RELEASE90-snapshot (PRESENT at snapshot there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
STOCKSESS16
D84-01 carried (`SPEC-CURRENT` @`f126b665e9719c4106ae0d35727b0cf772b92724` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) /
STOCKSESS15 D83-01 carried (`SPEC-CURRENT` @`de3948362bd730439c2c831342b6714c22606d04` there, `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there) /
STOCKREADY15-snapshot (PRESENT at snapshot there, `RUNBOOK-CURRENT` @`81a61ef697866bde912abf4cabe3df993bfe2d26` there) /
RELEASE89-snapshot (PRESENT at snapshot there, chain `READINESS-CHAIN: PRESENT-L1-L5` there) /
DEVSESS16
D82-01 carried (`SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there, 0 stale DEVSESS1 core tokens there, execution gated there) /
PITGATE14
D81-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) —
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

## 4. Live residuals v88 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V88: 4 (was LIVE-RESIDUALS-V87: 4 at v87) — order CONFIRMED same as v87 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v88
delta row is a gate-words fact (D88-01 PITGATE16), with
boot-cause NONE and device effect none; D82-01/D81-01/D80-01/D79-01/D78-01/D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01/D67-01/D67-02/D66-01/D65-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v88 row supplies photo text; PITGATE16 words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), DEVSESS18 snapshot words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), RELEASE94 snapshot words are snapshot words only (chain there), STOCKSESS17 carried words are closure words only (`SPEC-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), DEVSESS17 carried words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE15 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), RELEASE91 snapshot words are snapshot words only (chain there), RELEASE90 snapshot words are snapshot words only (chain there), STOCKSESS16 carried words are closure words only (`SPEC-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), STOCKREADY15 snapshot words are snapshot words only (`RUNBOOK-CURRENT` there), RELEASE89 snapshot words are snapshot words only (chain there), STOCKSESS15 carried words are closure words only (`SPEC-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), DEVSESS16 carried words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE14 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v88 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE16 gate words (D88-01 folded) plus DEVSESS18 snapshot words (§0 supporting) plus RELEASE94 snapshot words (§0) plus STOCKSESS17 closure words (D87-01 carried) plus DEVSESS17 closure words (D86-01 carried) plus PITGATE15 gate words (D85-01 carried) plus RELEASE91 snapshot words (§0) plus RELEASE90 snapshot words (§0) plus STOCKSESS16 closure words (D84-01 carried) plus STOCKREADY15 snapshot words (§0 supporting) plus RELEASE89 snapshot words (§0) plus STOCKSESS15 closure words (D83-01 carried) plus DEVSESS16 closure words (D82-01 carried) plus PITGATE14 gate words (D81-01 carried) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v88 row adds margin evidence, no rank change without photo.

## 5. Decision tree v88 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v87 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH87-AUDIT.md` §5 (noted verbatim-or-noted: identical to v86 §5 leaf text). PITGATE16 D88-01 words add no leaf and reword no leaf; DEVSESS18 §0 supporting words likewise; RELEASE94 §0 snapshot words likewise; STOCKSESS17 D87-01 carried words add no leaf and reword no leaf; DEVSESS17 D86-01 carried words add no leaf and reword no leaf; PITGATE15 D85-01 carried words likewise; RELEASE91 §0 snapshot words likewise; RELEASE90 §0 snapshot words likewise; STOCKSESS16 D84-01 carried words add no leaf and reword no leaf; STOCKREADY15 §0 supporting words likewise; RELEASE89 §0 snapshot words likewise; STOCKSESS15 D83-01 carried words likewise; DEVSESS16 D82-01 carried words likewise; PITGATE14 D81-01 carried words likewise.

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
14 leaves unchanged). D86-01 words add no new asset and reword no
leaf; D85-01 carried words likewise; D84-01 carried words likewise; D83-01 carried words likewise; D82-01 carried words likewise; D81-01 carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (PITGATE16-gatewords (D88-01 folded) + DEVSESS18-snapshot (§0 supporting) + RELEASE94-snapshot (§0) + STOCKSESS17-closurewords (D87-01 carried) + STOCKREADY16-snapshot (§0 supporting) + RELEASE93-snapshot (§0) + RELEASE92-snapshot (§0) + DEVSESS17-closurewords (D86-01 carried) + PITGATE15-gatewords (D85-01 carried) + RELEASE91-snapshot (§0) + RELEASE90-snapshot (§0) + STOCKSESS16-closurewords (D84-01 carried) + STOCKREADY15-snapshot (§0 supporting) + RELEASE89-snapshot (§0) + STOCKSESS15-closurewords (D83-01 carried) + DEVSESS16-closurewords (D82-01 carried) + PITGATE14-gatewords (D81-01 carried) + carried v87 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v87 §6 unchanged
(PIT dump gate `Flash STOP unchanged:` there (D88-01 folded §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (DEVSESS18 snapshot §0 supporting successor recheck),
RELEASE94 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (D87-01 carried §1, successor recheck),
`STOCK-READY.md` `RUNBOOK-CURRENT` @`6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` there (STOCKREADY16 snapshot §0 supporting successor recheck),
RELEASE93 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE92 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`fd10e1ea54a120cda0bdddc00d653707e3d911b4` there (D86-01 carried §1, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D85-01 carried §1, successor recheck),
RELEASE91 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE90 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`f126b665e9719c4106ae0d35727b0cf772b92724` there (D84-01 carried §1, successor recheck),
`STOCK-READY.md` `RUNBOOK-CURRENT` @`81a61ef697866bde912abf4cabe3df993bfe2d26` there (STOCKREADY15 snapshot §0 supporting successor recheck),
RELEASE89 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`de3948362bd730439c2c831342b6714c22606d04` there (D83-01 carried §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`c10d4bc49235b1f6d8df6560ee1a59bb21cb5bd2` there (D82-01 carried §1, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D81-01 carried §1, successor recheck),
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

D88 effects on this whole sequence: PITGATE16 (D88-01 folded) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
DEVSESS18 (§0 snapshot supporting, `SPEC-CURRENT` @bab4323c622dc8e8413d3308c8aab2bbf9b2e344) closure words only there;
RELEASE94 (§0 snapshot only, PRESENT audit at snapshot) words only there;
STOCKSESS17 (D87-01 carried, `SPEC-CURRENT` @d89975f1b3abdb7c7eabf63c33137f122be85991) closure words only there;
STOCKREADY16 (§0 snapshot supporting, `RUNBOOK-CURRENT` @6ba012e9a1378bd96f3a83325801fcd8ab7e1f35) words only there;
RELEASE93 (§0 snapshot only, PRESENT audit at snapshot, 27452 B) words only there;
RELEASE92 (§0 snapshot only, PRESENT at snapshot, 27897 B) words only there;
DEVSESS17 (D86-01 carried, `SPEC-CURRENT` @fd10e1ea54a120cda0bdddc00d653707e3d911b4) closure words only there;
PITGATE15 (D85-01 carried) gate words
only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
RELEASE91 (§0 snapshot only, PRESENT at snapshot, 27941 B) words only there;
RELEASE90 (§0 snapshot only, PRESENT at snapshot, 27835 B) words only there;
STOCKSESS16 (D84-01 carried) closure words
only (`SPEC-CURRENT` @f126b665e9719c4106ae0d35727b0cf772b92724, short `f126b66`, `STALE: 0`,
`No STALE token found — nothing to quote verbatim as stale`, `CP-PRESENT: NO`, `slot readiness 2/4`, `STOP until supplied`, `SUPPLY-SOURCE-FOUND`, `SLOT-ORDER-PROVEN`, `need same-package CP+CSC files for 4-slot load`, `Odin fact (Windows only`, `NO-EVIDENCE`);
STOCKREADY15 (§0 snapshot supporting, `RUNBOOK-CURRENT` @81a61ef697866bde912abf4cabe3df993bfe2d26) words only there;
RELEASE89 (§0 snapshot only, PRESENT at snapshot, 28834 B) words only there;
STOCKSESS15 (D83-01 carried) closure words only there;
DEVSESS16 (D82-01 carried) closure words only there;
PITGATE14 (D81-01 carried) gate words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth88.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D88 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D88-01 PITGATE16 `Flash STOP unchanged:` +
  `size=389` + `mtime_ns=1797012606081462440` + parser rc2 `BOOT-SIZE-NOT-FOUND` +
  parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  `Gate: image size must be ≤ BOOT size else STOP — do not flash.` +
  `test-pitgate16.py` present;
  D87-01 STOCKSESS17 carried `SPEC-CURRENT` @`d89975f1b3abdb7c7eabf63c33137f122be85991` +
  `STALE: 0` +
  `No STALE token found — nothing to quote verbatim as stale` +
  `CP-PRESENT: NO` + `slot readiness 2/4` + `STOP until supplied` +
  `test-stocksess17.py` present;
  D86-01 DEVSESS17 carried row referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; STOCKSESS17 fold / STOCKREADY16 snapshot / RELEASE93 snapshot / RELEASE92 snapshot / DEVSESS17 carried / PITGATE15 carried / RELEASE91 snapshot / RELEASE90 snapshot / STOCKSESS16 carried / STOCKREADY15 snapshot / RELEASE89 snapshot / STOCKSESS15 carried / DEVSESS16 carried
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v87), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH87-AUDIT.md` §5), live bounded checks
  (PITGATE16 folded tokens live,
  DEVSESS18 supporting tokens live,
  RELEASE94 snapshot-or-absent printed,
  STOCKSESS17 carried tokens live,
  STOCKREADY16 supporting tokens live,
  RELEASE93 snapshot-or-absent printed,
  RELEASE92 snapshot-or-absent printed,
  DEVSESS17 carried tokens live,
  PITGATE15 carried tokens live,
  RELEASE91 snapshot-or-absent printed,
  RELEASE90 snapshot-or-absent printed,
  STOCKSESS16 carried tokens live,
  STOCKREADY15 snapshot-or-absent supporting tokens live,
  RELEASE89 snapshot-or-absent printed,
  STOCKSESS15 carried tokens live,
  DEVSESS16 carried tokens live,
  PITGATE14 carried tokens live, dump 389B, parser sha + rc2, PHOTO form carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth88/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth88/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth88-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth88.py`,
`logs/phase-hangsynth88-*.log`. No git ops, no builds, no QEMU.
