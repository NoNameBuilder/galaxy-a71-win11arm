# HANGSYNTH54-AUDIT — hang ruled-out registry v54 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth54/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth54-*.log`.
Base: `acpi/HANGSYNTH53-AUDIT.md` PRESENT (144561 B, 1176 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D53-01 DEVSESS8 folded `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` (`5697ab0`) 0 stale DEVSESS1 core tokens, since DEVSESS7 (`4b9aa4e`) core diff empty (70 files overall), PITGATE6 live dump still 389B junk rc2 `BOOT-SIZE-NOT-FOUND` parser MATCH),
29 rows DEAD 27 LIVE 2 (registry carried), DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds
all size-GO flash STOP pending same-session device print-pit+photo,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, thresholds pristine 1488896 / bisect 1517568 /
boot10 1533952 / seclog 1542144 / 1564672-group, obsolete set exact4
unchanged by DEVSESS8-folded (carried) / OUTCOMERC3-PRESENT-cleaned (§0-carried) / RELEASE53-PRESENT-cleaned (§0-carried) / PITGATE6-folded (carried) / DEVSESS8-PRESENT-cleaned / RELEASE52-PRESENT-cleaned (carried) / STOCKSESS7-folded (carried) / SHAFIX56-folded (carried) / RELEASE49-carried /
HEALTH78-carried / DEVSESS7-folded / PITGATE5-folded / SHAFIX55-folded /
STATUSRC3-carried at v53 (hereafter carried).
This file is a delta vs v53, not a full registry reprint: no v53 verdict
flips on boot-cause; counts carried unchanged.
v54 delta facts: STOCKSESS7 RESTATED — D54-01 restates D51-01 carried
(closure words only, not a re-fold): `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`)
`STALE: 0` there, `git diff a1ac6c99 HEAD` on `STOCK-READY.md` /
`WEBSTOCK1-AUDIT.md` / `WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` /
`STOCKSESS1-AUDIT.md` empty there (diff empty), stale quoted if any:
none — `No STALE token found — nothing to quote verbatim as stale.` there,
`CP-PRESENT: NO` form as found + `slot readiness 2/4` retained,
`SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk,
`STOP until supplied` remains accurate), `≤ BOOT` gates `:10` bisect
1517568 B + `:37` stock boot live there, flash STOP unchanged;
PHONEREADY8 sibling §0-carried at snapshot (8147 B, 101 lines,
`RUNBOOK-CURRENT` there, STALE list empty there, PHONE-READY 52 lines
sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
`scripts/test-phoneready8.py` PRESENT 9643 B, `logs/phase-phoneready8-*` count 6,
`tmp/phase-phoneready8` ABSENT = lane cleaned, snapshot-or-absent) —
corroboration / runbook words only, no delta row, no gate flip;
RELEASE54 sibling §0-carried at snapshot (32795 B, 298 lines,
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there,
`scripts/test-release54.py` PRESENT 20599 B, `logs/phase-release54-*` count 5,
`tmp/phase-release54` ABSENT = lane cleaned, snapshot-or-absent) —
corroboration only, no delta row, no gate flip; boot-cause effect NONE on every row;
flash STOP unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 1
LIVE-RESIDUALS-V54: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth54-probe.log`):
`PITGATE6-AUDIT.md` is PRESENT at snapshot (8020 B, 171 lines,
`scripts/test-pitgate6.py` PRESENT 7625 B, logs `phase-pitgate6-*` count 6,
`tmp/phase-pitgate6` ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D52-01 (dump/parser gate
words only): `Flash STOP unchanged:` there, dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`,
parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, flash STOP unchanged.
`DEVSESS8-AUDIT.md` is PRESENT at snapshot (18139 B, 133 lines,
`scripts/test-devsess8.py` PRESENT 4499 B, logs `phase-devsess8-*` count 6,
`tmp/phase-devsess8` ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D53-01 (closure
words only): `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` (`5697ab0`) there, 0 stale DEVSESS1 core tokens there,
PITGATE6 389B junk rc2 restated there, flash STOP unchanged.
`PHONEREADY8-AUDIT.md` is PRESENT at snapshot (8147 B, 101 lines,
`scripts/test-phoneready8.py` PRESENT 9643 B, logs `phase-phoneready8-*` count 6,
`tmp/phase-phoneready8` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `RUNBOOK-CURRENT` there, STALE list empty there, PHONE-READY 52 lines 4724 B
sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there, cap `lines <=52 (got 52)` there, lane HEAD `c0e2c639188cbcc371b5e4228f37469c50739356` (`c0e2c63`) there, PITGATE6 STOP rc2 form there, no gate flip, boot-cause NONE; successor recheck.
`RELEASE54-AUDIT.md` is PRESENT at snapshot (32795 B, 298 lines,
`scripts/test-release54.py` PRESENT 20599 B, logs `phase-release54-*` count 5,
`tmp/phase-release54` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there, PHONEREADY8 `RUNBOOK-CURRENT` there as evidence words only there, PIT dump 389 B junk rc2 restated there, no gate flip, boot-cause NONE; successor recheck.
`OUTCOMERC3-AUDIT.md` is PRESENT at snapshot (5953 B, 86 lines,
`scripts/test-outcomerc3.py` PRESENT 4982 B, logs `phase-outcomerc3-*` count 5,
`tmp/phase-outcomerc3` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `OUTCOME-CURRENT` there, 0 stale items live there, `DECISION-ROWS: 27` there, §0 `PRESENT (landed, 48 lines)` live there, §2 boot12-fd12 row live there, `67108864` absent-and-correctly-absent there, no gate flip, boot-cause NONE; successor recheck.
`RELEASE53-AUDIT.md` is PRESENT at snapshot (31592 B, 292 lines,
`scripts/test-release53.py` PRESENT 19803 B, logs `phase-release53-*` count 5,
`tmp/phase-release53` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there, no gate flip, boot-cause NONE; successor recheck.
`RELEASE52-AUDIT.md` is PRESENT at final snapshot (30840 B, 290 lines, ABSENT at first probe this lane then PRESENT later — snapshot-or-absent successor recheck,
`scripts/test-release52.py` PRESENT, logs `phase-release52-*` count 5,
`tmp/phase-release52` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there, no gate flip, boot-cause NONE.

`STOCKSESS7-AUDIT.md` is PRESENT at snapshot (10247 B, 109 lines,
`scripts/test-stocksess7.py` PRESENT 8619 B, logs `phase-stocksess7-*` count 4,
tmp ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D51-01 (closure
words only): `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`),
`STALE: 0` there («STALE: 0»), flash STOP unchanged.
`SHAFIX56-AUDIT.md` is PRESENT at snapshot (5857 B, 110 lines,
`scripts/test-release49.py` PRESENT 17750 B untouched, `scripts/test-shafix56.py`
ABSENT = no new harness that lane, logs `phase-shafix56-*` count 7,
tmp ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D51-02 (race-closure
words only, no edit): HEALTH78 FAIL `FAIL  token '`APPLICABLE-4096` line 528' present` token quoted there classified
TRANSIENT-RACE, token live at `RELEASE49-AUDIT.md:153`, harness RESULT PASS rc0 there, flash STOP unchanged;
`RELEASE49-AUDIT.md` is PRESENT at snapshot (35232 B, 319 lines,
`scripts/test-release49.py` PRESENT 17750 B, logs `phase-release49-*` count 5,
tmp ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there, no gate flip, boot-cause NONE;
successor recheck.
`HEALTH78-AUDIT.md` is PRESENT at snapshot (16137 B, 252 lines,
`scripts/test-health78.py` PRESENT 3642 B, logs `phase-health78-*` count 18,
tmp ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `PASS: 7` `FAIL-STATE: 1` `OBSOLETE-BY-DESIGN: 0` `TRANSIENT-RACE: 0`
`ENV: 0` `ABSENT: 5` `TOTAL: 13` there, RELEASE49 FAIL noted there
(`FAIL  token '`APPLICABLE-4096` line 528' present` + `RESULT FAIL: 1 checks failed`), `scripts/test-hangsynth50.py`
ABSENT-SKIP at its snapshot (now PRESENT 21958 B here — snapshot-or-absent
successor recheck, no flip), no gate flip, boot-cause NONE; successor recheck.
`DEVSESS7-AUDIT.md` is PRESENT at snapshot (18105 B, 132 lines,
`scripts/test-devsess7.py` PRESENT 4497 B, logs `phase-devsess7-*` count 6,
tmp ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D50-01 carried
(closure words only): `SPEC-CURRENT` @`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (`4b9aa4e`),
`STALE: 0` DEVSESS1 core tokens there («0 stale»), flash STOP unchanged.
`PITGATE5-AUDIT.md` is PRESENT at snapshot (8025 B, 169 lines,
`scripts/test-pitgate5.py` PRESENT 7623 B, logs `phase-pitgate5-*` count 6,
tmp ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D49-01 carried
(dump/parser gate words only): Flash STOP unchanged there (389B junk rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser MATCH
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`), no gate flip, boot-cause NONE.
`SHAFIX55-AUDIT.md` is PRESENT at snapshot (4987 B, 100 lines,
`scripts/test-status54.py` PRESENT 18566 B untouched, `scripts/test-shafix55.py`
ABSENT = no new harness that lane, logs `phase-shafix55-*` count 8,
tmp ABSENT = lane cleaned, snapshot-or-absent) — folded §1 D49-02 carried
(race closure words only, no edit): HEALTH75 FAIL token quoted there classified TRANSIENT-RACE, token live at
`STATUS54-AUDIT.md:251`, harness RESULT PASS rc0 there, flash STOP unchanged;
`STATUSRC3-AUDIT.md` sibling PRESENT at snapshot (5035 B, 117 lines,
`scripts/test-statusrc3.py` PRESENT 2704 B, logs `phase-statusrc3-*` count 5,
tmp ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta
row: `STATUS54-CURRENT`, STALE none there, `CLAIMS: 13` `CHANGED: 2`
`UNCHANGED: 11` there, no gate flip, boot-cause NONE; successor recheck.
`OUTCOMERC2-AUDIT.md`, `RELEASE48-AUDIT.md`, `STOCKSESS6-AUDIT.md`
(folded §1 D48-01 carried), `DEVSESS6-AUDIT.md`
(folded §1 D47-01 carried), `PHONEREADY6-AUDIT.md` (§0-carried at v50),
`RELEASE45-AUDIT.md` (§0-carried at v50),
`PITGATE3-AUDIT.md`
(folded §1 D42-01 carried), `PITGATE4-AUDIT.md`
(folded §1 D46-01 carried), `RELEASE43-AUDIT.md` (§0-carried at v46),
`STOCKSESS5-AUDIT.md` (folded §1 D45-01 carried), `STATUS51-AUDIT.md`
(folded §1 D45-02 carried) and `DEVSESS5-AUDIT.md` (folded §1 D43-01 carried)
are PRESENT at snapshot with tmp scratches ABSENT = lanes cleaned (carried
here). `PHONE-READY.md` live 52 lines post GUIDE44 fold. `STOCK-READY.md`
live 42 lines GUIDE43 L40 intact. All §0 siblings except DEVSESS8 (folded §1 D53-01 carried), STOCKSESS7 (folded
§1 D51-01 carried, restated §1 D54-01), PHONEREADY8 (§0-carried), RELEASE54 (§0-carried), SHAFIX56 (folded §1 D51-02), DEVSESS7 (folded §1 D50-01 carried), PITGATE5 (folded §1 D49-01 carried), SHAFIX55 (folded §1 D49-02
carried) and STOCKSESS6 (folded §1 D48-01 carried) are carried §0.
Sibling audits live at project root (not `acpi/`), except HANGSYNTH50
itself (base, `acpi/`). Live checks bounded forms only: `lexists`/names +
named stat sizes + named-token reads, no img hash/content read, no scan
>10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH48-AUDIT.md` | PRESENT (84357 B, 931 lines) carried: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D48-01 STOCKSESS6-SPEC-CURRENT-A1AC6C9-STALE0, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `acpi/HANGSYNTH49-AUDIT.md` (base, `acpi/`) | PRESENT (92428 B, 962 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D49-01 PITGATE5-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2 + D49-02 SHAFIX55-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS7 token at v49 freeze (count 0 there) |
| `acpi/HANGSYNTH50-AUDIT.md` (base, `acpi/`) | PRESENT (105024 B, 1030 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D50-01 DEVSESS7-FOLDED-SPEC-CURRENT-4B9AA4E6-STALE0-FLASH-STOP-UNCHANGED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no STOCKSESS7/SHAFIX56/RELEASE49/HEALTH78 folded token at v50 freeze (counts 0 there each) |
| `acpi/HANGSYNTH51-AUDIT.md` (base, `acpi/`) | PRESENT (122227 B, 1103 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D51-01 STOCKSESS7-FOLDED-SPEC-CURRENT-81C31DB-STALE0 + D51-02 SHAFIX56-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no PITGATE6/DEVSESS8/RELEASE52 folded token at v51 freeze (counts 0 there each) |
| `acpi/HANGSYNTH52-AUDIT.md` (base, `acpi/`) | PRESENT (133725 B, 1143 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D52-01 PITGATE6-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; no DEVSESS8-folded/OUTCOMERC3/RELEASE53 folded token at v52 freeze |
| `PITGATE6-AUDIT.md` (sibling, root) | PRESENT (8020 B, 171 lines) at snapshot (`scripts/test-pitgate6.py` PRESENT 7625 B, `logs/phase-pitgate6-*` count 6, `tmp/phase-pitgate6` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D52-01 — `Flash STOP unchanged:` there (dump 389B junk `size=389` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser sha MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`), dump/parser gate words only, flash STOP unchanged |
| `DEVSESS8-AUDIT.md` (sibling, root) | PRESENT (18139 B, 133 lines) at snapshot (`scripts/test-devsess8.py` PRESENT 4499 B, `logs/phase-devsess8-*` count 6, `tmp/phase-devsess8` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D53-01 — `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` (`5697ab0`) there, 0 stale DEVSESS1 core tokens there («0 stale DEVSESS1 core tokens»), PITGATE6 dump 389B junk rc2 restated there, closure words only, flash STOP unchanged |
| `acpi/HANGSYNTH53-AUDIT.md` (base, `acpi/`) | PRESENT (144561 B, 1176 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D53-01 DEVSESS8-FOLDED-SPEC-CURRENT-5697AB0-STALE0, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; D54-01 restates D51-01 STOCKSESS7 carried, not a re-fold |
| `PHONEREADY8-AUDIT.md` (sibling, root) | PRESENT (8147 B, 101 lines) at snapshot (`scripts/test-phoneready8.py` PRESENT 9643 B, `logs/phase-phoneready8-*` count 6, `tmp/phase-phoneready8` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `RUNBOOK-CURRENT`, STALE list empty, PHONE-READY 52 lines 4724 B sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, cap `lines <=52 (got 52)`, PITGATE6 STOP rc2, no gate flip, boot-cause NONE; successor recheck |
| `RELEASE54-AUDIT.md` (sibling, root) | PRESENT (32795 B, 298 lines) at snapshot (`scripts/test-release54.py` PRESENT 20599 B, `logs/phase-release54-*` count 5, `tmp/phase-release54` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, PHONEREADY8 `RUNBOOK-CURRENT` evidence words only there, PIT dump 389 B junk rc2 restated there, no gate flip, boot-cause NONE; successor recheck |
| `OUTCOMERC3-AUDIT.md` (sibling, root) | PRESENT (5953 B, 86 lines) at snapshot (`scripts/test-outcomerc3.py` PRESENT 4982 B, `logs/phase-outcomerc3-*` count 5, `tmp/phase-outcomerc3` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `OUTCOME-CURRENT`, `DECISION-ROWS: 27`, §0 `PRESENT (landed, 48 lines)` live, §2 boot12-fd12 row (`1564672`, full sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, "Stage 3 late flash candidate, device-gated; pit gate still required") live, `67108864` absent-and-correctly-absent (0× live there), no gate flip, boot-cause NONE; successor recheck |
| `RELEASE53-AUDIT.md` (sibling, root) | PRESENT (31592 B, 292 lines) at snapshot (`scripts/test-release53.py` PRESENT 19803 B, `logs/phase-release53-*` count 5, `tmp/phase-release53` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` (DEVSESS8) / `OUTCOME-CURRENT` (OUTCOMERC3) evidence words only there, PIT dump 389 B junk rc2 restated there, no gate flip, boot-cause NONE; successor recheck |
| `RELEASE52-AUDIT.md` (sibling, root) | PRESENT at final snapshot (30840 B, 290 lines, ABSENT first probe then PRESENT later this lane = snapshot-or-absent successor recheck, `scripts/test-release52.py` PRESENT, `logs/phase-release52-*` count 5, `tmp/phase-release52` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there, PIT dump 389 B junk rc2 restated there, no gate flip, boot-cause NONE; successor recheck |
| `STOCKSESS7-AUDIT.md` (sibling, root) | PRESENT (10247 B, 109 lines) at snapshot (`scripts/test-stocksess7.py` PRESENT 8619 B, `logs/phase-stocksess7-*` count 4, `tmp/phase-stocksess7` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D51-01 — `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) `STALE: 0`, diff vs `a1ac6c99` empty there, closure words only, flash STOP unchanged |
| `SHAFIX56-AUDIT.md` (sibling, root) | PRESENT (5857 B, 110 lines) at snapshot (`scripts/test-release49.py` PRESENT 17750 B untouched sha256 `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`, `scripts/test-shafix56.py` ABSENT = no new harness that lane, `logs/phase-shafix56-*` count 7, `tmp/phase-shafix56` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D51-02 — `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH78 turn) → NO EDIT` there, race-closure words only, flash STOP unchanged |
| `RELEASE49-AUDIT.md` (sibling, root) | PRESENT (35232 B, 319 lines) at snapshot (`scripts/test-release49.py` PRESENT 17750 B, `logs/phase-release49-*` count 5, `tmp/phase-release49` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, `` `APPLICABLE-4096` line 528 `` token live count 1 at `:153` there, PIT dump 389 B junk rc2 restated there, no gate flip, boot-cause NONE; successor recheck |
| `HEALTH78-AUDIT.md` (sibling, root) | PRESENT (16137 B, 252 lines) at snapshot (`scripts/test-health78.py` PRESENT 3642 B, `logs/phase-health78-*` count 18, `tmp/phase-health78` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 7`, `FAIL-STATE: 1`, `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13`, RELEASE49 FAIL token `` FAIL  token '`APPLICABLE-4096` line 528' present `` + `RESULT FAIL: 1 checks failed` noted there, `scripts/test-hangsynth50.py` ABSENT-SKIP at its snapshot (superseded by v50 PRESENT here, snapshot-or-absent), no gate flip, boot-cause NONE; successor recheck |
| `DEVSESS7-AUDIT.md` (sibling, root) | PRESENT (18105 B, 132 lines) at snapshot (`scripts/test-devsess7.py` PRESENT 4497 B, `logs/phase-devsess7-*` count 6, `tmp/phase-devsess7` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D50-01 carried — `SPEC-CURRENT` @`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (`4b9aa4e`, parent `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`) 0 stale DEVSESS1 core tokens, core diff vs `e3180cb` empty there, closure words only, flash STOP unchanged |
| `OUTCOMERC2-AUDIT.md` (sibling, root) | PRESENT (5927 B, 85 lines) at snapshot (`scripts/test-outcomerc2.py` PRESENT 4982 B, `logs/phase-outcomerc2-*` count 5, `tmp/phase-outcomerc2` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `OUTCOME-CURRENT`, `DECISION-ROWS: 27`, §0 `PRESENT (landed, 48 lines)` live, §2 boot12-fd12 row (`1564672`, full sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, "Stage 3 late flash candidate, device-gated; pit gate still required") live, `67108864` absent-and-correctly-absent (0× live there), no gate flip, boot-cause NONE; successor recheck |
| `RELEASE48-AUDIT.md` (sibling, root) | PRESENT (36687 B, 329 lines) at snapshot (`scripts/test-release48.py` PRESENT 19410 B, `logs/phase-release48-*` count 5, `tmp/phase-release48` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, `SPEC-CURRENT` @`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (DEVSESS7) / `OUTCOME-CURRENT` (OUTCOMERC2) evidence words only there, PIT dump 389 B junk rc2 restated there, no gate flip, boot-cause NONE; successor recheck |
| `SHAFIX55-AUDIT.md` (sibling, root) | PRESENT (4987 B, 100 lines) at snapshot (`scripts/test-status54.py` PRESENT 18566 B untouched, `scripts/test-shafix55.py` ABSENT, `logs/phase-shafix55-*` count 8, `tmp/phase-shafix55` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D49-02 carried — `RELEASE40-AUDIT.md` PRESENT` FAIL ALREADY-RESOLVED TRANSIENT-RACE, NO EDIT, harness sha `e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca`, race-closure words only, flash STOP unchanged |
| `STATUSRC3-AUDIT.md` (sibling, root) | PRESENT (5035 B, 117 lines) at snapshot (`scripts/test-statusrc3.py` PRESENT 2704 B, `logs/phase-statusrc3-*` count 5, `tmp/phase-statusrc3` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `STATUS54-CURRENT`, STALE none there, `CLAIMS: 13` `CHANGED: 2` `UNCHANGED: 11` there, token count 1 at `STATUS54-AUDIT.md:251` there, no gate flip, boot-cause NONE; successor recheck |
| `PITGATE5-AUDIT.md` (sibling, root) | PRESENT (8025 B, 169 lines) at snapshot (`scripts/test-pitgate5.py` PRESENT 7623 B, `logs/phase-pitgate5-*` count 6, `tmp/phase-pitgate5` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D49-01 carried — Flash STOP unchanged there (389B junk `size=389` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, parser sha MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`), dump/parser gate words only, flash STOP unchanged |
| `STOCKSESS6-AUDIT.md` (sibling, root) | PRESENT (10118 B, 108 lines) at snapshot (`scripts/test-stocksess6.py` PRESENT 8607 B, `logs/phase-stocksess6-*` count 4, `tmp/phase-stocksess6` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D48-01 carried — `SPEC-CURRENT` @`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c9`) `STALE: 0`, diff empty, closure words only, flash STOP unchanged |
| `DEVSESS6-AUDIT.md` (sibling, root) | PRESENT (18344 B, 136 lines) at snapshot (`scripts/test-devsess6.py` PRESENT 4435 B, `logs/phase-devsess6-*` count 6, `tmp/phase-devsess6` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D47-01 carried — `SPEC-CURRENT` @`e3180cbcbdeb660c7423fb1886c77937876f5751` 0 stale DEVSESS1 core tokens, closure words only, flash STOP unchanged |
| `PHONEREADY6-AUDIT.md` (sibling, root) | PRESENT (7707 B, 95 lines) at snapshot (`scripts/test-phoneready6.py` PRESENT 8998 B, `logs/phase-phoneready6-*` count 6, `tmp/phase-phoneready6` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `RUNBOOK-CURRENT`, STALE list empty, 52 lines 4724 B sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there, no gate flip, boot-cause NONE; successor recheck |
| `RELEASE45-AUDIT.md` (sibling, root) | PRESENT (35068 B, 321 lines) at snapshot (`scripts/test-release45.py` PRESENT 18933 B, `logs/phase-release45-*` count 6, `tmp/phase-release45` ABSENT = lane cleaned at v50 snapshot — was PRESENT empty dir = in-flight at v49 freeze, successor recheck, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, no gate flip, boot-cause NONE; successor recheck |
| `PITGATE4-AUDIT.md` (sibling, root) | PRESENT carried (folded §1 D46-01 at v46): live dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND`, parser MATCH, flash STOP unchanged |
| `RELEASE43-AUDIT.md` (sibling, root) | PRESENT carried (§0 at v46): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there, no gate flip, boot-cause NONE |
| `DEVSESS5-AUDIT.md` (sibling, root) | PRESENT carried (folded §1 D43-01 at v43/v44/v45): `SPEC-CURRENT` @`21f52228c47fe68576884334584304d372cc4968` 0 stale DEVSESS1 core tokens there, closure words only, flash STOP unchanged |
| `STOCKSESS5-AUDIT.md` (sibling, root) | PRESENT carried (folded §1 D45-01 at v45): `SPEC-CURRENT` @`81c8971` 0 stale there, stock-session currency words only, flash STOP unchanged |
| `STATUS51-AUDIT.md` (sibling, root) | PRESENT carried (folded §1 D45-02 at v45): `CLAIMS: 13` `CHANGED: 3` `UNCHANGED: 10` HEAD `81c8971c` there, status-report currency words only, flash STOP unchanged |

## 1. Delta table vs v53

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v53; the v54 delta row adds no v53 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; STOCKSESS7 effect is closure words
only (D54-01 restates D51-01 carried, flash STOP unchanged all candidates); SHAFIX56 effect is
race-closure/harness-health words only (D51-02, flash STOP unchanged);
D50-01 carried row is DEVSESS7 closure words only there; D49-01/D49-02 carried
rows are PITGATE5 dump/parser gate words / SHAFIX55 race-closure words
only there; residuals/tree NO-CHANGE on every row; harness/device effect
per row. RELEASE49 `PASS: 0 BLOCKED: 7` and HEALTH78 `PASS: 7` `FAIL-STATE: 1`
(§0-carried, RELEASE49 FAIL noted HEALTH78, corroboration for D51-02) add no delta row: no verdict folded,
no gate flip, boot-cause NONE, flash STOP unchanged. STOCKSESS7 words are
folded only in D51-01 carried and restated only in D54-01, PHONEREADY8/RELEASE54 words are §0-carried only (no delta row), SHAFIX56 words folded only in D51-02, DEVSESS7 words
folded only in D50-01 carried, PITGATE5 words are
folded only in D49-01 carried, SHAFIX55 words folded only in D49-02
carried, STOCKSESS6 words folded only in D48-01 carried, DEVSESS6 words
folded only in D47-01 carried, PITGATE4 words folded only in D46-01
carried, STOCKSESS5/STATUS51/DEVSESS5 words carried in §§3/6 unchanged.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D48-01 | STOCKSESS6 STOCKSESS1 §§0-5 re-validation (stock-session closure words only, flash STOP unchanged all) | STOCKSESS6 not folded at v47 (STOCKSESS5-folded `SPEC-CURRENT` @`81c8971` D45-01 carried is last stock-session fold), no STOCKSESS6 folded at v47 | STOCKSESS6-FOLDED-SPEC-CURRENT-A1AC6C9-STALE0-FLASH-STOP-UNCHANGED | carried §1 D48-01 from v48 unchanged (see v48 §1 D48-01 verbatim there): `SPEC-CURRENT` @`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c9`) `STALE: 0`, diff empty, stale quoted if any: none — `No STALE token found — nothing to quote verbatim as stale.` there; boot-cause NONE; flash STOP unchanged; not re-folded as a v49 row |
| D49-01 | PITGATE5 live PIT dump + parser gate refresh (dump/parser gate words only, flash STOP unchanged all) | PITGATE5 §0-carried at v48 (PRESENT-at-snapshot 7862 B 167 lines, tmp PRESENT `parser-stderr.txt` = in-flight at v48 freeze, Flash STOP unchanged there, no verdict folded at v48), no PITGATE5 folded at v48 | PITGATE5-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | `PITGATE5-AUDIT.md` PRESENT (8025 B, 169 lines at snapshot, `scripts/test-pitgate5.py` PRESENT 7623 B, `logs/phase-pitgate5-*` count 6 at snapshot, `tmp/phase-pitgate5` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, live dump `tmp/phase-flash-pit.txt` `size=389` `mtime_ns=1797012606081462440` 0 `Entry #`, Heimdall v2.2.2 `ERROR: Protocol initialisation failed!` there, parser rc2 `BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim (`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`) there, no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates there; parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) MATCH vs PITPARSE5 there (count 1 full sha in PITPARSE5 there); web `16384 × 4096 = 67108864` (`APPLICABLE-4096`) clears every candidate size-only there, measured-dump-governs, web PIT is not a device dump, size-GO ≠ flash-GO there; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there; full HEAD `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c9`) restated there (STOCKSESS6-token corroboration, not a STOCKSESS6 re-fold); stale quoted if any: none operational — `STATUS55-AUDIT.md` ABSENT-first then PRESENT 46622 B later there is snapshot-or-absent in-flight wording only, not a stale gate token, 0 stale gate tokens, no verdict flip; PITGATE5 effect dump/parser gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-pitgate5.py` added by PITGATE5 lane, corroborates D49-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate5.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D49-02 | SHAFIX55 test-status54 HEALTH75 race closure (race-closure/no-edit words only, flash STOP unchanged all) | SHAFIX55 ABSENT-pending at v48 (§0-carried: root+`acpi/` ABSENT, `scripts/test-shafix55.py` ABSENT, logs diag count 3, tmp PRESENT empty dir = pending/in-flight, no verdict folded at v48), no SHAFIX55 folded at v48 | SHAFIX55-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT-FLASH-STOP-UNCHANGED | `SHAFIX55-AUDIT.md` PRESENT (4987 B, 100 lines at snapshot, `scripts/test-status54.py` PRESENT 18566 B untouched, `scripts/test-shafix55.py` ABSENT = no new harness that lane, `logs/phase-shafix55-*` count 8 at snapshot, `tmp/phase-shafix55` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH75 turn) → NO EDIT` there, edited NOTHING there; HEALTH75 FAIL quoted there — `FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'` there, `RESULT FAIL (1 fails)` there, script ABSENT at HEALTH75 prerun → PRESENT `18566 B` at end there, `STATUS54-AUDIT.md` `50716 B` at HEALTH75 prerun → `50870 B` at end there (stale quoted if any: that FAIL token is the quoted stale candidate there — classified TRANSIENT-RACE at HEALTH75 turn, not a live stale token, 0 live stale tokens after its 154 B expansion, no verdict flip); live token `'RELEASE40-AUDIT.md` PRESENT'` count 1 at `STATUS54-AUDIT.md:251` there (3-line block `:251-253` 68+54+32 = 154 B, delta `50870-50716 = 154` there); untouched `scripts/test-status54.py` sha256 `e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca` pre/post there, `RESULT PASS` rc0 there post-fix and post-cleanup there; `STATUSRC3-AUDIT.md` §0-carried corroborates there/§0 here — `STATUS54-CURRENT` there, STALE none there, `CLAIMS: 13` `CHANGED: 2` `UNCHANGED: 11` there (successor STATUS55 counts same there, not a STATUS54 correction there); SHAFIX55 effect race-closure/no-edit words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-status54.py` untouched by SHAFIX55 lane and by this lane, corroborates D49-02), no obsolete-4/fixed-3 addition (§1a) — `test-status54.py` is not in the obsolete-4 set, not added to fixed-3, ALREADY-RESOLVED → NO EDIT (same form as SHAFIX54 D41-03 carried); device-gate effect: none in substance — flash STOP unchanged all candidates (no dump, no photo, no gate word changed by SHAFIX55 there); rollback STOP unchanged in substance (2/4 carried); device effect: none |
| D50-01 | DEVSESS7 DEVSESS1 §§0-6 re-validation (closure words only, flash STOP unchanged all) | DEVSESS7 not folded at v49 (no DEVSESS7 token in v49, count 0 there; DEVSESS6-folded `SPEC-CURRENT` @`e3180cb` D47-01 carried is last DEVSESS-session fold), no DEVSESS7 folded at v49 | DEVSESS7-FOLDED-SPEC-CURRENT-4B9AA4E6-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS7-AUDIT.md` PRESENT (18105 B, 132 lines at snapshot, `scripts/test-devsess7.py` PRESENT 4497 B, `logs/phase-devsess7-*` count 6 at snapshot, `tmp/phase-devsess7` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (`4b9aa4e`, parent `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`) there; since DEVSESS6 (`e3180cb`), `git diff --name-only e3180cb HEAD -- <DEVSESS1 core sources>` = empty (36 files changed overall, audit/test records only) there, since DEVSESS5 (`21f5222`) core diff likewise empty there; execution stays gated (spec-ready ≠ executed) there: PITGATE5 live dump still 389B junk (`size=389`, `mtime_ns=1797012606081462440` identical to PITGATE3/PITGATE4/PITGATE5/DEVSESS6 there, 0 `Entry #`), parser rc2 `BOOT-SIZE-NOT-FOUND` verbatim, no `parsed_int`, `BOOT_bytes` unknown → STOP all there, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) = PITPARSE5/PITGATE4/PITGATE5 MATCH there, web `16384 × 4096 = 67108864` clears arithmetically, measured-dump-governs, size-GO ≠ flash-GO there; stale quoted if any: candidates quoted there all non-DEVSESS1-core — `is **not` + `present locally yet**` (`BISECT-PROTOCOL.md:68-69` pre-GUIDE45) ABSENT-live (count 0) RESOLVED there, `It is not present locally yet` ABSENT-live (count 0) there, non-meta AP name still live in `TEST-GUIDE.md` context only there, PHOTO `fd12` §5 field 0× MISSING there; two DEVSESS1-only glosses quoted there — `adb absent expected` (row 6 gloss) and `F = 4096` (row 16 operator statement) — not drift; closing line verbatim `No STALE DEVSESS1 token to list; verdict is SPEC-CURRENT, not SPEC-STALE.` there with `STALE: 0` core tokens, 0 live stale tokens, no verdict flip; DEVSESS7 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-devsess7.py` added by DEVSESS7 lane, corroborates D50-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess7.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D51-01 | STOCKSESS7 STOCKSESS1 §§0-5 re-validation (stock-session closure words only, flash STOP unchanged all) | STOCKSESS7 not folded at v50 (no STOCKSESS7 folded token at v50; STOCKSESS6-folded `SPEC-CURRENT` @`a1ac6c9` D48-01 carried is last stock-session fold), no STOCKSESS7 folded at v50 | STOCKSESS7-FOLDED-SPEC-CURRENT-81C31DB-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS7-AUDIT.md` PRESENT (10247 B, 109 lines at snapshot, `scripts/test-stocksess7.py` PRESENT 8619 B, `logs/phase-stocksess7-*` count 4 at snapshot, `tmp/phase-stocksess7` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`, `81c31db69e1547977e41dd4fb9ef935fbd3b32f3 work: push146 record, status57, release48, health77, assets60, tmpimage48` short form there) `STALE: 0` there; `git diff a1ac6c99 HEAD` on `STOCK-READY.md` / `WEBSTOCK1-AUDIT.md` / `WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` / `STOCKSESS1-AUDIT.md` is empty there (diff empty); cross-checks there: STOCKSESS6 `SPEC-CURRENT` @`a1ac6c99` `STALE: 0`, STOCKREADY6 `RUNBOOK-CURRENT` `STALE: 0` @`1012d92`, WEBSTOCK2 `SUPPLY-SOURCE-FOUND`, STOCKZIP1 2/4 `CP-PRESENT: NO`; `CP-PRESENT: NO` form as found in live `STOCK-READY.md:40` + `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4` retained, `SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk, `STOP until supplied` remains accurate), `≤ BOOT` gates `:10` bisect 1517568 B + `:37` stock boot live there; stale quoted if any: none — `No STALE token found — nothing to quote verbatim as stale.` there, 0 live stale tokens, no verdict flip; stock-session effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-stocksess7.py` added by STOCKSESS7 lane, corroborates D51-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess7.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |
| D51-02 | SHAFIX56 test-release49 HEALTH78 race closure (race-closure/harness-health words only, flash STOP unchanged all) | SHAFIX56 not folded at v50 (no SHAFIX56 folded at v50; SHAFIX55-folded `ALREADY-RESOLVED TRANSIENT-RACE NO EDIT` D49-02 carried is last shafix fold), no SHAFIX56 folded at v50 | SHAFIX56-FOLDED-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT-FLASH-STOP-UNCHANGED | `SHAFIX56-AUDIT.md` PRESENT (5857 B, 110 lines at snapshot, `scripts/test-release49.py` PRESENT 17750 B untouched, `scripts/test-shafix56.py` ABSENT = no new harness that lane, `logs/phase-shafix56-*` count 7 at snapshot, `tmp/phase-shafix56` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH78 turn) → NO EDIT` there, edited NOTHING there; HEALTH78 FAIL quoted there — `FAIL  token '`APPLICABLE-4096` line 528' present` there, `RESULT FAIL: 1 checks failed` there, `FAIL-STATE: 1` there, script ABSENT at HEALTH78 prerun → PRESENT `17750 B` at turn/end there, `RELEASE49-AUDIT.md` `35223 B` at HEALTH78 prerun → `35232 B` at end there (stale quoted if any: that FAIL token is the quoted stale candidate there — classified TRANSIENT-RACE at HEALTH78 turn, not a live stale token, 0 live stale tokens after its 9 B expansion (`35232-35223 = 9` = `len(' line 528')`), no verdict flip); live token `` `APPLICABLE-4096` line 528 `` count 1 at `RELEASE49-AUDIT.md:153` there, live guide token at `TEST-GUIDE.md:528` there; untouched `scripts/test-release49.py` sha256 `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10` pre/post there, `RESULT PASS` rc0 there post-fix and post-cleanup there; `RELEASE49-AUDIT.md` §0-carried corroborates there/§0 here — `PASS: 0 BLOCKED: 7` `CHANGED: 0` `UNCHANGED: 7` `BLOCKER-REFINED: 0` `READINESS-CHAIN: PRESENT-L1-L5` `CHAIN-STATE-CHANGED: 0` there; `HEALTH78-AUDIT.md` §0-carried corroborates there/§0 here — `PASS: 7` `FAIL-STATE: 1` `TOTAL: 13` there (HEALTH78 FAIL noted, harness-health words only); SHAFIX56 effect race-closure/no-edit words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-release49.py` untouched by SHAFIX56 lane and by this lane, corroborates D51-02; `scripts/test-shafix56.py` ABSENT), no obsolete-4/fixed-3 addition (§1a) — `test-release49.py` is not in the obsolete-4 set, not added to fixed-3, ALREADY-RESOLVED → NO EDIT (same form as SHAFIX55 D49-02 carried); device-gate effect: none in substance — flash STOP unchanged all candidates (no dump, no photo, no gate word changed by SHAFIX56 there); rollback STOP unchanged in substance (2/4 carried); device effect: none |

| D52-01 | PITGATE6 live PIT dump + parser gate refresh (dump/parser gate words only, flash STOP unchanged all) | PITGATE6 not folded at v51 (no PITGATE6 folded token at v51; PITGATE5-folded `Flash STOP unchanged` 389B junk rc2 D49-01 carried is last pitgate fold), no PITGATE6 folded at v51 | PITGATE6-FOLDED-FLASH-STOP-UNCHANGED-389B-RC2-BOOT-SIZE-NOT-FOUND-PARSER-MATCH | `PITGATE6-AUDIT.md` PRESENT (8020 B, 171 lines at snapshot, `scripts/test-pitgate6.py` PRESENT 7625 B, `logs/phase-pitgate6-*` count 6 at snapshot, `tmp/phase-pitgate6` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `Flash STOP unchanged:` there, live dump `tmp/phase-flash-pit.txt` `size=389` `mtime_ns=1797012606081462440` 0 `Entry #`, Heimdall v2.2.2 `ERROR: Protocol initialisation failed!` there, parser rc2 `BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim (`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`) there, no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates there; parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) MATCH vs PITPARSE5 there (count 1 full sha in PITPARSE5 there); web `16384 × 4096 = 67108864` (`APPLICABLE-4096`) clears every candidate size-only there, measured-dump-governs, web PIT is not a device dump, size-GO ≠ flash-GO there; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there; full HEAD `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (`f729b9c`) live git HEAD there (PITGATE6-lane snapshot, not a gate flip); stale quoted if any: `STATUS60-AUDIT.md` ABSENT at first lane-start probe and ABSENT at audit-write probe there is snapshot-or-absent in-flight wording only, not a stale gate token, 0 stale gate tokens, no verdict flip; PITGATE6 effect dump/parser gate words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-pitgate6.py` added by PITGATE6 lane, corroborates D52-01), no obsolete-4/fixed-3 addition (§1a) — `test-pitgate6.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |

| D53-01 | DEVSESS8 DEVSESS1 §§0-6 re-validation (closure words only, flash STOP unchanged all) | DEVSESS8 §0-carried at v52 (PRESENT 18139 B 133 lines, `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` there, 0 stale DEVSESS1 core tokens there, PITGATE6 389B junk rc2 restated there, no verdict folded at v52), no DEVSESS8 folded at v52 | DEVSESS8-FOLDED-SPEC-CURRENT-5697AB0-STALE0-FLASH-STOP-UNCHANGED | `DEVSESS8-AUDIT.md` PRESENT (18139 B, 133 lines at snapshot, `scripts/test-devsess8.py` PRESENT 4499 B, `logs/phase-devsess8-*` count 6 at snapshot, `tmp/phase-devsess8` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at current HEAD `5697ab052c771dddb8291590d781476292344283` (`5697ab0`, live-probe HEAD; PITGATE6 landed @`f729b9c`) there; since DEVSESS7 (`4b9aa4e`), `git diff --name-only 4b9aa4e HEAD -- <DEVSESS1 core sources>` = empty (70 files changed overall, audit/test records only) there, core diff vs `f729b9c` likewise empty there; execution stays gated (spec-ready ≠ executed) there: PITGATE6 live dump still 389B junk (`size=389`, `mtime_ns=1797012606081462440` identical to PITGATE3/PITGATE4/PITGATE5/PITGATE6/DEVSESS7 there, 0 `Entry #`), parser rc2 `BOOT-SIZE-NOT-FOUND` verbatim, no `parsed_int`, `BOOT_bytes` unknown → STOP all there, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) = PITPARSE5/PITGATE6 MATCH there, web `16384 × 4096 = 67108864` clears arithmetically, measured-dump-governs, size-GO ≠ flash-GO there; stale quoted if any: candidates quoted there all non-DEVSESS1-core — `is **not` + `present locally yet**` (`BISECT-PROTOCOL.md:68-69` pre-GUIDE45) ABSENT-live (count 0) RESOLVED there, `It is not present locally yet` ABSENT-live (count 0) there, non-meta AP name still live in `TEST-GUIDE.md` context only there, PHOTO `fd12` §5 field 0× MISSING there; two DEVSESS1-only glosses quoted there — `adb absent expected` (row 6 gloss) and `F = 4096` (row 16 operator statement) — not drift; closing line verbatim `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` there with 0 stale core tokens («0 stale DEVSESS1 core tokens»), 0 live stale tokens, no verdict flip; DEVSESS8 effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's fold (`scripts/test-devsess8.py` added by DEVSESS8 lane, corroborates D53-01), no obsolete-4/fixed-3 addition (§1a) — `test-devsess8.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |

| D54-01 | STOCKSESS7 STOCKSESS1 §§0-5 restatement (stock-session closure words only, flash STOP unchanged all) | STOCKSESS7 folded §1 D51-01 carried at v53 (`SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) `STALE: 0` there, diff vs `a1ac6c99` empty there), no STOCKSESS7 restated at v53 | STOCKSESS7-RESTATED-SPEC-CURRENT-81C31DB-STALE0-FLASH-STOP-UNCHANGED | `STOCKSESS7-AUDIT.md` PRESENT (10247 B, 109 lines at snapshot, `scripts/test-stocksess7.py` PRESENT 8619 B, `logs/phase-stocksess7-*` count 4 at snapshot, `tmp/phase-stocksess7` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`, `81c31db69e1547977e41dd4fb9ef935fbd3b32f3 work: push146 record, status57, release48, health77, assets60, tmpimage48` short form there) `STALE: 0` there; `git diff a1ac6c99 HEAD` on `STOCK-READY.md` / `WEBSTOCK1-AUDIT.md` / `WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` / `STOCKSESS1-AUDIT.md` is empty there (diff empty); cross-checks there: STOCKSESS6 `SPEC-CURRENT` @`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c99`) `STALE: 0`, STOCKREADY6 `RUNBOOK-CURRENT` `STALE: 0` @`1012d92`, WEBSTOCK2 `SUPPLY-SOURCE-FOUND`, STOCKZIP1 2/4 `CP-PRESENT: NO`; `CP-PRESENT: NO` form as found in live `STOCK-READY.md:40` + `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4` retained, `SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk, `STOP until supplied` remains accurate), `≤ BOOT` gates `:10` bisect 1517568 B + `:37` stock boot live there; stale quoted if any: none — `No STALE token found — nothing to quote verbatim as stale.` there, 0 live stale tokens, no verdict flip; D54-01 restates D51-01 carried, not a re-fold; stock-session effect closure words only, boot-cause NONE; harness effect: no harness edited by this lane's restatement (`scripts/test-stocksess7.py` added by STOCKSESS7 lane, corroborates D54-01), no obsolete-4/fixed-3 addition (§1a) — `test-stocksess7.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged all candidates same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured-dump-governs); rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied, 2/4 carried); device effect: none |

Notes: STOCKSESS7 (D54-01) restates D51-01 carried only — same STOCKSESS1 §§0-5, HEAD `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`), diff on STOCK-READY/WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS1 empty there — a spec-currency restatement, not a re-fold, not executed, not a GO. No live stale STOCKSESS1 token exists to quote there (`No STALE token found — nothing to quote verbatim as stale.`, `STALE: 0`, 0 stale). PHONEREADY8 (§0-carried) `RUNBOOK-CURRENT` and RELEASE54 (§0-carried) add no delta row: no verdict folded, no gate flip, boot-cause NONE. DEVSESS8 (D53-01) is the successor closure re-validation to DEVSESS7 (D50-01 carried): same DEVSESS1 §§0-6, HEAD moved `4b9aa4e` → `5697ab052c771dddb8291590d781476292344283` (`5697ab0`) with DEVSESS1-source diff empty since DEVSESS7 (70 files overall, audit/test records only there), PITGATE6 389B junk restated there — a spec-currency restatement, not executed, not a GO. No live stale DEVSESS1 token exists to quote there (candidates there are ABSENT-live RESOLVED / context-only / operator glosses; quoted verbatim there, 0 stale core tokens). OUTCOMERC3 (§0-carried) `OUTCOME-CURRENT` and RELEASE53 (§0-carried) add no delta row: no verdict folded, no gate flip, boot-cause NONE. PITGATE6 (D52-01 carried) is the successor dump/parser refresh to PITGATE5 (D49-01 carried): same 389B junk dump, same `mtime_ns=1797012606081462440`, parser rc2 `BOOT-SIZE-NOT-FOUND`, parser MATCH — a gate restatement, not a device dump, not a GO. No operational stale token exists to quote there (`STATUS60-AUDIT.md` ABSENT-first probe wording at PITGATE6 is snapshot-or-absent in-flight wording; STATUS60 PRESENT later is successor recheck only, not folded). DEVSESS8 words are folded only in D53-01. RELEASE52 (§0-carried) adds no delta row: no verdict folded, no gate flip, boot-cause NONE. STOCKSESS7 (D51-01) is the successor closure re-validation to STOCKSESS6 (D48-01 carried): same STOCKSESS1 §§0-5, HEAD moved `a1ac6c99` → `81c31db` with diff on STOCK-READY/WEBSTOCK1/WEBSTOCK2/STOCKZIP1/STOCKSESS1 empty there — a spec-currency restatement, not executed, not a GO. No live stale STOCKSESS1 token exists to quote there (`No STALE token found — nothing to quote verbatim as stale.`, `STALE: 0`, 0 stale). SHAFIX56 (D51-02) is the successor race closure to SHAFIX55 (D49-02 carried): HEALTH78 FAIL token quoted there (`FAIL  token '`APPLICABLE-4096` line 528' present`) is classified TRANSIENT-RACE there (9 B ` line 528` suffix landed seconds later, 35223 → 35232 B), token live count 1 at `RELEASE49-AUDIT.md:153`, untouched harness PASS — not stale, not obsolete. RELEASE49 (§0-carried) `PASS: 0 BLOCKED: 7` and HEALTH78 (§0-carried) `PASS: 7` `FAIL-STATE: 1` add no delta row: no verdict folded, no gate flip, boot-cause NONE. DEVSESS7 (D50-01 carried) is the successor closure re-validation to DEVSESS6 (D47-01 carried): same DEVSESS1 §§0-6, HEAD moved `e3180cb` → `4b9aa4e6` with DEVSESS1-source diff empty since DEVSESS6 (36 files overall, audit/test records only there), PITGATE5 389B junk restated there — a spec-currency restatement, not executed, not a GO. No live stale DEVSESS1 token exists to quote there (candidates there are ABSENT-live RESOLVED / context-only / operator glosses; quoted verbatim there, 0 stale core tokens). PITGATE5 (D49-01 carried) is the successor dump/parser refresh to PITGATE4
(D46-01 carried): same 389B junk dump, same `mtime_ns=1797012606081462440`,
parser rc2 `BOOT-SIZE-NOT-FOUND`, parser MATCH — a gate restatement, not a
device dump, not a GO. No operational stale token exists to quote there
(`STATUS55-AUDIT.md` ABSENT-first/PRESENT-later at PITGATE5 is
snapshot-or-absent in-flight wording). SHAFIX55 (D49-02) is the successor
race closure to SHAFIX54 (D41-03 carried): HEALTH75 FAIL token quoted there
(`FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'`) is classified
TRANSIENT-RACE there (154 B `:251-253` block landed seconds later), token
live count 1, untouched harness PASS — not stale, not obsolete. STATUSRC3
(§0-carried) `STATUS54-CURRENT` adds no delta row. OUTCOMERC2 (§0-carried) `OUTCOME-CURRENT` and RELEASE48 (§0-carried) `PASS: 0 BLOCKED: 7` add no delta row: no verdict folded, no gate flip, boot-cause NONE. Flash STOP unchanged on
the D51-01/D51-02 rows (junk dump governs, not doc/harness wording) and rollback STOP
unchanged in substance (CP/CSC files still absent 2/4, carried via STOCKSESS7 D51-01). STOCKSESS6
(D48-01 carried) / DEVSESS6 (D47-01 carried) / PITGATE4 (D46-01 carried) /
STOCKSESS5/STATUS51/DEVSESS5/outcomerc1/photorec4
(D45-01/D45-02/D43-01/D44-01/D44-02 carried) currency words intact.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by STOCKSESS7-restated (§1 D54-01) / PHONEREADY8-PRESENT-cleaned (§0-carried) / RELEASE54-PRESENT-cleaned (§0-carried) / DEVSESS8-folded (§1 D53-01 carried) / OUTCOMERC3-PRESENT-cleaned (§0-carried) / RELEASE53-PRESENT-cleaned (§0-carried) / PITGATE6-folded (§1 D52-01 carried) / DEVSESS8-PRESENT-cleaned / RELEASE52-ABSENT-in-flight / STOCKSESS7-folded (§1 D51-01 carried) / SHAFIX56-folded (§1 D51-02 carried) / RELEASE49-PRESENT-cleaned (§0-carried) / HEALTH78-PRESENT-cleaned (§0-carried) / DEVSESS7-folded (§1 D50-01 carried) / OUTCOMERC2-PRESENT-cleaned (§0-carried) / RELEASE48-PRESENT-cleaned (§0-carried) / PITGATE5-folded (§1 D49-01 carried) / SHAFIX55-folded (§1 D49-02 carried) / STATUSRC3-PRESENT-cleaned (§0-carried) / STOCKSESS6-folded (§1 D48-01 carried) / DEVSESS6-folded (§1 D47-01 carried) / PHONEREADY6-PRESENT-cleaned (§0-carried) / RELEASE45-PRESENT-at-snapshot (§0-carried) / PITGATE4-folded (§1 D46-01 carried) / RELEASE43-PRESENT-cleaned (§0-carried) / STOCKSESS5-folded (§1 D45-01 carried) / STATUS51-folded (§1 D45-02 carried) / RELEASE42-PRESENT-at-snapshot (§0-carried) / OUTCOMERC1-folded (§1 D44-01 carried) / PHOTOREC4-landed (§1 D44-02 carried) / RELEASE41-PRESENT-at-snapshot (§0-carried) / RELEASE40-PRESENT (§0-carried) / DEVSESS5-landed (§1 D43-01 carried) / RELEASE38-landed (§0-carried) / PITGATE3(carried) / RELEASE37(carried) / RELEASE36(PRESENT-carried) —
OUTCOME3 / GUIDE46 / PHOTOREC3 / RELEASE35 / DEVSESS4 / OUTCOME2 /
RELEASE34 / BISECT3 / SHAFIX52 / SHAFIX53 / RELEASE33 likewise add none,
none adds or removes an obsolete harness) — health sweeps must expect
FAIL-by-design for these 4 (OBSOLETE-BY-DESIGN, FAIL-by-design, no edit,
rc1 by design):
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

Notes: Obsolete-4 set restated verbatim for v54 health sweeps (carried
from v53/v52/v51/v50/v49/v48/v47/v46/v45/v44/v43/v42/v41/v40/v39/v38/v37/v36/v35/v34/v33/v32/v31/v30 §1a, no change — STOCKSESS7-restated (D54-01) / PHONEREADY8-PRESENT-cleaned (§0-carried) / RELEASE54-PRESENT-cleaned (§0-carried) / DEVSESS8-folded (D53-01 carried) / OUTCOMERC3 (§0-carried) / RELEASE53 (§0-carried) / PITGATE6-folded (D52-01 carried) / DEVSESS8 (§0-carried at v52) / RELEASE52 (§0-carried) / STOCKSESS7-folded (D51-01 carried) / SHAFIX56-folded (D51-02 carried) / RELEASE49 (§0-carried) / HEALTH78 (§0-carried) / DEVSESS7-folded (D50-01 carried) / OUTCOMERC2 (§0-carried) / RELEASE48 (§0-carried) / PITGATE5-folded (D49-01 carried) / SHAFIX55-folded (D49-02 carried) / STATUSRC3 (§0-carried) / STOCKSESS6-folded (D48-01 carried) / DEVSESS6-folded (D47-01 carried) / PHONEREADY6 (§0-carried) / RELEASE45 (§0-carried) / PITGATE4-folded (D46-01 carried) / RELEASE43 (§0-carried) add none,
DEVSESS5-landed (D43-01) / RELEASE38-landed (§0-carried) /
OUTCOMERC1-folded (§0-carried) / PITGATE3 / RELEASE37-landed
/ RELEASE36-PRESENT add no obsolete and remove none, exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
PHONEREADY4 disposition (D41-01) likewise adds no harness to either set
(`scripts/test-phoneready4.py` is its own lane corroboration, runbook
words only). STOCKREADY2 disposition (D41-02) likewise adds no harness
to either set (`scripts/test-stockready2.py` is its own lane
corroboration, runbook words only). SHAFIX54 disposition (D41-03) is
NO-EDIT evidence, not an addition: `scripts/test-status45.py`
ALREADY-RESOLVED rc0 untouched (sha `08ca9109…c87`) — not in the
obsolete-4 set, not added to the fixed-3 set (same form as SHAFIX53
D38-03 carried). PITGATE3 disposition (D42-01 carried) likewise adds no
harness to either set (`scripts/test-pitgate3.py` is its own lane
corroboration, gate words only). DEVSESS5 disposition (D43-01 carried) likewise
adds no harness to either set (`scripts/test-devsess5.py` is its own
lane corroboration, closure words only). OUTCOMERC1 disposition (D44-01) likewise adds no harness
to either set (`scripts/test-outcomerc1.py` is its own lane
corroboration, decision words only). PHOTOREC4 disposition (D44-02) likewise adds no harness
to either set (`scripts/test-photorec4.py` is its own lane
corroboration, photo-form words only). RELEASE38-landed (§0-carried), RELEASE40-PRESENT (§0-carried) and RELEASE41-PRESENT-at-snapshot (§0-carried) add none to either set. STOCKSESS5 disposition (D45-01) likewise adds no harness to either set (`scripts/test-stocksess5.py` is its own lane corroboration, stock-session words only). STATUS51 disposition (D45-02) likewise adds no harness to either set (`scripts/test-status51.py` is its own lane corroboration, status words only). RELEASE42-PRESENT-at-snapshot (§0-carried) adds none to either set. PITGATE4 disposition (D46-01) likewise adds no harness to either set (`scripts/test-pitgate4.py` is its own lane corroboration, gate words only). DEVSESS6 disposition (D47-01) likewise adds no harness to either set (`scripts/test-devsess6.py` is its own lane corroboration, closure words only). PHONEREADY6-PRESENT-cleaned (§0-carried) adds none to either set. RELEASE45-PRESENT-at-snapshot (§0-carried) adds none to either set. RELEASE43-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-release43.py` is its own lane corroboration, release words only). STOCKSESS6 disposition (D48-01) likewise adds no harness to either set (`scripts/test-stocksess6.py` is its own lane corroboration, stock-session words only). PITGATE5 disposition (D49-01) likewise adds no harness to either set (`scripts/test-pitgate5.py` is its own lane corroboration, gate words only). SHAFIX55 disposition (D49-02) is NO-EDIT evidence, not an addition: `scripts/test-status54.py` ALREADY-RESOLVED rc0 untouched (sha `e10dde4b…0271ca`) — not in the obsolete-4 set, not added to the fixed-3 set (same form as SHAFIX54 D41-03 carried). STATUSRC3-PRESENT-cleaned (§0-carried) adds none to either set. STOCKSESS7 disposition (D51-01) likewise adds no harness to either set (`scripts/test-stocksess7.py` is its own lane corroboration, stock-session words only). SHAFIX56 disposition (D51-02) is NO-EDIT evidence, not an addition: `scripts/test-release49.py` ALREADY-RESOLVED rc0 untouched (sha `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`) — not in the obsolete-4 set, not added to the fixed-3 set (same form as SHAFIX55 D49-02 carried; `scripts/test-shafix56.py` ABSENT). RELEASE49-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-release49.py` is its own lane corroboration, release words only). HEALTH78-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-health78.py` is its own lane corroboration, harness-health words only). DEVSESS7 disposition (D50-01 carried) likewise adds no harness to either set (`scripts/test-devsess7.py` is its own lane corroboration, closure words only). OUTCOMERC2-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-outcomerc2.py` is its own lane corroboration, decision words only; never create/edit `scripts/test-outcome4.py`, obsolete exact4 name). RELEASE48-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-release48.py` is its own lane corroboration, release words only).
DEVSESS8 disposition (D53-01) likewise adds no harness to either set (`scripts/test-devsess8.py` is its own lane corroboration, closure words only). OUTCOMERC3-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-outcomerc3.py` is its own lane corroboration, decision words only; never create/edit `scripts/test-outcome4.py`, obsolete exact4 name). RELEASE53-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-release53.py` is its own lane corroboration, release words only). PITGATE6 disposition (D52-01 carried) likewise adds no harness to either set (`scripts/test-pitgate6.py` is its own lane corroboration, gate words only). DEVSESS8-PRESENT-cleaned (§0-carried at v52) adds none to either set (`scripts/test-devsess8.py` is its own lane corroboration, closure words only). RELEASE52-PRESENT-cleaned (§0-carried) adds none to either set (no `scripts/test-release52.py` at snapshot). STOCKSESS7-restated disposition (D54-01) likewise adds no harness to either set (`scripts/test-stocksess7.py` is its own lane corroboration, stock-session words only). PHONEREADY8-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-phoneready8.py` is its own lane corroboration, runbook words only). RELEASE54-PRESENT-cleaned (§0-carried) adds none to either set (`scripts/test-release54.py` is its own lane corroboration, release words only).
Obsolete set updated exact list (v54):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
STOCKSESS7-restated file in set, no PHONEREADY8 file in set, no RELEASE54 file in set, no
DEVSESS8 file in set, no OUTCOMERC3 file in set, no RELEASE53 file in set, no PITGATE6 file in set, no RELEASE52 file in set, no
STOCKSESS7 file in set, no SHAFIX56 file in set, no RELEASE49 file in set, no HEALTH78 file in set, no
DEVSESS7 file in set, no OUTCOMERC2 file in set, no RELEASE48 file in set, no
PITGATE5 file in set, no SHAFIX55 file in set, no STATUSRC3 file in set, no
STOCKSESS6 file in set, no
DEVSESS6 file in set, no PHONEREADY6 file in set, no RELEASE45 file in set, no
PITGATE4 file in set, no RELEASE43 file in set, no
STOCKSESS5 file in set, no STATUS51 file in set, no RELEASE42 file in set, no
DEVSESS5 file in set, no RELEASE38 file in set, no OUTCOMERC1 file in
set, no PHOTOREC4 file in set, no RELEASE41 file in set, no RELEASE40 file in set, no PHONEREADY4 file in set, no STOCKREADY2 file in set, no SHAFIX54 file
in set, no RELEASE37 file in set, no RELEASE36 file in set, no PITGATE3 file in
set, no OUTCOME3
file in set, no GUIDE46 file in set, no PHOTOREC3 file in set, no
RELEASE35 file in set, no DEVSESS4 file in set, no OUTCOME2 file in set,
no RELEASE34 file in set, no BISECT3 file in set, no SHAFIX52 file in
set, no SHAFIX53 file in set, no RELEASE33 file in set, no GUIDE45 file
in set) — unchanged by STOCKSESS7-restated / PHONEREADY8-PRESENT-cleaned / RELEASE54-PRESENT-cleaned / DEVSESS8-folded / OUTCOMERC3-PRESENT-cleaned / RELEASE53-PRESENT-cleaned / PITGATE6-folded (carried) / DEVSESS8-PRESENT-cleaned / RELEASE52-ABSENT-in-flight / STOCKSESS7-folded (carried) / SHAFIX56-folded (carried) / RELEASE49-PRESENT-cleaned / HEALTH78-PRESENT-cleaned / DEVSESS7-folded (carried) / OUTCOMERC2-PRESENT-cleaned / RELEASE48-PRESENT-cleaned / PITGATE5-folded (carried) / SHAFIX55-folded (carried) / STATUSRC3-PRESENT-cleaned / STOCKSESS6-folded (carried) / DEVSESS6-folded (carried) / PHONEREADY6-PRESENT-cleaned / RELEASE45-PRESENT-at-snapshot / PITGATE4-folded / RELEASE43-PRESENT-cleaned / STOCKSESS5-folded / STATUS51-folded /
RELEASE42-PRESENT-at-snapshot / DEVSESS5-landed / RELEASE38-landed /
OUTCOMERC1-folded / PHOTOREC4-landed / PHONEREADY4 / STOCKREADY2 / SHAFIX54 /
RELEASE37-landed / PITGATE3.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v53 (`READINESS-CHAIN: PASS-L5`, v53 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. STOCKSESS7 (D54-01 restates D51-01, stock-session closure words only) folds no chain link; PHONEREADY8 (§0-carried, runbook words) and RELEASE54 (§0-carried) fold no chain link; DEVSESS8 (D53-01 carried, closure words only) folds no chain link; OUTCOMERC3 (§0-carried, decision words) and RELEASE53 (§0-carried) fold no chain link; PITGATE6 (D52-01 carried, dump/parser gate words only) folds no chain link; RELEASE52 (§0-carried) folds no chain link; PITGATE3 (D42-01 carried, dump/parser gate words only) folds no chain link; PITGATE4 (D46-01, dump/parser gate words only) folds no chain link; DEVSESS6 (D47-01 carried, closure words only) folds no chain link; STOCKSESS6 (D48-01, stock-session words only) folds no chain link; PITGATE5 (D49-01, dump/parser gate words only) and SHAFIX55 (D49-02 carried, race-closure/no-edit words only) folds no chain link; STOCKSESS7 (D51-01, stock-session closure words only) and SHAFIX56 (D51-02 carried form as race-closure/no-edit words only) fold no chain link; RELEASE49 (§0-carried, release words only) and HEALTH78 (§0-carried, harness-health words only) fold no chain link; DEVSESS7 (D50-01 carried, closure words only) folds no chain link; OUTCOMERC2 (§0-carried, decision words only) and RELEASE48 (§0-carried, release words only) fold no chain link; STATUSRC3 (§0-carried) folds no chain link; PHONEREADY6 (§0-carried, runbook words only) and RELEASE45 (§0-carried) fold no chain link; RELEASE43 (§0-carried) folds no chain link;
PHONEREADY4
(D41-01, runbook words only), STOCKREADY2 (D41-02, runbook words only)
and SHAFIX54 (D41-03, no-edit words only) fold no chain link; OUTCOME3/
GUIDE46 (D40-01, carried), PHOTOREC3 (D40-02, carried), DEVSESS4
(D39-01, carried), OUTCOME2 (D39-02, carried), BISECT3 (D38-01,
carried), SHAFIX52 (D38-02, carried) and SHAFIX53 (D38-03, carried)
likewise; RELEASE37 release form `READINESS-CHAIN: PRESENT-L1-L5`
(`CHAIN-STATE-CHANGED: 0`) is the same FD12BUILD PASS fact in release
form, as was RELEASE36's/RELEASE35's (§0-carried here); DEVSESS5 (D43-01, closure words only)
and RELEASE38 (§0-carried, `READINESS-CHAIN: PRESENT-L1-L5`,
`CHAIN-STATE-CHANGED: 0`) fold no chain link; OUTCOMERC1 (D44-01 carried, decision words only), PHOTOREC4 (D44-02 carried, photo-form words only) and RELEASE41 PRESENT-at-snapshot (§0-carried) fold no chain link; STOCKSESS5 (D45-01, stock-session words only), STATUS51 (D45-02, status words only) and RELEASE42 PRESENT-at-snapshot (§0-carried) likewise fold no chain link.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v53), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D54-01 restated is stock-session closure words; PHONEREADY8/RELEASE54 §0-carried are runbook/release words; D53-01 carried is closure words; OUTCOMERC3/RELEASE53 §0-carried are decision/release words; D52-01 carried is dump/parser gate words; RELEASE52 §0-carried are ABSENT words; D51-01 carried is stock-session closure words; D51-02 is race-closure/no-edit words; RELEASE49/HEALTH78 §0-carried are release/harness-health words; D50-01 carried is closure words; OUTCOMERC2/RELEASE48 §0-carried are decision/release words; D49-01 carried is dump/parser gate words; D49-02 carried is race-closure/no-edit words; D48-01 carried is stock-session words; D47-01 carried is closure words; D46-01 carried is dump/parser gate words; D45-01/D45-02 carried are stock-session/status words; D44-01/D44-02 carried are currency words;
D43-01 carried is closure words; RELEASE41/RELEASE40/RELEASE38/RELEASE37
§0 carry the same chain fact unchanged, OUTCOMERC1/PHOTOREC4 fold no link).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v28 + committed GUIDE40 fold;
this lane flashes nothing. PASS-L5 (§2) is build readiness only, asset
only, not a fix, no device evidence. Device-gate blockers (both open,
tokens): PIT dump absent on host as usable dump — live file is junk
(D33-02 carried: `size=389`, 389 B junk, 0 `Entry #`, `no PIT dump on host` usable,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion, `PITGATE1-AUDIT.md` §1.1, PITGATE2 §1);
GO iff `BOOT_bytes ≥ img_size`; `F` unstated/unclear → STOP — do not flash on
an unstated conversion. Exit-2 fallback: `BOOT-SIZE-NOT-FOUND` exit 2,
`Exit: 0 found, 2 not found`; eyeball alone does not unlock a flash —
GO needs fresh same-session capture, print-pit rc 0, pit-parse rc 0,
stated `F` next to `parsed_int`.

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

PITGATE2 effect on this gate (D33-02, carried): live dump words sourced —
`tmp/phase-flash-pit.txt` `size=389`, Heimdall v2.2.2
`ERROR: Protocol initialisation failed!`, `Entry #` blocks 0, parser
rc2 `BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim, no `parsed_int`,
parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B, MATCH vs PITPARSE5); web
`16384 × 4096 = 67108864` arithmetically clears all candidates, but
measured-dump-governs — web PIT is not a device dump, `BOOT_bytes`
unknown → STOP all candidates now; gate line verbatim
`Gate: image size must be ≤ BOOT size else STOP — do not flash.`
Flash STOP unchanged if junk dump — dump is junk (flash STOP unchanged if junk dump). Next GO requires
fresh same-session `heimdall detect` positive, `heimdall print-pit >
tmp/phase-flash-pit.txt` rc0, pit-parse rc0, stated `F` next to
`parsed_int`, photo.

GUIDE45 effect on this gate (D37-01): AP-present-form words only —
BISECT Safety `:62,67-69,74-75` folded in place (543 lines kept,
`stock AP present (`AP-PRESENT: YES`)` meta form
`AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
with `5853721210` on disk, stale absent-wording removed, BISECT context stale closed,
TEST-GUIDE context carried); gate line `:63` Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash. byte-identical; BOOT gate /
flash words untouched. No gate loosening; the protocol working as
written is the gate blocking: live dump still 389 B junk, parser rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all
candidates, `67108864` arithmetic clears all, measured-dump-governs.
Flash STOP unchanged; rollback STOP unchanged in substance (CP/CSC
files still absent 2/4).
DEVSESS3 effect on this gate (D36-01, carried): spec-currency words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44` (0 stale core tokens;
BISECT Safety context stale was quoted there and is now closed by
GUIDE45 D37-01, TEST-GUIDE context still carried, no flip); flash STOP
unchanged. PHONEREADY3 effect on this gate (D36-02, carried):
runbook-currency words only — `PHONE-READY.md` `RUNBOOK-CURRENT`
(STALE list: empty, `:1-47` CURRENT, `:48-52` S1/S2 CURRENT,
`lines <=52 (got 52)`); flash STOP unchanged.
RELEASE32 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 0`, G3 PIT words carried unchanged, live dump 389 B
junk rc2 restated). STATUS41 §0 effect on this gate: none in substance
(`CHANGED: 2` HEAD+disk tokens only there, gate verdict GATED/STOP
carried, PIT token 389 B junk restated there).

BISECT3 effect on this gate (D38-01): SPEC-verdict words only —
`BISECT-PROTOCOL.md` `SPEC-CURRENT` 0 stale tokens at HEAD `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`,
543 lines sha256 `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`, GUIDE45 fold `:62-75` live
(`stock AP present (`AP-PRESENT: YES`)`, meta name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, `5853721210` on disk), BOOT gate
`:63` Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash. byte-identical, Stage steps unchanged; DEVSESS3 STALE
flag (`STILL LIVE in `BISECT-PROTOCOL.md` Safety`, `present locally yet`)
quoted there RESOLVED live (stale counts 0). TEST-GUIDE context
carried (`:540` non-meta count 1, `:356` AP-absent prose count 1,
outside BISECT scope, no verdict flip). "spec-current ≠ flash GO":
live dump still 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, no
`parsed_int`, `BOOT_bytes` unknown → STOP all candidates,
`67108864` arithmetic clears all, measured-dump-governs.
Flash STOP unchanged; rollback STOP unchanged in substance (2/4).

SHAFIX52 effect on this gate (D38-02): harness-words only —
`scripts/test-bisectproto.py` `LIVE-GUARD → FIXED`
`RESULT passes=53 fails=0` rc0 (pre-fix exactly
`FAIL doc token: stock AP filename` and
`FAIL doc token: stock AP absent warning`, passes=50 fails=2 rc1);
DOC tokens now meta name + `stock AP present (`AP-PRESENT: YES`)` +
`present locally now (5853721210 B)`; BISECT doc not edited by that
lane (sha `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`), BOOT gate `:63` untouched, no gate
loosening. Flash STOP unchanged on same junk-dump grounds.
SHAFIX53 effect on this gate (D38-03): no-edit words only —
`scripts/test-status41.py` untouched sha `0387611a76d8da23ef4e9644b26e9ad5bc86256c2b1c31c906aa2379af6e0106`,
repro `RESULT PASS` rc0; HEALTH60 FAIL token
`7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23` quoted there was TRANSIENT-RACE at its turn
(STATUS41 52508 → 52561 B expansion seconds later), pin == live
phoneready2 sha, ALREADY-RESOLVED → NO EDIT, not obsolete.
Flash STOP unchanged; rollback STOP unchanged in substance.
RELEASE33 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 1` G5 GUIDE45+SHAFIX52 evidence-form counted once
there, gates unchanged, `READINESS-CHAIN: PRESENT-L1-L5`,
`CHAIN-STATE-CHANGED: 0`, PIT dump 389 B junk rc2 restated there).

DEVSESS4 effect on this gate (D39-01): SPEC-verdict words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD
`99f10af58291a209d548079b0be723a8c8e86e9a` (parent
`3e1bd6fa3311565dfdea996cb86f5771c17e11ce`), only DEVSESS1-source diff
since DEVSESS3 is `BISECT-PROTOCOL.md` GUIDE45 fold (6+/6-, Safety
`:59-79`) which DEVSESS1 never quotes (no AP-present/absent token in
DEVSESS1 §§0-6), BOOT gate `:63` byte-identical, parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) = PITPARSE5, live dump still 389B junk rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`. "spec-current ≠ executed"
there: `BOOT_bytes` unknown → STOP all candidates, `67108864`
arithmetic clears all, measured-dump-governs. Flash STOP unchanged;
rollback STOP unchanged in substance (2/4).

OUTCOME2 effect on this gate (D39-02): decision-rows words only —
R01–R27 MATCH live BISECT/PHOTO 27/27, PIT gate row MATCH (gate
`:63` "Gate for any `--BOOT` flash: image size must be ≤ BOOT size
else STOP — do not flash." intact, `BOOT-SIZE-NOT-FOUND` OUTCOME 6× /
BISECT 1× / PHOTO 1× there); narrow `OUTCOME-STALE` items (§0 PHOTO
"37 lines" vs live 48, §2 fd12 row missing at its snapshot) are
doc-snapshot words no decision row consumes, and `67108864` MISSING
from OUTCOME/BISECT/PHOTO there is a context note (web candidate, not
a flash GO), not a row defect or gate loosening. Flash STOP unchanged
same junk-dump grounds; rollback STOP unchanged in substance.

OUTCOME3/GUIDE46 effect on this gate (D40-01): closure words only —
`OUTCOME-CURRENT` 0 stale live; GUIDE46 fold touched only OUTCOME
§0 count token (37→48) + §2 fd12 row (1564672 B, FD12BUILD sha,
"Stage 3 late flash candidate, device-gated; pit gate still
required"), gates preserved verbatim there (§2 gate rule, oversize-flag
wording, pit-parse `img size must be ≤ BOOT size else STOP` untouched),
`67108864` NOT added (absent-and-correctly-absent, web-only). Flash
STOP unchanged same junk-dump grounds (389 B, rc2 `BOOT-SIZE-NOT-FOUND`,
no `parsed_int`); rollback STOP unchanged in substance.

PHOTOREC3 effect on this gate (D40-02): photo-form words only —
`PHOTO-CURRENT` 0 stale in the 48-line form; §1 PIT field live
(`BOOT size from pit-parse: ____ (or NOT-FOUND: `BOOT-SIZE-NOT-FOUND`)`,
"img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP, do
not flash") MATCH PITGATE2 STOP rc2; §2 `MemoryBaseAddress=` /
`Exception at` discriminators verbatim. No photo supplied, no gate
loosening. Flash STOP unchanged; rollback STOP unchanged in substance.

PHONEREADY4 effect on this gate (D41-01): runbook-currency words only —
`PHONE-READY.md` `RUNBOOK-CURRENT`, STALE list empty (52 lines, 4724 B,
sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
byte-identical to GUIDE44-after and PHONEREADY3 despite HEAD
`6fddf1ff67c655cfd2b5851734c6d0db7f347e01`); S1 supply tokens `:51` +
S2 AP-present tokens `:48-50` live, cap `lines <=52 (got 52)`, user/gate
lines `:1-47` match DEVSESS4 `SPEC-CURRENT` and PITGATE2 STOP rc2.
Flash STOP unchanged same junk-dump grounds; rollback STOP unchanged in
substance (2/4, CP/CSC still absent).

STOCKREADY2 effect on this gate (D41-02): runbook-currency words only —
`STOCK-READY.md` `RUNBOOK-CURRENT`, `STALE: 0` (42 lines, GUIDE43 L40
fold intact); L40 supply/slot tokens live, both `≤ BOOT` gates intact
(`:10` bisect 1517568 B, `:37` stock boot, each "else STOP — do not
flash"), CP/CSC still absent vs live `~/Downloads/`
(`DL_CP_CSC_DXB1_COUNT=0`, `slot readiness 2/4`). Flash STOP unchanged;
rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied).

SHAFIX54 effect on this gate (D41-03): no-edit words only —
`scripts/test-status45.py` untouched (sha256
`08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c`,
16823 B live this lane), `RESULT PASS` rc0; HEALTH64 FAIL token
`STATUS43-AUDIT.md` PRESENT` was TRANSIENT-RACE at its turn (STATUS45
39467 → 39727 B expansion seconds later, token live at `:295`),
ALREADY-RESOLVED → NO EDIT, not obsolete, not a live-guard update.
Flash STOP unchanged; rollback STOP unchanged in substance.

PITGATE3 effect on this gate (D42-01): dump/parser gate words only —
live dump restated `tmp/phase-flash-pit.txt` `size=389`,
`mtime_ns=1797012606081462440` unchanged vs PITGATE2/DEVSESS4, 0 `Entry #`,
Heimdall v2.2.2 `ERROR: Protocol initialisation failed!`; parser rc2
`BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim, no `parsed_int`,
`BOOT_bytes` unknown → STOP all candidates; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5; `16384 × 4096 = 67108864` (`APPLICABLE-4096`)
clears all sizes arithmetically, measured-dump-governs, web PIT is not a
device dump. STATUS46 sibling (§0 there) C8 PIT fold agrees (`size=389`,
`BOOT-SIZE-NOT-FOUND`, `size-GO ≠ flash GO`); ASSETS47 there
snapshot-or-absent (ABSENT first, PRESENT 15474 B later) asserts no
PIT/BOOT gate token — snapshot-only, nothing folded. Flash STOP
unchanged; rollback STOP unchanged in substance.

DEVSESS5 effect on this gate (D43-01): closure words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD
`21f52228c47fe68576884334584304d372cc4968` (parent `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`); since DEVSESS4 (`99f10af58291a209d548079b0be723a8c8e86e9a`)
DEVSESS1-source diff empty (111 files changed overall, audit/harness
records only there); stale candidates quoted there all non-DEVSESS1
(BISECT `present locally yet` ABSENT-live RESOLVED, PHONE step-7 absent
wording ABSENT-live, TEST-GUIDE non-meta AP + PHOTO fd12-field MISSING
context only, no flip); PITGATE3 restated there: live dump `size=389`
389B junk `mtime_ns=1797012606081462440` unchanged, 0 `Entry #`, parser
rc2 `BOOT-SIZE-NOT-FOUND` no `parsed_int`, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5; "spec-ready ≠ executed" there:
`BOOT_bytes` unknown → STOP all candidates, `67108864` arithmetic
clears all, measured-dump-governs. Flash STOP unchanged; rollback STOP
unchanged in substance (2/4).

OUTCOMERC1 effect on this gate (D44-01): decision-row currency words only —
`OUTCOME-CURRENT` 0 stale there, R01–R27 MATCH (`DECISION-ROWS: 27`), §2
boot12-fd12 row with "Stage 3 late flash candidate, device-gated; pit gate
still required" live there, `67108864` absent-and-correctly-absent in
OUTCOME there (web-only, gate stays measured pit-parse
`BOOT-SIZE-NOT-FOUND`). Flash STOP unchanged same junk-dump grounds
(389 B, rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`); rollback STOP
unchanged in substance (2/4).

PHOTOREC4 effect on this gate (D44-02): photo-form currency words only —
`PHOTO-CURRENT` 0 stale in the 48-line form (sha
`3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`);
§1 PIT field live (`BOOT size from pit-parse: ____ (or NOT-FOUND:
`BOOT-SIZE-NOT-FOUND`)`, "img size ≤ BOOT size checked: yes/no/not-checked
— if no, STOP, do not flash") MATCH PITGATE2 STOP rc2; §2
`MemoryBaseAddress=` / `Exception at` SEC/DXE discriminators verbatim;
2 MISSING gaps quoted §1 D44-02 (no fd12 §5 field, no standalone `(A1)`
§5 label — gaps-not-stale, PHOTO-CURRENT unchanged). No photo supplied,
no gate loosening. Flash STOP unchanged; rollback STOP unchanged in
substance.

STOCKSESS5 effect on this gate (D45-01): stock-session currency words only —
`SPEC-CURRENT` at HEAD `81c8971` (`81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` chain token as found in STATUS51 there; STOCKSESS5 short token `81c8971`), `STALE: 0` there, STOCKSESS1 §§0-5 tokens CURRENT live in `STOCK-READY.md` L40 + `:10`/`:37` `≤ BOOT` gates; `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` / `DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4` retained, `SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk). Flash STOP unchanged same junk-dump grounds (389 B, rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`); rollback STOP unchanged in substance (`STOP until supplied`, Odin on Windows only, #502 `NO-EVIDENCE` heimdall `.lz4` only).

STATUS51 effect on this gate (D45-02): status-report words only —
`CLAIMS: 13`, `CHANGED: 3`, `UNCHANGED: 10` there at HEAD `81c8971c` (full `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`); C8 UNCHANGED there: flash gates GATED/STOP, TEST-GUIDE `APPLICABLE-4096` / `BOOT_bytes=67108864` at HEAD, PIT token still `size=389` failed Heimdall log 0 `Entry #` (PITGATE3 restated there); C4 UNCHANGED there: photo outstanding, no photo landed; C13 UNCHANGED there: `READINESS-CHAIN: PASS-L5` carried. Disk C7 CHANGED there (`8959873024` margin `+1517953024` vs gate `7441920000`, delta `-4382720` vs STATUS50) is volatile snapshot words only, no gate effect. Flash STOP unchanged; rollback STOP unchanged in substance (CP/CSC still absent 2/4 there).

PITGATE4 effect on this gate (D46-01): dump/parser gate words only —
live dump restated `tmp/phase-flash-pit.txt` `size=389`,
`mtime_ns=1797012606081462440` unchanged vs PITGATE3/DEVSESS5, 0 `Entry #`,
Heimdall v2.2.2 `ERROR: Protocol initialisation failed!`; parser rc2
`BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim
(`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`),
no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5; `16384 × 4096 = 67108864` (`APPLICABLE-4096`)
clears all sizes arithmetically, measured-dump-governs, web PIT is not a
device dump; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.`
`STATUS52-AUDIT.md` sibling there snapshot-or-absent ABSENT-first then PRESENT 45032 B
later there — snapshot-only stale quoted §1, contents not folded beyond
snapshot-or-absent there, no gate flip here. Flash STOP unchanged;
rollback STOP unchanged in substance (2/4).

DEVSESS6 pending §0 effect on this gate: none in substance (ABSENT at
first check, PRESENT later at probe, contents not folded here, no gate
words folded here, no dump, no photo) — no gate flip. [v46 §0 token,
superseded by D47-01 folded below]

DEVSESS6 effect on this gate (D47-01): closure words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD
`e3180cbcbdeb660c7423fb1886c77937876f5751` (parent
`81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`); since DEVSESS5
(`21f52228c47fe68576884334584304d372cc4968`) DEVSESS1-source diff empty
(58 files changed overall there); stale candidates quoted there all
non-DEVSESS1-core (BISECT `present locally yet` ABSENT-live RESOLVED,
PHONE step-7 `It is not present locally yet` ABSENT-live, TEST-GUIDE
non-meta AP + PHOTO fd12-field MISSING context only, no flip);
PITGATE4 restated there: live dump `size=389` 389B junk
`mtime_ns=1797012606081462440` unchanged, 0 `Entry #`, parser rc2
`BOOT-SIZE-NOT-FOUND` no `parsed_int`, parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5; "spec-ready ≠ executed" there:
`BOOT_bytes` unknown → STOP all candidates, `67108864` arithmetic
clears all, measured-dump-governs. Flash STOP unchanged; rollback STOP
unchanged in substance (2/4).

STOCKSESS6 effect on this gate (D48-01): stock-session currency words only —
STOCKSESS1 §§0-5 `SPEC-CURRENT` `STALE: 0` at HEAD `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c9`);
`git diff 81c8971 HEAD` and `git diff 8544b4b HEAD` on `STOCK-READY.md` /
`WEBSTOCK1-AUDIT.md` / `WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` /
`STOCKSESS1-AUDIT.md` are empty there (diff empty); stale quoted if any:
none — `No STALE token found — nothing to quote verbatim as stale.` there;
`CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
`DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4` retained,
`SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk),
`STOP until supplied`, `≤ BOOT` gates `:10` bisect 1517568 B + `:37` stock
boot live there. Flash STOP unchanged; rollback STOP unchanged in substance
(STOP-until-CP/CSC-supplied, 2/4).

PHONEREADY6 §0 effect on this gate: none in substance (`RUNBOOK-CURRENT`
there, STALE list empty, PHONE-READY 52 lines 4724 B
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
`:1-47` match DEVSESS6 `SPEC-CURRENT`, PITGATE4 STOP rc2 restated there)
— no gate flip.

RELEASE45 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in
`RELEASE45-AUDIT.md`; PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`
restated there, parser sha MATCH there) — no gate flip.

PITGATE5 effect on this gate (D49-01): dump/parser gate words only —
live dump restated `tmp/phase-flash-pit.txt` `size=389`,
`mtime_ns=1797012606081462440` unchanged vs PITGATE4/DEVSESS6 there, 0 `Entry #`,
Heimdall v2.2.2 `ERROR: Protocol initialisation failed!` there; parser rc2
`BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim
(`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`) there,
no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates there; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5 there; `16384 × 4096 = 67108864` (`APPLICABLE-4096`)
clears all sizes arithmetically, measured-dump-governs, web PIT is not a
device dump; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there.
`STATUS55-AUDIT.md` sibling there snapshot-or-absent ABSENT-first then PRESENT
46622 B later there — snapshot-only, contents not folded beyond
snapshot-or-absent there, no gate flip here. Flash STOP unchanged;
rollback STOP unchanged in substance (2/4).

SHAFIX55 effect on this gate (D49-02): race-closure/no-edit words only —
`scripts/test-status54.py` untouched sha256
`e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca`
pre/post there, `RESULT PASS` rc0 there; HEALTH75 FAIL token
`FAIL missing audit token: 'RELEASE40-AUDIT.md` PRESENT'` quoted there was
TRANSIENT-RACE at its turn (`STATUS54-AUDIT.md` 50716 → 50870 B expansion
seconds later, delta 154 = `:251-253` block, token live count 1 at `:251`),
ALREADY-RESOLVED → NO EDIT, not obsolete, not a live-guard update.
Flash STOP unchanged; rollback STOP unchanged in substance.

STATUSRC3 §0 effect on this gate: none in substance (`STATUS54-CURRENT`
there, STALE none there, token count 1 at `STATUS54-AUDIT.md:251` there,
`CLAIMS: 13` `CHANGED: 2` `UNCHANGED: 11` there) — no gate flip.

DEVSESS7 effect on this gate (D50-01): closure words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD
`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (`4b9aa4e`, parent `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`); since DEVSESS6 (`e3180cb`)
`git diff --name-only e3180cb HEAD -- <DEVSESS1 core sources>` empty
(36 files changed overall there, audit/test records only), since DEVSESS5
(`21f5222`) core diff likewise empty there; stale candidates quoted there
all non-DEVSESS1-core (BISECT `present locally yet` ABSENT-live RESOLVED,
PHONE `It is not present locally yet` ABSENT-live, TEST-GUIDE non-meta AP
context only, PHOTO `fd12` §5 MISSING context only, `adb absent expected`
+ `F = 4096` gloss only, no flip); PITGATE5 restated there: live dump
`size=389` 389B junk `mtime_ns=1797012606081462440` unchanged vs
PITGATE3/PITGATE4/PITGATE5/DEVSESS6, 0 `Entry #`, parser rc2
`BOOT-SIZE-NOT-FOUND` no `parsed_int`, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B)
MATCH vs PITPARSE5/PITGATE4/PITGATE5; "spec-ready ≠ executed" there:
`BOOT_bytes` unknown → STOP all candidates, `67108864` arithmetic
clears all, measured-dump-governs. Flash STOP unchanged; rollback STOP
unchanged in substance (2/4).

OUTCOMERC2 §0 effect on this gate: none in substance (`OUTCOME-CURRENT`
there, 0 stale items live there, `DECISION-ROWS: 27` there,
`PRESENT (landed, 48 lines)` §0 live there, §2 boot12-fd12 row live there
with "Stage 3 late flash candidate, device-gated; pit gate still required",
`67108864` absent-and-correctly-absent there — web-only, gate stays
measured pit-parse `BOOT-SIZE-NOT-FOUND`) — no gate flip; its prior stale
items (`37 lines` token, missing §2 fd12 row) quoted there are resolved
by GUIDE46 fold, not live stale here.

RELEASE48 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in
`RELEASE48-AUDIT.md`; DEVSESS7 `SPEC-CURRENT` @`4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` + OUTCOMERC2
`OUTCOME-CURRENT` folded there as evidence words only, PIT dump 389 B junk
rc2 `BOOT-SIZE-NOT-FOUND` restated there, parser sha MATCH there) — no gate flip.
STOCKSESS7 effect on this gate (D51-01): stock-session closure words only —
STOCKSESS1 §§0-5 `SPEC-CURRENT` `STALE: 0` at HEAD `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`);
`git diff a1ac6c99 HEAD` on `STOCK-READY.md` / `WEBSTOCK1-AUDIT.md` /
`WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` / `STOCKSESS1-AUDIT.md` empty there (diff empty);
stale quoted if any: none — `No STALE token found — nothing to quote verbatim as stale.` there;
`CP-PRESENT: NO` form as found / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
`DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4` retained,
`SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk),
`STOP until supplied`, `≤ BOOT` gates `:10` bisect 1517568 B + `:37` stock
boot live there. Flash STOP unchanged; rollback STOP unchanged in substance
(STOP-until-CP/CSC-supplied, 2/4).

SHAFIX56 effect on this gate (D51-02): race-closure/no-edit/harness-health words only —
`scripts/test-release49.py` untouched sha256
`7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`
pre/post there, `RESULT PASS` rc0 there; HEALTH78 FAIL token
`FAIL  token '`APPLICABLE-4096` line 528' present` quoted there was
TRANSIENT-RACE at its turn (`RELEASE49-AUDIT.md` 35223 → 35232 B expansion
seconds later, delta 9 = `len(' line 528')`, token live count 1 at `:153`,
live guide `TEST-GUIDE.md:528`),
ALREADY-RESOLVED → NO EDIT, not obsolete, not a live-guard update.
Flash STOP unchanged; rollback STOP unchanged in substance.

RELEASE49 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in
`RELEASE49-AUDIT.md`; PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`
restated there, parser sha MATCH there) — no gate flip.

