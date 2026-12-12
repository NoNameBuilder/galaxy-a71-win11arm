# HANGSYNTH66-AUDIT — hang ruled-out registry v66 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth66/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth66-*.log`.
Base: `acpi/HANGSYNTH65-AUDIT.md` PRESENT (39701 B, 454 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D65-01 OUTCOMERC6
`OUTCOME-CURRENT` @`cfdbd53255a7923924e467483b7e52ccb9d1950f` (`cfdbd53`)
there, 0 stale items live there, `DECISION-ROWS: 27` there, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there,
flash STOP unchanged there), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO
flash STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged at v65
(carried).
This file is a delta vs v65, not a full registry reprint: no v65 verdict
flips on boot-cause; counts carried unchanged.
v66 delta facts: PHONEREADY11 PRESENT at snapshot this lane
(8472 B, 106 lines, `scripts/test-phoneready11.py` PRESENT 9891 B,
`logs/phase-phoneready11-*` count 6, `tmp/phase-phoneready11` ABSENT = lane cleaned,
snapshot-or-absent) — folded §1 D66-01 (closure words only, no edit):
`RUNBOOK-CURRENT` there @`e2f0f378e48cb02227fdeff5a667e41b9a825358`
(short `e2f0f37`) there, `RUNBOOK-CURRENT — no STALE token found` there,
STALE list empty there (`No STALE verbatim token to list` there),
`PHONE-READY.md` 52 lines, 4724 B, sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
S1 `SUPPLY-SOURCE-FOUND` live there, S2 `AP-PRESENT: YES` live there,
cap `lines <=52 (got 52)` there, gate STOP rc2 unchanged there
(PITGATE9 `size=389`, `BOOT-SIZE-NOT-FOUND`, `67108864` web-only there);
stale quoted if any: no live STALE there, 5 stale-candidate rows quoted
absent there (short forms §1 D66-01); flash STOP unchanged;
PHOTOREC9 PRESENT at snapshot this lane
(12025 B, 126 lines, `scripts/test-photorec9.py` PRESENT 7065 B,
`logs/phase-photorec9-*` count 5, `tmp/phase-photorec9` ABSENT = lane cleaned,
snapshot-or-absent; `PHOTO-CURRENT` there) —
carried §0/§6 context only, NOT folded as a v66 delta row, flash STOP unchanged;
RELEASE65 PRESENT at snapshot this lane
(30186 B, 279 lines, `scripts/test-release65.py` PRESENT 16441 B,
`logs/phase-release65-*` count 5 at snapshot, `tmp/phase-release65` ABSENT = lane cleaned
at snapshot, snapshot-or-absent;
chain `READINESS-CHAIN: PRESENT-L1-L5` there) — snapshot §0 only,
NOT folded as a v66 delta row, flash STOP unchanged; boot-cause
effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V66: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth66-probe.log`):
`acpi/HANGSYNTH65-AUDIT.md` is PRESENT at snapshot (39701 B, 454 lines,
`scripts/test-hangsynth65.py` PRESENT 16199 B, `logs/phase-hangsynth65-*`
count 5, `tmp/phase-hangsynth65` ABSENT = lane cleaned, snapshot-or-absent)
— base: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D65-01 OUTCOMERC6-FOLDED,
DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; flash STOP unchanged.
`PHONEREADY11-AUDIT.md` is PRESENT at snapshot (8472 B, 106 lines,
`scripts/test-phoneready11.py` PRESENT 9891 B, `logs/phase-phoneready11-*`
count 6, `tmp/phase-phoneready11` ABSENT = lane cleaned, snapshot-or-absent;
folded here D66-01) — `RUNBOOK-CURRENT` there @`e2f0f378e48cb02227fdeff5a667e41b9a825358`
(short `e2f0f37`) there, `RUNBOOK-CURRENT — no STALE token found` there,
STALE list empty there, `PHONE-READY.md` 52 lines sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
S1 `SUPPLY-SOURCE-FOUND` live there, S2 `AP-PRESENT: YES` live there,
cap `lines <=52 (got 52)` there, gate STOP rc2 there (`size=389`,
`BOOT-SIZE-NOT-FOUND`, `67108864` web-only there); stale quoted if any:
none live there, 5 stale-candidate rows quoted absent there (short §1 D66-01);
flash STOP unchanged.
`PHOTOREC9-AUDIT.md` is PRESENT at snapshot (12025 B, 126 lines,
`scripts/test-photorec9.py` PRESENT 7065 B, `logs/phase-photorec9-*`
count 5, `tmp/phase-photorec9` ABSENT = lane cleaned, snapshot-or-absent;
carried §0/§6 context only here, NOT folded as a v66 delta row) —
`PHOTO-CURRENT` there, 48 lines there, sha
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there,
2 MISSING context gaps-not-stale there (no fd12 §5 field, no standalone `(A1)` label there);
flash STOP unchanged.
`RELEASE65-AUDIT.md` is PRESENT at snapshot (30186 B, 279 lines,
`scripts/test-release65.py` PRESENT 16441 B, `logs/phase-release65-*`
count 5 at snapshot, `tmp/phase-release65` ABSENT = lane cleaned at snapshot,
snapshot-or-absent; snapshot only here, NOT folded as a v66 delta row;
chain `READINESS-CHAIN: PRESENT-L1-L5` there, PASS 0 BLOCKED 7 there);
flash STOP unchanged.
All other v65 §0 siblings (OUTCOMERC6-carried (`OUTCOMERC6-AUDIT.md` 6319 B, 90 lines, R01–R27 intact there)/DEVSESS11-carried/PITGATE9-carried/HANGRC1/RELEASE64-carried (`RELEASE64-AUDIT.md` 30019 B, 279 lines)/DEVSESS10/OUTCOMERC5/RELEASE61/PITGATE8-carried/
RELEASE60/DEVSESS9/STOCKSESS8/PHOTOREC7/RELEASE58/OUTCOMERC4/RELEASE57/
STATUSRC1/RELEASE56/SHAFIX57/HEALTH83/PHONEREADY8/RELEASE54/OUTCOMERC3/
STOCKSESS7 and earlier carried rows) are carried here §0 unchanged from
v65 — snapshot tokens as in v65 `acpi/HANGSYNTH65-AUDIT.md` §0, successor
recheck, no gate flip, boot-cause NONE.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH65
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH65-AUDIT.md` (base, `acpi/`) | PRESENT (39701 B, 454 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D65-01 OUTCOMERC6-FOLDED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no PHONEREADY11-fold row at v65 freeze in v65 (carried §0/§6 there) |
| `PHONEREADY11-AUDIT.md` (sibling, root) | PRESENT (8472 B, 106 lines) at snapshot (`scripts/test-phoneready11.py` PRESENT 9891 B, `logs/phase-phoneready11-*` count 6, `tmp/phase-phoneready11` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D66-01 — `RUNBOOK-CURRENT` there @`e2f0f37` there, STALE list empty there, `67108864` web-only there, closure words only, flash STOP unchanged |
| `PHOTOREC9-AUDIT.md` (sibling, root) | PRESENT (12025 B, 126 lines) at snapshot (`scripts/test-photorec9.py` PRESENT 7065 B, `logs/phase-photorec9-*` count 5, `tmp/phase-photorec9` ABSENT = lane cleaned, snapshot-or-absent; carried §0/§6 context only, NOT folded §1): `PHOTO-CURRENT` there, flash STOP unchanged |
| `RELEASE65-AUDIT.md` (sibling, root) | PRESENT (30186 B, 279 lines) at snapshot (`scripts/test-release65.py` PRESENT 16441 B, `logs/phase-release65-*` count 5 at snapshot, `tmp/phase-release65` ABSENT = lane cleaned at snapshot, snapshot-or-absent; snapshot only, NOT folded §1), flash STOP unchanged |

## 1. Delta table vs v65

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v65; the v66 delta rows add no v65 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; PHONEREADY11 effect is closure words
only (D66-01, flash STOP unchanged all candidates);
D65-01/D64-01/D63-01/D61-01 carried rows are closure/gate words
only there; residuals/tree NO-CHANGE on every row;
harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D66-01 | PHONEREADY11 PHONE-READY.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | PHONEREADY11 not folded at v65, no PHONEREADY11 delta row at v65 | PHONEREADY11-FOLDED-RUNBOOK-CURRENT-E2F0F37-STALE0-FLASH-STOP-UNCHANGED | `PHONEREADY11-AUDIT.md` PRESENT (8472 B, 106 lines at snapshot, `scripts/test-phoneready11.py` PRESENT 9891 B, `logs/phase-phoneready11-*` count 6 at snapshot, `tmp/phase-phoneready11` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `RUNBOOK-CURRENT` there @`e2f0f378e48cb02227fdeff5a667e41b9a825358` (short `e2f0f37`) there, `RUNBOOK-CURRENT — no STALE token found` there, STALE list empty there, `No STALE verbatim token to list` there, `PHONE-READY.md` 52 lines, 4724 B, sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there, S1 live there, S2 live there, cap `lines <=52 (got 52)` there, exact CP/CSC/HOME_CSC `.tar.md5` tokens there, `slot readiness 2/4` there, still-absent `CP-PRESENT: NO` there, prior `PHONEREADY10-AUDIT.md` (`RUNBOOK-CURRENT` @`d8f87e528cec20dd158bd5cbac672e2c0bd57567`, short `d8f87e5`) there; GATE: same-session print-pit plus pit-parse plus `Gate: img size must be ≤ BOOT size else STOP — do not flash.` there, PITGATE9 live `size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND`, `67108864` web-only, `measured-dump-governs` there; stale quoted if any: no live STALE verbatim there (`No STALE verbatim token to list` there), 5 stale-candidate rows quoted absent short there — (1) "`It is not present locally yet`" NO to live "`It is present locally now (5853721210 B)`" there, (2) non-meta AP name NO to only `_meta_OS13` form there, (3) `SUPPLY-SOURCE-FOUND` absent NO, (4) lines >52 NO, (5) gate loosening NO; nothing live-stale to quote verbatim there, no verdict flip there; PHONEREADY11 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold and no doc edit by PHONEREADY11 lane there (`scripts/test-phoneready11.py` added by PHONEREADY11 lane, corroborates D66-01), no obsolete-4/fixed-3 addition (§1a) — `test-phoneready11.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates (gate stays measured pit-parse there, `BOOT-SIZE-NOT-FOUND` fallback there); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D65-01 | OUTCOMERC6 OUTCOME-AUDIT.md re-validation at current HEAD (closure words only, flash STOP unchanged all) | OUTCOMERC6 carried §0/§6 at v64 (OUTCOMERC5 folded predecessor carried there), no OUTCOMERC6 delta row at v64 | OUTCOMERC6-FOLDED-OUTCOME-CURRENT-DECISION27-STALE0-FLASH-STOP-UNCHANGED | carried §1 D65-01 from v65 unchanged (see v65 §1 D65-01 verbatim there): `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there, `PRESENT (landed, 48 lines)` there, §2 boot12-fd12 row live there (1564672 B, sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` there), `67108864` absent-and-correctly-absent there, gate stays measured pit-parse `BOOT-SIZE-NOT-FOUND` there; boot-cause NONE; flash STOP unchanged; superseded as v66 delta wording by D66-01 closure row above, substance unchanged |
| D64-01 | DEVSESS11 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS11 not folded at v63 (DEVSESS10 folded D61-01 at v61 is predecessor), no DEVSESS11 delta row at v63 | DEVSESS11-FOLDED-SPEC-CURRENT-9C3D5FF-STALE0-FLASH-STOP-UNCHANGED | carried §1 D64-01 from v64 unchanged (see v64 §1 D64-01 verbatim there): `SPEC-CURRENT` there @9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`) there, 0 stale DEVSESS1 core tokens there, 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v66 delta wording by D66-01 closure row above, substance unchanged |
| D63-01 | PITGATE9 live PIT dump + parser gate refresh re-validation (gate words only, flash STOP unchanged all) | PITGATE9 not folded at v62 (PITGATE8 folded D62-01 at v62 is predecessor), no PITGATE9 delta row at v62 | PITGATE9-REVALIDATED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | carried §1 D63-01 from v63 unchanged (see v63 §1 D63-01 verbatim there): `Flash STOP unchanged:` there, live dump still 389B junk there, parser rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v66 delta wording by D66-01 closure row above, substance unchanged |
| D62-01 | PITGATE8 live PIT dump + parser gate refresh re-validation (gate words only, flash STOP unchanged all) | PITGATE8 carried D60-01 at v61 (DEVSESS10-folded D61-01 is v61 delta row), no PITGATE8 re-fold at v61 | PITGATE8-REVALIDATED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | carried §1 D62-01 from v62 unchanged (see v62 §1 D62-01 verbatim there): `Flash STOP unchanged:` there, 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; superseded as v66 delta wording by D66-01 closure row above, substance unchanged |
| D61-01 | DEVSESS10 DEVSESS1 §§0-6 re-validation at current HEAD (closure words only, flash STOP unchanged all) | DEVSESS10 folded D61-01 at v61 (DEVSESS9 folded D56-01 at v56 is predecessor), no DEVSESS10 delta row at v64 | DEVSESS10-FOLDED-SPEC-CURRENT-CFDBD53-STALE0-FLASH-STOP-UNCHANGED | carried §1 D61-01 from v61 unchanged (see v61 §1 D61-01 verbatim there): `SPEC-CURRENT` there @`cfdbd53` there, `No STALE DEVSESS1 token to list` there, 389B junk rc2 `BOOT-SIZE-NOT-FOUND` there, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` there; boot-cause NONE; flash STOP unchanged; not re-folded as a v66 row (D66-01 is the v66 closure successor row via PHONEREADY11; D64-01 via DEVSESS11) |
| D58-01 | STOCKSESS8 STOCKSESS1 §§0-5 re-validation at current HEAD (closure words only, flash STOP unchanged all) | STOCKSESS8 folded D58-01 at v58 (no STOCKSESS8 folded at v57), no STOCKSESS8 delta row at v64 | STOCKSESS8-FOLDED-SPEC-CURRENT-C0E2C63-STALE0-FLASH-STOP-UNCHANGED | carried §1 D58-01 from v58 unchanged (see v58 §1 D58-01 verbatim there): `SPEC-CURRENT` there @`c0e2c63` there, `STALE: 0` there; boot-cause NONE; flash STOP unchanged; not re-folded as a v66 row |

Notes: PHONEREADY11 (D66-01) is the closure successor to PHONEREADY10
carried at v65: `RUNBOOK-CURRENT` @`e2f0f37`, `RUNBOOK-CURRENT — no STALE token found`,
STALE list empty, `PHONE-READY.md` 52 lines sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
S1 `SUPPLY-SOURCE-FOUND` live, S2 `AP-PRESENT: YES` live,
cap `lines <=52 (got 52)`, gate STOP rc2 (`size=389`, `BOOT-SIZE-NOT-FOUND`),
`67108864` web-only, `measured-dump-governs` — closure words only, not a
fresh dump, not flash-GO.
Flash STOP unchanged on the D66-01 row (measured pit-parse gate governs,
not doc/harness wording) and rollback STOP unchanged in substance
(CP/CSC files still absent 2/4, carried) on every row. Closure/stale
words only on D66-01; stale quoted if any: none live there, 5 stale-candidate
rows quoted absent short in D66-01.
PHOTOREC9 (§0/§6 carried context only, `PHOTO-CURRENT` there) and
RELEASE65 (§0 snapshot only, PRESENT at snapshot, `tmp/phase-release65` ABSENT
at snapshot, `logs/phase-release65-*` count 5 at snapshot) fold no v66 row here; successor lanes recheck.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by
PHONEREADY11-folded-v66 (§1 D66-01) / OUTCOMERC6-folded-v65 (§1 D65-01 carried) / PHOTOREC9-context (§0/§6, not folded) / RELEASE65-snapshot (§0, not folded) / RELEASE64-snapshot (§0, carried) / DEVSESS11-folded-v64 (§1 D64-01 carried) / PITGATE9-folded-v63 (§1 D63-01 carried) /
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

Notes: Obsolete-4 set restated verbatim for v66 health sweeps (carried
from v65/v64 §1a, no change — PHONEREADY11-folded-v66 (D66-01) /
OUTCOMERC6-folded-v65 (D65-01 carried) /
PHOTOREC9-context (§0/§6) / RELEASE65-snapshot (§0) / RELEASE64-snapshot (§0, carried) / DEVSESS11-folded-v64 (D64-01 carried) add none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PHONEREADY11 disposition (D66-01) likewise adds no harness to either set
(`scripts/test-phoneready11.py` is its own lane corroboration, `RUNBOOK-CURRENT` there, closure words only).
OUTCOMERC6 disposition (D65-01 carried) likewise adds no harness to either set
(`scripts/test-outcomerc6.py` is its own lane corroboration, `OUTCOME-CURRENT` there, closure words only).
PHOTOREC9 disposition (§0/§6 carried context) likewise adds no harness to either set
(`scripts/test-photorec9.py` is its own lane corroboration, `PHOTO-CURRENT` there).
RELEASE65 disposition (§0 snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane, snapshot-or-absent; `scripts/test-release65.py` PRESENT at snapshot).
RELEASE64 disposition (carried snapshot) likewise adds no harness to either set
(PRESENT at snapshot this lane in v65, snapshot-or-absent; `scripts/test-release64.py` PRESENT there).
DEVSESS11 disposition (D64-01 carried) likewise adds no harness to either set
(`scripts/test-devsess11.py` is its own lane corroboration, closure words only).
PITGATE9/DEVSESS10/OUTCOMERC5/RELEASE61 dispositions (carried)
likewise add none.
Obsolete set updated exact list (v66):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
no PHONEREADY11 file in set, no RELEASE65 file in set, no OUTCOMERC6 file in set, no PHOTOREC9 file in set, no RELEASE64 file in set, no DEVSESS11 file in set, no RELEASE63 file in set, no PITGATE9 file in set, no RELEASE62 file in set, no HANGRC1 file in set, no RELEASE61 file in set, no OUTCOMERC5 file in set, no RELEASE60 file in set, no DEVSESS10 file in set, no RELEASE59 file in set, no DEVSESS9 file in set, no STOCKSESS8 file in set, no PHOTOREC7 file in set, no RELEASE58 file in set, no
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
GUIDE45 file in set) — unchanged by PHONEREADY11-folded-v66 / OUTCOMERC6-folded-v65 (carried) / PHOTOREC9-context / RELEASE65-snapshot / RELEASE64-snapshot (carried) / DEVSESS11-folded-v64 (carried) / PITGATE9-folded-v63 (carried) /
PITGATE8-folded-v62 (carried) / DEVSESS10-folded-v61 (carried) / PITGATE8-folded-v60 (carried).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v65 (`READINESS-CHAIN: PASS-L5`, v65 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PHONEREADY11 (D66-01, closure words only) folds no chain link; OUTCOMERC6 (D65-01 carried) likewise folds no chain link; PHOTOREC9 (§0/§6 carried context only) folds no chain link here; RELEASE65 (§0 snapshot only) folds no chain link here; RELEASE64 (carried) likewise folds no chain link; DEVSESS11 (D64-01 carried) likewise folds no chain link;
PITGATE9/DEVSESS10/OUTCOMERC5/RELEASE61 (carried) likewise fold
no chain link; all earlier carried rows likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v65), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D66-01 is PHONEREADY11 closure words).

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

OUTCOMERC6 effect on this gate (D65-01, closure words only):
`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, 0 stale items live there,
`67108864` absent-and-correctly-absent there (web-only candidate there,
no dump/GO claim there), gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND` there, §2 boot12-fd12 row there
`Stage 3 late flash candidate, device-gated; pit gate still required` there —
evidence words only, no gate flip there. Flash STOP unchanged. Live dump
still 389B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
`BOOT_bytes` unknown → STOP all candidates (carried §3 gate, unchanged
in substance); parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`.

PHONEREADY11 effect on this gate (D66-01, closure words only):
`RUNBOOK-CURRENT` there @`e2f0f37` there, STALE list empty there,
`PHONE-READY.md` gate lines live there (`Gate: img size must be ≤ BOOT size else STOP — do not flash.` there),
PITGATE9 live `size=389`, parser `rc=2` `BOOT-SIZE-NOT-FOUND` there,
`67108864` web-only there, `measured-dump-governs` there, gate loosening NO there —
evidence words only, no gate flip there. Flash STOP unchanged.

PHOTOREC9 effect on this gate (§0/§6 carried context only, not folded):
`PHOTO-CURRENT` there, 48 lines there — evidence words only,
no gate flip asserted by this carry. Flash STOP unchanged.

RELEASE65 effect on this gate (§0 snapshot only, not folded):
snapshot words only — PRESENT at snapshot here (30186 B, 279 lines),
`scripts/test-release65.py` PRESENT at snapshot, chain
`READINESS-CHAIN: PRESENT-L1-L5` there (that lane's chain form, distinct
from `PASS-L5` here), no gate flip asserted by this fold. Flash STOP unchanged.
RELEASE64 effect on this gate (carried snapshot only, not folded): snapshot words
only there in v65, chain `READINESS-CHAIN: PRESENT-L1-L5` there, no gate flip. Flash STOP unchanged.

Carried gate words unchanged in substance (v65 §3 carried): PHONEREADY11 D66-01 (`RUNBOOK-CURRENT` there @`e2f0f37` there, gate stays measured pit-parse there) / OUTCOMERC6 D65-01 (carried, `OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, gate stays measured pit-parse there) / DEVSESS11 D64-01 (carried, closure words only) / PITGATE9 D63-01 (carried, gate words only) / DEVSESS10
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

## 4. Live residuals v66 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V66: 4 — order CONFIRMED same as v65 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v66
delta row is a closure fact (D66-01), with
boot-cause NONE and device effect none; D65-01/D64-01/D63-01 carried rows
likewise closure/gate words only, boot-cause NONE; none supplies
device/photo evidence, so no residual promotes or demotes.
CP/CSC absent 2/4 restated (no usable dump, no photo) — rank 1 unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v66 row supplies photo text; PITGATE9 words are wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v66 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PHONEREADY11 revalidated closure (D66-01) plus OUTCOMERC6 D65-01 carried closure plus DEVSESS11 D64-01 carried closure words prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v66 row adds margin evidence, no rank change without photo.

## 5. Decision tree v66 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v65 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH65-AUDIT.md` §5. PHONEREADY11 D66-01 words add no leaf and reword no leaf.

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
14 leaves unchanged). D66-01 words add no new asset and reword no
leaf; D65-01/D64-01/D63-01 carried words likewise; the TRIAGE2 obsolete set (§1a)
is a health-sweep expectation, not a DT-10 spec token, so no leaf text
changes for it.

## 6. Next-device-test sequence (PHONE-READY.md re-validated PHONEREADY11 (D66-01 folded) + OUTCOME-AUDIT re-validated OUTCOMERC6 (D65-01 carried) + DEVSESS1 §§0-6 re-validated DEVSESS11 (D64-01 carried) + PITGATE9-gatewords (D63-01 carried) + carried v65 sequence, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing specs carried from v65 §6 unchanged
(`PHONE-READY.md` `RUNBOOK-CURRENT` @`e2f0f37` there (D66-01 folded §1, successor recheck),
DEVSESS1 §§0-6 `SPEC-CURRENT`, DEVSESS9 re-validates `SPEC-CURRENT`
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

D66 effects on this whole sequence: PHONEREADY11 (D66-01) closure words
only (`RUNBOOK-CURRENT` @`e2f0f37`, STALE list empty, `No STALE verbatim token to list`,
`PHONE-READY.md` 52 lines, S1 `SUPPLY-SOURCE-FOUND` live, S2 `AP-PRESENT: YES` live,
cap `lines <=52 (got 52)`, gate STOP rc2 `BOOT-SIZE-NOT-FOUND`,
`67108864` web-only, `measured-dump-governs`);
OUTCOMERC6 carried (D65-01) closure words
only (`OUTCOME-CURRENT`, `DECISION-ROWS: 27`, 0 stale items live,
`PRESENT (landed, 48 lines)`, §2 boot12-fd12 row live,
`67108864` absent-and-correctly-absent, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND`, `Stage 3 late flash candidate, device-gated; pit gate still required`);
DEVSESS11 carried D64-01 closure words only (`SPEC-CURRENT`
@9c3d5ffa410b84f2a90885fe2502bff4c666758b (`9c3d5ff`), 0 stale DEVSESS1
core tokens, `No STALE DEVSESS1 token to list`, 389B junk rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`,
`67108864` size-GO only, measured-dump-governs, spec-ready ≠ executed);
PITGATE9 carried D63-01 gate words only (`Flash STOP unchanged:`, 389B junk,
parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`);
PHOTOREC9 carried context words only (`PHOTO-CURRENT` there);
RELEASE65 (§0 snapshot only, PRESENT at snapshot, `PRESENT-L1-L5` there) words only there;
RELEASE64 (carried snapshot only, `PRESENT-L1-L5` there) words only there;
flash STOP unchanged; rollback STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth66.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D66 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/device
  effect tokens (D66-01 PHONEREADY11 `RUNBOOK-CURRENT` +
  `e2f0f378e48cb02227fdeff5a667e41b9a825358` + `e2f0f37` + STALE list empty +
  `No STALE verbatim token to list` +
  `PHONE-READY.md` 52 lines sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` +
  `SUPPLY-SOURCE-FOUND` + `AP-PRESENT: YES` + `lines <=52 (got 52)` +
  `BOOT-SIZE-NOT-FOUND` + `67108864` web-only + `measured-dump-governs` +
  stale quoted if any: no live STALE verbatim there +
  `test-phoneready11.py` present + measured pit-parse gate),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS), FD12 FD sha `853c87ce…` full + desc 89,
  DEVICE-GATE quotes, thresholds ≥1488896/1517568/1533952/1542144/1564672,
  BOOT `67108864` size-GO + flash STOP tokens, obsolete-4 restated
  (`OBSOLETE-BY-DESIGN`, exact4; PHONEREADY11 fold/PHOTOREC9 carried/RELEASE65 snapshot
  are evidence in §1a, not additions), residual count
  + rank order (confirm/no-reorder vs v65), tree-leaf count
  (`TREE-LEAVES: 14` + DT-01..DT-14, DT lines verbatim vs
  `acpi/HANGSYNTH65-AUDIT.md` §5), live bounded checks
  (PHONEREADY11 folded tokens live, PHOTOREC9 carried tokens live,
  RELEASE65 snapshot-or-absent printed only,
  dump 389B, parser sha + rc2, PHONE/STOCK forms carried). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth66/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth66/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth66-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth66.py`,
`logs/phase-hangsynth66-*.log`. No git ops, no builds, no QEMU.
