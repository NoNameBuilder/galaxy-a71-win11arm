# HANGSYNTH41-AUDIT — hang ruled-out registry v41 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth41/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth41-*.log`.
Base: `acpi/HANGSYNTH40-AUDIT.md` PRESENT (58416 B, 680 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (D40-01 OUTCOME3 `OUTCOME-CURRENT`
0 stale GUIDE46-closed, D40-02 PHOTOREC3 `PHOTO-CURRENT` 0 stale
2 MISSING context), 29 rows DEAD 27 LIVE 2 (registry carried),
DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all size-GO
flash STOP pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group, obsolete set exact4 unchanged by
OUTCOME3/GUIDE46/PHOTOREC3/RELEASE35 at v40 (hereafter carried).
This file is a delta vs v40, not a full registry reprint: no v40 verdict
flips on boot-cause; counts carried unchanged.
v41 delta facts: PHONEREADY4 LANDED — `PHONE-READY.md` re-validated
`RUNBOOK-CURRENT`: 0 stale tokens (STALE list empty; stale candidates
quoted absent there; see §1 D41-01); STOCKREADY2 LANDED —
`STOCK-READY.md` re-validated `RUNBOOK-CURRENT`: `STALE: 0`, no stale
token to quote (see §1 D41-02); SHAFIX54 LANDED — `scripts/test-status45.py`
HEALTH64 FAIL classified ALREADY-RESOLVED TRANSIENT-RACE, NO EDIT
(see §1 D41-03); RELEASE37 ABSENT at snapshot (sibling in-flight:
`tmp/phase-release37` present-empty, `logs/phase-release37-*` count 1
inventory only, no audit/script — carried §0, no delta row, successor
recheck); RELEASE36 PRESENT-carried §0 (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0`, `BLOCKER-REFINED: 0` there, no delta row, no gate flip);
boot-cause effect NONE on every row; flash STOP unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 3
LIVE-RESIDUALS-V41: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth41-probe.log`):
`PHONEREADY4-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (landed, folded §1 D41-01);
`STOCKREADY2-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (landed, folded §1 D41-02);
`SHAFIX54-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (landed, folded §1 D41-03);
`RELEASE37-AUDIT.md` is ABSENT at snapshot (in-flight sibling:
`scripts/test-release37.py` ABSENT, `tmp/phase-release37` PRESENT-empty,
`logs/phase-release37-*` count 1 inventory log only = snapshot-or-absent,
carried here §0, no delta row — verdict unknown at snapshot, successor
recheck; RELEASE36 below is the last landed release audit).
`RELEASE36-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (carried here §0, no delta row — `PASS: 0
BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN:
PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` there). A landing or cleanup
after the snapshot is a successor-lane recheck, not folded here; in
particular RELEASE37's absence is quoted as its snapshot state and
PHONEREADY4/STOCKREADY2/SHAFIX54 verdicts are quoted as their snapshot
verdicts (§1). `PHONE-READY.md` live 52 lines (4724 B, sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`) post
GUIDE44 fold. `STOCK-READY.md` live 42 lines (4742 B) GUIDE43 L40 intact.
`STATUS45-AUDIT.md` live token `` `STATUS43-AUDIT.md` PRESENT `` count 1
(SHAFIX54 §1 D41-03). `PHOTO-INTAKE.md` carried 48 lines live (v40 form,
outside D41 scope). All §0 siblings except PHONEREADY4/STOCKREADY2/
SHAFIX54 (folded §1) are carried §0. Sibling audits live at project root
(not `acpi/`), except HANGSYNTH40 itself. Live checks bounded forms
only: `lexists`/names + named stat sizes + named-token reads, no img
hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH40-AUDIT.md` | PRESENT (58416 B, 680 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D40-01 OUTCOME3-OUTCOME-CURRENT-0-STALE-GUIDE46-CLOSED, D40-02 PHOTOREC3-PHOTO-CURRENT-0-STALE-2-MISSING-CONTEXT, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; RELEASE35 PRESENT-carried §0 there (now RELEASE36 PRESENT-carried + RELEASE37 ABSENT-in-flight here) |
| `PHONEREADY4-AUDIT.md` (sibling, root) | PRESENT (7381 B, 93 lines) at snapshot (`scripts/test-phoneready4.py` PRESENT 8950 B, `logs/phase-phoneready4-*` count 6, `tmp/phase-phoneready4` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D41-01 — "`RUNBOOK-CURRENT` — no STALE token found", STALE list empty, PHONE-READY 52 lines sha `651c755c…fa90ebe` byte-identical to GUIDE44-after/PHONEREADY3, HEAD `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` |
| `STOCKREADY2-AUDIT.md` (sibling, root) | PRESENT (5881 B, 78 lines) at snapshot (`scripts/test-stockready2.py` PRESENT 8236 B, `logs/phase-stockready2-*` count 4, `tmp/phase-stockready2` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D41-02 — `RUNBOOK-CURRENT`, `STALE: 0`, STOCK-READY 42 lines GUIDE43 L40 intact, both `≤ BOOT` gates live, CP/CSC absent `slot readiness 2/4` |
| `SHAFIX54-AUDIT.md` (sibling, root) | PRESENT (4785 B, 97 lines) at snapshot (`scripts/test-status45.py` PRESENT 16823 B untouched sha `08ca9109…c87`, `logs/phase-shafix54-*` count 8, `tmp/phase-shafix54` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D41-03 — HEALTH64 `test-status45.py` FAIL ALREADY-RESOLVED (TRANSIENT-RACE) → NO EDIT, repro `RESULT PASS` rc0, token `STATUS43-AUDIT.md` PRESENT` live at `STATUS45-AUDIT.md:295` |
| `RELEASE37-AUDIT.md` (sibling, root) | ABSENT at snapshot (`scripts/test-release37.py` ABSENT, `logs/phase-release37-*` count 1 inventory only, `tmp/phase-release37` PRESENT-empty = in-flight sibling, snapshot-or-absent) — carried here §0, no delta row, no verdict quoted (unknown at snapshot); `RELEASE36-AUDIT.md` PRESENT (35236 B, 315 lines, `scripts/test-release36.py` PRESENT 26297 B, `logs/phase-release36-*` count 5, `tmp/phase-release36` ABSENT) carried §0: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, no gate flip, boot-cause NONE |

## 1. Delta table vs v40

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v40; the v41 delta rows add no v40 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; PHONEREADY4 effect is runbook-
currency words only (D41-01, `RUNBOOK-CURRENT` for PHONE-READY, 0 stale,
flash STOP unchanged); STOCKREADY2 effect is runbook-currency words only
(D41-02, `RUNBOOK-CURRENT`/`STALE: 0` for STOCK-READY, flash STOP
unchanged, rollback STOP unchanged in substance); SHAFIX54 effect is
no-edit words only (D41-03, ALREADY-RESOLVED TRANSIENT-RACE, flash STOP
unchanged); residuals/tree NO-CHANGE on every row; harness/device
effect per row. RELEASE37 ABSENT (§0) and RELEASE36 PRESENT (§0) add no
delta row: RELEASE37 had no landed verdict at snapshot (in-flight
sibling, successor recheck), RELEASE36 verdicts unchanged (`CHANGED: 0`,
`BLOCKER-REFINED: 0` there), no gate flip.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D41-01 | PHONEREADY4 revalidation of PHONE-READY.md runbook currency (runbook words only, flash STOP unchanged) | PHONEREADY3 `RUNBOOK-CURRENT` (D36-02, carried): STALE list empty, `:1-47` CURRENT, `:48-52` S1/S2 CURRENT, `lines <=52 (got 52)` at its snapshot | PHONEREADY4-RUNBOOK-CURRENT-0-STALE-FLASH-STOP-UNCHANGED | `PHONEREADY4-AUDIT.md` PRESENT (7381 B, 93 lines at snapshot, `scripts/test-phoneready4.py` PRESENT 8950 B, `logs/phase-phoneready4-*` count 6, `tmp/phase-phoneready4` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — "`RUNBOOK-CURRENT` — no STALE token found. S1 supply-source-found and S2 AP-present tokens are live in PHONE-READY `:48-52` exactly as GUIDE44 folded them, cap kept (lines <=52 (got 52)), and the user-step / BOOT-gate lines `:1-47` still match DEVSESS4 `SPEC-CURRENT` and PITGATE2 STOP-rc2 wording. STALE list: empty."; live PHONE-READY 52 lines, 4724 B, sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` byte-identical to GUIDE44-after and PHONEREADY3 measured live despite HEAD `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`; S1 `:51` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` count 1 + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` / CSC / HOME_CSC `.tar.md5` tokens, `:52` `CP-PRESENT: NO` / `CSC-PRESENT: NO` / `HOME_CSC-PRESENT: NO` / `slot readiness 2/4` / `user download same-package needed`; S2 `:48` `Exact file on disk now (AP-PRESENT: YES)` count 1, `:49` meta AP name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`, `:50` `It is present locally now (5853721210 B)`; CAP `lines <=52 (got 52)` ==52; USER `:5`/`:9-13`/`:17-27`/`:36-40`/`:46-47` MATCH DEVSESS4 rows 1-8, 28-33 (`SPEC-CURRENT` @`99f10af58291a209d548079b0be723a8c8e86e9a`); GATE `:29-35` print-pit rc0 + pit-parse + `Gate: img size must be ≤ BOOT size else STOP — do not flash.` MATCH PITGATE2 STOP rc2 (`size=389`, `BOOT-SIZE-NOT-FOUND`); PHOTO `:36-40` MATCH PHOTOREC3 `PHOTO-CURRENT`; stale quoted if any: NO STALE verbatim token live there — stale candidates quoted absent counts 0: `It is not present locally yet` count 0, non-meta AP name `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip` count 0, Lines >52 NO (52), gate loosening NO (`:34,:42` ≤ STOP lines intact); PHONEREADY4 effect runbook-currency words only, boot-cause NONE; harness effect: no harness edited by PHONEREADY4 (`scripts/test-phoneready4.py` added by that lane, corroborates D41-01), no obsolete-4/fixed-3 addition (§1a) — `test-phoneready4.py` is not in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured pit-parse ≤ governs); device effect: none |
| D41-02 | STOCKREADY2 revalidation of STOCK-READY.md runbook currency (runbook words only, flash STOP unchanged) | STOCK-READY carried GUIDE43 L40 form with STOCKSESS3 `SPEC-CURRENT` (`STALE: 0` there) and WEBSTOCK2 `SUPPLY-SOURCE-FOUND` words, but no STOCKREADY `RUNBOOK-CURRENT` verdict since GUIDE43 fold | STOCKREADY2-RUNBOOK-CURRENT-STALE-0-FLASH-STOP-UNCHANGED | `STOCKREADY2-AUDIT.md` PRESENT (5881 B, 78 lines at snapshot, `scripts/test-stockready2.py` PRESENT 8236 B, `logs/phase-stockready2-*` count 4, `tmp/phase-stockready2` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — `RUNBOOK-CURRENT` + `STALE: 0`: "Live `STOCK-READY.md` is 42 lines (`42 lines`), GUIDE43 L40 supply fold intact. L40 supply tokens, slot map, `≤ BOOT` gates, and CP/CSC-absent/2-of-4 claims all match live sources and live `~/Downloads/` stat/listdir this lane. No STALE token found"; R1 `:40` `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates):` + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` / CSC / HOME_CSC tokens (`WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`); R2 slot map `SLOT-ORDER-PROVEN assignment map, WEBSTOCK1` + `BL file to BL slot, AP file to AP slot, CP file to CP slot, CSC/HOME_CSC file to CSC slot` + `CSC erases the phone, HOME_CSC keeps your data` + `No temporal slot order asserted`; R3 both `≤ BOOT` gates live (`:10` bisect 1517568 B must be ≤ BOOT size else STOP, `:37` stock boot must be ≤ BOOT size else STOP, each above its `heimdall flash --BOOT` line); R4 `:40` `CP-PRESENT: NO, CSC-PRESENT: NO, HOME_CSC-PRESENT: NO` + live `DL_CP_CSC_DXB1_COUNT=0`; R5 `BL-PRESENT: YES, AP-PRESENT: YES` + live stat BL zip 50958440 B / AP meta zip 5853721210 B (names+stat only); R6 `slot readiness 2/4 — need same-package CP+CSC files for 4-slot load`; R7 42 lines ≤42 in-place GUIDE43 fold; cross-checks STOCKSESS3 `SPEC-CURRENT` (`STALE: 0` there), WEBSTOCK1 `SLOT-ORDER-PROVEN`; stale quoted if any: STALE list none there — no STALE token to quote verbatim as stale, `STALE: 0` (every checked token live verbatim or by live stat/listdir); STOCKREADY2 effect runbook-currency words only, boot-cause NONE; harness effect: no harness edited by STOCKREADY2 (`scripts/test-stockready2.py` added by that lane, corroborates D41-02), no obsolete-4/fixed-3 addition (§1a); device-gate effect: none in substance — flash STOP unchanged (both `≤ BOOT` gates intact, live dump still 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, measured-dump-governs; rollback STOP unchanged in substance 2/4); device effect: none |
| D41-03 | SHAFIX54 HEALTH64 status45 FAIL race disposition (no-edit words only, flash STOP unchanged) | HEALTH64 FAIL on `scripts/test-status45.py` rc1 missing token at its turn `2026-12-12T03:18:08+02:00` (audit then 39467 B in-flight) | SHAFIX54-ALREADY-RESOLVED-TRANSIENT-RACE-NO-EDIT-FLASH-STOP-UNCHANGED | `SHAFIX54-AUDIT.md` PRESENT (4785 B, 97 lines at snapshot, `logs/phase-shafix54-*` count 8, `tmp/phase-shafix54` ABSENT = lane cleaned, snapshot-or-absent): classification quoted — "ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH64 turn) → NO EDIT"; HEALTH64 claim quoted there: `FAIL missing audit token: 'STATUS43-AUDIT.md` PRESENT'` / `RESULT FAIL (1 fails)` rc1 at `2026-12-12T03:18:08+02:00` (log `logs/phase-health64-test-status45.py.log` same FAIL; HEALTH64 recorded script 16542 B → 16823 B, `STATUS45-AUDIT.md` 39467 B at its end capture); harness side `scripts/test-status45.py:169` AUDIT_TOKENS `"STATUS43-AUDIT.md` PRESENT",`; audit side live `STATUS45-AUDIT.md:295` (39727 B) token count 1 (live this lane count 1); timing delta `39727-39467 = 260` B = exactly the 4-line block `:295-298` (260 B) absent/truncated at HEALTH64 turn, present seconds later (mtime `2026-12-12T03:18:56`); STATUS45 own logs then PASS (`phase-status45-harness/postclean` `RESULT PASS`); preserved unchanged all of `scripts/test-status45.py` sha256 `08ca9109004871975420a1e5ae0a4bdff80c1a7b0c61a12361ef82127246a87c` pre/post (16823 B live this lane), repro `RESULT PASS` rc0; stale quoted if any: HEALTH64 FAIL token quoted above is resolved live — pinned wording already equals live `:295`, neither live-guard update nor OBSOLETE/snapshot-frozen claim applies there (no snapshot-frozen docstring, live audit satisfies it), per SHAFIX53 status41 race precedent; SHAFIX54 effect no-edit words only, boot-cause NONE; harness effect: `scripts/test-status45.py` untouched by SHAFIX54 (its own lane seeds in tmp scratch there corroborate), no obsolete-4/fixed-3 addition (§1a) — `test-status45.py` is not in obsolete-4 set and not added to fixed-3; device-gate effect: none in substance — flash STOP unchanged same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`); device effect: none |

Notes: PHONEREADY4 (D41-01) re-validates the exact PHONE-READY form
GUIDE44 folded and PHONEREADY3 already ruled CURRENT: same 52-line sha,
same S1/S2 tokens, stale candidates quoted absent counts 0 — a currency
recheck at a moved HEAD, not a doc edit. STOCKREADY2 (D41-02) supplies
the first STOCKREADY `RUNBOOK-CURRENT` verdict for the GUIDE43 L40
STOCK-READY form: `STALE: 0`, both `≤ BOOT` gates quoted live, CP/CSC
absence confirmed by live stat/listdir — source-found ≠ on-disk, so
rollback 2/4 and flash STOP both stand. SHAFIX54 (D41-03) closes the
HEALTH64 status45 FAIL as a timing race, not a token defect: the 260 B
block carrying the token landed seconds after HEALTH64's turn, the
harness sha is unchanged, and NO EDIT follows the SHAFIX53 precedent.
Neither runbook lane supplies device/photo evidence. Flash STOP
unchanged on every row (junk dump governs, not doc/harness wording)
and rollback STOP unchanged in substance (CP/CSC files still absent
2/4). RELEASE37 ABSENT-in-flight (§0) adds no delta row; either its
landing or RELEASE36's successor after the snapshot is a successor-lane
recheck.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by PHONEREADY4 /
STOCKREADY2 / SHAFIX54 / RELEASE37-ABSENT / RELEASE36(PRESENT-carried) —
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

Notes: Obsolete-4 set restated verbatim for v41 health sweeps (carried
from v40/v39/v38/v37/v36/v35/v34/v33/v32/v31/v30 §1a, no change —
PHONEREADY4 / STOCKREADY2 / SHAFIX54 / RELEASE37-ABSENT /
RELEASE36-PRESENT add no obsolete and remove none, exact set only):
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
D38-03 carried). Obsolete set updated exact list (v41):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
PHONEREADY4 file in set, no STOCKREADY2 file in set, no SHAFIX54 file
in set, no RELEASE37 file in set, no RELEASE36 file in set, no OUTCOME3
file in set, no GUIDE46 file in set, no PHOTOREC3 file in set, no
RELEASE35 file in set, no DEVSESS4 file in set, no OUTCOME2 file in set,
no RELEASE34 file in set, no BISECT3 file in set, no SHAFIX52 file in
set, no SHAFIX53 file in set, no RELEASE33 file in set, no GUIDE45 file
in set) — unchanged by PHONEREADY4 / STOCKREADY2 / SHAFIX54 /
RELEASE37-ABSENT.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v40 (`READINESS-CHAIN: PASS-L5`, v40 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. PHONEREADY4
(D41-01, runbook words only), STOCKREADY2 (D41-02, runbook words only)
and SHAFIX54 (D41-03, no-edit words only) fold no chain link; OUTCOME3/
GUIDE46 (D40-01, carried), PHOTOREC3 (D40-02, carried), DEVSESS4
(D39-01, carried), OUTCOME2 (D39-02, carried), BISECT3 (D38-01,
carried), SHAFIX52 (D38-02, carried) and SHAFIX53 (D38-03, carried)
likewise; RELEASE36 release form `READINESS-CHAIN: PRESENT-L1-L5`
(`CHAIN-STATE-CHANGED: 0`) is the same FD12BUILD PASS fact in release
form, as was RELEASE35's; RELEASE37 ABSENT at snapshot (§0) folds
nothing.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v40), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D41 rows are runbook/no-edit words
facts; RELEASE36 §0 carries the same chain fact unchanged, RELEASE37
ABSENT folds nothing).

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

RELEASE36 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 0` in `RELEASE36-AUDIT.md`, successor to
`RELEASE35-AUDIT.md`; `PASS: 0 BLOCKED: 7`,
`READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`, PIT dump
389 B junk rc2 restated there). RELEASE37 ABSENT at snapshot (§0)
folds nothing on this gate.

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
SHAFIX54 no-edit words only, D41-03).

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
flash STOP unchanged.
Carried rollback gate words unchanged in substance:
`STOP-until-CP/CSC-supplied`, `Odin on Windows only`, heimdall `.lz4`
issue `#502` `NO-EVIDENCE`, `CP-PRESENT: NO`, `slot readiness 2/4`.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D37-01 (GUIDE45 photo fields untouched is spec wording only).

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v41 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V41: 4 — order CONFIRMED same as v40 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v41
delta rows are runbook-currency/no-edit words facts with boot-cause NONE
and device effect none; they supply no device/photo evidence, so no
residual promotes or demotes. RELEASE36 §0 and RELEASE37-ABSENT §0 carry
no device evidence either. PHONEREADY4/STOCKREADY2 `RUNBOOK-CURRENT`
verdicts re-validate blank runbook forms only — no photo text is
supplied by them — so residual rank 1 is unchanged; SHAFIX54 race
disposition is harness-timing words, also not photo evidence.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v41 row supplies photo text; PHONEREADY4/STOCKREADY2 runbook MATCHes and SHAFIX54 race quotes are spec/harness wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v41 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE2 junk-dump naming (D33-02 carried) proves dump words only; PHONEREADY4/STOCKREADY2/SHAFIX54 dispositions prove runbook/no-edit words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v41 row adds margin evidence, no rank change without photo.

## 5. Decision tree v41 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v40 §5 / v39 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH40-AUDIT.md` §5 (PHONEREADY4 D41-01 / STOCKREADY2 D41-02 runbook CURRENT rows intact, SHAFIX54 D41-03 race quoted, no leaf reworded; runbook/no-edit items are not DT-10 spec tokens):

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
14 leaves unchanged). D41 rows stock no new asset and reword no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2+DEVSESS3+DEVSESS4-revalidated + STOCKSESS1/STOCKSESS2-revalidated + WEBSTOCK2/GUIDE43-supply-words + SHAFIX50/PITGATE2-words + PHONEREADY2/GUIDE44/PHONEREADY3-runbook-words + SHAFIX51-harness-words + GUIDE45-BISECT-AP-words + BISECT3-SPEC-words + SHAFIX52-harness-words + SHAFIX53-noedit-words + OUTCOME2-decisionwords + OUTCOME3/GUIDE46-closurewords + PHOTOREC3-formwords, words only — main-agent/user only)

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