HEALTH78 §0 effect on this gate: none in substance (`PASS: 7`, `FAIL-STATE: 1`,
`OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`, `TOTAL: 13` in
`HEALTH78-AUDIT.md`; RELEASE49 FAIL noted there — harness-health words only,
SHAFIX56 D51-02 classifies it TRANSIENT-RACE; `scripts/test-hangsynth50.py`
ABSENT-SKIP at its snapshot here superseded by v50 PRESENT — snapshot-or-absent
wording only, no gate flip) — no gate flip.


PITGATE6 effect on this gate (D52-01): dump/parser gate words only —
live dump restated `tmp/phase-flash-pit.txt` `size=389`,
`mtime_ns=1797012606081462440` unchanged vs PITGATE5/DEVSESS7 there, 0 `Entry #`,
Heimdall v2.2.2 `ERROR: Protocol initialisation failed!` there; parser rc2
`BOOT-SIZE-NOT-FOUND` stdout/stderr verbatim
(`stdout='BOOT-SIZE-NOT-FOUND\n'`, `stderr='BOOT-SIZE-NOT-FOUND\n'`) there,
no `parsed_int`, `BOOT_bytes` unknown → STOP all candidates there; parser sha256
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
(6666 B) MATCH vs PITPARSE5 there; `16384 × 4096 = 67108864` (`APPLICABLE-4096`)
clears all sizes arithmetically, measured-dump-governs, web PIT is not a
device dump; gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.` there.
`STATUS60-AUDIT.md` sibling there snapshot-or-absent ABSENT at first lane-start probe and ABSENT at audit-write probe there — snapshot-only, contents not folded beyond
snapshot-or-absent there, no gate flip here (`f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (`f729b9c`) PITGATE6-lane HEAD there). Flash STOP unchanged:;
rollback STOP unchanged in substance (2/4).

