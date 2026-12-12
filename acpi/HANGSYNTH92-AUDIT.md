# HANGSYNTH92-AUDIT — hang ruled-out registry v92 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth92/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth92-*.log`.
Base: `acpi/HANGSYNTH91-AUDIT.md` PRESENT (97533 B, 513 lines at snapshot,
`scripts/test-hangsynth91.py` PRESENT 13609 B, `logs/phase-hangsynth91-*`
count 6, `tmp/phase-hangsynth91` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D91-01 PITGATE17
closure/gate words there, flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v91
(carried).
This file is a delta vs v91, not a full registry reprint: no v91 verdict
flips on boot-cause; counts carried unchanged.
v92 delta facts: DEVSESS19 PRESENT at snapshot this lane
(17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B,
`logs/phase-devsess19-*` count 6, `tmp/phase-devsess19` ABSENT = lane cleaned,
snapshot-or-absent; sibling at project root, not `acpi/`) — folded §1 D92-01 (closure words only, no edit):
`SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, live dump 389B rc2 STOP there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there;
flash STOP unchanged;
RELEASE98 sibling snapshot-or-absent this lane: PRESENT at snapshot
(28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B,
`logs/phase-release98-*` count 6, `tmp/phase-release98` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v92 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
PITGATE17-carried PRESENT snapshot-or-absent §0 (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B,
`logs/phase-pitgate17-*` count 6, `tmp/phase-pitgate17` ABSENT = lane cleaned) — carried §1 D91-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
RELEASE97 sibling snapshot-or-absent this lane: PRESENT at snapshot
(28660 B, 179 lines, `scripts/test-release97.py` PRESENT 15707 B,
`logs/phase-release97-*` count 5, `tmp/phase-release97` ABSENT = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v92 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
STOCKSESS18-carried PRESENT snapshot-or-absent §0 (13010 B, 163 lines, `scripts/test-stocksess18.py` PRESENT 10326 B,
`logs/phase-stocksess18-*` count 5, `tmp/phase-stocksess18` ABSENT = lane cleaned) — carried §1 D90-01 (closure words only, no edit):
`SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (short `010b817` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there;
stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
DEVSESS18-carried PRESENT snapshot-or-absent §0 (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B,
`logs/phase-devsess18-*` count 6, `tmp/phase-devsess18` ABSENT = lane cleaned) — carried §1 D89-01 (closure words only, no edit):
`SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there;
flash STOP unchanged;
PITGATE16-carried PRESENT snapshot-or-absent §0 (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B,
`logs/phase-pitgate16-*` count 6, `tmp/phase-pitgate16` ABSENT = lane cleaned) — carried §1 D88-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
RELEASE96-carried PRESENT snapshot-or-absent §0 (28462 B, 177 lines, `scripts/test-release96.py` snapshot-or-absent,
`logs/phase-release96-*` snapshot-or-absent, `tmp/phase-release96` snapshot-or-absent) — carried §0 supporting (snapshot words only, no edit):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V92: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth92-probe.log`):
`acpi/HANGSYNTH91-AUDIT.md` is PRESENT at snapshot (97533 B, 513 lines,
`scripts/test-hangsynth91.py` PRESENT 13609 B, `logs/phase-hangsynth91-*`
count 6, `tmp/phase-hangsynth91` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D91-01 PITGATE17-FOLDED,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS19-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B, `logs/phase-devsess19-*` count 6, `tmp/phase-devsess19` ABSENT = lane cleaned, snapshot-or-absent stated; folded here D92-01; sibling at project root, not `acpi/`; `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; flash STOP unchanged.
`RELEASE98-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B at snapshot, `logs/phase-release98-*` count 6 at snapshot, `tmp/phase-release98` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v92 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`PITGATE17-AUDIT.md` is PRESENT at snapshot (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B,
`logs/phase-pitgate17-*` count 6, `tmp/phase-pitgate17` ABSENT = lane cleaned, snapshot-or-absent;
carried here D91-01, NOT folded as new v92 row; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE97-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28660 B, 179 lines, `scripts/test-release97.py` PRESENT 15707 B at snapshot, `logs/phase-release97-*` count 5 at snapshot, `tmp/phase-release97` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v92 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`STOCKSESS18-AUDIT.md` is PRESENT at snapshot (13010 B, 163 lines, `scripts/test-stocksess18.py` PRESENT 10326 B,
`logs/phase-stocksess18-*` count 5, `tmp/phase-stocksess18` ABSENT = lane cleaned, snapshot-or-absent;
carried here D90-01, NOT folded as new v92 row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (short `010b817` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`STOCKREADY17-AUDIT.md` is PRESENT at snapshot (9068 B, 123 lines, `scripts/test-stockready17.py` PRESENT 9169 B,
`logs/phase-stockready17-*` count 5, `tmp/phase-stockready17` ABSENT = lane cleaned, snapshot-or-absent;
carried here D90-01 cross-check, NOT a new v92 delta row; sibling at project root, not `acpi/`) — `RUNBOOK-CURRENT` there @`734e6ab1271e2e0bb0a49171027612666fdbaa8d` there (short `734e6ab` there), `STALE: 0` there, runbook words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCK-READY token there; flash STOP unchanged.
`DEVSESS18-AUDIT.md` is PRESENT at snapshot (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B,
`logs/phase-devsess18-*` count 6, `tmp/phase-devsess18` ABSENT = lane cleaned, snapshot-or-absent;
carried here D89-01, NOT folded as new v92 row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; flash STOP unchanged.
`PITGATE16-AUDIT.md` is PRESENT at snapshot (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B,
`logs/phase-pitgate16-*` count 6, `tmp/phase-pitgate16` ABSENT = lane cleaned, snapshot-or-absent;
carried here D88-01, NOT a new v92 delta row; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE96-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28462 B, 177 lines, `scripts/test-release96.py` PRESENT 15573 B at snapshot, `logs/phase-release96-*` count 5 at snapshot, `tmp/phase-release96` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v92 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE95-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27935 B, 174 lines, `scripts/test-release95.py` PRESENT 15509 B at snapshot, `logs/phase-release95-*` count 5 at snapshot, `tmp/phase-release95` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v92 delta row; chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE94-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B at snapshot, `logs/phase-release94-*` count 6 at snapshot, `tmp/phase-release94` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v92 delta row (carried §0 from v91); chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, CHANGED 0 there, UNCHANGED 7 there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
All other v91 §0 siblings (`STOCKSESS17-AUDIT.md`/`STOCKREADY16-AUDIT.md`/`RELEASE93-AUDIT.md`/`RELEASE92-AUDIT.md`/`DEVSESS17-AUDIT.md`/`PITGATE15-AUDIT.md`/`RELEASE91-AUDIT.md`/`RELEASE90-AUDIT.md`/`STOCKSESS16-AUDIT.md`/`STOCKREADY15-AUDIT.md`/`RELEASE89-AUDIT.md`/`STOCKSESS15-AUDIT.md`/`DEVSESS16-AUDIT.md`/`PITGATE14-AUDIT.md` and earlier carried rows) are carried here §0 unchanged from
v91 — snapshot tokens as in v91 `acpi/HANGSYNTH91-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH91
itself (base, `acpi/`); DEVSESS19-AUDIT.md is at project root (`DEVSESS19-AUDIT.md`), not `acpi/DEVSESS19-AUDIT.md`; RELEASE98-AUDIT.md likewise at project root; PITGATE17-AUDIT.md likewise at project root; RELEASE97-AUDIT.md likewise at project root; STOCKSESS18-AUDIT.md likewise at project root; STOCKREADY17-AUDIT.md likewise at project root; RELEASE96-AUDIT.md likewise at project root; DEVSESS18-AUDIT.md likewise at project root; PITGATE16-AUDIT.md likewise at project root; RELEASE95-AUDIT.md likewise at project root; RELEASE94-AUDIT.md likewise at project root. Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH91-AUDIT.md` (base, `acpi/`) | PRESENT (97533 B, 513 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D91-01 PITGATE17-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS19 fold row at v91 (DEVSESS19 snapshot-only at v91) |
| `DEVSESS19-AUDIT.md` (sibling, root) | PRESENT (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B) at snapshot (`logs/phase-devsess19-*` count 6, `tmp/phase-devsess19` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D92-01 — `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), closure words only, flash STOP unchanged |
| `RELEASE98-AUDIT.md` (sibling, root) | PRESENT audit (28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B) at snapshot (`logs/phase-release98-*` count 6 at snapshot, `tmp/phase-release98` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `PITGATE17-AUDIT.md` (sibling, root) | PRESENT (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B) at snapshot (`logs/phase-pitgate17-*` count 6, `tmp/phase-pitgate17` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D91-01, NOT folded as new v92 row) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |
| `RELEASE97-AUDIT.md` (sibling, root) | PRESENT audit (28660 B, 179 lines, `scripts/test-release97.py` PRESENT 15707 B) at snapshot (`logs/phase-release97-*` count 5 at snapshot, `tmp/phase-release97` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `STOCKSESS18-AUDIT.md` (sibling, root) | PRESENT (13010 B, 163 lines, `scripts/test-stocksess18.py` PRESENT 10326 B) at snapshot (`logs/phase-stocksess18-*` count 5, `tmp/phase-stocksess18` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D90-01, NOT folded as new v92 row — `SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there, closure words only, flash STOP unchanged |
| `STOCKREADY17-AUDIT.md` (sibling, root) | PRESENT (9068 B, 123 lines, `scripts/test-stockready17.py` PRESENT 9169 B) at snapshot (`logs/phase-stockready17-*` count 5, `tmp/phase-stockready17` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D90-01 cross-check, NOT folded as new v92 row) — `RUNBOOK-CURRENT` there @`734e6ab1271e2e0bb0a49171027612666fdbaa8d` there, `STALE: 0` there, runbook words only, flash STOP unchanged |
| `DEVSESS18-AUDIT.md` (sibling, root) | PRESENT (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B) at snapshot (`logs/phase-devsess18-*` count 6, `tmp/phase-devsess18` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D89-01, NOT folded as new v92 row — `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there, closure words only, flash STOP unchanged |
| `PITGATE16-AUDIT.md` (sibling, root) | PRESENT (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B) at snapshot (`logs/phase-pitgate16-*` count 6, `tmp/phase-pitgate16` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D88-01, NOT folded as new v92 row) — `Flash STOP unchanged:` there, gate words only, flash STOP unchanged |
| `RELEASE96-AUDIT.md` (sibling, root) | PRESENT audit (28462 B, 177 lines, `scripts/test-release96.py` PRESENT 15573 B) at snapshot (`logs/phase-release96-*` count 5 at snapshot, `tmp/phase-release96` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE95-AUDIT.md` (sibling, root) | PRESENT audit (27935 B, 174 lines, `scripts/test-release95.py` PRESENT 15509 B) at snapshot (`logs/phase-release95-*` count 5 at snapshot, `tmp/phase-release95` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE94-AUDIT.md` (sibling, root) | PRESENT audit (27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B) at snapshot (`logs/phase-release94-*` count 6 at snapshot, `tmp/phase-release94` ABSENT at snapshot, snapshot-or-absent stated; snapshot only, NOT folded §1 (carried §0)), flash STOP unchanged |

## 1. Delta table vs v91

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v91; the v92 delta rows add no v91 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS19 effect is closure words
only (D92-01, flash STOP unchanged all candidates); PITGATE17 carried effect is gate words
only (D91-01 carried, flash STOP unchanged all candidates); STOCKSESS18 carried effect is closure words
only (D90-01 carried, flash STOP unchanged all candidates); DEVSESS18 carried effect is closure words
only (D89-01 carried, flash STOP unchanged all candidates); PITGATE16 carried effect is gate words
only (D88-01 carried, flash STOP unchanged all candidates); STOCKSESS17 carried effect is closure words
only (D87-01 carried, flash STOP unchanged all candidates); DEVSESS17 carried effect is closure words
only (D86-01 carried, flash STOP unchanged all candidates); earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D92-01 | DEVSESS19 DEVSESS1 §0-§6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS19 snapshot-only at v91, no DEVSESS19 delta row at v91 | DEVSESS19-FOLDED-SPEC-CURRENT-9779394-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS19-AUDIT.md` PRESENT (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B, `logs/phase-devsess19-*` count 6 at snapshot, `tmp/phase-devsess19` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, live dump 389B rc2 STOP there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there, no verdict flip there; PITGATE17 carried words supporting there (`PITGATE17-AUDIT.md` PRESENT 8675 B 177 lines there at snapshot here, `scripts/test-pitgate17.py` PRESENT 7509 B, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D91-01 here, NOT folded separate v92 row there originally); RELEASE98 snapshot words there (`RELEASE98-AUDIT.md` PRESENT 28264 B 175 lines there at snapshot here, `scripts/test-release98.py` PRESENT 15588 B, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v92 row there); RELEASE97 snapshot words there (`RELEASE97-AUDIT.md` PRESENT 28660 B 179 lines there at snapshot here, `scripts/test-release97.py` PRESENT 15707 B, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v92 row there); STOCKSESS18 carried words supporting there (`STOCKSESS18-AUDIT.md` PRESENT 13010 B 163 lines there at snapshot here, `SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (short `010b817` there), `STALE: 0` there, carried §1 D90-01 here, NOT folded separate v92 row there originally); DEVSESS18 carried words supporting there (`DEVSESS18-AUDIT.md` PRESENT 16930 B 142 lines there at snapshot here, `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, carried §1 D89-01 here, NOT folded separate v92 row there originally); PITGATE16 carried words supporting there (`PITGATE16-AUDIT.md` PRESENT 8785 B 179 lines there at snapshot here, `scripts/test-pitgate16.py` PRESENT 7412 B, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D88-01 here, NOT folded separate v92 row there originally); DEVSESS19 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by DEVSESS19 lane there (`scripts/test-devsess19.py` added by DEVSESS19 lane, corroborates D92-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess19.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D91-01 | PITGATE17 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE17 snapshot-only at v90, no PITGATE17 delta row at v90 | PITGATE17-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | `PITGATE17-AUDIT.md` PRESENT (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B, `logs/phase-pitgate17-*` count 6 at snapshot, `tmp/phase-pitgate17` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there, no verdict flip there; DEVSESS19 snapshot words there (`DEVSESS19-AUDIT.md` PRESENT 17533 B 140 lines there at snapshot here, `scripts/test-devsess19.py` PRESENT 3894 B, `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, snapshot §0 only here, NOT folded separate v91 row there); RELEASE97 snapshot words there (`RELEASE97-AUDIT.md` ABSENT audit there at snapshot here, `logs/phase-release97-*` count 1 at snapshot, `tmp/phase-release97` PRESENT at snapshot, snapshot §0 only here, NOT folded separate v91 row there); STOCKSESS18 carried words supporting there (`STOCKSESS18-AUDIT.md` PRESENT 13010 B 163 lines there at snapshot here, `SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (short `010b817` there), `STALE: 0` there, carried §1 D90-01 here, NOT folded separate v91 row there originally); DEVSESS18 carried words supporting there (`DEVSESS18-AUDIT.md` PRESENT 16930 B 142 lines there at snapshot here, `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, carried §1 D89-01 here, NOT folded separate v91 row there originally); PITGATE16 carried words supporting there (`PITGATE16-AUDIT.md` PRESENT 8785 B 179 lines there at snapshot here, `scripts/test-pitgate16.py` PRESENT 7412 B, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D88-01 here, NOT folded separate v91 row there originally); PITGATE17 effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by PITGATE17 lane there (`scripts/test-pitgate17.py` added by PITGATE17 lane, corroborates D91-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate17.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D90-01 | STOCKSESS18 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS18 snapshot-only at v89, no STOCKSESS18 delta row at v89 | STOCKSESS18-FOLDED-SPEC-CURRENT-010B817-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS18-AUDIT.md` PRESENT (13010 B, 163 lines at snapshot, `scripts/test-stocksess18.py` PRESENT 10326 B, `logs/phase-stocksess18-*` count 5 at snapshot, `tmp/phase-stocksess18` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (short `010b817` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there, not `SPEC-STALE` there, `CP-PRESENT: NO` there, `CSC-PRESENT: NO` there, `HOME_CSC-PRESENT: NO` there, `DL_CP_CSC_DXB1_COUNT=0` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there, `SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `user download same-package needed` there, `Odin fact (Windows only` there, `NO-EVIDENCE` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there, no verdict flip there; STOCKREADY17 supporting words there (`STOCKREADY17-AUDIT.md` PRESENT 9068 B 123 lines there at snapshot here, `scripts/test-stockready17.py` PRESENT 9169 B, `RUNBOOK-CURRENT` there @`734e6ab1271e2e0bb0a49171027612666fdbaa8d` there (short `734e6ab` there), `STALE: 0` there, snapshot §0/§3 supporting only here / D90-01 cross-check, NOT folded separate v90 row there); DEVSESS18 carried words supporting there (`DEVSESS18-AUDIT.md` PRESENT 16930 B 142 lines there at snapshot here, `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), `Stale count: 0 DEVSESS1 core tokens` there, carried §1 D89-01 here, NOT folded separate v90 row there originally); RELEASE96 snapshot words there (`RELEASE96-AUDIT.md` PRESENT audit 28462 B 177 lines there at snapshot here, `scripts/test-release96.py` ABSENT at snapshot, `logs/phase-release96-*` count 1 at snapshot, `tmp/phase-release96` PRESENT at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v90 row there); STOCKSESS17 carried words supporting there (`STOCKSESS17-AUDIT.md` PRESENT 12782 B 159 lines there at snapshot here, `SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, carried §1 D87-01 here, NOT folded separate v90 row there originally); STOCKSESS18 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by STOCKSESS18 lane there (`scripts/test-stocksess18.py` added by STOCKSESS18 lane, corroborates D90-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess18.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse, `BOOT-SIZE-NOT-FOUND` fallback carried); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D89-01 | DEVSESS18 DEVSESS1 §§0-6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS18 snapshot-only at v88, no DEVSESS18 delta row at v88 | DEVSESS18-FOLDED-SPEC-CURRENT-BAB4323-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS18-AUDIT.md` PRESENT (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B, `logs/phase-devsess18-*` count 6 at snapshot, `tmp/phase-devsess18` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`): verdict quoted — `SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), 0 stale DEVSESS1 core tokens there, `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there, not `SPEC-STALE` there, `Execution stays gated (spec-ready ≠ executed)` there, `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, live dump 389B rc2 STOP there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there, no verdict flip there; PITGATE16 carried words supporting there (`PITGATE16-AUDIT.md` PRESENT 8785 B 179 lines there at snapshot here, `scripts/test-pitgate16.py` PRESENT 7412 B there at snapshot here, `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there, carried §1 D88-01 here, NOT folded separate v89 row there originally); RELEASE95 snapshot words there (`RELEASE95-AUDIT.md` PRESENT audit 27935 B 174 lines there at snapshot here, `scripts/test-release95.py` PRESENT 15509 B there at snapshot here, `logs/phase-release95-*` count 5 at snapshot, `tmp/phase-release95` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v89 row there); RELEASE94 carried snapshot words there (`RELEASE94-AUDIT.md` PRESENT 27691 B 174 lines there at snapshot here, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, snapshot §0 only here, NOT folded separate v89 row there); STOCKSESS17 carried words supporting there (`STOCKSESS17-AUDIT.md` PRESENT 12782 B 159 lines there at snapshot here, `SPEC-CURRENT` there @`d89975f1b3abdb7c7eabf63c33137f122be85991` there (short `d89975f` there), `STALE: 0` there, carried §1 D87-01 here, NOT folded separate v89 row there originally); DEVSESS18 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by DEVSESS18 lane there (`scripts/test-devsess18.py` added by DEVSESS18 lane, corroborates D89-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess18.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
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

Notes: DEVSESS19 (D92-01 folded) is the closure-words successor to DEVSESS18
carried at v91 (D89-01 carried): `SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE17 (D91-01 carried) is the gate-words predecessor carried at v91 (D91-01 folded there): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
STOCKSESS18 (D90-01 carried) is the closure-words predecessor carried at v91 (D90-01 folded there): `SPEC-CURRENT` @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there, `STALE: 0` there, CP/CSC absent 2/4, STOP until supplied — closure words only, not a fresh dump, not flash-GO.
DEVSESS18 (D89-01 carried) is the closure-words predecessor carried at v89 (D89-01 folded there): `SPEC-CURRENT` @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (short `bab4323` there), 0 stale DEVSESS1 core tokens, execution gated — closure words only, not a fresh dump, not flash-GO.
PITGATE16 (D88-01 carried) is the gate-words predecessor carried at v88 (D88-01 carried): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
STOCKSESS17 (D87-01 carried) is the closure-words successor to STOCKSESS16 carried at v86 (D84-01 carried): `SPEC-CURRENT` @`d89975f1b3abdb7c7eabf63c33137f122be85991` there, `STALE: 0` there, CP/CSC absent 2/4, STOP until supplied — closure words only, not a fresh dump, not flash-GO.
Flash STOP unchanged on the D92-01 row (closure words) and on the D91-01 carried row (gate words, measured pit-parse gate governs) and on the D90-01 carried row (closure words) and on the D89-01 carried row (closure words) and on the D88-01 carried row (gate words, measured pit-parse gate governs) and on every earlier carried row, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D91-01 carried/D88-01 carried/D85-01 carried/D81-01 carried/D79-01 carried/D75-01 carried/D74-01 carried/D68-01 carried; closure/stale words only on D92-01 DEVSESS19 folded/D90-01 carried/D89-01 carried/D86-01 carried/D84-01 carried/D83-01 carried/D82-01 carried/D80-01 carried/D78-01 carried/D77-01 carried/D76-01 carried/D73-01 carried/D72-01/D71-01/D70-01/D69-01; stale quoted if any (DEVSESS19 D92-01): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there; stale quoted if any (PITGATE17 D91-01 carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS18 D90-01 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS18 D89-01 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there; stale quoted if any (PITGATE16 D88-01 carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (DEVSESS17 D86-01 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS19-folded-v92 (§1 D92-01) / PITGATE17-folded-v91 (§1 D91-01 carried) / STOCKSESS18-folded-v90 (§1 D90-01 carried) / DEVSESS18-folded-v89 (§1 D89-01 carried) / PITGATE16-folded-v88 (§1 D88-01 carried) / RELEASE95-snapshot (§0) / RELEASE94-snapshot (§0) / STOCKSESS17-folded-v87 (§1 D87-01 carried) / DEVSESS17-folded-v86 (§1 D86-01 carried) / PITGATE15-folded-v85 (§1 D85-01 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v92 health sweeps (carried
from v91/v90/v89/v88/v87/v86/v85 §1a, no change — DEVSESS19-folded-v92 (D92-01) / PITGATE17-folded-v91 (D91-01 carried) / STOCKSESS18-folded-v90 (D90-01 carried) / DEVSESS18-folded-v89 (D89-01 carried) / PITGATE16-folded-v88 (D88-01 carried) / RELEASE98-snapshot (§0) / RELEASE97-snapshot (§0) / RELEASE96-snapshot (§0) / RELEASE95-snapshot (§0) / RELEASE94-snapshot (§0) /
STOCKSESS17-folded-v87 (D87-01 carried) /
DEVSESS17-folded-v86 (D86-01 carried) /
PITGATE15-folded-v85 (D85-01 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PITGATE17 disposition (D91-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate17.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate17.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS19 disposition (D92-01 folded) likewise adds no harness to either set
(`scripts/test-devsess19.py` is its own lane corroboration, `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there, closure words only, `test-devsess19.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE98 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release98.py` PRESENT at snapshot, `test-release98.py` is not in the obsolete-4 set).
RELEASE97 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release97.py` PRESENT at snapshot, `test-release97.py` is not in the obsolete-4 set).
STOCKSESS18 disposition (D90-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess18.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess18.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE96 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release96.py` PRESENT at snapshot, `test-release96.py` is not in the obsolete-4 set).
DEVSESS18 disposition (D89-01 carried) likewise adds no harness to either set
(`scripts/test-devsess18.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-devsess18.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE16 disposition (D88-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate16.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate16.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE95 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release95.py` PRESENT at snapshot, `test-release95.py` is not in the obsolete-4 set).
RELEASE94 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release94.py` PRESENT at snapshot, `test-release94.py` is not in the obsolete-4 set).
RELEASE92 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release92.py` PRESENT at snapshot, `test-release92.py` is not in the obsolete-4 set).
STOCKREADY15 disposition (§0 snapshot supporting) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-stockready15.py` PRESENT at snapshot, `test-stockready15.py` is not in the obsolete-4 set).
STOCKSESS17 disposition (D87-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess17.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess17.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
Obsolete set updated exact list (v92):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no DEVSESS19 file in set, no RELEASE98 file in set, no PITGATE17 file in set, no RELEASE97 file in set, no STOCKSESS18 file in set, no DEVSESS18 file in set, no PITGATE16 file in set, no RELEASE96 file in set, no RELEASE95 file in set, no RELEASE94 file in set, no STOCKSESS17 file in set, no DEVSESS17 file in set, no PITGATE15 file in set) — unchanged by DEVSESS19-folded-v92 / PITGATE17-folded-v91-carried / STOCKSESS18-folded-v90-carried / DEVSESS18-folded-v89-carried / PITGATE16-folded-v88-carried / RELEASE98-snapshot / RELEASE97-snapshot / RELEASE96-snapshot / RELEASE95-snapshot / RELEASE94-snapshot / STOCKSESS17-folded-v87-carried.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v90 (`READINESS-CHAIN: PASS-L5`, v91 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS19 (D92-01 folded, closure words only) folds no chain link; PITGATE17 (D91-01 carried, gate words only) folds no chain link; STOCKSESS18 (D90-01 carried, closure words only) folds no chain link; DEVSESS18 (D89-01 carried, closure words only) folds no chain link; PITGATE16 (D88-01 carried, gate words only) folds no chain link; RELEASE98 (§0 snapshot only) folds no chain link here; RELEASE97 (§0 snapshot only) folds no chain link here; RELEASE96 (§0 snapshot only) folds no chain link here; RELEASE95 (§0 snapshot only) folds no chain link here; RELEASE94 (§0 snapshot only) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v91), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D92-01 is closure words; D91-01 carried is gate words; D90-01 carried is closure words; D89-01 carried is closure words; D88-01 carried is gate words).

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

PITGATE17 effect on this gate (D91-01 carried, gate words only):
`PITGATE17-AUDIT.md` PRESENT at snapshot here (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE17 carried): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

DEVSESS19 effect on this gate (D92-01 folded, closure words only):
`DEVSESS19-AUDIT.md` PRESENT at snapshot here (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B),
`SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` (short `9779394`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, PITGATE17 live dump 389B rc2 `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS19): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there.

RELEASE98 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B at snapshot, `logs/phase-release98-*` count 6 at snapshot, `tmp/phase-release98` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE97 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28660 B, 179 lines, `scripts/test-release97.py` PRESENT 15707 B at snapshot, `logs/phase-release97-*` count 5 at snapshot, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, `tmp/phase-release97` ABSENT at snapshot = lane cleaned,
no gate flip asserted by this snapshot. Flash STOP unchanged.

STOCKSESS18 effect on this gate (D90-01 carried, closure words only):
`STOCKSESS18-AUDIT.md` PRESENT at snapshot here (13010 B, 163 lines, `scripts/test-stocksess18.py` PRESENT 10326 B),
`SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` (short `010b817`) there, `STALE: 0` there,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS18): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.
STOCKREADY17 cross-check on this gate (runbook words only):
`STOCKREADY17-AUDIT.md` PRESENT at snapshot here (9068 B, 123 lines, `scripts/test-stockready17.py` PRESENT 9169 B),
`RUNBOOK-CURRENT` there @`734e6ab1271e2e0bb0a49171027612666fdbaa8d` (short `734e6ab`) there, `STALE: 0` there — evidence words only, no gate flip there. Flash STOP unchanged.

DEVSESS18 effect on this gate (D89-01 carried, closure words only):
`DEVSESS18-AUDIT.md` PRESENT at snapshot here (16930 B, 142 lines, `scripts/test-devsess18.py` PRESENT 3949 B),
`SPEC-CURRENT` there @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (short `bab4323`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS18): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there.

PITGATE16 effect on this gate (D88-01 carried, gate words only):
`PITGATE16-AUDIT.md` PRESENT at snapshot here (8785 B, 179 lines, `scripts/test-pitgate16.py` PRESENT 7412 B), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE16): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

RELEASE96 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28462 B, 177 lines, `scripts/test-release96.py` PRESENT 15573 B at snapshot),
`tmp/phase-release96` ABSENT at snapshot = lane cleaned, `logs/phase-release96-*` count 5 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE95 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (27935 B, 174 lines, `scripts/test-release95.py` PRESENT 15509 B at snapshot),
`scripts/test-release95.py` PRESENT at snapshot, `tmp/phase-release95` ABSENT at snapshot = lane cleaned, `logs/phase-release95-*` count 5 at snapshot,
chain `READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE94 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (27691 B, 174 lines, `scripts/test-release94.py` PRESENT 15357 B at snapshot),
chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there, `PASS: 0 BLOCKED: 7` there, CHANGED 0 there, UNCHANGED 7 there,
PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v91 §3 carried + D92-01/D91-01/D90-01/D89-01/D88-01): DEVSESS19
D92-01 folded (`SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` there, `Stale count: 0 DEVSESS1 core tokens` there) /
PITGATE17
D91-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
STOCKSESS18
D90-01 carried (`SPEC-CURRENT` @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there) /
DEVSESS18
D89-01 carried (`SPEC-CURRENT` @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there) /
PITGATE16
D88-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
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
only, heimdall `.lz4` issue #502 `NO-EVIDENCE`, `≤ BOOT` gates bisect
1517568 B + stock boot live). Photo discriminators (form fields,
verbatim): `MemoryBaseAddress=` line visible ⇒ both GCD stages passed;
1-line `Exception at` only = SEC era, ~47-line dump ending ASSERT = DXE era.
Photo blocker token: no device photo evidence on host at snapshot, photo-gated.
Parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 4. Live residuals v92 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V92: 4 (was LIVE-RESIDUALS-V91: 4 at v91) — order CONFIRMED same as v91 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v92
delta row is a closure-words fact (D92-01 DEVSESS19), with
boot-cause NONE and device effect none; D90-01/D89-01/D88-01/D87-01/D86-01/D85-01/D84-01/D83-01/D82-01/D81-01/D80-01/D79-01/D78-01/D77-01/D76-01/D75-01/D74-01/D73-01/D72-01/D71-01/D70-01/D69-01/D68-01/D67-01/D67-02/D66-01/D65-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v92 row supplies photo text; DEVSESS19 words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE17 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), STOCKSESS18 carried words are closure words only (`SPEC-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), DEVSESS18 carried words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE16 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), RELEASE95 snapshot words are snapshot words only (chain there), RELEASE94 snapshot words are snapshot words only (chain there), STOCKSESS17 carried words are closure words only (`SPEC-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v92 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS19 closure words (D92-01 folded) plus PITGATE17 gate words (D91-01 carried) plus STOCKSESS18 closure words (D90-01 carried) plus DEVSESS18 closure words (D89-01 carried) plus PITGATE16 gate words (D88-01 carried) plus RELEASE98 snapshot words (§0) plus RELEASE97 snapshot words (§0) plus RELEASE96 snapshot words (§0) plus RELEASE95 snapshot words (§0) plus RELEASE94 snapshot words (§0) plus STOCKSESS17 closure words (D87-01 carried) plus DEVSESS17 closure words (D86-01 carried) plus PITGATE15 gate words (D85-01 carried) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v92 row adds margin evidence, no rank change without photo.

## 5. Decision tree v92 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v91 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH91-AUDIT.md` §5 (noted verbatim-or-noted: identical to v91 §5 leaf text). DEVSESS19 D92-01 words add no leaf and reword no leaf; PITGATE17 D91-01 carried words add no leaf and reword no leaf; STOCKSESS18 D90-01 carried words add no leaf and reword no leaf; DEVSESS18 D89-01 carried words add no leaf and reword no leaf; PITGATE16 D88-01 carried words add no leaf and reword no leaf; RELEASE98 §0 snapshot words likewise; RELEASE97 §0 snapshot words likewise; RELEASE96 §0 snapshot words likewise; RELEASE95 §0 snapshot words likewise; RELEASE94 §0 snapshot words likewise; earlier carried words likewise.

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
14 leaves unchanged). D92-01 words add no new asset and reword no leaf; D91-01 carried words add no new asset and reword no leaf; D90-01 carried words likewise; D89-01 carried words likewise; D88-01 carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (DEVSESS19-closurewords (D92-01 folded) + PITGATE17-gatewords (D91-01 carried) + STOCKSESS18-closurewords (D90-01 carried) + DEVSESS18-closurewords (D89-01 carried) + PITGATE16-gatewords (D88-01 carried) + RELEASE98-snapshot (§0) + RELEASE97-snapshot (§0) + RELEASE96-snapshot (§0) + RELEASE95-snapshot (§0) + carried v91 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v90 §6 unchanged
(DEVSESS1 §§0-6 `SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` there (D92-01 folded §1, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D91-01 carried §1, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (D90-01 carried §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`bab4323c622dc8e8413d3308c8aab2bbf9b2e344` there (D89-01 carried §1, successor recheck),
PIT dump gate `Flash STOP unchanged:` there (D88-01 carried §1, successor recheck),
RELEASE96 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE95 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
RELEASE94 snapshot §0 supporting (chain `READINESS-CHAIN: PRESENT-L1-L5` there, successor recheck),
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

D92 effects on this whole sequence: DEVSESS19 (D92-01 folded) closure words only (`SPEC-CURRENT` @977939417929662d845c80a97eacc12ce922d913, `Stale count: 0 DEVSESS1 core tokens`);
PITGATE17 (D91-01 carried) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
STOCKSESS18 (D90-01 carried) closure words only (`SPEC-CURRENT` @010b8177d0ba24b3c1a23accaa5e1540a7774f51);
DEVSESS18 (D89-01 carried) closure words only (`SPEC-CURRENT` @bab4323c622dc8e8413d3308c8aab2bbf9b2e344);
PITGATE16 (D88-01 carried) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
RELEASE98 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE97 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE96 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE95 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE94 (§0 snapshot only, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth92.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D92/D91/D90/D89/D88 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D92-01 DEVSESS19 `SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` +
  `9779394` +
  `Stale count: 0 DEVSESS1 core tokens` +
  `No `STALE` DEVSESS1 token to list` +
  `## STALE search (verbatim)` +
  `Execution stays gated (spec-ready ≠ executed)` +
  `BOOT-SIZE-NOT-FOUND` +
  `test-devsess19.py` present;
  D91-01 PITGATE17 carried row referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS19 fold / PITGATE17 carried / STOCKSESS18 carried / DEVSESS18 carried / PITGATE16 carried / RELEASE98 snapshot / RELEASE97 snapshot / RELEASE96 snapshot / RELEASE95 snapshot / RELEASE94 snapshot
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v91), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH91-AUDIT.md` §5), live bounded checks
  (DEVSESS19 folded tokens live,
  PITGATE17 carried tokens live,
  STOCKSESS18 carried tokens live,
  DEVSESS18 carried tokens live,
  PITGATE16 carried tokens live,
  RELEASE98 snapshot-or-absent printed,
  RELEASE97 snapshot-or-absent printed,
  RELEASE96 snapshot-or-absent printed,
  RELEASE95 snapshot-or-absent printed,
  RELEASE94 snapshot-or-absent printed,
  dump 389B, parser sha + rc2, PHOTO form carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth92/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth92/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth92-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth92.py`,
`logs/phase-hangsynth92-*.log`. No git ops, no builds, no QEMU.
