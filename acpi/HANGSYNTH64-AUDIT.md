# HANGSYNTH64-AUDIT — hang ruled-out registry v64 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth64/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth64-*.log`.
Base: `acpi/HANGSYNTH63-AUDIT.md` PRESENT (33983 B, 406 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D63-01 PITGATE9
`Flash STOP unchanged:` there, 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there,
parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO
flash STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v63
(carried).
This file is a delta vs v63, not a full registry reprint: no v63 verdict
flips on boot-cause; counts carried unchanged.
v64 delta facts: DEVSESS11 PRESENT at snapshot this lane
(18475 B, 140 lines, `scripts/test-devsess11.py` PRESENT 4724 B,
`logs/phase-devsess11-*` count 6, `tmp/phase-devsess11` ABSENT = lane cleaned,
snapshot-or-absent) — folded §1 D64-01 (closure words only, no edit):
`SPEC-CURRENT`: 0 stale DEVSESS1 core tokens there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there,
live dump still 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there,
`BOOT_bytes` unknown there → STOP all there, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
execution stays gated there (spec-ready ≠ executed there); stale quoted if any:
none quoted as stale DEVSESS1 core token there (`No STALE DEVSESS1 token to list`
there, `Stale count: 0 DEVSESS1 core tokens` there; its STALE-search candidates
there ruled not DEVSESS1 tokens / resolved / context only there), flash STOP unchanged;
OUTCOMERC6 PRESENT at snapshot this lane
(6319 B, 90 lines, `scripts/test-outcomerc6.py` PRESENT 5260 B,
`logs/phase-outcomerc6-*` count 5, `tmp/phase-outcomerc6` ABSENT = lane cleaned,
snapshot-or-absent; `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there) —
carried §0/§6 context only, NOT folded as a v64 delta row, flash STOP unchanged;
RELEASE63 PRESENT at snapshot this lane
(29706 B, 276 lines, `scripts/test-release63.py` PRESENT 16297 B,
`logs/phase-release63-*` count 5, `tmp/phase-release63` ABSENT = lane cleaned,
snapshot-or-absent; HEALTH91 FAIL noted there — `scripts/test-release63.py`
FAIL rc1 there, 3 token fails there) — snapshot §0 only,
NOT folded as a v64 delta row, flash STOP unchanged; boot-cause
effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V64: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth64-probe.log`):
`acpi/HANGSYNTH63-AUDIT.md` is PRESENT at snapshot (33983 B, 406 lines,
`scripts/test-hangsynth63.py` PRESENT 14616 B, `logs/phase-hangsynth63-*`
count 6, `tmp/phase-hangsynth63` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D63-01 PITGATE9-folded,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`DEVSESS11-AUDIT.md` is PRESENT at snapshot (18475 B, 140 lines,
`scripts/test-devsess11.py` PRESENT 4724 B, `logs/phase-devsess11-*`
count 6, `tmp/phase-devsess11` ABSENT = lane cleaned, snapshot-or-absent;
folded here D64-01) — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens there
@9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there, `No STALE DEVSESS1 token to list` there,
live dump still 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there,
no `parsed_int` there, `BOOT_bytes` unknown there → STOP all there, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
web BOOT `67108864` clears every candidate size arithmetically there but
measured-dump-governs there, execution stays gated there (spec-ready ≠ executed
there); stale quoted if any: none quoted as stale DEVSESS1 core token there,
`Stale count: 0 DEVSESS1 core tokens` there; flash STOP unchanged.
`OUTCOMERC6-AUDIT.md` is PRESENT at snapshot (6319 B, 90 lines,
`scripts/test-outcomerc6.py` PRESENT 5260 B, `logs/phase-outcomerc6-*`
count 5, `tmp/phase-outcomerc6` ABSENT = lane cleaned, snapshot-or-absent;
carried §0/§6 context only here, NOT folded as a v64 delta row) —
`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, `SPEC-CURRENT` there
@9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there; flash STOP unchanged.
`RELEASE63-AUDIT.md` is PRESENT at snapshot (29706 B, 276 lines,
`scripts/test-release63.py` PRESENT 16297 B, `logs/phase-release63-*`
count 5, `tmp/phase-release63` ABSENT = lane cleaned, snapshot-or-absent;
snapshot only here, NOT folded as a v64 delta row; HEALTH91 FAIL noted there —
`scripts/test-release63.py` FAIL rc1 there, 3 token fails there,
`HEALTH91-AUDIT.md` PRESENT 16255 B 233 lines at snapshot); flash STOP unchanged.
All other v63 §0 siblings (PITGATE9-carried/HANGRC1/RELEASE62/DEVSESS10/OUTCOMERC5/RELEASE61/PITGATE8-carried/
RELEASE60/DEVSESS9/STOCKSESS8/PHOTOREC7/RELEASE58/OUTCOMERC4/RELEASE57/
STATUSRC1/RELEASE56/SHAFIX57/HEALTH83/PHONEREADY8/RELEASE54/OUTCOMERC3/
STOCKSESS7 and earlier carried rows) are carried here §0 unchanged from
v63 — snapshot tokens as in v63 `acpi/HANGSYNTH63-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH63
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH63-AUDIT.md` (base, `acpi/`) | PRESENT (33983 B, 406 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D63-01 PITGATE9-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS11-revalidation row at v64 freeze in v63 (D61-01 carried there) |
| `DEVSESS11-AUDIT.md` (sibling, root) | PRESENT (18475 B, 140 lines) at snapshot (`scripts/test-devsess11.py` PRESENT 4724 B, `logs/phase-devsess11-*` count 6, `tmp/phase-devsess11` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D64-01 — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there, 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, closure words only, flash STOP unchanged |
| `OUTCOMERC6-AUDIT.md` (sibling, root) | PRESENT (6319 B, 90 lines) at snapshot (`scripts/test-outcomerc6.py` PRESENT 5260 B, `logs/phase-outcomerc6-*` count 5, `tmp/phase-outcomerc6` ABSENT = lane cleaned, snapshot-or-absent; carried §0/§6 context only, NOT folded §1): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, flash STOP unchanged |
| `RELEASE63-AUDIT.md` (sibling, root) | PRESENT (29706 B, 276 lines) at snapshot (`scripts/test-release63.py` PRESENT 16297 B, `logs/phase-release63-*` count 5, `tmp/phase-release63` ABSENT = lane cleaned, snapshot-or-absent; snapshot only, NOT folded §1; HEALTH91 FAIL noted there — `scripts/test-release63.py` FAIL rc1 there), flash STOP unchanged |

## 1. Delta table vs v63

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v62; the v64 delta rows add no v63 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; DEVSESS11 effect is closure words
only (D64-01, flash STOP unchanged all candidates);
D63-01/D62-01/D61-01 carried rows are closure/gate words
only there; residuals/tree NO-CHANGE on every row;
harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D64-01 | DEVSESS11 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS11 not folded at v63 (DEVSESS10 folded D61-01 at v61 is predecessor), no DEVSESS11 delta row at v63 | DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS11-AUDIT.md` PRESENT (18475 B, 140 lines at snapshot, `scripts/test-devsess11.py` PRESENT 4724 B, `logs/phase-devsess11-*` count 6 at snapshot, `tmp/phase-devsess11` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there, `No STALE DEVSESS1 token to list` there, live dump still 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there → STOP all there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, web BOOT `67108864` clears every candidate size arithmetically there but measured-dump-governs there, execution stays gated there (spec-ready ≠ executed there); stale quoted if any: none quoted as stale DEVSESS1 core token there, `Stale count: 0 DEVSESS1 core tokens` there, its STALE-search candidates there ruled not DEVSESS1 tokens / resolved / context only there, nothing to quote verbatim as stale DEVSESS1 core token there, no verdict flip there; DEVSESS11 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no spec edit by DEVSESS11 lane there (`scripts/test-devsess11.py` added by DEVSESS11 lane, corroborates D64-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess11.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (live dump 389B junk rc2 there, `BOOT_bytes` unknown there, measured-dump-governs rule unchanged there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D63-01 | PITGATE9 live PIT dump + parser gate refresh re-validation (gate words only, flash STOP unchanged all) | PITGATE9 not folded at v62 (PITGATE8 folded D62-01 at v62 is predecessor), no PITGATE9 delta row at v62 | PITGATE9-REVALIDATED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | carried §1 D63-01 from v63 unchanged (see v63 §1 D63-01 verbatim there): `PITGATE9-AUDIT.md` PRESENT (8325 B, 174 lines at snapshot, `scripts/test-pitgate9.py` PRESENT 7636 B, `logs/phase-pitgate9-*` count 6 at snapshot, `tmp/phase-pitgate9` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, live dump still 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there → STOP all there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there, web BOOT `67108864` clears every candidate size arithmetically there but measured-dump-governs there; gate line verbatim there via PITGATE9: `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there; stale quoted if any: none quoted there, no stale token quoted in `PITGATE9-AUDIT.md` there, nothing to quote verbatim as stale there, no verdict flip there; PITGATE9 effect gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no spec edit by PITGATE9 lane there (`scripts/test-pitgate9.py` added by PITGATE9 lane, corroborates D63-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate9.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (live dump 389B junk rc2 there, `BOOT_bytes` unknown there, measured-dump-governs rule unchanged there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D62-01 | PITGATE8 live PIT dump + parser gate refresh re-validation (gate words only, flash STOP unchanged all) | PITGATE8 carried D60-01 at v61 (DEVSESS10-folded D61-01 is v61 delta row), no PITGATE8 re-fold at v61 | PITGATE8-REVALIDATED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | carried §1 D62-01 from v62 unchanged (see v62 §1 D62-01 verbatim there): `Flash STOP unchanged:` there, live dump still 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, `BOOT_bytes` unknown there → STOP all there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v64 delta wording by D64-01 closure row above, substance unchanged |
| D61-01 | DEVSESS10 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS10 folded D61-01 at v61 (DEVSESS9 folded D56-01 at v56 is predecessor), no DEVSESS10 delta row at v63 | DEVSESS10-FOLDED-SPEC-CURRENT-CFDBD53-STALE0-FLASH-STOP-UNCHANGED | carried §1 D61-01 from v61 unchanged (see v61 §1 D61-01 verbatim there): `SPEC-CURRENT` there @`cfdbd53` there, `No STALE DEVSESS1 token to list` there, 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; not re-folded as a v63 row (D63-01 is the v63 gate successor row via PITGATE9) |
| D60-01 | PITGATE8 live PIT dump + parser gate refresh (gate words only, flash STOP unchanged all) | PITGATE8 folded D60-01 at v60 (PITGATE7 folded D59-01 at v59 is predecessor), no PITGATE8 delta row at v63 | PITGATE8-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | carried §1 D60-01 from v60 unchanged (see v60 §1 D60-01 verbatim there; v61 §1 D60-01 carried row): `Flash STOP unchanged:` there, live dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there, no `parsed_int` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v63 delta wording by D63-01 revalidation row above, substance unchanged |
| D58-01 | STOCKSESS8 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS8 folded D58-01 at v58 (no STOCKSESS8 folded at v57), no STOCKSESS8 delta row at v63 | STOCKSESS8-FOLDED-SPEC-CURRENT-C0E2C63-STALE0-FLASH-STOP-UNCHANGED | carried §1 D58-01 from v58 unchanged (see v58 §1 D58-01 verbatim there): `SPEC-CURRENT` there @`c0e2c63` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; not re-folded as a v63 row |

Notes: DEVSESS11 (D64-01) is the closure successor to DEVSESS10
folded D61-01: `SPEC-CURRENT` @`9c3d5ffa410b84f2a90885fe2502bff4c666758b` (`9c3d5ff`),
0 stale DEVSESS1 core tokens, `No STALE DEVSESS1 token to list`, 389B junk rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
`67108864` size-GO only, measured-dump-governs, spec-ready ≠ executed —
closure words only, not a fresh dump, not flash-GO. Flash STOP unchanged on the D64-01 row
(dump junk + `BOOT_bytes` unknown governs, not doc/harness wording) and
rollback STOP unchanged in substance (CP/CSC files still absent 2/4,
carried) on every row. Closure/stale words only on D64-01.
OUTCOMERC6 (§0/§6 carried context only, `OUTCOME-CURRENT` there) and
RELEASE63 (§0 snapshot only, PRESENT at snapshot, HEALTH91 FAIL noted there)
fold no v64 row here; successor lanes recheck.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
DEVSESS11-folded-v64 (§1 D64-01) / OUTCOMERC6-carried (§0/§6, not folded) / RELEASE63-snapshot (§0, not folded, HEALTH91 FAIL noted) / PITGATE9-folded-v63 (§1 D63-01 carried) /
PITGATE8-folded-v62 (§1 D62-01 carried) /
DEVSESS10-folded-v61 (§1 D61-01 carried) / PITGATE8-folded-v60 (§1 D60-01 carried) / STOCKSESS8-folded (§1 D58-01 carried) /
DEVSESS9-folded (carried) /
STATUSRC1-folded (carried) / RELEASE56-folded (carried) /
SHAFIX57-folded / HEALTH83-PRESENT-cleaned / STOCKSESS7-restated /
PHONEREADY8 / RELEASE54 / DEVSESS8-folded / OUTCOMERC3 / RELEASE53 /
PITGATE6-folded / RELEASE52 / STOCKSESS7-folded / SHAFIX56-folded /
RELEASE49 / HEALTH78 / DEVSESS7-folded / OUTCOMERC2 / RELEASE48 /
PITGATE5-folded / SHAFIX55-folded / STATUSRC3 / STOCKSESS6-folded /
DEVSESS6-folded / PHONEREADY6 / RELEASE45 / PITGATE4-folded / RELEASE43 /
STOCKSESS5-folded / STATUS51-folded / RELEASE42 / OUTCOMERC1-folded /
PHOTOREC4-landed / RELEASE41 / RELEASE40 / DEVSESS5-landed /
RELEASE38-landed / PITGATE3(carried) / RELEASE37(carried) /
RELEASE36(PRESENT-carried) — OUTCOME3 / GUIDE46 / PHOTOREC3 / RELEASE35 /
DEVSESS4 / OUTCOME2 / RELEASE34 / BISECT3 / SHAFIX52 / SHAFIX53 / RELEASE33
likewise add none, none adds or removes an obsolete harness) — health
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

Notes: Obsolete-4 set restated verbatim for v64 health sweeps (carried
from v63/v62 §1a, no change — DEVSESS11-folded-v64 (D64-01) /
OUTCOMERC6-carried (§0/§6) / RELEASE63-snapshot (§0, HEALTH91 FAIL noted) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
DEVSESS11 disposition (D64-01) likewise adds no harness to either set
(`scripts/test-devsess11.py` is its own lane corroboration, closure words only).
OUTCOMERC6 disposition (§0/§6 carried context) likewise adds no harness to either set
(`scripts/test-outcomerc6.py` is its own lane corroboration, `OUTCOME-CURRENT` there).
RELEASE63 disposition (§0 snapshot, HEALTH91 FAIL noted) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release63.py` FAIL rc1 there per HEALTH91).
PITGATE9/DEVSESS10/OUTCOMERC5/RELEASE61 dispositions (carried)
likewise add none.
Obsolete set updated exact list (v64):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
no DEVSESS11 file in set, no OUTCOMERC6 file in set, no RELEASE63 file in set, no PITGATE9 file in set, no RELEASE62 file in set, no HANGRC1 file in set, no RELEASE61 file in set, no OUTCOMERC5 file in set, no RELEASE60 file in set, no DEVSESS10 file in set, no RELEASE59 file in set, no DEVSESS9 file in set, no STOCKSESS8 file in set, no PHOTOREC7 file in set, no RELEASE58 file in set, no
PITGATE8 file in set, no PITGATE7 file in set, no OUTCOMERC4 file in set, no RELEASE57 file in set, no
DEVSESS9 file in set, no STATUSRC1 file in set, no RELEASE56 file in set, no
SHAFIX57 file in set, no HEALTH83 file in set, no STOCKSESS7-restated file in set, no PHONEREADY8 file in set, no RELEASE54
file in set, no DEVSESS8 file in set, no OUTCOMERC3 file in set, no
RELEASE53 file in set, no PITGATE6 file in set, no RELEASE52 file in set, no
STOCKSESS7 file in set, no SHAFIX56 file in set, no RELEASE49 file in set, no
HEALTH78 file in set, no DEVSESS7 file in set, no OUTCOMERC2 file in set, no
RELEASE48 file in set, no PITGATE5 file in set, no SHAFIX55 file in set, no
STATUSRC3 file in set, no STOCKSESS6 file in set, no DEVSESS6 file in set, no
PHONEREADY6 file in set, no RELEASE45 file in set, no PITGATE4 file in set, no
RELEASE43 file in set, no STOCKSESS5 file in set, no STATUS51 file in set, no
RELEASE42 file in set, no DEVSESS5 file in set, no RELEASE38 file in set, no
OUTCOMERC1 file in set, no PHOTOREC4 file in set, no RELEASE41 file in set, no
RELEASE40 file in set, no PHONEREADY4 file in set, no STOCKREADY2 file in set,
no SHAFIX54 file in set, no RELEASE37 file in set, no RELEASE36 file in set, no
PITGATE3 file in set, no OUTCOME3 file in set, no GUIDE46 file in set, no
PHOTOREC3 file in set, no RELEASE35 file in set, no DEVSESS4 file in set, no
OUTCOME2 file in set, no RELEASE34 file in set, no BISECT3 file in set, no
SHAFIX52 file in set, no SHAFIX53 file in set, no RELEASE33 file in set, no
GUIDE45 file in set) — unchanged by DEVSESS11-folded-v64 / OUTCOMERC6-carried / RELEASE63-snapshot (HEALTH91 FAIL noted) / PITGATE9-folded-v63 (carried) /
PITGATE8-folded-v62 (carried) / DEVSESS10-folded-v61 (carried) / PITGATE8-folded-v60 (carried).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v63 (`READINESS-CHAIN: PASS-L5`, v63 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. DEVSESS11 (D64-01, closure words only) folds no chain link; OUTCOMERC6 (§0/§6 carried context only) folds no chain link here; RELEASE63 (§0 snapshot only, HEALTH91 FAIL noted) folds no chain link here;
PITGATE9/DEVSESS10/OUTCOMERC5/RELEASE61 (carried) likewise fold
no chain link; all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v63), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D64-01 is DEVSESS11 closure words).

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

DEVSESS11 effect on this gate (D64-01, closure words only):
`SPEC-CURRENT`: 0 stale DEVSESS1 core tokens there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there,
live dump still 389B junk there, parser rc2 there, `BOOT-SIZE-NOT-FOUND` gate
token there, no `parsed_int` there, `BOOT_bytes` unknown there → STOP all there,
parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
execution stays gated there (spec-ready ≠ executed there) — evidence words
only, no gate flip there. Flash STOP unchanged.

RELEASE63 effect on this gate (§0 snapshot only, not folded; HEALTH91 FAIL noted):
snapshot words only — PRESENT at snapshot here (29706 B, 276 lines),
`scripts/test-release63.py` PRESENT at snapshot, logs count 5 at snapshot,
`scripts/test-release63.py` FAIL rc1 there per HEALTH91, no gate flip asserted
by this fold. Flash STOP unchanged.

OUTCOMERC6 effect on this gate (§0/§6 carried context only, not folded):
`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there — evidence words only,
no gate flip asserted by this carry. Flash STOP unchanged.

Carried gate words unchanged in substance (v63 §3 carried): DEVSESS11 D64-01 (`SPEC-CURRENT` there @`9c3d5ffa410b84f2a90885fe2502bff4c666758b` (`9c3d5ff`) there, 0 stale DEVSESS1 core tokens there) / PITGATE9 D63-01 (carried, gate words only) / DEVSESS10
D61-01 (carried) (`SPEC-CURRENT` there @`cfdbd53255a7923924e467483b7e52ccb9d1950f` (`cfdbd53`) there, 0 stale DEVSESS1 core tokens there) / STOCKSESS8 D58-01 / OUTCOMERC4 D57-02 (`OUTCOME-CURRENT`
@`9c16c7472f13bdea40eab67cb9bec95db2085b72`, `DECISION-ROWS: 27` there) / DEVSESS9 etc. — live dump
still 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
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

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 4. Live residuals v64 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V64: 4 — order CONFIRMED same as v63 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v64
delta row is a closure fact (D64-01), with
boot-cause NONE and device effect none; D63-01/D61-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v64 row supplies photo text; PITGATE9 words are wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v64 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: DEVSESS11 revalidated closure (D64-01) plus PITGATE9 D63-01 carried gate words prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v64 row adds margin evidence, no rank change without photo.

## 5. Decision tree v64 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v63 §5 / v62 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH63-AUDIT.md` §5. DEVSESS11 D64-01 words add no leaf and reword no leaf.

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
14 leaves unchanged). D64-01 words add no new asset and reword no
leaf; D63-01/D61-01 carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6 re-validated DEVSESS11 (D64-01 folded) + PITGATE9-gatewords (D63-01 carried) + carried v63 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v63 §6 unchanged
(DEVSESS1 §§0-6 `SPEC-CURRENT`, DEVSESS9 re-validates `SPEC-CURRENT`
@`9c16c7472f13bdea40eab67cb9bec95db2085b72` (`9c16c74`) there, DEVSESS11
D64-01 `SPEC-CURRENT` there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there,
0 stale DEVSESS1 core tokens there (folded §1, successor recheck),
DEVSESS10 carried D61-01 `SPEC-CURRENT` there
@cfdbd53255a7923924e467483b7e52ccb9d1950f (`cfdbd53`) there, STOCKSESS1
§§0-5 `SPEC-CURRENT` `STALE: 0`, STOCKSESS8 re-validates `SPEC-CURRENT`
@`c0e2c639188cbcc371b5e4228f37469c50739356` (`c0e2c63`) there, rollback
STOP-until-CP/CSC-supplied 2/4, Odin on Windows only, #502 `NO-EVIDENCE`).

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

D64 effects on this whole sequence: DEVSESS11 (D64-01) closure words
only (`SPEC-CURRENT` @9c3d5ffa410b84f2a90885fe2502bff4c666758b
(`9c3d5ff`), 0 stale DEVSESS1 core tokens, `No STALE DEVSESS1 token to list`,
389B junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
`67108864` size-GO only, measured-dump-governs, spec-ready ≠ executed);
PITGATE9 carried D63-01 gate words only (`Flash STOP unchanged:`, 389B junk,
parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
OUTCOMERC6 carried context words only (`OUTCOME-CURRENT` there,
`DECISION-ROWS: 27` there);
RELEASE63 (§0 snapshot only, PRESENT at snapshot, HEALTH91 FAIL noted) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth64.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D64 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D64-01 DEVSESS11 `SPEC-CURRENT` +
  0 stale DEVSESS1 core tokens @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) +
  `No STALE DEVSESS1 token to list` + 389B junk rc2 `BOOT-SIZE-NOT-FOUND` +
  no `parsed_int` + `BOOT_bytes` unknown + STOP all + parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  stale quoted if any: none quoted as stale DEVSESS1 core token +
  `test-devsess11.py` present + `BOOT-SIZE-NOT-FOUND` token +
  `OUTCOME-CURRENT` token),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87ce…` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; DEVSESS11 fold/OUTCOMERC6 carried/RELEASE63 snapshot (HEALTH91 FAIL noted)
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v63), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH63-AUDIT.md` §5), live bounded checks
  (DEVSESS11 folded tokens live, OUTCOMERC6 carried tokens live,
  RELEASE63 snapshot-or-absent printed only (HEALTH91 FAIL noted),
  dump 389B, parser sha + rc2, PHONE/STOCK forms carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth64/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth64/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth64-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth64.py`,
`logs/phase-hangsynth64-*.log`. No git ops, no builds, no QEMU.