DEVSESS8 effect on this gate (D53-01): closure words only —
DEVSESS1 §§0-6 `SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD
`5697ab052c771dddb8291590d781476292344283` (`5697ab0`); since DEVSESS7 (`4b9aa4e`)
`git diff --name-only 4b9aa4e HEAD -- <DEVSESS1 core sources>` empty
(70 files changed overall there, audit/test records only), core diff vs `f729b9c`
likewise empty there; PITGATE6 restated there: live dump `size=389` 389B junk
`mtime_ns=1797012606081462440` unchanged vs PITGATE3/PITGATE4/PITGATE5/PITGATE6/DEVSESS7, 0 `Entry #`, parser rc2
`BOOT-SIZE-NOT-FOUND` no `parsed_int`, parser sha256 `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) MATCH vs PITPARSE5/PITGATE6; "spec-ready ≠ executed" there:
`BOOT_bytes` unknown → STOP all candidates, `67108864` arithmetic
clears all, measured-dump-governs. Closing line verbatim there
`No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` (0 stale core tokens).
Flash STOP unchanged; rollback STOP
unchanged in substance (2/4).

STOCKSESS7 effect on this gate (D54-01 restated, restates D51-01): stock-session closure words only —
STOCKSESS1 §§0-5 `SPEC-CURRENT` `STALE: 0` at HEAD `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`);
`git diff a1ac6c99 HEAD` on `STOCK-READY.md` / `WEBSTOCK1-AUDIT.md` /
`WEBSTOCK2-AUDIT.md` / `STOCKZIP1-AUDIT.md` / `STOCKSESS1-AUDIT.md` empty there (diff empty);
stale quoted if any: none — `No STALE token found — nothing to quote verbatim as stale.` there;
`CP-PRESENT: NO` form as found / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` /
`DL_CP_CSC_DXB1_COUNT=0` / `slot readiness 2/4` retained,
`SUPPLY-SOURCE-FOUND` additive only (source found ≠ files on disk),
`STOP until supplied`, `≤ BOOT` gates `:10` bisect 1517568 B + `:37` stock
boot live there. Flash STOP unchanged; rollback STOP unchanged in substance
(STOP-until-CP/CSC-supplied, 2/4).

