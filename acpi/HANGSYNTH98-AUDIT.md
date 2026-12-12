# HANGSYNTH98-AUDIT — hang ruled-out registry v98 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth98/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth98-*.log`.
Base: `acpi/HANGSYNTH97-AUDIT.md` PRESENT (43355 B, 376 lines at snapshot,
`scripts/test-hangsynth97.py` PRESENT 9888 B, `logs/phase-hangsynth97-*`
count 6, `tmp/phase-hangsynth97` ABSENT = lane cleaned, snapshot-or-absent):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D97-01 PITGATE18-carried
closure/gate words there, flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO flash
STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v97
(carried).
This file is a delta vs v97, not a full registry reprint: no v97 verdict
flips on boot-cause; counts carried unchanged.
v98 delta facts: DEVSESS21 PRESENT at snapshot this lane
(17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B,
`logs/phase-devsess21-*` count 6 at snapshot, `tmp/phase-devsess21`
ABSENT at snapshot = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`; landed since v97 snapshot and since this lane's first probe) — folded §1 D98-01 (closure words only, no edit), version folded DEVSESS21 (newest devsess, folded v98 at D98-01; DEVSESS20-carried predecessor already folded v95 at D95-01, NOT re-folded at v98):
`SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, PITGATE19 live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `1517568` there, `measured-dump-governs` there;
stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No STALE token to list` there verbatim in substance (`No `STALE` DEVSESS1 token to list` there), `SPEC-CURRENT`, not `SPEC-STALE` there verbatim, no live-stale DEVSESS1 token there;
flash STOP unchanged;
PITGATE18-carried cross-check §0 (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B,
`logs/phase-pitgate18-*` count 6, `tmp/phase-pitgate18` ABSENT = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`) — carried cross-check §1 D97-01 (gate words only, no edit):
`Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there;
stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there;
flash STOP unchanged;
RELEASE104 sibling snapshot-or-absent this lane: PRESENT at snapshot
(26530 B, 163 lines, `scripts/test-release104.py` PRESENT 14763 B at snapshot, `logs/phase-release104-*` count 5 at snapshot, `tmp/phase-release104` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`) — snapshot §0 only, NOT folded as a separate v98 delta row (snapshot words supporting no gate flip):
chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
RELEASE103-carried cross-check: PRESENT at snapshot (28334 B, 166 lines, `scripts/test-release103.py` PRESENT 16036 B at snapshot, `logs/phase-release103-*` count 5 at snapshot, `tmp/phase-release103` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; sibling at project root, not `acpi/`): chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there;
flash STOP unchanged;
boot-cause effect NONE on every row.
REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V98: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth98-probe.log`):
`acpi/HANGSYNTH97-AUDIT.md` is PRESENT at snapshot (43355 B, 376 lines,
`scripts/test-hangsynth97.py` PRESENT 9888 B, `logs/phase-hangsynth97-*`
count 6, `tmp/phase-hangsynth97` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D97-01 PITGATE18-carried,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS21-AUDIT.md` is PRESENT at snapshot (17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B,
`logs/phase-devsess21-*` count 6, `tmp/phase-devsess21` ABSENT = lane cleaned, snapshot-or-absent;
folded here D98-01, newest devsess, folded v98 (landed since v97 snapshot); sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, closure words only; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No STALE token to list` there in substance, no live-stale DEVSESS1 token there; flash STOP unchanged.
`DEVSESS20-AUDIT.md` is PRESENT at snapshot (17498 B, 139 lines, `scripts/test-devsess20.py` PRESENT 3894 B,
`logs/phase-devsess20-*` count 6, `tmp/phase-devsess20` ABSENT = lane cleaned, snapshot-or-absent;
carried cross-check here D95-01, NOT folded as new v98 row (DEVSESS21 folded instead); sibling at project root, not `acpi/`) — `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there (short `67566c6` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, closure words only; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No STALE token to list` there in substance, no live-stale DEVSESS1 token there; flash STOP unchanged.
`PITGATE18-AUDIT.md` is PRESENT at snapshot (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B,
`logs/phase-pitgate18-*` count 6, `tmp/phase-pitgate18` ABSENT = lane cleaned, snapshot-or-absent;
carried cross-check here D97-01, NOT folded as new v98 row; sibling at project root, not `acpi/`) — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate words only; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; flash STOP unchanged.
`RELEASE104-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (26530 B, 163 lines, `scripts/test-release104.py` PRESENT 14763 B at snapshot, `logs/phase-release104-*` count 5 at snapshot, `tmp/phase-release104` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only here, NOT folded as a v98 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
`RELEASE103-AUDIT.md` sibling snapshot-or-absent: PRESENT at snapshot (28334 B, 166 lines, `scripts/test-release103.py` PRESENT 16036 B at snapshot, `logs/phase-release103-*` count 5 at snapshot, `tmp/phase-release103` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried cross-check here, NOT folded as a v98 delta row; sibling at project root, not `acpi/`; chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there); flash STOP unchanged.
All other v97 §0 siblings are carried here §0 unchanged from
v97 — snapshot tokens as in v97 `acpi/HANGSYNTH97-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH97
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH97-AUDIT.md` (base, `acpi/`) | PRESENT (43355 B, 376 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D97-01 PITGATE18-carried, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS21 fold row at v97 (DEVSESS21 absent at v97 snapshot, landed since) |
| `DEVSESS21-AUDIT.md` (sibling, root) | PRESENT (17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B) at snapshot (`logs/phase-devsess21-*` count 6, `tmp/phase-devsess21` ABSENT = lane cleaned, snapshot-or-absent): folded §1 D98-01, newest devsess — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), closure words only, flash STOP unchanged |
| `DEVSESS20-AUDIT.md` (sibling, root) | PRESENT (17498 B, 139 lines, `scripts/test-devsess20.py` PRESENT 3894 B) at snapshot (`logs/phase-devsess20-*` count 6, `tmp/phase-devsess20` ABSENT = lane cleaned, snapshot-or-absent): carried cross-check §1 D95-01, NOT folded as new v98 row (DEVSESS21 folded instead) — `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there (short `67566c6` there), closure words only, flash STOP unchanged |
| `PITGATE18-AUDIT.md` (sibling, root) | PRESENT (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B) at snapshot (`logs/phase-pitgate18-*` count 6, `tmp/phase-pitgate18` ABSENT = lane cleaned, snapshot-or-absent): carried cross-check §1 D97-01, NOT folded as new v98 row — `Flash STOP unchanged:` there, live dump 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH there, gate words only, flash STOP unchanged |
| `RELEASE104-AUDIT.md` (sibling, root) | PRESENT audit (26530 B, 163 lines, `scripts/test-release104.py` PRESENT 14763 B at snapshot) at snapshot (`logs/phase-release104-*` count 5 at snapshot, `tmp/phase-release104` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; snapshot only, NOT folded §1), flash STOP unchanged |
| `RELEASE103-AUDIT.md` (sibling, root) | PRESENT audit (28334 B, 166 lines, `scripts/test-release103.py` PRESENT 16036 B) at snapshot (`logs/phase-release103-*` count 5 at snapshot, `tmp/phase-release103` ABSENT at snapshot = lane cleaned, snapshot-or-absent stated; carried cross-check, NOT folded §1), flash STOP unchanged |

## 1. Delta table vs v97

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v97; the v98 delta row adds no v97 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS21-folded effect is closure words
only (D98-01 folded, flash STOP unchanged all candidates); DEVSESS20-carried predecessor likewise closure words only; earlier carried rows likewise closure/gate words
only; residuals/tree
NO-CHANGE on every row; harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D98-01 | DEVSESS21 DEVSESS1 §§0-6 re-validation at 329b31e (closure words only, flash STOP unchanged all); newest devsess, landed since v97 snapshot | DEVSESS21 absent at v97, no DEVSESS21 delta row at v97; DEVSESS20 folded at v95 D95-01, carried at v96/v97 (DEVSESS21 absent at this lane's first probe, PRESENT at recheck) | DEVSESS21-FOLDED-SPEC-CURRENT-329B31E-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS21-AUDIT.md` PRESENT (17763 B, 140 lines at snapshot, `scripts/test-devsess21.py` PRESENT 3894 B, `logs/phase-devsess21-*` count 6, `tmp/phase-devsess21` ABSENT at snapshot = lane cleaned, snapshot-or-absent; sibling at project root, not `acpi/`; newest devsess to fold): verdict quoted — `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there, PITGATE19 live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `1517568` there, `measured-dump-governs` there, gate stays STOP all there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No STALE token to list` there in substance (`No `STALE` DEVSESS1 token to list` there), `SPEC-CURRENT`, not `SPEC-STALE` there verbatim, no live-stale DEVSESS1 token there, no verdict flip there; version folded DEVSESS21 (folded v98 D98-01; DEVSESS20-carried predecessor there `SPEC-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411` there, carried cross-check here, NOT re-folded there); PITGATE19 cross-check there (`PITGATE19-AUDIT.md` PRESENT 8670 B 177 lines there at snapshot here, `scripts/test-pitgate19.py` PRESENT 7511 B, `Flash STOP unchanged:` there, gate words only, cross-check here, NOT folded separate v98 row there); PITGATE18-carried cross-check there (`PITGATE18-AUDIT.md` PRESENT 8670 B 177 lines there at snapshot here, `Flash STOP unchanged:` there, carried §0/§1 cross-check here, NOT folded separate v98 row there); RELEASE104 snapshot-or-absent words there (`RELEASE104-AUDIT.md` PRESENT 26530 B 163 lines there at snapshot here, `scripts/test-release104.py` PRESENT 14763 B, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v98 row there); RELEASE103-carried cross-check there (`RELEASE103-AUDIT.md` PRESENT 28334 B 166 lines there at snapshot here, `scripts/test-release103.py` PRESENT 16036 B, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there, snapshot §0 only here, NOT folded separate v98 row there); DEVSESS21 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by DEVSESS21 lane there (`scripts/test-devsess21.py` added by DEVSESS21 lane, corroborates D98-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess21.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays ≤ BOOT, `BOOT-SIZE-NOT-FOUND` there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D97-01 | PITGATE18-carried PIT dump gate refresh (gate words only, flash STOP unchanged all); PITGATE19 absent — no new pitgate | PITGATE19 absent at v96, no PITGATE19 delta row at v96; PITGATE18 folded at v94 D94-01, carried at v95/v96 | PITGATE18-CARRIED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND | carried §1 D97-01 from v97 unchanged (see v97 §1 D97-01 verbatim there): `Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; boot-cause NONE; flash STOP unchanged; device effect: none |
| D95-01 | DEVSESS20 DEVSESS1 §§0-6 re-validation at 67566c6 (closure words only, flash STOP unchanged all) | DEVSESS20 snapshot-only/absent at v94, no DEVSESS20 delta row at v94 | DEVSESS20-FOLDED-SPEC-CURRENT-67566C6-STALE0-FLASH-STOP-UNCHANGED | carried §1 D95-01 from v97/v95 unchanged (see v95 §1 D95-01 verbatim there): `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there; stale quoted if any: `Stale count: 0 DEVSESS1 core tokens` there verbatim, no live-stale DEVSESS1 token there; boot-cause NONE; flash STOP unchanged; device effect: none |

Notes: DEVSESS21 landed since the v97 snapshot (and since this lane's first probe) — folded at v98.
DEVSESS21 (D98-01 folded) is the newest devsess; DEVSESS20 (D95-01 folded, carried) is its predecessor:
`SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (short `329b31e` there), `Stale count: 0 DEVSESS1 core tokens` there, `Execution stays gated (spec-ready ≠ executed)` there — closure words only, not a fresh dump, not flash-GO. Version folded: DEVSESS21 (folded v98 D98-01; DEVSESS20-carried predecessor already folded v95, not re-folded).
PITGATE18 (D94-01 folded, D97-01 carried) is the newest pitgate cross-check carried at v97: `Flash STOP unchanged:` there, live dump 389B junk `size=389` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — gate words only, not a fresh dump, not flash-GO. Carried gate words: `Flash STOP unchanged:` there; STOCKSESS19 slot-map tokens carried: `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, `need same-package CP+CSC files for 4-slot load`, `Odin fact (Windows only` there.
Flash STOP unchanged on the D98-01 row (closure words, DEVSESS21 folded) and on the D97-01 carried row (gate words) and on the D95-01 carried row (closure words) and on every earlier carried row, and rollback STOP unchanged in
substance (CP/CSC files still absent 2/4, carried) on every row.
Gate words only on D97-01 PITGATE18-carried; closure words only on D98-01 DEVSESS21-folded; closure words only on D95-01 DEVSESS20-carried; stale quoted if any (DEVSESS21): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No STALE token to list` there in substance, no live-stale DEVSESS1 token there; stale quoted if any (PITGATE18): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there; stale quoted if any (STOCKSESS19 D93-01 carried): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS21-folded-v98 (§1 D98-01) / DEVSESS20-carried-v95 (§1 D95-01 carried) / PITGATE18-carried-v97 (§1 D97-01 carried) / RELEASE104-snapshot (§0) / RELEASE103-snapshot (§0 carried) likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v98 health sweeps (carried
from v97/v96/v95 §1a, no change — DEVSESS21-folded-v98 (D98-01) / DEVSESS20-carried (D95-01 carried) / PITGATE18-carried-v97 (D97-01 carried) / RELEASE104-snapshot (§0) / RELEASE103-snapshot (§0 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
DEVSESS21 disposition (D98-01 folded, v98) likewise adds no harness to either set
(`scripts/test-devsess21.py` is its own lane corroboration, `SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` there, closure words only, `test-devsess21.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
DEVSESS20 disposition (D95-01 carried) likewise adds no harness to either set
(`scripts/test-devsess20.py` is its own lane corroboration, `SPEC-CURRENT` there @`67566c6d297be3c4ddb700d1294692d533bcf411` there, closure words only, `test-devsess20.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
PITGATE18 disposition (D94-01/D97-01 carried) likewise adds no harness to either set
(`scripts/test-pitgate18.py` is its own lane corroboration, `Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there, gate words only, `test-pitgate18.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKSESS19 disposition (D93-01 carried) likewise adds no harness to either set
(`scripts/test-stocksess19.py` is its own lane corroboration, `SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` there, closure words only, `test-stocksess19.py` is not in the obsolete-4 set; PRESENT at snapshot, snapshot-or-absent).
STOCKREADY18 disposition (§0 carried cross-check) likewise adds no harness to either set
(`scripts/test-stockready18.py` PRESENT at snapshot, `test-stockready18.py` is not in the obsolete-4 set).
RELEASE104 disposition (§0 snapshot-or-absent) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release104.py` PRESENT 14763 B at snapshot, `test-release104.py` is not in the obsolete-4 set).
RELEASE103 disposition (§0 carried snapshot) likewise adds no harness to either set
(PRESENT audit at snapshot this lane, snapshot-or-absent; `scripts/test-release103.py` PRESENT at snapshot 16036 B, `test-release103.py` is not in the obsolete-4 set).
Obsolete set updated exact list (v97):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no DEVSESS21 file in set, no DEVSESS20 file in set, no PITGATE19 file in set, no PITGATE18 file in set, no STOCKSESS19 file in set, no RELEASE104 file in set, no RELEASE103 file in set, no STOCKREADY18 file in set) — unchanged by DEVSESS21-folded-v98 / DEVSESS20-carried / PITGATE18-carried-v97 / RELEASE104-snapshot-or-absent / RELEASE103-carried.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v97 (`READINESS-CHAIN: PASS-L5`, v97 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS21 (D98-01 folded, closure words only) folds no chain link; DEVSESS20-carried (D95-01 carried, closure words only) folds no chain link; PITGATE18-carried (D97-01 carried, gate words only) folds no chain link; STOCKSESS19-carried (closure words only) folds no chain link; STOCKREADY18 (§0 carried cross-check, closure words only) folds no chain link; RELEASE104 (§0 snapshot only) folds no chain link here; RELEASE103 (§0 carried snapshot only) folds no chain link here;
all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v97), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D98-01 is closure words folded; D97-01 carried is gate words).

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

DEVSESS21 effect on this gate (D98-01 folded, closure words only; newest devsess):
`DEVSESS21-AUDIT.md` PRESENT at snapshot here (17763 B, 140 lines, `scripts/test-devsess21.py` PRESENT 3894 B),
`SPEC-CURRENT` there @`329b31ec857478b29510eb0e336f76d547dc5f0b` (short `329b31e`) there, `Stale count: 0 DEVSESS1 core tokens` there,
`Execution stays gated (spec-ready ≠ executed)` there, PITGATE19 live dump still 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (DEVSESS21): `Stale count: 0 DEVSESS1 core tokens` there verbatim, `No STALE token to list` there in substance, no live-stale DEVSESS1 token there.
Version folded: DEVSESS21 (folded v98 D98-01; DEVSESS20-carried predecessor already folded v95, not re-folded at v98).
DEVSESS20-carried predecessor effect (D95-01 carried, closure words only): `DEVSESS20-AUDIT.md` PRESENT 17498 B 139 lines there, `SPEC-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411` (short `67566c6`) there, `Stale count: 0 DEVSESS1 core tokens` there — closure words only, flash STOP unchanged.
PITGATE19 cross-check effect (present at snapshot, gate words only, not a separate v98 row): `PITGATE19-AUDIT.md` PRESENT 8670 B 177 lines there, `scripts/test-pitgate19.py` PRESENT 7511 B, `Flash STOP unchanged:` there, live dump 389B junk `size=389` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there — gate words only, flash STOP unchanged.

PITGATE18 effect on this gate (D97-01/D94-01 carried, gate words only; PITGATE19 absent, no new pitgate):
`PITGATE18-AUDIT.md` PRESENT at snapshot here (8670 B, 177 lines, `scripts/test-pitgate18.py` PRESENT 7511 B),
`Flash STOP unchanged:` there, live dump 389B junk there (`size=389` there, `mtime_ns=1797012606081462440` there, 0 `Entry #` there), parser `rc=2` `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, `16384 × 4096 = 67108864` there, `APPLICABLE-4096` there, `measured-dump-governs` there, `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (PITGATE18): count 0 `STALE` there, count 0 `stale` there, nothing live-stale to quote verbatim there.
Version folded: PITGATE18-carried (already folded v94, not re-folded at v98).

STOCKSESS19 effect on this gate (carried, closure words only; STOCKSESS20 absent, no new stocksess; verdict `STOCKSESS19-CARRIED-SPEC-CURRENT-4EB0BD0-STALE0-FLASH-STOP-UNCHANGED` there):
`STOCKSESS19-AUDIT.md` PRESENT at snapshot here (13238 B, 167 lines, `scripts/test-stocksess19.py` PRESENT 10460 B),
`SPEC-CURRENT` there @`4eb0bd0302050585f76168a26bdf5b7940336770` (short `4eb0bd0`) there, `STALE: 0` there,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `STOP until supplied` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there, `Gate: bisect img 1517568 B must be ≤ BOOT size else STOP` there, `Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP` there — evidence words only, no gate flip there. Flash STOP unchanged.
Stale quoted if any (STOCKSESS19): `No STALE token found — nothing to quote verbatim as stale` there verbatim, `STALE: 0` there verbatim, no live-stale STOCKSESS1 token there.
Version folded: STOCKSESS19-carried (already folded v93, not re-folded at v98; STOCKSESS20 absent).

STOCKREADY18 effect on this gate (§0 carried cross-check, closure words only):
`STOCKREADY18-AUDIT.md` PRESENT at snapshot here (9370 B, 128 lines, `scripts/test-stockready18.py` PRESENT 9287 B),
`RUNBOOK-CURRENT` there @`977939417929662d845c80a97eacc12ce922d913` (short `9779394`) there, `STALE: 0` there,
`CP-PRESENT: NO` there, `slot readiness 2/4` there, `SUPPLY-SOURCE-FOUND` there, `1517568` there — evidence words only, no gate flip there. Flash STOP unchanged.

RELEASE104 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (26530 B, 163 lines, `scripts/test-release104.py` PRESENT 14763 B at snapshot, `logs/phase-release104-*` count 5 at snapshot, `tmp/phase-release104` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

RELEASE103 effect on this gate (§0 carried snapshot only, not folded):
snapshot words only — PRESENT audit at snapshot here (28334 B, 166 lines, `scripts/test-release103.py` PRESENT 16036 B at snapshot, `logs/phase-release103-*` count 5 at snapshot, `tmp/phase-release103` ABSENT at snapshot = lane cleaned, chain `READINESS-CHAIN: PRESENT-L1-L5` there, `PASS: 0 BLOCKED: 7` there, PIT dump 389 B rc2 `BOOT-SIZE-NOT-FOUND` there), no gate flip asserted by this snapshot. Flash STOP unchanged.

Carried gate words unchanged in substance (v97 §3 carried + D98-01/D97-01/D95-01): DEVSESS20
D95-01 carried (`SPEC-CURRENT` @`67566c6d297be3c4ddb700d1294692d533bcf411` there, `Stale count: 0 DEVSESS1 core tokens` there, `BOOT-SIZE-NOT-FOUND` there) /
PITGATE18
D94-01 carried (`Flash STOP unchanged:` there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there) /
STOCKSESS19
D93-01 carried (`SPEC-CURRENT` @`4eb0bd0302050585f76168a26bdf5b7940336770` there, `STALE: 0` there) —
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

## 4. Live residuals v98 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V98: 4 (was LIVE-RESIDUALS-V97: 4 at v97) — order CONFIRMED same as v97 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v98
delta row is a folded closure-words fact (D98-01 DEVSESS21-folded, newest devsess), with
boot-cause NONE and device effect none; D97-01/D95-01 carried rows
likewise gate/closure words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v98 row supplies photo text; DEVSESS21 folded words are closure words only (`SPEC-CURRENT` there, `Execution stays gated (spec-ready ≠ executed)` there), DEVSESS20 carried words are closure words only (`SPEC-CURRENT` there), PITGATE18 carried words are gate words only (`Flash STOP unchanged:` there, `BOOT-SIZE-NOT-FOUND` there), STOCKSESS19 carried words are closure words only (`SPEC-CURRENT` there, `STOP until supplied` there), STOCKREADY18 carried words are closure words only (`RUNBOOK-CURRENT` there, `CP-PRESENT: NO` there, `slot readiness 2/4` there), RELEASE104 snapshot words are snapshot words only, RELEASE103 carried snapshot words are snapshot words only (chain there), still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v98 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS21 closure words (D98-01 folded) plus DEVSESS20 closure words (D95-01 carried) plus PITGATE19 gate words (cross-check) plus PITGATE18 gate words (D97-01 carried) plus STOCKSESS19 closure words (carried) plus STOCKREADY18 closure words (§0) plus RELEASE104 snapshot words (§0) plus RELEASE103 carried snapshot words (§0) prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v98 row adds margin evidence, no rank change without photo.

Confirm/no-reorder: residuals 4 confirm, order CONFIRMED, no reorder, LIVE-RESIDUALS-V98: 4.

## 5. Decision tree v98 (14 leaves unchanged, leaf text verbatim-or-noted)

TREE-LEAVES: 14 — 14 leaves unchanged from v97 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH97-AUDIT.md` §5 (noted verbatim-or-noted: identical to v97 §5 leaf text). DEVSESS21 D98-01 words add no leaf and reword no leaf; DEVSESS20-carried D95-01 words likewise; PITGATE18-carried D97-01 words likewise; RELEASE104 §0 snapshot words likewise; RELEASE103 §0 carried snapshot words likewise; earlier carried words likewise.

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
14 leaves unchanged, tree 14 verbatim-or-noted). D98-01 words add no new asset and reword no leaf; D97-01 carried words add no new asset and reword no leaf; D95-01 carried words likewise; earlier carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (DEVSESS21-closurewords (D98-01 folded) + DEVSESS20-carried-closurewords (D95-01 carried) + PITGATE18-carried-gatewords (D97-01) + STOCKSESS19-carried (§0) + STOCKREADY18-carried (§0) + RELEASE104-snapshot (§0) + RELEASE103-carried (§0) + carried v97 sequence, words only — main-agent/user only)
No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v97 §6 unchanged
(STOCKSESS1 §§0-5 `SPEC-CURRENT` @`4eb0bd0302050585f76168a26bdf5b7940336770` there (carried §1, successor recheck; version folded STOCKSESS19-carried),
DEVSESS1 §§0-6 `SPEC-CURRENT` @`329b31ec857478b29510eb0e336f76d547dc5f0b` there (D98-01 folded §1, successor recheck; DEVSESS20-carried predecessor @`67566c6d297be3c4ddb700d1294692d533bcf411` there),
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

D98 effects on this whole sequence: DEVSESS21 (D98-01 folded) closure words only (`SPEC-CURRENT` @329b31ec857478b29510eb0e336f76d547dc5f0b, `Stale count: 0 DEVSESS1 core tokens`, `Execution stays gated (spec-ready ≠ executed)`, version folded DEVSESS21);
DEVSESS20 (D95-01 carried) closure words only (`SPEC-CURRENT` @67566c6d297be3c4ddb700d1294692d533bcf411, `Stale count: 0 DEVSESS1 core tokens`, version folded DEVSESS20-carried);
PITGATE18 (D97-01 carried) gate words only (`Flash STOP unchanged:`, 389B junk `size=389`, parser rc2 `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, version folded PITGATE18-carried);
STOCKSESS19 (carried) closure words only (`SPEC-CURRENT` @4eb0bd0302050585f76168a26bdf5b7940336770, `STALE: 0`, version folded STOCKSESS19-carried);
STOCKREADY18 (§0 carried) closure words only (`RUNBOOK-CURRENT` @977939417929662d845c80a97eacc12ce922d913);
RELEASE104 (§0 snapshot only, PRESENT audit at snapshot) words only there;
RELEASE103 (§0 carried snapshot only, PRESENT audit at snapshot) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth98.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + D98-01 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D98-01 DEVSESS21-folded `SPEC-CURRENT` +
  `329b31ec857478b29510eb0e336f76d547dc5f0b` +
  `329b31e` +
  `Stale count: 0 DEVSESS1 core tokens` +
  `Execution stays gated (spec-ready ≠ executed)` +
  `BOOT-SIZE-NOT-FOUND` +
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  DEVSESS21 folded, PRESENT at snapshot;
  D97-01/D95-01 carried rows referenced),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token and `BOOT-SIZE-NOT-FOUND` token and
  `SPEC-CURRENT` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS21-folded / DEVSESS20-carried / PITGATE18-carried / RELEASE104-snapshot
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v97), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH97-AUDIT.md` §5), live bounded checks
  (DEVSESS21 folded tokens live, DEVSESS20-carried + PITGATE18-carried + PITGATE19 cross-check + STOCKSESS19-carried + STOCKREADY18 tokens live,
  RELEASE104 snapshot-or-absent printed, RELEASE103 carried tokens live,
  dump 389B, parser sha + PHOTO form carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth98/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth98/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth98-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth98.py`,
`logs/phase-hangsynth98-*.log`. No git ops, no builds, no QEMU.