D41 effects on this whole sequence: PHONEREADY4 runbook-currency words only (`RUNBOOK-CURRENT`, STALE list empty, PHONE-READY 52 lines sha `651c755c…fa90ebe`, `:48-52` S1/S2 CURRENT); flash STOP unchanged. STOCKREADY2 runbook-currency words only (`RUNBOOK-CURRENT`, `STALE: 0`, STOCK-READY 42 lines L40 supply/slot tokens + both `≤ BOOT` gates live, `slot readiness 2/4`); flash STOP unchanged, rollback STOP unchanged in substance. SHAFIX54 no-edit words only (`test-status45.py` ALREADY-RESOLVED TRANSIENT-RACE NO EDIT, `RESULT PASS` rc0 untouched sha `08ca9109…c87`); flash STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth41.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (3) + sequential D41 numbering, old/new
  verdict pairs, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (D41-01 PHONEREADY4 `RUNBOOK-CURRENT` STALE list
  empty + PHONE sha `651c755c…` + stale candidates quoted absent;
  D41-02 STOCKREADY2 `RUNBOOK-CURRENT` `STALE: 0` + both `≤ BOOT` gates
  + `slot readiness 2/4`; D41-03 SHAFIX54 ALREADY-RESOLVED
  TRANSIENT-RACE NO EDIT + HEALTH64 FAIL token quoted resolved +
  `test-status45.py` sha unchanged), RELEASE37 ABSENT-carried §0 tokens
  (snapshot-or-absent in-flight) + RELEASE36 PRESENT-carried §0 tokens
  (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`,
  `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`),
  chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5
  links and the rule PASS-only-with-FD12BUILD-sha+desc enforced in code
  (img-alone ≠ PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12 FD sha
  `853c87ce…` full + desc 89, DEVICE-GATE quotes (pit-parse
  `BOOT-SIZE-NOT-FOUND`, exit 2, `BOOT_bytes = parsed_int × F`, oversize
  1564672 / +30720 / fit UNKNOWN, `no PIT dump on host`,
  `no device photo evidence`, `MemoryBaseAddress=`), thresholds
  `≥ 1488896` / `≥ 1517568` / `≥ 1533952` / `≥ 1542144` / `≥ 1564672`
  in §3, BOOT `67108864` size-GO all + flash STOP pending device
  print-pit+photo tokens, obsolete-4 harness set restated
  (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact
  fixed 3 `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`;
  PHONEREADY4/STOCKREADY2 runbook + SHAFIX54 no-edit are evidence in
  §1a, not additions to either set), residual count + rank order
  (confirm/no-reorder vs v40), tree-leaf count statement
  (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH40-AUDIT.md` §5), §6 DEVSESS1/DEVSESS2/DEVSESS3/
  DEVSESS4 sequence tokens (Download mode, detect, print-pit,
  pit-parse, bisect-first flash, photo intake, `SPEC-CURRENT`) +
  STOCKSESS1 rollback tokens (2/4, STOP-until-CP/CSC-supplied, Odin
  on Windows only, #502) + STOCKSESS2 tokens (`SPEC-CURRENT`,
  `STALE: 0`) + WEBSTOCK2/GUIDE43 tokens (`SUPPLY-SOURCE-FOUND`, exact
  CP token) + SHAFIX50 tokens (`GUIDE43 L40 verbatim live`, carried) +
  PITGATE2 tokens (`size=389`, `BOOT-SIZE-NOT-FOUND`, parser sha, flash
  STOP unchanged if junk dump, carried) + PHONEREADY2/GUIDE44 tokens
  (`RUNBOOK-STALE` pre-fold list carried, `PHONE-READY.md:48-52`) +
  SHAFIX51 tokens (`LIVE-GUARD`, `FIXED`, `passes=100`, carried) +
  PHONEREADY3 tokens (`RUNBOOK-CURRENT`, `STALE list: empty`, carried) +
  GUIDE45 tokens (`AP-PRESENT: YES` form, 543 lines, TEST-GUIDE
  context carried) + BISECT3/SHAFIX52/SHAFIX53 tokens (`SPEC-CURRENT`
  0 stale, passes=53, ALREADY-RESOLVED NO EDIT, carried) + OUTCOME2
  tokens (carried) + OUTCOME3/GUIDE46 tokens (carried) + PHOTOREC3
  tokens (carried) + PHONEREADY4 tokens (`RUNBOOK-CURRENT`, PHONE sha,
  stale absent) + STOCKREADY2 tokens (`RUNBOOK-CURRENT`, `STALE: 0`,
  both `≤ BOOT` gates) + SHAFIX54 tokens (TRANSIENT-RACE, NO EDIT,
  status45 sha), reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3),
  live bounded checks (BISECT post-GUIDE45 form carried; TEST-GUIDE
  non-meta carried; PHOTO-INTAKE 48 lines; PHONEREADY4 landed tokens
  live (`RUNBOOK-CURRENT`) + `test-phoneready4.py` present; STOCKREADY2
  landed tokens live (`RUNBOOK-CURRENT`, `STALE: 0`) +
  `test-stockready2.py` present; SHAFIX54 status45 token live at
  `STATUS45-AUDIT.md:295` + harness sha match; RELEASE37 snapshot-or-
  absent printed (ABSENT expected at freeze); RELEASE36 landed tokens
  live (carried §0); PHONE-READY 52L sha + SUPPLY token; STOCK-READY
  42L + L40 tokens; PIT dump stat 389 B / 0 `Entry #` + parser sha256
  match, Downloads CP/CSC DXB1 count 0 live). No builds, no img
  hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth41/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth41/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth41-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth41.py`,
`logs/phase-hangsynth41-*.log`. No git ops, no builds, no QEMU.