PHONEREADY8 §0 effect on this gate: none in substance (`RUNBOOK-CURRENT`
there, STALE list empty there, PHONE-READY 52 lines sha
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
`:1-47` match DEVSESS8 `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` there, PITGATE6 STOP rc2 there) — no gate flip.

RELEASE54 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in `RELEASE54-AUDIT.md`; PHONEREADY8 `RUNBOOK-CURRENT` evidence words only there, PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there, parser sha MATCH there) — no gate flip.

OUTCOMERC3 §0 effect on this gate: none in substance (`OUTCOME-CURRENT`
there, 0 stale items live there, `DECISION-ROWS: 27` there,
`PRESENT (landed, 48 lines)` §0 live there, §2 boot12-fd12 row live there
with "Stage 3 late flash candidate, device-gated; pit gate still required",
`67108864` absent-and-correctly-absent there — web-only, gate stays
measured pit-parse `BOOT-SIZE-NOT-FOUND`) — no gate flip.

RELEASE53 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in `RELEASE53-AUDIT.md`; DEVSESS8 `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` + OUTCOMERC3 `OUTCOME-CURRENT` folded there as evidence words only, PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there, parser sha MATCH there) — no gate flip.

RELEASE52 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in `RELEASE52-AUDIT.md`; PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there, parser sha MATCH there; ABSENT at first probe this lane then PRESENT later — snapshot-or-absent) — no gate flip.

