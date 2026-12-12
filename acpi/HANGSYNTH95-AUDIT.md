# HANGSYNTH95-AUDIT — hang ruled-out registry v95 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth95/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth95-*.log`.
Base: `acpi/HANGSYNTH94-AUDIT.md` PRESENT (55283 B, 434 lines at snapshot,
`scripts/test-hangsynth94.py` PRESENT 11927 B, `logs/phase-hangsynth94-*`
count 6, `tmp/phase-hangsynth94` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D94-01 PITGATE18
closure/gate words there, flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v94
(carried).
This file is a delta vs v94, not a full registry reprint: no v94 verdict
flips on boot-cause; counts carried unchanged.
v95 delta facts: DEVSESS20 PRESENT at snapshot this lane
(17498 B, 139 lines, `scripts/test-devsess20.py` PRESENT 3894 B,
`logs/phase-devsess20-*` count 6 at snapshot, `tmp/phase-devsess20` ABSENT at snapshot = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — folded §1 D95-01 (closure words only, no edit), version folded DEVSESS20 (newest devsess, present, so DEVSESS19 fallback SPEC-CURRENT carried cross-check not needed as folded version):
`SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there (short `67566c6` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, live dump 389B junk (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `present locally yet` there RESOLVED only (ABSENT live, DEVSESS1 never quoted it), no live-stale DEVSESS1 core token there;
flash STOP unchanged;
RELEASE101 sibling snapshot-or-absent this lane: PRESENT at snapshot
(28227 B, 164 lines, `scripts/test-release101.py` PRESENT 16253 B at snapshot,
`logs/phase-release101-*` count 1 at snapshot, `tmp/phase-release101` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v95 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
PITGATE18-carried PRESENT snapshot-or-absent §0 (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B,
`logs/phase-pitgate18-*` count 6, `tmp/phase-pitgate18` ABSENT = lane cleaned) — carried §1 D94-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
STOCKSESS19-carried PRESENT snapshot-or-absent §0 (13238 B, 167 lines, `scripts/test-stocksess19.py` PRESENT 10460 B,
`logs/phase-stocksess19-*` count 5, `tmp/phase-stocksess19` ABSENT = lane cleaned) — carried §1 D93-01 (closure words only, no edit):
`SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` there (short `4eb0bd0` there), `STALE: 0` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there;
stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there;
flash STOP unchanged;
DEVSESS19-carried PRESENT snapshot-or-absent §0 (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B,
`logs/phase-devsess19-*` count 6, `tmp/phase-devsess19` ABSENT = lane cleaned) — carried §1 D92-01 (closure words only, no edit; DEVSESS19 fallback SPEC-CURRENT predecessor cross-check here, DEVSESS20 present so folded version is DEVSESS20 not DEVSESS19):
`SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there;
stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there;
flash STOP unchanged;
PITGATE17-carried PRESENT snapshot-or-absent §0 (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B,
`logs/phase-pitgate17-*` count 6, `tmp/phase-pitgate17` ABSENT = lane cleaned) — carried §1 D91-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
RELEASE100-carried PRESENT snapshot-or-absent §0 (28594 B, 169 lines, `scripts/test-release100.py` PRESENT 16599 B,
`logs/phase-release100-*` count 5, `tmp/phase-release100` ABSENT = lane cleaned) — carried §0 supporting (snapshot words only, no edit):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
RELEASE99-carried PRESENT snapshot-or-absent §0 (28418 B, 171 lines, `scripts/test-release99.py` PRESENT 16038 B,
`logs/phase-release99-*` count 5, `tmp/phase-release99` ABSENT = lane cleaned) — carried §0 supporting (snapshot words only, no edit):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
RELEASE98-carried PRESENT snapshot-or-absent §0 (28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B,
`logs/phase-release98-*` count 6, `tmp/phase-release98` ABSENT = lane cleaned) — carried §0 supporting (snapshot words only, no edit):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V95: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth95-probe.log`):
`acpi/HANGSYNTH94-AUDIT.md` is PRESENT at snapshot (55283 B, 434 lines,
`scripts/test-hangsynth94.py` PRESENT 11927 B, `logs/phase-hangsynth94-*`
count 6, `tmp/phase-hangsynth94` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D94-01 PITGATE18-FOLDED,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS20-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (17498 B, 139 lines, `scripts/test-devsess20.py` PRESENT 3894 B, `logs/phase-devsess20-*` count 6 at snapshot, `tmp/phase-devsess20` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; folded here D95-01, version folded DEVSESS20; sibling at project root, not `acpi/`; `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; flash STOP unchanged.
`RELEASE101-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28227 B, 164 lines, `scripts/test-release101.py` PRESENT 16253 B at snapshot, `logs/phase-release101-*` count 1 at snapshot, `tmp/phase-release101` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v95 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`PITGATE18-AUDIT.md` is PRESENT at snapshot (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B,
`logs/phase-pitgate18-*` count 6, `tmp/phase-pitgate18` ABSENT = lane cleaned, snapshot-or-absent;
carried here D94-01, NOT folded as new v95 row; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`STOCKSESS19-AUDIT.md` is PRESENT at snapshot (13238 B, 167 lines, `scripts/test-stocksess19.py` PRESENT 10460 B,
`logs/phase-stocksess19-*` count 5, `tmp/phase-stocksess19` ABSENT = lane cleaned, snapshot-or-absent;
carried here D93-01, NOT folded as new v95 row; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` there (short `4eb0bd0` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, closure words only; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; flash STOP unchanged.
`DEVSESS19-AUDIT.md` is PRESENT at snapshot (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B,
`logs/phase-devsess19-*` count 6, `tmp/phase-devsess19` ABSENT = lane cleaned, snapshot-or-absent;
carried here D92-01, NOT folded as new v95 row; DEVSESS19 fallback SPEC-CURRENT predecessor cross-check here; sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, closure words only; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; flash STOP unchanged.
`PITGATE17-AUDIT.md` is PRESENT at snapshot (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B,
`logs/phase-pitgate17-*` count 6, `tmp/phase-pitgate17` ABSENT = lane cleaned, snapshot-or-absent;
carried here D91-01, NOT folded as new v95 row; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE100-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28594 B, 169 lines, `scripts/test-release100.py` PRESENT 16599 B at snapshot, `logs/phase-release100-*` count 5 at snapshot, `tmp/phase-release100` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v95 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE99-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28418 B, 171 lines, `scripts/test-release99.py` PRESENT 16038 B at snapshot, `logs/phase-release99-*` count 5 at snapshot, `tmp/phase-release99` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v95 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE98-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B at snapshot, `logs/phase-release98-*` count 6 at snapshot, `tmp/phase-release98` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v95 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
All other v94 §0 siblings are carried here §0 unchanged from
v94 — snapshot tokens as in v94 `acpi/HANGSYNTH94-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH94
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH94-AUDIT.md` (base, `acpi/`) | PRESENT (55283 B, 434 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D94-01 PITGATE18-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS20 fold row at v94 (DEVSESS20 snapshot-only/absent at v94) |
| `DEVSESS20-AUDIT.md` (sibling, root) | PRESENT (17498 B, 139 lines, `scripts/test-devsess20.py` PRESENT 3894 B) at snapshot (`logs/phase-devsess20-*` count 6 at snapshot, `tmp/phase-devsess20` ABSENT at snapshot = lane cleaned, snapshot-or-absent): verdict folded §1 D95-01, version folded DEVSESS20 — `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there, closure words only, flash STOP unchanged |
| `RELEASE101-AUDIT.md` (sibling, root) | PRESENT audit (28227 B, 164 lines, `scripts/test-release101.py` PRESENT 16253 B) at snapshot (`logs/phase-release101-*` count 1 at snapshot, `tmp/phase-release101` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `PITGATE18-AUDIT.md` (sibling, root) | PRESENT (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B) at snapshot (`logs/phase-pitgate18-*` count 6, `tmp/phase-pitgate18` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D94-01, NOT folded as new v95 row — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |
| `STOCKSESS19-AUDIT.md` (sibling, root) | PRESENT (13238 B, 167 lines, `scripts/test-stocksess19.py` PRESENT 10460 B) at snapshot (`logs/phase-stocksess19-*` count 5, `tmp/phase-stocksess19` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D93-01, NOT folded as new v95 row — `SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` there (short `4eb0bd0` there), closure words only, flash STOP unchanged |
| `DEVSESS19-AUDIT.md` (sibling, root) | PRESENT (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B) at snapshot (`logs/phase-devsess19-*` count 6, `tmp/phase-devsess19` ABSENT = lane cleaned, snapshot-or-absent): carried §1 D92-01, NOT folded as new v95 row — `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), closure words only, flash STOP unchanged |
| `PITGATE17-AUDIT.md` (sibling, root) | PRESENT (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B) at snapshot (`logs/phase-pitgate17-*` count 6, `tmp/phase-pitgate17` ABSENT = lane cleaned, snapshot-or-absent; carried §1 D91-01, NOT folded as new v95 row) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, gate words only, flash STOP unchanged |
| `RELEASE100-AUDIT.md` (sibling, root) | PRESENT audit (28594 B, 169 lines, `scripts/test-release100.py` PRESENT 16599 B) at snapshot (`logs/phase-release100-*` count 5 at snapshot, `tmp/phase-release100` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE99-AUDIT.md` (sibling, root) | PRESENT audit (28418 B, 171 lines, `scripts/test-release99.py` PRESENT 16038 B) at snapshot (`logs/phase-release99-*` count 5 at snapshot, `tmp/phase-release99` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE98-AUDIT.md` (sibling, root) | PRESENT audit (28264 B, 175 lines, `scripts/test-release98.py` PRESENT 15588 B) at snapshot (`logs/phase-release98-*` count 6 at snapshot, `tmp/phase-release98` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |

## 1. Delta table vs v94

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v94; the v95 delta rows add no v94 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS20 effect is closure words
only (D95-01, flash STOP unchanged all candidates); PITGATE18 carried effect is gate words
only (D94-01 carried, flash STOP unchanged all candidates); STOCKSESS19 carried effect is closure words
only (D93-01 carried, flash STOP unchanged all candidates); DEVSESS19 carried effect is closure words
only (D92-01 carried, flash STOP unchanged all candidates); PITGATE17 carried effect is gate words
only (D91-01 carried, flash STOP unchanged all candidates); STOCKSESS18 carried effect is closure words
only (D90-01 carried, flash STOP unchanged all candidates); earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D95-01 | DEVSESS20 DEVSESS1 §0-§6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS20 snapshot-only/absent at v94, no DEVSESS20 delta row at v94 | DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS20-AUDIT.md` PRESENT (17498 B, 139 lines at snapshot, `scripts/test-devsess20.py` PRESENT 3894 B, `logs/phase-devsess20-*` count 6 at snapshot, `tmp/phase-devsess20` ABSENT at snapshot = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`; version folded DEVSESS20, DEVSESS19 fallback SPEC-CURRENT @carried cross-check NOT needed as folded version): verdict quoted — `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there (short `67566c6` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, `exit 2` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `present locally yet` RESOLVED ABSENT there only, no live-stale DEVSESS1 core token there, no verdict flip there; DEVSESS19 carried cross-check there (`DEVSESS19-AUDIT.md` PRESENT 17533 B 140 lines there at snapshot here, `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there, `Stale count: 0 DEVSESS1 core tokens` there, carried §1 D92-01 here, NOT folded separate v95 row there originally, DEVSESS19 fallback SPEC-CURRENT); RELEASE101 snapshot-or-absent words there (`RELEASE101-AUDIT.md` PRESENT 28227 B 164 lines there at snapshot here, `scripts/test-release101.py` PRESENT 16253 B, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v95 row there); PITGATE18 carried words supporting there (`PITGATE18-AUDIT.md` PRESENT 8670 B 177 lines there at snapshot here, `Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, carried §1 D94-01 here, NOT folded separate v95 row there originally); DEVSESS20 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by DEVSESS20 lane there (`scripts/test-devsess20.py` added by DEVSESS20 lane, corroborates D95-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess20.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D94-01 | PITGATE18 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE18 snapshot-only/absent at v93, no PITGATE18 delta row at v93 | PITGATE18-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D94-01 from v94 unchanged (see v94 §1 D94-01 verbatim there): `Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D93-01 | STOCKSESS19 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS19 snapshot-only/absent at v92, no STOCKSESS19 delta row at v92 | STOCKSESS19-FOLDED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED | carried §1 D93-01 from v94 unchanged (see v94 §1 D93-01 verbatim there): `SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` there (short `4eb0bd0` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D92-01 | DEVSESS19 DEVSESS1 §0-§6 re-validation at probe HEAD (closure words only, flash STOP unchanged all) | DEVSESS19 snapshot-only at v91, no DEVSESS19 delta row at v91 | DEVSESS19-FOLDED-SPEC-CURRENT-9779394-STALE0-FLASH-STOP-UNCHANGED | carried §1 D92-01 from v94 unchanged (see v94 §1 D92-01 verbatim there): `SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `No `STALE` DEVSESS1 token to list` there verbatim, no live-stale DEVSESS1 core token there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D91-01 | PITGATE17 PIT dump gate refresh at probe (gate words only, flash STOP unchanged all) | PITGATE17 snapshot-only at v90, no PITGATE17 delta row at v90 | PITGATE17-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D91-01 from v94 unchanged (see v94 §1 D91-01 verbatim there): `Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D90-01 | STOCKSESS18 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS18 snapshot-only at v89, no STOCKSESS18 delta row at v89 | STOCKSESS18-FOLDED-SPEC-CURRENT-010B817-STALE0-FLASH-STOP-UNCHANGED | carried §1 D90-01 from v94 unchanged (see v94 §1 D90-01 verbatim there): `SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (short `010b817` there), `STALE: 0` there, `No STALE token found — nothing to quote verbatim as stale` there verbatim, `CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `1517568` there; stale quoted if any: `No STALE token found — nothing to quote verbatim as stale` there verbatim, no live-stale STOCKSESS1 token there; boot-cause NONE; flash STOP unchanged; device effect: none |

Notes: DEVSESS20 (D95-01 folded) is the closure-words successor to DEVSESS19
carried at v94 (D92-01 carried): `SPEC-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411` there (short `67566c6` there), `Stale count: 0 DEVSESS1 core tokens` there, execution gated — closure words only, not a fresh dump, not flash-GO. Version folded: DEVSESS20.
DEVSESS19 (D92-01 carried) is the closure-words predecessor carried at v94 (D92-01 folded there at v92): `SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` there (short `9779394` there), `Stale count: 0 DEVSESS1 core tokens` there, execution gated — closure words only, not a fresh dump, not flash-GO. DEVSESS19 fallback SPEC-CURRENT carried cross-check here, not folded version at v95 because DEVSESS20 present.
PITGATE18 (D94-01 carried) is the gate-words predecessor carried at v94 (D94-01 folded there): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
STOCKSESS19 (D93-01 carried) is the closure-words predecessor carried at v94 (D93-01 folded there): `SPEC-CURRENT` @`4eb0bd0302050585f76168a26bdf5b7940336770` there (short `4eb0bd0` there), `STALE: 0` there, execution gated — closure words only, not a fresh dump, not flash-GO. STOCKSESS18 fallback cross-check @`010b817` there.`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` there, `need same-package CP+CSC files for 4-slot load` there, `Odin fact (Windows only` there.
PITGATE17 (D91-01 carried) is the gate-words predecessor carried at v94 (D91-01 folded there): `Flash STOP unchanged:`, 389B junk, parser `rc=2`
`BOOT-SIZE-NOT-FOUND`, parser MATCH — gate words only, not a fresh dump, not flash-GO.
STOCKSESS18 (D90-01 carried) is the closure-words predecessor carried at v94: `SPEC-CURRENT` @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there, `STALE: 0` there, CP/CSC absent 2/4, STOP until supplied — closure words only, not a fresh dump, not flash-GO.
Flash STOP unchanged on the D95-01 row (closure words) and on the D94-01 carried row (gate words) and on the D93-01 carried row (closure words) and on the D92-01 carried row (closure words) and on the D91-01 carried row (gate words, measured pit-parse gate governs) and on the D90-01 carried row (closure words) and on every earlier carried row, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate/closure words only on D95-01 DEVSESS20 folded/D94-01 carried/D92-01 carried; closure/stale words only on D93-01 STOCKSESS19 carried/D90-01 carried; stale quoted if any (DEVSESS20 D95-01): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `present locally yet` there RESOLVED ABSENT only, no live-stale DEVSESS1 core token there; stale quoted if any (PITGATE18 D94-01 carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS19 D93-01 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there; stale quoted if any (DEVSESS19 D92-01 carried): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there; stale quoted if any (PITGATE17 D91-01 carried): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS18 D90-01 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS20-folded-v95 (§1 D95-01) / PITGATE18-folded-v94 (§1 D94-01 carried) / STOCKSESS19-folded-v93 (§1 D93-01 carried) / DEVSESS19-folded-v92 (§1 D92-01 carried) / PITGATE17-folded-v91 (§1 D91-01 carried) / STOCKSESS18-folded-v90 (§1 D90-01 carried) / RELEASE101-snapshot (§0) / RELEASE100-snapshot (§0) / RELEASE99-snapshot (§0) / RELEASE98-snapshot (§0) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v95 health sweeps (carried
from v94/v93/v92/v91/v90 §1a, no change — DEVSESS20-folded-v95 (D95-01) / PITGATE18-folded-v94 (D94-01 carried) / STOCKSESS19-folded-v93 (D93-01 carried) / DEVSESS19-folded-v92 (D92-01 carried) / PITGATE17-folded-v91 (D91-01 carried) / STOCKSESS18-folded-v90 (D90-01 carried) / RELEASE101-snapshot (§0) / RELEASE100-snapshot (§0) / RELEASE99-snapshot (§0) / RELEASE98-snapshot (§0) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
DEVSESS20 disposition (D95-01 folded) likewise adds no harness to either set
(`scripts/test-devsess20.py` is its own lane corroboration, `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there, closure words only, `test-devsess20.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE101 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release101.py` PRESENT at snapshot 16253 B, `test-release101.py` is not in the obsolete-4 set).
PITGATE18 disposition (D94-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate18.py` is its own lane corroboration, `Flash STOP unchanged:` there, gate words only, `test-pitgate18.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE100 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release100.py` PRESENT at snapshot, `test-release100.py` is not in the obsolete-4 set).
STOCKSESS19 disposition (D93-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess19.py` is its own lane corroboration, `SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` there, closure words only, `test-stocksess19.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
RELEASE99 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release99.py` PRESENT at snapshot, `test-release99.py` is not in the obsolete-4 set).
STOCKSESS18 disposition (D90-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess18.py` is its own lane corroboration, `SPEC-CURRENT` there, closure words only, `test-stocksess18.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
Obsolete set updated exact list (v95):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no DEVSESS20 file in set, no RELEASE101 file in set, no PITGATE18 file in set, no RELEASE100 file in set, no STOCKSESS19 file in set, no RELEASE99 file in set, no STOCKSESS18 file in set, no DEVSESS19 file in set, no PITGATE17 file in set, no RELEASE98 file in set) — unchanged by DEVSESS20-folded-v95 / PITGATE18-folded-v94-carried / STOCKSESS19-folded-v93-carried / DEVSESS19-folded-v92-carried / PITGATE17-folded-v91-carried / STOCKSESS18-folded-v90-carried / RELEASE101-snapshot-or-absent / RELEASE100-snapshot / RELEASE99-snapshot / RELEASE98-snapshot.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v94 (`READINESS-CHAIN: PASS-L5`, v94 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS20 (D95-01 folded, closure words only) folds no chain link; PITGATE18 (D94-01 carried, gate words only) folds no chain link; STOCKSESS19 (D93-01 carried, closure words only) folds no chain link; DEVSESS19 (D92-01 carried, closure words only) folds no chain link; PITGATE17 (D91-01 carried, gate words only) folds no chain link; STOCKSESS18 (D90-01 carried, closure words only) folds no chain link; RELEASE101 (§0 snapshot only) folds no chain link here; RELEASE100 (§0 snapshot only) folds no chain link here; RELEASE99 (§0 snapshot only) folds no chain link here; RELEASE98 (§0 snapshot only) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v94), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D95-01 is closure words; D94-01 carried is gate words; D93-01 carried is closure words; D92-01 carried is closure words; D91-01 carried is gate words; D90-01 carried is closure words).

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

DEVSESS20 effect on this gate (D95-01 folded, closure words only):
`DEVSESS20-AUDIT.md` PRESENT at snapshot here (17498 B, 139 lines, `scripts/test-devsess20.py` PRESENT 3894 B),
`SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` (short `67566c6`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there, `size=389` there, `mtime_ns=1797012606081462440` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS20): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, `present locally yet` there RESOLVED ABSENT only, no live-stale DEVSESS1 core token there.
Version folded: DEVSESS20 (version folded DEVSESS20); DEVSESS19 fallback SPEC-CURRENT @carried cross-check only, not needed as folded version because DEVSESS20 present.

RELEASE101 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28227 B, 164 lines, `scripts/test-release101.py` PRESENT 16253 B at snapshot, `logs/phase-release101-*` count 1 at snapshot, `tmp/phase-release101` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

PITGATE18 effect on this gate (D94-01 carried, gate words only):
`PITGATE18-AUDIT.md` PRESENT at snapshot here (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE18 carried): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

RELEASE100 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28594 B, 169 lines, `scripts/test-release100.py` PRESENT 16599 B at snapshot, `logs/phase-release100-*` count 5 at snapshot, `tmp/phase-release100` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

STOCKSESS19 effect on this gate (D93-01 carried, closure words only):
`STOCKSESS19-AUDIT.md` PRESENT at snapshot here (13238 B, 167 lines, `scripts/test-stocksess19.py` PRESENT 10460 B),
`SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` (short `4eb0bd0`) there, `STALE: 0` there,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS19): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.

RELEASE99 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28418 B, 171 lines, `scripts/test-release99.py` PRESENT 16038 B at snapshot, `logs/phase-release99-*` count 5 at snapshot, `tmp/phase-release99` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

DEVSESS19 effect on this gate (D92-01 carried, closure words only):
`DEVSESS19-AUDIT.md` PRESENT at snapshot here (17533 B, 140 lines, `scripts/test-devsess19.py` PRESENT 3894 B),
`SPEC-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` (short `9779394`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there, `67108864` there, `1517568` there, `BOOT_bytes = parsed_int × F` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS19): `No `STALE` DEVSESS1 token to list` there verbatim, `## STALE search (verbatim)` there verbatim heading, no live-stale DEVSESS1 core token there.

PITGATE17 effect on this gate (D91-01 carried, gate words only):
`PITGATE17-AUDIT.md` PRESENT at snapshot here (8675 B, 177 lines, `scripts/test-pitgate17.py` PRESENT 7509 B), `Flash STOP unchanged:` there,
live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2`
`BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there, web BOOT `67108864` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
`Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE17 carried): count 0 `STALE` there verbatim absent, count 0 `stale` there, nothing live-stale to quote verbatim there.

STOCKSESS18 effect on this gate (D90-01 carried, closure words only):
`STOCKSESS18-AUDIT.md` PRESENT at snapshot here (13010 B, 163 lines, `scripts/test-stocksess18.py` PRESENT 10326 B),
`SPEC-CURRENT` there @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` (short `010b817`) there, `STALE: 0` there,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS18): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.

Carried gate words unchanged in substance (v94 §3 carried + D95-01/D94-01/D93-01/D92-01/D91-01/D90-01): DEVSESS20
D95-01 folded (`SPEC-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) /
PITGATE18
D94-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
STOCKSESS19
D93-01 carried (`SPEC-CURRENT` @`4eb0bd0302050585f76168a26bdf5b7940336770` there, `STALE: 0` there) /
DEVSESS19
D92-01 carried (`SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` there, `Stale count: 0 DEVSESS1 core tokens` there) /
PITGATE17
D91-01 carried (`Flash STOP unchanged:` there, 389B junk there, parser rc2
`BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
STOCKSESS18
D90-01 carried (`SPEC-CURRENT` @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there) —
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

## 4. Live residuals v95 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V95: 4 (was LIVE-RESIDUALS-V94: 4 at v94) — order CONFIRMED same as v94 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v95
delta row is a closure-words fact (D95-01 DEVSESS20), with
boot-cause NONE and device effect none; D94-01/D93-01/D92-01/D91-01/D90-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v95 row supplies photo text; DEVSESS20 words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE18 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), STOCKSESS19 carried words are closure words only (`SPEC-CURRENT` there, `STOP until supplied` there), DEVSESS19 carried words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), PITGATE17 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, `measured-dump-governs` there), STOCKSESS18 carried words are closure words only (`SPEC-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), RELEASE101 snapshot words are snapshot words only (chain there), RELEASE100 snapshot words are snapshot words only (chain there), RELEASE99 snapshot words are snapshot words only (chain there), RELEASE98 snapshot words are snapshot words only (chain there), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v95 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS20 closure words (D95-01 folded) plus PITGATE18 gate words (D94-01 carried) plus STOCKSESS19 closure words (D93-01 carried) plus DEVSESS19 closure words (D92-01 carried) plus PITGATE17 gate words (D91-01 carried) plus STOCKSESS18 closure words (D90-01 carried) plus RELEASE101 snapshot words (§0) plus RELEASE100 snapshot words (§0) plus RELEASE99 snapshot words (§0) plus RELEASE98 snapshot words (§0) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v95 row adds margin evidence, no rank change without photo.

## 5. Decision tree v95 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v94 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH94-AUDIT.md` §5 (noted verbatim-or-noted: identical to v94 §5 leaf text). DEVSESS20 D95-01 words add no leaf and reword no leaf; PITGATE18 D94-01 carried words add no leaf and reword no leaf; STOCKSESS19 D93-01 carried words add no leaf and reword no leaf; DEVSESS19 D92-01 carried words add no leaf and reword no leaf; PITGATE17 D91-01 carried words add no leaf and reword no leaf; STOCKSESS18 D90-01 carried words add no leaf and reword no leaf; RELEASE101 §0 snapshot words likewise; RELEASE100 §0 snapshot words likewise; RELEASE99 §0 snapshot words likewise; RELEASE98 §0 snapshot words likewise; earlier carried words likewise.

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
14 leaves unchanged). D95-01 words add no new asset and reword no leaf; D94-01 carried words add no new asset and reword no leaf; D93-01 carried words add no new asset and reword no leaf; D92-01 carried words add no new asset and reword no leaf; D91-01 carried words add no new asset and reword no leaf; D90-01 carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (DEVSESS20-closurewords (D95-01 folded) + PITGATE18-gatewords (D94-01 carried) + STOCKSESS19-closurewords (D93-01 carried) + DEVSESS19-closurewords (D92-01 carried) + PITGATE17-gatewords (D91-01 carried) + STOCKSESS18-closurewords (D90-01 carried) + RELEASE101-snapshot (§0) + RELEASE100-snapshot (§0) + RELEASE99-snapshot (§0) + RELEASE98-snapshot (§0) + carried v94 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v94 §6 unchanged
(DEVSESS1 §§0-6 `SPEC-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411` there (D95-01 DEVSESS20 folded §1, successor recheck; version folded DEVSESS20),
PIT dump gate `Flash STOP unchanged:` there (D94-01 carried §1, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`4eb0bd0302050585f76168a26bdf5b7940336770` there (D93-01 carried §1, successor recheck; version folded STOCKSESS19),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`977939417929662d845c80a97eacc12ce922d913` there (D92-01 carried §1, successor recheck; DEVSESS19 fallback SPEC-CURRENT predecessor, not folded version at v95),
PIT dump gate `Flash STOP unchanged:` there (D91-01 carried §1, successor recheck),
STOCKSESS1 §§0-5 `SPEC-CURRENT` @`010b8177d0ba24b3c1a23accaa5e1540a7774f51` there (D90-01 carried §1, successor recheck; fallback version, not needed this lane),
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

D95 effects on this whole sequence: DEVSESS20 (D95-01 folded) closure words only (`SPEC-CURRENT` @67566c6d297be3c4ddb700d1294692d533bcf411, `Stale count: 0 DEVSESS1 core tokens`, version folded DEVSESS20);
PITGATE18 (D94-01 carried) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
STOCKSESS19 (D93-01 carried) closure words only (`SPEC-CURRENT` @4eb0bd0302050585f76168a26bdf5b7940336770, `STALE: 0`, version folded STOCKSESS19);
DEVSESS19 (D92-01 carried) closure words only (`SPEC-CURRENT` @977939417929662d845c80a97eacc12ce922d913, `Stale count: 0 DEVSESS1 core tokens`);
PITGATE17 (D91-01 carried) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
STOCKSESS18 (D90-01 carried) closure words only (`SPEC-CURRENT` @010b8177d0ba24b3c1a23accaa5e1540a7774f51);
RELEASE101 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE100 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE99 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE98 (§0 snapshot only, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth95.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D95/D94/D93/D92/D91/D90 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D95-01 DEVSESS20 `SPEC-CURRENT` +
  `67566c6d297be3c4ddb700d1294692d533bcf411` +
  `67566c6` +
  `BOOT-SIZE-NOT-FOUND` +
  `Stale count: 0 DEVSESS1 core tokens` +
  `Execution stays gated (spec-ready ≠ executed)` +
  `test-devsess20.py` present;
  D94-01 PITGATE18 carried row referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS20 fold / PITGATE18 carried / STOCKSESS19 carried / DEVSESS19 carried / PITGATE17 carried / STOCKSESS18 carried / RELEASE101 snapshot-or-absent / RELEASE100 snapshot / RELEASE99 snapshot / RELEASE98 snapshot
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v94), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH94-AUDIT.md` §5), live bounded checks
  (DEVSESS20 folded tokens live or DEVSESS19 fallback SPEC-CURRENT tokens live if DEVSESS20 absent,
  PITGATE18 carried tokens live,
  STOCKSESS19 carried tokens live,
  DEVSESS19 carried tokens live,
  PITGATE17 carried tokens live,
  STOCKSESS18 carried tokens live,
  RELEASE101 snapshot-or-absent printed,
  RELEASE100 snapshot-or-absent printed,
  RELEASE99 snapshot-or-absent printed,
  RELEASE98 snapshot-or-absent printed,
  dump 389B, parser sha + rc2, PHOTO form carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth95/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth95/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth95-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth95.py`,
`logs/phase-hangsynth95-*.log`. No git ops, no builds, no QEMU.