RELEASE43 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in
`RELEASE43-AUDIT.md`; PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`
restated there, parser sha MATCH there) — no gate flip. Its snapshot
PITGATE4 token (7765 B 164 lines, script ABSENT, logs count 1, tmp PRESENT
empty dir at its snapshot) is superseded by PITGATE4 PRESENT landed
cleaned here — snapshot-only, quoted §0/§1, no gate flip.

RELEASE42 §0 effect on this gate: none in substance (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in `RELEASE42-AUDIT.md`; PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there, parser sha live-MATCH there) — no gate flip. Its snapshot token `STATUS51-AUDIT.md` ABSENT at its inventory snapshot (tmp PRESENT `inventory.py` there) is superseded by STATUS51 PRESENT landed here — snapshot-only, quoted §0/§1, no gate flip.

RELEASE38 §0 effect on this gate: none in substance
(`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` in
`RELEASE38-AUDIT.md`; DEVSESS5 `SPEC-CURRENT` folded there as evidence
words only, PIT dump 389B junk rc2 restated there) — no gate flip.
OUTCOMERC1 effect on this gate (D44-01, see above): none in substance
(decision words only, `67108864` absent-and-correctly-absent in OUTCOME
there, gate stays measured pit-parse there) — no gate flip.
RELEASE41/RELEASE40 §0 effect on this gate: none in substance (`PASS: 0
BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN:
PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there; PIT dump 389B junk rc2
restated there) — no gate flip.

RELEASE36 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 0` in `RELEASE36-AUDIT.md`, successor to
`RELEASE35-AUDIT.md`; `PASS: 0 BLOCKED: 7`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, PIT dump
389 B junk rc2 restated there). RELEASE37 landed since v41 snapshot (§0-carried): `PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`,
`CHAIN-STATE-CHANGED: 0` in `RELEASE37-AUDIT.md` — no gate flip, folds
nothing new on this gate. DEVSESS5 (D43-01) folds closure words only
on this gate (PITGATE3 restatement keeps STOP, see above); RELEASE38
landed (§0-carried) folds nothing new; OUTCOMERC1 folded
(§0) folds nothing on this gate.

RELEASE35 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 1` GUIDE46 edited-doc subform counted once at its
G5 there, RELEASE34 form carried unchanged — same fold as D40-01
closure words, gates preserved there;
`PASS: 0 BLOCKED: 7`, `READINESS-CHAIN: PRESENT-L1-L5`,
`CHAIN-STATE-CHANGED: 0`, PIT dump 389 B junk rc2 restated there).

GUIDE40@HEAD effect on this gate (carried from v28 §3):
`TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864
(16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512)
noted as rejected, not applicable." / "Flash gate STOP pending
same-session device print-pit: `heimdall print-pit >
tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump." No new thresholds; gate rule unchanged. Boot-cause NONE; thresholds all size-GO. Flash
STOP pending same-session device print-pit+photo regardless — even a
sourced factor applied to a web PIT (firmware meta, no Samsung
provenance hash) is not a device dump, size-GO only, not flash-GO,
web ≠ on-device dump; GO needs fresh same-session
`heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + pit-parse rc0 +
stated `F`, and if any raw field differs from the web S1 entry the
arithmetic is void. §3 thresholds and blockers unchanged in substance
(PITGATE2 refreshes dump/parser words only, D33-02 carried;
GUIDE45 AP-present-form words only, D37-01; BISECT3 SPEC words
only, D38-01; SHAFIX52 harness words only, D38-02; SHAFIX53
no-edit words only, D38-03; OUTCOME3/GUIDE46 closure words only,
D40-01; PHOTOREC3 form words only, D40-02;
PHONEREADY4/STOCKREADY2 runbook words only, D41-01/D41-02;
SHAFIX54 no-edit words only, D41-03; PITGATE3 dump/parser gate
words only, D42-01 carried; DEVSESS5 closure words only, D43-01;
RELEASE38-landed §0-carried; OUTCOMERC1 folded §0-carried; STOCKSESS5-folded §1 D45-01 carried stock-session words only; STATUS51-folded §1 D45-02 carried status words only; RELEASE42-PRESENT-at-snapshot §0-carried; PITGATE4-folded §1 D46-01 carried dump/parser gate words only; DEVSESS6-folded §1 D47-01 closure words only; PHONEREADY6-PRESENT-cleaned §0-carried; RELEASE45-PRESENT-at-snapshot §0-carried; RELEASE43-PRESENT-cleaned §0-carried; STOCKSESS6-folded §1 D48-01 stock-session words only; PITGATE5-folded §1 D49-01 dump/parser gate words only; SHAFIX55-folded §1 D49-02 carried race-closure/no-edit words only; STATUSRC3-PRESENT-cleaned §0-carried; DEVSESS7-folded §1 D50-01 closure words only; OUTCOMERC2-PRESENT-cleaned §0-carried; RELEASE48-PRESENT-cleaned §0-carried).

DEVSESS1 specs the session that could close the gate (carried D26-02
one-line sequence: bisect first, Measured dump governs, `F = 4096`
`APPLICABLE-4096` next to `parsed_int`) but runs nothing: Measured dump
governs — spec ≠ measured dump ≠ flash GO, web `67108864` is never a
flash input. Carried gate words unchanged in substance here: GUIDE45
D37-01 — `BISECT-PROTOCOL.md:62-75` AP-present form, flash STOP
unchanged, TEST-GUIDE context carried; DEVSESS3 D36-01 — DEVSESS1
`SPEC-CURRENT` at HEAD `d588535` words only, flash STOP unchanged;
PHONEREADY3 D36-02 — PHONE `RUNBOOK-CURRENT` words only, flash STOP
unchanged (STALE list empty). BISECT3 D38-01 — BISECT `SPEC-CURRENT`
0 stale words only, flash STOP unchanged; SHAFIX52 D38-02 —
bisectproto LIVE-GUARD FIXED words only, flash STOP unchanged;
SHAFIX53 D38-03 — status41 ALREADY-RESOLVED NO EDIT words only,
flash STOP unchanged. DEVSESS4 D39-01 — DEVSESS1 `SPEC-CURRENT`
0 stale at `99f10af` words only, flash STOP unchanged. OUTCOME2
D39-02 — R01–R27 MATCH 27/27 narrow-STALE snapshot words only,
flash STOP unchanged (carried). OUTCOME3/GUIDE46 D40-01 —
`OUTCOME-CURRENT` 0 stale, both OUTCOME2 items closed, words only,
flash STOP unchanged. PHOTOREC3 D40-02 — `PHOTO-CURRENT` 0 stale,
2 MISSING context gaps, words only, flash STOP unchanged.
PHONEREADY4 D41-01 — PHONE `RUNBOOK-CURRENT` words only,
flash STOP unchanged. STOCKREADY2 D41-02 — STOCK `RUNBOOK-CURRENT`
`STALE: 0` words only, flash STOP unchanged. SHAFIX54 D41-03 —
status45 ALREADY-RESOLVED TRANSIENT-RACE NO EDIT words only,
flash STOP unchanged. PITGATE3 D42-01 carried — 389B junk rc2
`BOOT-SIZE-NOT-FOUND`, parser MATCH words only, flash STOP unchanged.
DEVSESS5 D43-01 — DEVSESS1 `SPEC-CURRENT` 0 stale at `21f52228c47fe68576884334584304d372cc4968`
closure words only, flash STOP unchanged. RELEASE38 landed
§0-carried — no gate flip. OUTCOMERC1 folded §0-carried
— `OUTCOME-CURRENT` words only, flash STOP unchanged. RELEASE37
landed §0-carried — no gate flip. STOCKSESS5 D45-01 — STOCKSESS1 `SPEC-CURRENT` 0 stale at HEAD `81c8971` stock-session words only (`STALE: 0`, CP/CSC absent 2/4, rollback STOP), flash STOP unchanged. STATUS51 D45-02 — status words only (C8 flash GATED/STOP unchanged, C4 photo outstanding, C13 `PASS-L5` unchanged there), flash STOP unchanged. RELEASE42 §0-carried — `PASS: 0 BLOCKED: 7` release form, no gate flip. PITGATE4 D46-01 — 389B junk rc2 `BOOT-SIZE-NOT-FOUND`, parser MATCH gate words only, flash STOP unchanged. DEVSESS6 D47-01 — `SPEC-CURRENT` 0 stale at `e3180cbcbdeb660c7423fb1886c77937876f5751` closure words only, flash STOP unchanged. PHONEREADY6 §0-carried — `RUNBOOK-CURRENT` there, no gate flip. RELEASE45 §0-carried — `PASS: 0 BLOCKED: 7` release form there, no gate flip. RELEASE43 §0-carried — `PASS: 0 BLOCKED: 7` release form (`CHANGED: 0`, `BLOCKER-REFINED: 0` there), no gate flip. STOCKSESS6 D48-01 — `SPEC-CURRENT` `STALE: 0` at `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` stock-session words only, flash STOP unchanged, rollback STOP unchanged (`STOP until supplied`, 2/4). PITGATE5 D49-01 — 389B junk rc2 there, flash STOP unchanged. SHAFIX55 D49-02 carried — ALREADY-RESOLVED TRANSIENT-RACE NO EDIT, flash STOP unchanged. STATUSRC3 §0-carried — `STATUS54-CURRENT` there, no gate flip. DEVSESS7 D50-01 — DEVSESS1 `SPEC-CURRENT` 0 stale at HEAD `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` closure words only, flash STOP unchanged. OUTCOMERC2 §0-carried — `OUTCOME-CURRENT` there, no gate flip. RELEASE48 §0-carried — `PASS: 0 BLOCKED: 7` release form there, no gate flip. STOCKSESS7 D51-01 — `SPEC-CURRENT` `STALE: 0` at HEAD `81c31db69e1547977e41dd4fb9ef935fbd3b32f3` stock-session closure words only, flash STOP unchanged, rollback STOP unchanged (`STOP until supplied`, 2/4). SHAFIX56 D51-02 — ALREADY-RESOLVED TRANSIENT-RACE NO EDIT harness-health words only (`test-release49.py` untouched sha `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`), flash STOP unchanged. RELEASE49 §0-carried — `PASS: 0 BLOCKED: 7` release form there, no gate flip. HEALTH78 §0-carried — `PASS: 7` `FAIL-STATE: 1` harness-health form there (RELEASE49 FAIL noted), no gate flip.
Carried rollback gate words unchanged in substance:
`STOP-until-CP/CSC-supplied`, `Odin on Windows only`, heimdall `.lz4`
issue `#502` `NO-EVIDENCE`, `CP-PRESENT: NO`, `slot readiness 2/4`.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D37-01 (GUIDE45 photo fields untouched is spec wording only).

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8990781440 margin +1548861440 vs gate 7441920000

## 4. Live residuals v54 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V54: 4 — order CONFIRMED same as v53 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v54
delta row is a restated closure-words fact (D54-01 restates D51-01), with boot-cause NONE and
device effect none; PHONEREADY8 / RELEASE54 §0-carried rows are runbook / release words only, boot-cause NONE (D53-01/D52-01/D51-02 carried rows likewise); none supplies device/photo evidence,
so no residual promotes or demotes. STOCKSESS7 restates CP/CSC absent 2/4 (no usable dump, no photo) — so residual rank 1 is unchanged.
1. **Unmodelled photo text — RANK 1.** Unchanged: no v54 row supplies photo text; STOCKSESS7 restated closure words (D54-01) and DEVSESS8 carried closure words (PITGATE6 389B junk rc2 restated there) and PHONEREADY8/RELEASE54 §0 words are wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v54 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE3/PITGATE4 junk-dump restatement (D42-01 carried / D46-01) and PITGATE5 folded restatement (D49-01 carried) plus PITGATE6 folded restatement (D52-01 carried) plus DEVSESS8 folded restatement (D53-01 carried) plus STOCKSESS7 restated (D54-01) plus DEVSESS7/SHAFIX56 carried rows prove words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v54 row adds margin evidence, no rank change without photo.

## 5. Decision tree v54 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v53 §5 / v52 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH53-AUDIT.md` §5 (= `acpi/HANGSYNTH52-AUDIT.md` §5, identical there verified this lane; STOCKSESS7 D54-01 restated closure words intact in §§1/3/6, PHONEREADY8/RELEASE54 §0-carried words intact in §§0/3/6, DEVSESS8 D53-01 carried closure words intact in §§1/3/6, OUTCOMERC3/RELEASE53 §0-carried words intact in §§0/3/6, PITGATE6 D52-01 carried dump/parser gate words intact in §§1/3/6, RELEASE52 §0-carried words intact in §§0/3/6, STOCKSESS7 D51-01 closure words intact in §§1/3/6, SHAFIX56 D51-02 race/harness-health words intact in §§1/3/6, RELEASE49/HEALTH78 §0-carried release/harness-health words intact in §§0/3/6, DEVSESS7 D50-01 carried closure words intact in §§1/3/6, PITGATE5 D49-01 carried dump/parser gate words intact, SHAFIX55 D49-02 carried race words intact, STOCKSESS6 D48-01 carried stock-session words intact,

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
14 leaves unchanged). D54-01 restated words add no new asset and reword no leaf; PHONEREADY8/RELEASE54 §0-carried words likewise; D53-01 carried words likewise; OUTCOMERC3/RELEASE53 §0-carried words likewise; D52-01 carried words likewise; D51-01/D51-02 carried words likewise; RELEASE49/HEALTH78 §0-carried words likewise; D50-01 carried closure words add no new asset and reword no leaf; OUTCOMERC2/RELEASE48 §0-carried words likewise; D49-01/D49-02 carried words likewise; D48-01 carried stock-session words likewise; D47-01 carried closure words likewise; D46-01 carried gate words likewise; D45-01/D45-02 carried stock/status likewise; D44-01/D44-02 carried likewise; D43-01 carried likewise;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2+DEVSESS3+DEVSESS4-revalidated + STOCKSESS1/STOCKSESS2-revalidated + WEBSTOCK2/GUIDE43-supply-words + SHAFIX50/PITGATE2-words + PHONEREADY2/GUIDE44/PHONEREADY3-runbook-words + SHAFIX51-harness-words + GUIDE45-BISECT-AP-words + BISECT3-SPEC-words + SHAFIX52-harness-words + SHAFIX53-noedit-words + OUTCOME2-decisionwords + OUTCOME3/GUIDE46-closurewords + PHOTOREC3-formwords + PITGATE3-dump/parser-words + DEVSESS5-closurewords + OUTCOMERC1-decisionwords + PHOTOREC4-formwords + STOCKSESS5-stockwords + STATUS51-statuswords + PITGATE4-dump/parser-words + DEVSESS6-closurewords + PHONEREADY6-runbookwords + RELEASE45-releasewords + STOCKSESS6-stockwords + PITGATE5-dump/parserwords (folded) + SHAFIX55-racewords (folded) + STATUSRC3-statuswords (§0-carried) + DEVSESS7-closurewords (folded) + OUTCOMERC2-decisionwords (§0-carried) + RELEASE48-releasewords (§0-carried) + STOCKSESS7-stockwords (folded) + SHAFIX56-racewords (folded) + RELEASE49-releasewords (§0-carried) + HEALTH78-healthwords (§0-carried, RELEASE49 FAIL noted) + PITGATE6-dump/parserwords (folded) + DEVSESS8-closurewords (§0-carried at v52) + RELEASE52-releasewords (§0-carried) + DEVSESS8-closurewords (folded) + OUTCOMERC3-decisionwords (§0-carried) + RELEASE53-releasewords (§0-carried) + STOCKSESS7-closurewords (restated D54-01) + PHONEREADY8-runbookwords (§0-carried) + RELEASE54-releasewords (§0-carried), words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing Windows-boot spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02, carried), re-validated `SPEC-CURRENT` by DEVSESS2 and
re-validated `SPEC-CURRENT` (0 stale core tokens) by `DEVSESS3-AUDIT.md`
at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44` (D36-01, carried);
rollback spec is `STOCKSESS1-AUDIT.md` §§0-5 (D30-01, carried),
re-validated `SPEC-CURRENT` `STALE: 0` by `STOCKSESS2-AUDIT.md` (D31-01,
carried), with supply-source words from `WEBSTOCK2-AUDIT.md` /
`GUIDE43-AUDIT.md` (D32-01, words only, rollback STOP unchanged in
substance), `SHAFIX50-AUDIT.md` harness-fix words (D33-01, carried),
PITGATE2 dump/parser/gate words (D33-02, carried, live dump 389 B junk,
parser rc2, flash STOP unchanged), `PHONEREADY2-AUDIT.md`
runbook-currency words (D34-01, carried), `GUIDE44-AUDIT.md` in-place
fold words (D35-01, carried), `SHAFIX51-AUDIT.md` harness-fix words
(D35-02, carried), `DEVSESS3-AUDIT.md` spec revalidation words (D36-01,
carried), `PHONEREADY3-AUDIT.md` runbook revalidation words (D36-02,
carried), and `GUIDE45-AUDIT.md` BISECT AP-present fold words (D37-01,
`BISECT-PROTOCOL.md:62-75` AP-present form, 543 lines kept, flash STOP
unchanged, TEST-GUIDE context carried), `BISECT3-AUDIT.md` SPEC
revalidation words (D38-01, `SPEC-CURRENT` 0 stale, flash STOP
unchanged, TEST-GUIDE context carried), `SHAFIX52-AUDIT.md` harness-fix
words (D38-02, bisectproto FIXED passes=53, flash STOP unchanged),
and `SHAFIX53-AUDIT.md` no-edit disposition words (D38-03, status41
ALREADY-RESOLVED rc0 untouched, flash STOP unchanged),
`DEVSESS4-AUDIT.md` spec revalidation words (D39-01, `SPEC-CURRENT`
0 stale at HEAD `99f10af58291a209d548079b0be723a8c8e86e9a`, flash STOP
unchanged), and `OUTCOME2-AUDIT.md` decision-row words (D39-02,
R01–R27 MATCH 27/27, narrow `OUTCOME-STALE` snapshot items, flash
`OUTCOME3-AUDIT.md` closure words (D40-01, `OUTCOME-CURRENT` 0 stale,
`GUIDE46-AUDIT.md` §0 37→48 + §2 fd12 row live, flash STOP unchanged), and
`PHOTOREC3-AUDIT.md` form words (D40-02, `PHOTO-CURRENT` 0 stale,
MISSING fd12 §5/(A1) context gaps, flash STOP unchanged),
per `BISECT-PROTOCOL.md` +
`PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md` / `PITGATE2-AUDIT.md` /
`PHONE-READY.md` (GUIDE44 post-fold form):
DEVSESS5 revalidation words (D43-01, `SPEC-CURRENT` 0 stale DEVSESS1
core tokens at HEAD `21f52228c47fe68576884334584304d372cc4968`, parent `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`, DEVSESS1-source
diff since DEVSESS4 empty): §§0-6 currency words only, flash STOP
unchanged.

1. **Preconditions + Download mode (§0).** SM-A715F only, battery ≥50%,
   USB data cable (not charge-only), bootloader already unlocked; if old
   FD10 assert screen still shows, Stage 0 photo first, no power-cycle.
   Phone off → hold Volume Down + Power → blue SM-A715F Download Mode
   screen (alt from recovery only: `adb reboot download`); any other
   screen → STOP. User plugs USB, tells agent "ready". Tool sanity:
   `adb --version` + `heimdall version` must answer (`adb absent expected` gloss, DEVSESS2 row 6 MATCH gloss: absent adb listing in Download Mode is neither GO nor STOP).
   Sha verify: `sha256sum out/Mu-a71-boot-bisect.img` =
   `c4ff708b7f6a5de6fd764cf42b9462c72225ae7c489f314770ea9dc5fbcd5c82`
   (1517568 B) else STOP.
2. **detect + print-pit (same session, before any flash).**
   `heimdall detect` positive only, else STOP; then fresh
   `heimdall print-pit > tmp/phase-flash-pit.txt` (§1, `TEST-GUIDE.md:530`);
   require rc 0, non-empty file with `--- Entry #` lines — else stop,
   report exact output, do not flash, never reuse an old pit file.
   (Live file now is PITGATE2 `size=389` 389 B junk dump, 0 `Entry #` — never reuse.)
3. **pit-parse gate (§2).** `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`; parser rc0 prints `parsed_int` (rc2 =
   `BOOT-SIZE-NOT-FOUND` exit 2 → STOP, §6). State `F = 4096`
   (`APPLICABLE-4096`, Device Type 8 UFS) + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, compare per §3 threshold
   (`≥ 1488896` pristine / `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` 1564672-group) else STOP.
   Measured dump governs: web BOOT `67108864` B (`16384×4096`) is
   expected arithmetic only, never a flash input; rejected 512 B
   candidate 8388608 B also size-GO, noted rejected. Gate still STOP
   pending same-session device print-pit+photo, web ≠ on-device dump
   (PITGATE2 live parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`).
4. **Flash candidate order (§4, one flash at a time, stop + report
   between stages; protocol order, not pure size — §3).** Stage 1
   bisect first: `heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
   require rc 0 / `BOOT upload successful`, no blind retry, no reboot command
   (phone reboots itself). Outcome A → pristine, then seclog
   (A1 only); outcome B → boot11 → memmaprev → B1 sequence
   `R08→R11→R09`; FD12 canonical is a separate Stage-3 late candidate,
   not immediate next flash. Each downstream step = fresh session
   §§0-3. Disk reclaim (§3 token) is coordinator-approved words only.
   Stock-restore/rollback words only (D30-01, STOCKSESS1 §§0-5 spec,
   carried GUIDE42 census + D32-01 WEBSTOCK2/GUIDE43 supply words):
   `slot readiness 2/4` — BL/AP file-present
   (`BL-PRESENT: YES` 50958440 B, `AP-PRESENT: YES` 5853721210 B under the
   on-disk `_meta_OS13` name, exact
   `A715FXXSBDXB1 / A715FXXSBDXB1`), CP/CSC exact-package files verified
   ABSENT on disk (`CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0`, live Downloads CP/CSC DXB1 count 0) —
   `CP/CSC user-supply-needed` in substance, now source-named in
   PHONE too (GUIDE44):
   `SUPPLY-SOURCE-FOUND` (`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, Samfrew fetched + Samfw corroborates),
   exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `user download same-package needed`, STOP-until-CP/CSC-supplied
   (`STOP until supplied`): 4-slot load still needs those files on
   disk, no partial flash, then STOP until a re-census confirms
   `CP-PRESENT: YES` / `CSC-PRESENT: YES`, and the CSC-vs-HOME_CSC
   choice remains the user's. Odin slot assignment BL→BL, AP→AP,
   CP→CP, CSC-or-HOME_CSC→CSC is the `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`
   map (`No temporal slot order asserted.`, `CSC erases the phone, HOME_CSC keeps your data`), not a flash instruction in this sequence. Route: Odin on Windows only;
   heimdall `.lz4` unsupported (issue #502, `NO-EVIDENCE` heimdall AP
   route, no heimdall AP step). Stock session boots no Windows image
   (`no Windows boot attempt in this stock session`) — Windows-boot DEVICE-GATE unchanged flash STOP. STOCKSESS2 re-validation (D31-01),
   WEBSTOCK2+GUIDE43 supply words (D32-01), SHAFIX50 harness fix
   (D33-01, carried), PITGATE2 gate words (D33-02, carried),
   PHONEREADY2 runbook words (D34-01), GUIDE44 in-place fold (D35-01)
   SHAFIX51 harness fix (D35-02, carried), DEVSESS3 spec revalidation
   (D36-01) and PHONEREADY3 runbook revalidation (D36-02) and GUIDE45
   BISECT fold (D37-01) leave this unchanged:
   `SPEC-CURRENT`, `STALE: 0`, `SUPPLY-SOURCE-FOUND` words only,
   rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied
   still holds until the files are on disk; GUIDE44 S2 naming now
   matches the on-disk `_meta_OS13` AP, CP/CSC absence governs),
   flash STOP unchanged (live dump junk 389 B, parser rc2).
BISECT3 effect on this sequence: SPEC-verdict words only (`SPEC-CURRENT` 0 stale tokens in BISECT at HEAD `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, 543 lines, gate `:63` byte-identical, DEVSESS3 STALE flag RESOLVED in BISECT live, TEST-GUIDE context carried, spec-current ≠ flash GO); flash STOP unchanged. SHAFIX52 effect on this sequence: harness-words only (`test-bisectproto.py` LIVE-GUARD FIXED, passes=53 fails=0 rc0); flash STOP unchanged. SHAFIX53 effect on this sequence: no-edit words only (`test-status41.py` ALREADY-RESOLVED TRANSIENT-RACE NO EDIT, RESULT PASS rc0 untouched); flash STOP unchanged. DEVSESS4 effect on this sequence: spec-currency words only (`SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD `99f10af58291a209d548079b0be723a8c8e86e9a`, parent `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, spec-ready ≠ executed, PITGATE2 389B junk rc2 governs); flash STOP unchanged. OUTCOME2 effect on this sequence: decision-rows words only (R01–R27 MATCH 27/27 live BISECT/PHOTO, `DECISION-ROWS: 27`, narrow `OUTCOME-STALE` §0/§2 snapshot items quoted §1, `67108864` token absence context note not a row defect); flash STOP unchanged (carried, now closed by D40-01). OUTCOME3/GUIDE46 effect on this sequence: closure words only (`OUTCOME-CURRENT` 0 stale live, §0 `PRESENT (landed, 48 lines)` token + §2 fd12 row with pit gate still required, gates preserved, `67108864` correctly absent); flash STOP unchanged. PHOTOREC3 effect on this sequence: photo-form words only (`PHOTO-CURRENT` 0 stale, §1–§5 fields MATCH live BISECT/OUTCOME/DEVSESS4/PITGATE2, MISSING fd12 §5 field + standalone `(A1)` label context gaps quoted §1); flash STOP unchanged.
DEVSESS5 effect on this sequence: closure words only (`SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD `21f52228c47fe68576884334584304d372cc4968`, parent `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`); flash STOP unchanged. OUTCOMERC1 effect on this sequence: decision-row currency words only (`OUTCOME-CURRENT` 0 stale, R01–R27 MATCH, §2 fd12 row pit-gated, `67108864` correctly absent); flash STOP unchanged. PHOTOREC4 effect on this sequence: photo-form currency words only (`PHOTO-CURRENT` 0 stale, §1 PIT gate + §2 discriminators MATCH, 2 MISSING gaps-not-stale quoted §1 D44-02); flash STOP unchanged.
5. **Photo intake (§5).** Whole screen top-to-bottom as soon as it
   freezes, transcribe hex-verbatim last-first, one `PHOTO-INTAKE.md`
   form per flash+boot: §1 record (img+sha-prefix, BOOT size or
   `BOOT-SIZE-NOT-FOUND`, heimdall rc/`BOOT upload successful`), §2
   transcription (`MemoryBaseAddress=` yes/no, `Exception at` 1-line
   SEC era vs ~47-line DXE era), §3 exactly one outcome class (A)/(B)/
   (C)/(D), §5 Stage-3 sub-branch verbatim; hang recovery only after
   photo: VolDn+Power ~10 s power-off, stop and report before any
   next stage. Abort branches §6 (parser rc2, heimdall rc≠0, oversize
   `PIT-BOOT-OVERSIZE`, `F` unknown, sha mismatch, no Download screen)
   are all STOP — do not flash. DEVSESS2 effect on this whole sequence:
   spec-currency words only (`SPEC-CURRENT`, 0 stale);
   flash STOP unchanged. STOCKSESS2 effect on the rollback words in this
   sequence: spec-currency words only (`SPEC-CURRENT`, `STALE: 0`);
   rollback STOP unchanged. WEBSTOCK2+GUIDE43 effect: supply-source
   words only (`SUPPLY-SOURCE-FOUND`); rollback STOP unchanged in
   substance (files still absent 2/4); Windows-boot flash STOP
   unchanged. SHAFIX50 effect on this sequence: harness-words only
   (`GUIDE43 L40 verbatim live`); flash STOP unchanged. PITGATE2
   effect on this sequence: dump/parser/gate words only (389 B junk,
   parser rc2 `BOOT-SIZE-NOT-FOUND`); flash STOP unchanged if junk dump
   (dump is junk). PHONEREADY2 effect on this sequence: runbook-currency words only (phone steps rows 1-8, 11 CURRENT; stock step 7
   `RUNBOOK-STALE` S1/S2 quoted §1 at its freeze); flash STOP unchanged; rollback
   STOP unchanged in substance. GUIDE44 effect on this sequence: runbook-currency words only (`PHONE-READY.md:48-52` S1/S2 fixed in place, 52 lines kept, `AP-PRESENT: YES` meta form, `SUPPLY-SOURCE-FOUND` present with CP/CSC still absent 2/4); flash STOP unchanged; rollback STOP unchanged in substance. SHAFIX51 effect on this sequence: harness-words only (`test-phoneready2.py` LIVE-GUARD FIXED, `passes=100` rc0); flash STOP unchanged. DEVSESS3 effect on this sequence: spec-currency words only (`SPEC-CURRENT` at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44`, 0 stale DEVSESS1 core tokens; BISECT Safety `present locally yet` context stale now closed by GUIDE45 D37-01, TEST-GUIDE context carried (successor doc lane owns the carried context), does not flip verdict); flash STOP unchanged. PHONEREADY3 effect on this sequence: runbook-currency words only (`RUNBOOK-CURRENT`, STALE list empty, `:1-47` CURRENT, `:48-52` S1/S2 CURRENT, `lines <=52 (got 52)`); flash STOP unchanged. GUIDE45 effect on this sequence: AP-present-form words only (`BISECT-PROTOCOL.md:62-75`, `stock AP present (`AP-PRESENT: YES`)` meta form `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, `5853721210` on disk, stale absent-wording removed, gate `:63` byte-identical, TEST-GUIDE context carried); flash STOP unchanged.

D41 effects on this whole sequence: PHONEREADY4 runbook-currency words only (`RUNBOOK-CURRENT`, STALE list empty, PHONE-READY 52 lines sha `651c755c…fa90ebe`, `:48-52` S1/S2 CURRENT); flash STOP unchanged. STOCKREADY2 runbook-currency words only (`RUNBOOK-CURRENT`, `STALE: 0`, STOCK-READY 42 lines L40 supply/slot tokens + both `≤ BOOT` gates live, `slot readiness 2/4`); flash STOP unchanged, rollback STOP unchanged in substance. SHAFIX54 no-edit words only (`test-status45.py` ALREADY-RESOLVED TRANSIENT-RACE NO EDIT, `RESULT PASS` rc0 untouched sha `08ca9109…c87`); flash STOP unchanged. PITGATE3 effect (D42-01): dump/parser gate words only (`size=389` junk rc2 `BOOT-SIZE-NOT-FOUND`, parser sha MATCH vs PITPARSE5, `mtime_ns=1797012606081462440` unchanged); flash STOP unchanged all candidates. RELEASE37 landed (§0-carried): no gate flip. DEVSESS5 effect (D43-01): closure words only (`SPEC-CURRENT` 0 stale at `21f52228c47fe68576884334584304d372cc4968`, parent `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`, spec-ready ≠ executed, PITGATE3 389B junk rc2 restated there); flash STOP unchanged. RELEASE38 landed (§0-carried): no gate flip. OUTCOMERC1 effect (D44-01): `OUTCOME-CURRENT` words only; flash STOP unchanged. PHOTOREC4 effect (D44-02): `PHOTO-CURRENT` words only, gaps-not-stale quoted; flash STOP unchanged. RELEASE41/RELEASE40 §0-carried: no gate flip.

D45 effects on this whole sequence: STOCKSESS5 (D45-01) stock-session re-validation words only (`SPEC-CURRENT` at HEAD `81c8971`, `STALE: 0`, STOCK-READY 42 lines L40 `SUPPLY-SOURCE-FOUND` + exact CP token retained, `CP-PRESENT: NO` / `slot readiness 2/4`, `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, Odin on Windows only, #502 `NO-EVIDENCE`, `:10`/`:37` `≤ BOOT` gates live; no stale token to quote there); flash STOP unchanged, rollback STOP unchanged in substance (`STOP until supplied` until CP/CSC files on disk). STATUS51 (D45-02) status-report words only (`CLAIMS: 13`, `CHANGED: 3`, `UNCHANGED: 10` at HEAD `81c8971c` full `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`; C1 HEAD moved `64d04a4d`→`81c8971c`, C3 remote equality broken `1 0`, C7 disk `8959873024` volatile snapshot only; C4 photo outstanding UNCHANGED, C8 flash GATED/STOP UNCHANGED with PIT `size=389` rc2 `BOOT-SIZE-NOT-FOUND`, C13 chain `PASS-L5` UNCHANGED there); flash STOP unchanged. RELEASE42 PRESENT-at-snapshot (§0-carried, tmp PRESENT at snapshot) folds no sequence step and no gate flip.

D46 effects on this whole sequence: PITGATE4 (D46-01) dump/parser gate words only (`size=389` junk rc2 `BOOT-SIZE-NOT-FOUND`, `stdout='BOOT-SIZE-NOT-FOUND\n'` verbatim, no `parsed_int`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` MATCH vs PITPARSE5, `mtime_ns=1797012606081462440` unchanged vs PITGATE3/DEVSESS5, web `16384 × 4096 = 67108864` size-GO only, measured-dump-governs, gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.`); flash STOP unchanged all candidates. DEVSESS6 pending-at-first-check (§0-carried, ABSENT first then PRESENT later at probe, contents not folded) folds no sequence step and no gate flip. RELEASE43 PRESENT-cleaned (§0-carried) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there).

D47 effects on this whole sequence: DEVSESS6 (D47-01) closure words only (`SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD `e3180cbcbdeb660c7423fb1886c77937876f5751`, parent `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1`, `e3180cb` short token, since DEVSESS5 `21f52228c47fe68576884334584304d372cc4968` DEVSESS1-source diff empty, spec-ready \u2260 executed, PITGATE4 389B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there `size=389` `mtime_ns=1797012606081462440`); flash STOP unchanged. PHONEREADY6 PRESENT-at-snapshot (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`RUNBOOK-CURRENT` there, STALE list empty, PHONE-READY 52 lines sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there). RELEASE45 PRESENT-at-snapshot (§0-carried, tmp PRESENT empty dir at snapshot) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there).

D48 effects on this whole sequence: STOCKSESS6 (D48-01) stock-session closure words only (`SPEC-CURRENT` `STALE: 0` at HEAD `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c9`), diff empty `git diff 81c8971 HEAD` + `git diff 8544b4b HEAD` over `STOCK-READY.md`/`WEBSTOCK1-AUDIT.md`/`WEBSTOCK2-AUDIT.md`/`STOCKZIP1-AUDIT.md`/`STOCKSESS1-AUDIT.md`, no stale token quoted there, `CP-PRESENT: NO` / `slot readiness 2/4`, `SUPPLY-SOURCE-FOUND` additive only ≠ on disk, `STOP until supplied`, `:10` + `:37` `≤ BOOT` gates live there); flash STOP unchanged, rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied until files on disk). PITGATE5 PRESENT-at-snapshot (§0-carried, tmp PRESENT at snapshot) folds no sequence step and no gate flip (Flash STOP unchanged there, 389B junk rc2). SHAFIX55 ABSENT-pending-at-snapshot (§0-carried, tmp PRESENT empty dir at snapshot) folds no sequence step and no gate flip. D49 effects on this whole sequence: PITGATE5 (D49-01) dump/parser gate words only (`size=389` junk rc2 `BOOT-SIZE-NOT-FOUND`, `stdout='BOOT-SIZE-NOT-FOUND\n'` verbatim, no `parsed_int`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` MATCH vs PITPARSE5, `mtime_ns=1797012606081462440` unchanged vs PITGATE4/DEVSESS6, web `16384 × 4096 = 67108864` size-GO only, measured-dump-governs, gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.`); flash STOP unchanged all candidates. SHAFIX55 (D49-02) race-closure/no-edit words only (`scripts/test-status54.py` untouched sha `e10dde4b7c862524fcee0b91cde64d07b95a18c0d48055400bfdada9460271ca`, HEALTH75 FAIL token `'RELEASE40-AUDIT.md` PRESENT'` TRANSIENT-RACE, token live count 1 at `STATUS54-AUDIT.md:251`, `RESULT PASS` rc0, ALREADY-RESOLVED → NO EDIT); flash STOP unchanged. STATUSRC3 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`STATUS54-CURRENT` there, STALE none there).

D50 effects on this whole sequence: DEVSESS7 (D50-01) closure words only (`SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26`, `4b9aa4e` short token, parent `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`, since DEVSESS6 `e3180cb` DEVSESS1-source diff empty, spec-ready ≠ executed, PITGATE5 389B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there `size=389` `mtime_ns=1797012606081462440`); flash STOP unchanged. OUTCOMERC2 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, §2 boot12-fd12 row pit-gated there, `67108864` correctly absent there). RELEASE48 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there).

D51 effects on this whole sequence: STOCKSESS7 (D51-01) stock-session closure words only (`SPEC-CURRENT` `STALE: 0` at HEAD `81c31db69e1547977e41dd4fb9ef935fbd3b32f3`, `81c31db` short token, diff vs `a1ac6c99` empty, `CP-PRESENT: NO` form as found, `slot readiness 2/4`, `SUPPLY-SOURCE-FOUND` additive only ≠ on disk, `STOP until supplied`, `:10` + `:37` `≤ BOOT` gates live there, no stale token quoted there); flash STOP unchanged, rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied until files on disk). SHAFIX56 (D51-02) race-closure/harness-health words only (`scripts/test-release49.py` untouched sha `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10`, HEALTH78 FAIL token `'APPLICABLE-4096` line 528'` TRANSIENT-RACE, token live count 1 at `RELEASE49-AUDIT.md:153`, `RESULT PASS` rc0, ALREADY-RESOLVED → NO EDIT); flash STOP unchanged. RELEASE49 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there). HEALTH78 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`PASS: 7`, `FAIL-STATE: 1`, `TOTAL: 13` there, RELEASE49 FAIL noted there).

D54 effects on this whole sequence: STOCKSESS7 (D54-01 restated D51-01 carried) stock-session closure words only (`SPEC-CURRENT` `STALE: 0` at HEAD `81c31db69e1547977e41dd4fb9ef935fbd3b32f3`, `81c31db` short token, diff vs `a1ac6c99` empty, `CP-PRESENT: NO` form as found, `slot readiness 2/4`, `SUPPLY-SOURCE-FOUND` additive only ≠ on disk, `STOP until supplied`, `:10` + `:37` `≤ BOOT` gates live there, no stale token quoted there); flash STOP unchanged, rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied until files on disk). PHONEREADY8 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`RUNBOOK-CURRENT` there, STALE list empty there, PHONE-READY 52 lines sha `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there). RELEASE54 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there).

D53 effects on this whole sequence: DEVSESS8 (D53-01) closure words only (`SPEC-CURRENT` 0 stale DEVSESS1 core tokens at HEAD `5697ab052c771dddb8291590d781476292344283`, `5697ab0` short token, since DEVSESS7 `4b9aa4e` DEVSESS1-source diff empty (70 files changed overall there, audit/test records only), spec-ready ≠ executed, PITGATE6 389B junk rc2 `BOOT-SIZE-NOT-FOUND` restated there `size=389` `mtime_ns=1797012606081462440`); flash STOP unchanged. OUTCOMERC3 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`OUTCOME-CURRENT` there, `DECISION-ROWS: 27` there, §2 boot12-fd12 row pit-gated there, `67108864` correctly absent there). RELEASE53 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there).

D52 effects on this whole sequence: PITGATE6 (D52-01) dump/parser gate words only (`size=389` junk rc2 `BOOT-SIZE-NOT-FOUND`, `stdout='BOOT-SIZE-NOT-FOUND\n'` verbatim, no `parsed_int`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` MATCH vs PITPARSE5, `mtime_ns=1797012606081462440` unchanged vs PITGATE5/DEVSESS7, web `16384 × 4096 = 67108864` size-GO only, measured-dump-governs, gate line verbatim `Gate: image size must be ≤ BOOT size else STOP — do not flash.`, PITGATE6-lane HEAD `f729b9ca40d202533dd0dbd9f7f6de445833b8fd` (`f729b9c`)); flash STOP unchanged all candidates. DEVSESS8 PRESENT-cleaned (§0-carried, tmp ABSENT at snapshot) folds no sequence step and no gate flip (`SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` there, PITGATE6 junk restated there). RELEASE52 PRESENT-cleaned (§0-carried, tmp ABSENT at final snapshot; ABSENT at first probe this lane then PRESENT later) folds no sequence step and no gate flip (`PASS: 0 BLOCKED: 7` there, chain `READINESS-CHAIN: PRESENT-L1-L5` there).

## 7. Harness / seed / logs

- `scripts/test-hangsynth54.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (1) + sequential D54 numbering, old/new
  verdict pair, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (D54-01 STOCKSESS7 restated `SPEC-CURRENT` @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) + `STALE: 0` + `No STALE token found — nothing to quote verbatim as stale.` + `CP-PRESENT: NO` form as found + `slot readiness 2/4` + `SUPPLY-SOURCE-FOUND` additive only + `STOP until supplied` + restates D51-01 carried not a re-fold + `test-stocksess7.py` present; D53-01 carried DEVSESS8 `SPEC-CURRENT` @`5697ab052c771dddb8291590d781476292344283` (`5697ab0`) + 0 stale DEVSESS1 core tokens + `No `STALE` DEVSESS1 token to list; verdict is `SPEC-CURRENT`, not `SPEC-STALE`.` + `adb absent expected` + `F = 4096` gloss + presence `present locally yet` RESOLVED + PITGATE6 389B junk rc2 restated + `test-devsess8.py` present; PHONEREADY8 §0-carried tokens (`RUNBOOK-CURRENT`, STALE list empty, PHONE-READY 52 lines sha) + RELEASE54 §0-carried tokens (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`); D52-01 carried PITGATE6 `Flash STOP unchanged:` + dump 389B junk rc2 `BOOT-SIZE-NOT-FOUND` + no `parsed_int` + parser MATCH `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` + `measured-dump-governs` + gate line verbatim + `test-pitgate6.py` present + DEVSESS8 §0-carried `SPEC-CURRENT` @`5697ab0` + RELEASE52 §0-carried ABSENT snapshot-or-absent; D51-01 carried STOCKSESS7 `SPEC-CURRENT`
  @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3` (`81c31db`) + `STALE: 0` +
  `No STALE token found — nothing to quote verbatim as stale.` +
  `CP-PRESENT: NO` form as found + `slot readiness 2/4` +
  `SUPPLY-SOURCE-FOUND` additive only + `STOP until supplied` +
  `test-stocksess7.py` present; D51-02 SHAFIX56 `ALREADY-RESOLVED` +
  `TRANSIENT-RACE` + `NO EDIT` + HEALTH78 FAIL token
  `FAIL  token '`APPLICABLE-4096` line 528' present` +
  `RESULT FAIL: 1 checks failed` + `FAIL-STATE: 1` + token live count 1
  at `RELEASE49-AUDIT.md:153` + `test-release49.py` untouched sha
  `7c55b313b355760919c945057f8f50c83c08b01acb5f97fd4fb1ba6b3995bc10` +
  `scripts/test-shafix56.py` ABSENT),
  RELEASE49 §0-carried tokens carried (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`,
  `CHAIN-STATE-CHANGED: 0`, tmp ABSENT at snapshot noted),
  HEALTH78 §0-carried tokens (`PASS: 7`, `FAIL-STATE: 1`,
  `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 5`,
  `TOTAL: 13`, RELEASE49 FAIL noted, `test-hangsynth50.py` ABSENT-SKIP
  superseded),
  DEVSESS7-folded D50-01 carried tokens (`SPEC-CURRENT` @`4b9aa4e6`, 0 stale there),
  PITGATE5-folded D49-01 carried tokens (`size=389`, rc2
  `BOOT-SIZE-NOT-FOUND`, parser MATCH, `test-pitgate5.py`),
  SHAFIX55-folded D49-02 carried tokens (TRANSIENT-RACE, `test-status54.py`
  untouched sha, NO EDIT),
  STATUSRC3 §0-carried tokens (`STATUS54-CURRENT`, STALE none,
  `CLAIMS: 13` `CHANGED: 2` `UNCHANGED: 11`),
  STOCKSESS6-folded D48-01 carried tokens (`SPEC-CURRENT`
  @`a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (`a1ac6c9`), `STALE: 0`),
  DEVSESS6-folded D47-01 carried tokens (`SPEC-CURRENT` @`e3180cb`,
  0 stale there),
  PHONEREADY6-PRESENT-cleaned §0-carried tokens
  (`RUNBOOK-CURRENT`, STALE list empty, `651c755c…fa90ebe`, 52 lines 4724 B),
  RELEASE45-PRESENT-cleaned §0-carried tokens
  (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`,
  `CHAIN-STATE-CHANGED: 0`, tmp ABSENT at snapshot noted — was in-flight
  at v49 freeze, successor recheck),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token + `SPEC-CURRENT`
  @`81c31db` token
  with L1..L5 links and the rule PASS-only-with-FD12BUILD-sha+desc
  enforced in code (img-alone ≠ PASS, RELEASE11 PRESENT-UNVERIFIED
  token), FD12 FD sha `853c87ce…` full + desc 89, DEVICE-GATE quotes
  (pit-parse `BOOT-SIZE-NOT-FOUND`, exit 2, `BOOT_bytes = parsed_int × F`,
  oversize 1564672 / +30720 / fit UNKNOWN, `no PIT dump on host`,
  `no device photo evidence`, `MemoryBaseAddress=`), thresholds
  `≥ 1488896` / `≥ 1517568` / `≥ 1533952` / `≥ 1542144` / `≥ 1564672`
  in §3, BOOT `67108864` size-GO all + flash STOP pending device
  print-pit+photo tokens, obsolete-4 harness set restated
  (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact
  fixed 3 `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`;
  STOCKSESS7 folded, SHAFIX56 folded, RELEASE49 §0-carried and HEALTH78 §0-carried are
  evidence in §1a, not additions to either set),
  residual count + rank order (confirm/no-reorder vs v53), tree-leaf
  count statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines
  verbatim vs `acpi/HANGSYNTH53-AUDIT.md` §5), §6 DEVSESS1/DEVSESS2/
  DEVSESS3/DEVSESS4/DEVSESS5/DEVSESS6/DEVSESS7 sequence tokens (Download mode, detect,
  print-pit, pit-parse, bisect-first flash, photo intake, `SPEC-CURRENT`
  @`81c31db69e1547977e41dd4fb9ef935fbd3b32f3`) +
  STOCKSESS1 rollback tokens (2/4, STOP-until-CP/CSC-supplied, Odin
  on Windows only, #502) + STOCKSESS7 tokens (`SPEC-CURRENT` @`81c31db`,
  `STALE: 0`) + SHAFIX56 tokens (TRANSIENT-RACE, `test-release49.py` untouched sha) + RELEASE49 tokens (§0-carried) + HEALTH78 tokens (§0-carried `FAIL-STATE: 1`) + STOCKSESS6 tokens (`SPEC-CURRENT` @`a1ac6c9`,
  `STALE: 0`, `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161`) +
  STOCKSESS5 tokens (`SPEC-CURRENT` @`81c8971`, `STALE: 0`) + STATUS51 tokens (`CHANGED: 3`, HEAD `81c8971c`,
  `PASS-L5` unchanged there) + PITGATE4 tokens (D46-01 carried, `size=389`,
  parser MATCH) + DEVSESS6 tokens (D47-01 folded) + PHONEREADY6 tokens
  (§0-carried `RUNBOOK-CURRENT`) + RELEASE45 tokens (§0-carried) + OUTCOMERC2 tokens (§0-carried `OUTCOME-CURRENT`) + RELEASE48 tokens (§0-carried) + WEBSTOCK2/GUIDE43 tokens (`SUPPLY-SOURCE-FOUND`,
  exact CP token) + carried tokens (PITGATE3/OUTCOMERC1/PHOTOREC4 etc.),
  reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks
  (PITGATE6 folded tokens live + `test-pitgate6.py` present; DEVSESS8 §0-carried tokens live + `test-devsess8.py` present; RELEASE52 snapshot-or-absent (ABSENT first, successor recheck); BISECT post-GUIDE45 form carried; TEST-GUIDE non-meta carried;
  PHOTO-INTAKE 48 lines + sha; PHONEREADY8 §0-carried tokens live + `test-phoneready8.py` present; RELEASE54 §0-carried tokens live + `test-release54.py` present; STOCKSESS7 folded tokens live +
  `test-stocksess7.py` present; SHAFIX56 folded tokens live +
  `test-release49.py` present sha + `test-shafix56.py` absent; RELEASE49 §0-carried tokens live +
  `test-release49.py` present; HEALTH78 §0-carried tokens live +
  `test-health78.py` present + FAIL token live; DEVSESS7 folded tokens live +
  `test-devsess7.py` present; OUTCOMERC2 §0-carried tokens live +
  `test-outcomerc2.py` present; RELEASE48 §0-carried tokens live +
  `test-release48.py` present; PITGATE5 folded tokens live +
  `test-pitgate5.py` present; SHAFIX55 folded tokens live +
  `test-status54.py` present sha; STATUSRC3 §0-carried tokens live +
  `test-statusrc3.py` present; STOCKSESS6 folded tokens live +
  `test-stocksess6.py` present; DEVSESS6 folded tokens live +
  `test-devsess6.py` present; PHONEREADY6 tokens live +
  `test-phoneready6.py` present; RELEASE45 tokens live +
  `test-release45.py` present; PITGATE4 carried tokens live +
  `test-pitgate4.py` present; STOCKSESS5/STATUS51 carried tokens live; PHONE-READY 52L sha +
  SUPPLY token; STOCK-READY 42L + L40 tokens; PIT dump stat 389 B /
  0 `Entry #` + parser sha256 match, Downloads CP/CSC DXB1 count 0
  live). No builds, no img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth54/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth54/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth54-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth54.py`,
`logs/phase-hangsynth54-*.log`. No git ops, no builds, no QEMU.
