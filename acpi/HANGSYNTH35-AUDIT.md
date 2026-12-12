# HANGSYNTH35-AUDIT — hang ruled-out registry v35 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth35/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth35-*.log`.
Base: `acpi/HANGSYNTH34-AUDIT.md` PRESENT (42597 B, 505 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1 (D34-01 PHONEREADY2
`RUNBOOK-STALE(list)` S1/S2 stock-restore step 7 only, phone-step rows
1-8, 11 CURRENT, flash STOP unchanged), 29 rows DEAD 27 LIVE 2 (registry
carried), DEVICE-GATE BOOT `67108864` B sourced size-GO thresholds all
size-GO flash STOP pending same-session device print-pit+photo,
4 residuals ranked unmodelled > EL3 > corruption > joint memmap,
14-leaf tree DT-01..DT-14, thresholds pristine 1488896 / bisect 1517568 /
boot10 1533952 / seclog 1542144 / 1564672-group, obsolete set exact4
unchanged by PHONEREADY2/RELEASE29/RELEASE30(ABSENT then)/STATUS38 at v34.
This file is a delta vs v34, not a full registry reprint: no v34 verdict
flips on boot-cause; counts carried unchanged.
v35 delta facts: GUIDE44 LANDED — PHONEREADY2 stale S1+S2 folded into
`PHONE-READY.md` in place at `:48-52` only (52 lines kept, 4724 B):
supply-source-found + CP/CSC-still-absent tokens added, stale
AP-absent wording replaced with on-disk `AP-PRESENT: YES` form, no gate
loosening; SHAFIX51 PRESENT at snapshot (landed): `test-phoneready2.py`
LIVE-GUARD → FIXED, phoneready2 post-fix PASS 100 (GUIDE44 recorded its
intended post rc1, 4 fails); RELEASE30 PRESENT at snapshot (was ABSENT
at v34 snapshot; carried §0, no delta row, no gate flip);
boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V35: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:55:46+02:00 this lane (probe log,
`logs/phase-hangsynth35-probe.log`). `GUIDE44-AUDIT.md` is PRESENT at
snapshot with its tmp scratch ABSENT = lane cleaned at freeze (landed,
folded §1 D35-01); `SHAFIX51-AUDIT.md` is PRESENT at snapshot with its
tmp scratch ABSENT = lane cleaned at freeze (landed, folded §1 D35-02);
`RELEASE30-AUDIT.md` is PRESENT at snapshot (was ABSENT at the v34
snapshot) with its tmp scratch ABSENT = lane cleaned at freeze
(carried here §0, no delta row — its verdicts unchanged, see table).
`PHONE-READY.md` at snapshot is the GUIDE44 post-fold form (4724 B,
52 lines, sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`):
`SUPPLY-SOURCE-FOUND` count 1, `_meta_OS13` count 1,
`It is not present locally yet` count 0, `AP-PRESENT: YES` count 1,
`CP-PRESENT: NO` count 1, `67108864` count 0. All §0 siblings except
GUIDE44 + SHAFIX51 (folded §1) are carried §0. A sibling
landing/cleanup/edit after the snapshot is a successor-lane recheck,
not folded here. Sibling audits live at project root (not `acpi/`),
except HANGSYNTH34 itself. Live checks bounded forms only:
`lexists`/names + named stat sizes + named-token reads, no img
hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH34-AUDIT.md` | PRESENT (42597 B, 505 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 1, D34-01 PHONEREADY2-RUNBOOK-STALE-S1S2-PHONE-CURRENT-FLASH-STOP-UNCHANGED (`RUNBOOK-STALE(list)` S1/S2 stock step 7 only at its freeze, phone rows 1-8, 11 CURRENT, live dump 389 B junk parser rc2, flash STOP unchanged), DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; PHONE-READY in-flight edit at its snapshot flagged successor-lane recheck (now GUIDE44-landed, folded D35-01) |
| `GUIDE44-AUDIT.md` (sibling, root) | PRESENT (6788 B, 125 lines) at snapshot (`scripts/test-guide44.py` PRESENT 4785 B, `logs/phase-guide44-*` count 13, `tmp/phase-guide44` ABSENT = lane cleaned, snapshot-or-absent): LANDED, folded §1 D35-01 — S1+S2 folded in place at `PHONE-READY.md:48-52` only (5 lines replaced, 52 lines kept): S1 supply-source-found token + exact CP/CSC/HOME_CSC names added with still-absent `CP-PRESENT: NO`/`slot readiness 2/4`; S2 stale AP-absent wording replaced with on-disk `AP-PRESENT: YES` + `_meta_OS13` name; `PHONE-READY.md` after 4724 B sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; no gate loosening (BOOT gate + STOP tokens untouched, safety1 census unchanged PASS); phoneready2 post rc1 intended (4 intentional stale-assert fails at GUIDE44 freeze, later fixed SHAFIX51 D35-02) |
| `SHAFIX51-AUDIT.md` (sibling, root) | PRESENT (6797 B, 109 lines) at snapshot (`logs/phase-shafix51-*` count 7, `tmp/phase-shafix51` ABSENT = lane cleaned, snapshot-or-absent; no `scripts/test-shafix51.py` — it edited only `scripts/test-phoneready2.py`, PRESENT 9476 B 244 lines sha256 `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`): LANDED, folded §1 D35-02 — classification `LIVE-GUARD → FIXED` (OBSOLETE-BY-DESIGN considered, rejected), phoneready2 repro `RESULT passes=85 fails=4` rc1 → post-fix `RESULT passes=100 fails=0` `OVERALL PASS` rc0, audit-token asserts vs PHONEREADY2 preserved; harness words only, folds no hang-registry gate flip, boot-cause NONE |
| `RELEASE30-AUDIT.md` (sibling, root) | PRESENT (31567 B, 322 lines) at snapshot (`scripts/test-release30.py` PRESENT 21418 B, `logs/phase-release30-*` count 7, `tmp/phase-release30` ABSENT = lane cleaned, snapshot-or-absent) — was ABSENT at the v34 snapshot, now landed; carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` (release form, same FD12BUILD PASS fact), `CHAIN-STATE-CHANGED: 0`; PHONEREADY2/PITGATE2 restated carried tokens only, no refinement counted; folds no hang-registry gate flip, boot-cause NONE |
| `PHONEREADY2-AUDIT.md` + `SHAFIX50-AUDIT.md` + `PITGATE2-AUDIT.md` (siblings, root) | PRESENT per v34 §0 snapshot (carried): PHONEREADY2 `RUNBOOK-STALE(list)` S1/S2 (D34-01; GUIDE44 now folds its two fixes into PHONE-READY, D35-01); SHAFIX50 `test-hangsynth30.py` GUIDE43 L40 live-guard FIXED (harness words only, D33-01 carried); PITGATE2 live dump 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND`, flash STOP unchanged if junk dump (dump is junk); no new PHONEREADY2/SHAFIX50/PITGATE2 row this lane beyond D35-01/D35-02 folds above |

## 1. Delta table vs v34

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v34; the v35 delta rows add no v34 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; GUIDE44 effect is runbook-currency
words only (D35-01, S1/S2 now fixed in place, flash STOP unchanged,
rollback STOP unchanged in substance); SHAFIX51 effect is harness
live-guard words only (D35-02); residuals/tree NO-CHANGE on every row;
harness/device effect per row. RELEASE30 (PRESENT §0) adds no delta
row: its gate verdicts are unchanged (`CHANGED: 0`, `BLOCKER-REFINED: 0`).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D35-01 | GUIDE44 PHONE-READY.md S1/S2 in-place fold (runbook-currency words only, flash STOP unchanged) | PHONE-READY step 7 RUNBOOK-STALE S1/S2 at PHONEREADY2 freeze (D34-01; supply-source missing, AP non-meta/not-present) | GUIDE44-PHONE-S1S2-FIXED-INPLACE-52L-FLASH-STOP-UNCHANGED | `GUIDE44-AUDIT.md` PRESENT (6788 B at snapshot, `scripts/test-guide44.py` PRESENT 4785 B, `logs/phase-guide44-*` count 13, `tmp/phase-guide44` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — "S1+S2 folded in place at PHONE-READY `:48-52` only (5 lines replaced, 52 lines kept): supply-source-found + CP/CSC-still-absent tokens added, stale AP-absent wording replaced with on-disk AP-PRESENT: YES form. No gate loosening (BOOT gate + STOP tokens untouched, safety1 census unchanged PASS)."; live GUIDE44 facts: `PHONE-READY.md:48-52` before 52 lines sha256 `a565ac1b30c39ffe257b226c48a376ad7618af451bf005ff05b067fc14a5009c` (PHONEREADY2 §0) → after 52 lines, 4724 B, sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`, `git diff --numstat: 5 5 PHONE-READY.md` (lines 48-52 replaced in place), `lines <=52 (got 52)`; S1 fix: `Supply source found (SUPPLY-SOURCE-FOUND, WEBSTOCK2, Samfrew fetched + Samfw corroborates)` + exact `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`, `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5` named at source, still absent `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `slot readiness 2/4`, user download same-package needed, `Do not invent restore steps` kept — supply source found ≠ files on disk; S2 fix: `AP-PRESENT: YES` as written + on-disk `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip` + `It is present locally now (5853721210 B)`, stale non-meta AP name + `It is not present locally yet` removed, `may not boot Android after a --BOOT` flash + recovery-reachable warnings preserved keyed to CP+CSC arrival; phone steps rows 1-8, 11 CURRENT carried from D34-01/PHONEREADY2 (blue Download Mode screen SM-A715F, Download mode, print-pit, parser gate pit-parse `BOOT raw_token=` + `parsed_int`, bisect-first flash, photo, hang recovery; `Gate: img size must be ≤ BOOT size else STOP — do not flash.`); GUIDE44 old-harness note: `test-phoneready2.py` post rc1 intended (4 fails exactly its stale live asserts, 85 audit-token passes still pass, harness not edited there — fixed later D35-02); GUIDE44 effect runbook-currency words only, boot-cause NONE; harness effect: GUIDE44 harness PASS tokens carried (`SUPPLY-SOURCE-FOUND` full form, exact CP/CSC/HOME_CSC tokens, `CP-PRESENT: NO`, `AP-PRESENT: YES`, meta AP name, stale-token absent guards, `lines <=52 (got 52)`), no v35 harness edited by this row beyond §7; device-gate effect: none in substance — DEVICE-GATE BOOT `67108864` size-GO thresholds all size-GO, flash STOP unchanged (live dump `size=389` 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND` exit 2, no `parsed_int`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, `BOOT_bytes` unknown → STOP all candidates, pending fresh same-session print-pit rc0 + pit-parse rc0 + stated `F` + photo); device effect: none |
| D35-02 | SHAFIX51 test-phoneready2.py live-guard fix (harness words only, flash STOP unchanged) | scripts/test-phoneready2.py LIVE-GUARD stale S1/S2 asserts FAIL rc1 post-GUID44 (85 pass, 4 fail, unrepaired) | SHAFIX51-LIVE-GUARD-FIXED-PHONEREADY2-100PASS | `SHAFIX51-AUDIT.md` PRESENT (6797 B at snapshot, `logs/phase-shafix51-*` count 7, `tmp/phase-shafix51` ABSENT = lane cleaned, snapshot-or-absent; edited ONLY `scripts/test-phoneready2.py` 232 → 244 lines, post-fix sha256 `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`): verdict quoted — "Classification: LIVE-GUARD → FIXED; OBSOLETE-BY-DESIGN considered, rejected" (only `verify_live()` pins living `PHONE-READY.md` S1/S2 state, no census-date/catalog/TOTAL pin; audit-verdict tokens vs static `PHONEREADY2-AUDIT.md` preserved); repro verbatim: rc1 `FAIL live PHONE SUPPLY-SOURCE-FOUND count 0 (absent)`, `FAIL live PHONE CP_A715F count 0 (absent)`, AP_NONMETA token fail, `It is not present locally yet` fail, `RESULT passes=85 fails=4 scratch_absent=True`, `OVERALL FAIL` — matching GUIDE44 old-harness table (phoneready2 post rc1 intended); fix minimal to measured-live GUIDE44 `PHONE-READY.md:48-52` (52 lines unchanged sha `651c755c…`): counts `SUPPLY-SOURCE-FOUND count >=1 (GUIDE44 present)`, `CP_A715F count >=1 (GUIDE44 present)`, stale-absent guards `AP_NONMETA not in phone` + `"It is not present locally yet" not in phone`, token list `AP_META`, `AP-PRESENT: YES`, `It is present locally now (5853721210 B)`, `SUPPLY` full form, exact CP/CSC/HOME_CSC tokens, `CP-PRESENT: NO`, `slot readiness 2/4`; preserved unchanged: `AUDIT_TOKENS`/`verify_audit()` vs `PHONEREADY2-AUDIT.md` (incl. `RUNBOOK-STALE`, `AP_NONMETA`, `It is not present locally yet`), 52-line cap, dump/parser live checks; verification: post-fix `RESULT passes=100 fails=0 scratch_absent=True`, `OVERALL PASS`, rc0; S1 seed + built-in audit seed rc1 expected; post-cleanup phoneready2 PASS rc0 — SHAFIX51 effect harness-words only, boot-cause NONE; harness effect: `test-phoneready2.py` LIVE-GUARD FIXED evidence (not an obsolete-4 addition, not a TRIAGE2 fixed-3 addition), no v35 harness edited by this row beyond §7; device-gate effect: none in substance — DEVICE-GATE BOOT `67108864` size-GO thresholds all size-GO, flash STOP unchanged (live dump `size=389` 389 B junk, parser rc2 `BOOT-SIZE-NOT-FOUND` exit 2, no `parsed_int`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`, `BOOT_bytes` unknown → STOP all candidates, pending fresh same-session print-pit rc0 + pit-parse rc0 + stated `F` + photo); device effect: none |

Notes: GUIDE44 (D35-01) is a runbook-currency fact about `PHONE-READY.md`
step 7 now folded in place: S1 supply-source-found words present with
CP/CSC still absent on disk (`slot readiness 2/4`), S2 AP-present
`AP-PRESENT: YES` under the on-disk `_meta_OS13` name; phone steps
1-8, 11 CURRENT carried; flash STOP unchanged (junk dump governs, not
runbook wording) and rollback STOP unchanged in substance (files still
absent 2/4, user download same-package needed). SHAFIX51 (D35-02) is the
harness consequence of that fold: GUIDE44 intentionally flipped
phoneready2's 4 stale live asserts to rc1 (recorded, not edited there);
SHAFIX51 then fixes exactly those live asserts minimal to measured
GUIDE44 values, `RESULT passes=100 fails=0` rc0 post-fix/post-cleanup,
preserving PHONEREADY2 audit-verdict tokens unchanged. RELEASE30
PRESENT (§0) adds no delta row: `CHANGED: 0` with `BLOCKER-REFINED: 0`
(its snapshot predates the GUIDE44 fold; a later in-lane check there
already noted the folded tokens in-flight on the phone doc only, no
gate verdict changed either way). Either landing/cleanup after the
snapshot is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by GUIDE44 /
SHAFIX51 / RELEASE30(PRESENT-carried) — PHONEREADY2/RELEASE29/STATUS38
likewise add none, none adds or removes an obsolete
harness) — health sweeps must expect FAIL-by-design for these 4
(OBSOLETE-BY-DESIGN, FAIL-by-design, no edit, rc1 by design):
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

Notes: Obsolete-4 set restated verbatim for v35 health sweeps (carried
from v34/v33/v32/v31/v30 §1a, no change — GUIDE44/SHAFIX51/RELEASE30-PRESENT
add no obsolete and remove none, exact
set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX49 disposition (v28 D28-01) remains FIXED evidence, not an
addition: `scripts/test-hangsynth25.py` FIXED live-guard (GUIDE41 L40
pin → GUIDE42 L40 pin, PASS rc0 in HEALTH46) — that file is not in the
obsolete-4 set, and is not added to the TRIAGE2 fixed-3 set above.
SHAFIX50 disposition (D33-01, carried) likewise FIXED evidence, not an
addition: `scripts/test-hangsynth30.py` FIXED live-guard (GUIDE42 L40 pin →
GUIDE43 L40 pin, PASS rc0 postfix/post-cleanup) — not in the obsolete-4
set, not added to the TRIAGE2 fixed-3 set above.
SHAFIX51 disposition (D35-02) likewise FIXED evidence, not an
addition: `scripts/test-phoneready2.py` FIXED live-guard (post-GUID44
S1/S2 live pins, `RESULT passes=100 fails=0` rc0 postfix/post-cleanup) —
not in the obsolete-4 set, not added to the TRIAGE2 fixed-3 set above.
GUIDE44 row (D35-01) is a §1 runbook-currency-words fact only (§3
blockers/thresholds unchanged in substance, flash STOP unchanged).

Obsolete set updated exact list (v35): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no GUIDE44 file
in set, no SHAFIX51 file in set, no RELEASE30 file in set, no
phoneready2 file in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v34 (`READINESS-CHAIN: PASS-L5`, v34 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. GUIDE44
(D35-01) and SHAFIX51 (D35-02) fold no chain link; RELEASE30 release
form `READINESS-CHAIN: PRESENT-L1-L5` (`CHAIN-STATE-CHANGED: 0`) is the
same FD12BUILD PASS fact in release form.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v34), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D35 rows are runbook/harness-words
facts; RELEASE30 §0 carries the same chain fact unchanged).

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
Flash STOP unchanged if junk dump — dump is junk. Next GO requires
fresh same-session `heimdall detect` positive, `heimdall print-pit >
tmp/phase-flash-pit.txt` rc0, pit-parse rc0, stated `F` next to
`parsed_int`, photo. SHAFIX50 effect on this gate (D33-01, carried):
none — harness live-guard words only (`STOCK-READY.md:40 GUIDE43 L40 verbatim
live` in `test-hangsynth30.py`), gate tokens/thresholds unchanged.

GUIDE44 effect on this gate (D35-01): runbook-currency words only —
`PHONE-READY.md` step 7 S1/S2 now fixed in place at `:48-52` (52 lines,
`SUPPLY-SOURCE-FOUND` present with `CP-PRESENT: NO`/`slot readiness 2/4`,
`AP-PRESENT: YES` meta name); phone steps CURRENT carried; the runbook
working as written is the gate blocking: live dump still 389 B junk, parser rc2
`BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all
candidates, `67108864` count 0 in PHONE correct (symbolic BOOT
form, measured-dump-governs, web PIT is not a device dump). Flash STOP
unchanged; rollback STOP unchanged in substance (CP/CSC files still
absent 2/4 despite supply-words now in PHONE too).
SHAFIX51 effect on this gate (D35-02): none — harness live-guard words
only (`test-phoneready2.py` live pins updated to GUIDE44 measured values,
post-fix `passes=100` rc0); gate tokens/thresholds unchanged.
RELEASE30 §0 effect on this gate: none in substance (`CHANGED: 0`,
`BLOCKER-REFINED: 0`, G3 PIT words carried unchanged, live dump 389 B
junk rc2 restated).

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
GUIDE44 runbook-currency words only, D35-01; SHAFIX51 harness words only, D35-02).

DEVSESS1 specs the session that could close the gate (carried D26-02
one-line sequence: bisect first, Measured dump governs, `F = 4096`
`APPLICABLE-4096` next to `parsed_int`) but runs nothing: Measured dump
governs — spec ≠ measured dump ≠ flash GO, web `67108864` is never a
flash input. WEBSTOCK2/GUIDE43 (D32-01, carried) rollback supply words
only, rollback STOP unchanged in substance, Windows-boot DEVICE-GATE
unchanged: BOOT `67108864` size-GO thresholds all size-GO, flash STOP
pending same-session device print-pit+photo is unchanged by D35-01
(and D35-02/D34-01/D33-01/D33-02/D32-01); no restore/flash step is instructed here.
Carried gate words unchanged in substance here: `PITGATE2-AUDIT.md`
D33-02 — flash STOP unchanged if junk dump; `SUPPLY-SOURCE-FOUND`,
`CP-PRESENT: NO`, `slot readiness 2/4`, `STOP-until-CP/CSC-supplied`,
Odin on Windows only, heimdall #502 `NO-EVIDENCE`,
`STOCK-READY.md:40 GUIDE43 L40 verbatim live`; GUIDE44 D35-01 —
`PHONE-READY.md:48-52` S1/S2 fixed in place, rollback STOP unchanged in
substance (files still absent 2/4), flash STOP unchanged; SHAFIX51
D35-02 — phoneready2 LIVE-GUARD FIXED words only, flash STOP unchanged.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D35-01/D35-02 (GUIDE44 photo fields CURRENT is spec wording only).

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v35 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V35: 4 — order CONFIRMED same as v34 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v35
delta rows are runbook/harness-words facts with boot-cause NONE and
device effect none; they supply no device/photo evidence, so no
residual promotes or demotes. RELEASE30 §0 carries no device
evidence either.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v35 row supplies photo text; GUIDE44 photo fields CURRENT is spec wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v35 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE2 junk-dump naming (D33-02 carried) proves dump words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v35 row adds margin evidence, no rank change without photo.

## 5. Decision tree v35 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v34 §5 / v33 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH34-AUDIT.md` §5:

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
14 leaves unchanged). D35 rows stock no new asset and reword no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (DEVSESS1 §§0-6, DEVSESS2-revalidated + STOCKSESS1/STOCKSESS2-revalidated + WEBSTOCK2/GUIDE43-supply-words + SHAFIX50/PITGATE2-words + PHONEREADY2/GUIDE44-runbook-words + SHAFIX51-harness-words, words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Governing Windows-boot spec is `DEVSESS1-AUDIT.md` §§0-6 (folded
D26-02, carried), re-validated `SPEC-CURRENT` by DEVSESS2 at HEAD
`b6042383062a6455b8b85cbc05b0f2b918824f1a` (D29-01, carried); rollback
spec is `STOCKSESS1-AUDIT.md` §§0-5 (D30-01, carried), re-validated
`SPEC-CURRENT` `STALE: 0` by `STOCKSESS2-AUDIT.md` (D31-01, carried),
with supply-source words from `WEBSTOCK2-AUDIT.md` /
`GUIDE43-AUDIT.md` (D32-01, words only, rollback STOP unchanged in
substance), `SHAFIX50-AUDIT.md` harness-fix words (D33-01, carried),
PITGATE2 dump/parser/gate words (D33-02, carried, live dump 389 B junk,
parser rc2, flash STOP unchanged), `PHONEREADY2-AUDIT.md`
runbook-currency words (D34-01, phone steps CURRENT, stock step 7
`RUNBOOK-STALE` S1/S2 at its freeze), `GUIDE44-AUDIT.md` in-place fold
words (D35-01, `PHONE-READY.md:48-52` S1/S2 fixed, 52 lines kept, flash
STOP unchanged), and `SHAFIX51-AUDIT.md` harness-fix words (D35-02,
`test-phoneready2.py` LIVE-GUARD FIXED `passes=100`, flash STOP
unchanged), per `BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md` /
`PITGATE2-AUDIT.md` / `PHONE-READY.md` (GUIDE44 post-fold form):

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
   carried GUIDE42 census + D32-01 WEBSTOCK2/GUIDE43 supply words +
   D35-01 GUIDE44 step-7 folded form at `PHONE-READY.md:48-52`):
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
   `user download same-package needed` (`need same-package CP+CSC files for 4-slot load`, STOCK-READY L40 carried),
   STOP-until-CP/CSC-supplied (`STOP until supplied`): 4-slot load still
   needs those files on disk, no partial flash, then STOP until a
   re-census confirms `CP-PRESENT: YES` / `CSC-PRESENT: YES`, and the
   CSC-vs-HOME_CSC choice remains the user's. Odin slot assignment
   BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC is the
   `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` map (`No temporal slot order asserted.`, `CSC erases the phone, HOME_CSC keeps your data`), not a
   flash instruction in this sequence. Route: Odin on Windows only;
   heimdall `.lz4` unsupported (issue #502, `NO-EVIDENCE` heimdall AP
   route, no heimdall AP step). Stock session boots no Windows image
   (`no Windows boot attempt in this stock session`) — Windows-boot DEVICE-GATE unchanged flash STOP. STOCKSESS2 re-validation (D31-01),
   WEBSTOCK2+GUIDE43 supply words (D32-01), SHAFIX50 harness fix
   (D33-01, carried), PITGATE2 gate words (D33-02, carried),
   PHONEREADY2 runbook words (D34-01), GUIDE44 in-place fold (D35-01)
   and SHAFIX51 harness fix (D35-02) leave this unchanged:
   `SPEC-CURRENT`, `STALE: 0`, `SUPPLY-SOURCE-FOUND` words only,
   rollback STOP unchanged in substance (STOP-until-CP/CSC-supplied
   still holds until the files are on disk; GUIDE44 S2 naming now
   matches the on-disk `_meta_OS13` AP, CP/CSC absence governs),
   flash STOP unchanged (live dump junk 389 B, parser rc2).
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
   spec-currency words only (`SPEC-CURRENT`, 0 stale); flash STOP
   unchanged. STOCKSESS2 effect on the rollback words in this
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
   STOP unchanged in substance. GUIDE44 effect on this sequence: runbook-currency words only (`PHONE-READY.md:48-52` S1/S2 fixed in place, 52 lines kept, `AP-PRESENT: YES` meta form, `SUPPLY-SOURCE-FOUND` present with CP/CSC still absent 2/4); flash STOP unchanged; rollback STOP unchanged in substance. SHAFIX51 effect on this sequence: harness-words only (`test-phoneready2.py` LIVE-GUARD FIXED, `passes=100` rc0); flash STOP unchanged.

## 7. Harness / seed / logs

- `scripts/test-hangsynth35.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D35 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (D35-01 GUIDE44-PHONE-S1S2-FIXED-INPLACE-52L-FLASH-STOP-UNCHANGED +
  GUIDE44 verdict quoted + S1/S2 fix tokens verbatim (`SUPPLY-SOURCE-FOUND`
  full form, exact CP/CSC/HOME_CSC tokens, `CP-PRESENT: NO`,
  `slot readiness 2/4`, `AP-PRESENT: YES`, `_meta_OS13`,
  `It is present locally now (5853721210 B)`, stale non-meta +
  `It is not present locally yet` removed, `lines <=52 (got 52)`,
  PHONE sha `651c755c…`) + phone rows 1-8, 11 CURRENT tokens + flash STOP
  unchanged (`size=389` + 389 B junk + parser rc2 `BOOT-SIZE-NOT-FOUND` +
  no `parsed_int` + `67108864` count 0 correct form + parser sha
  `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` +
  `APPLICABLE-4096` + `PIT-BOOT-OVERSIZE`); D35-02
  SHAFIX51-LIVE-GUARD-FIXED-PHONEREADY2-100PASS + LIVE-GUARD→FIXED
  verdict quoted (OBSOLETE-BY-DESIGN considered/rejected) + repro
  `passes=85 fails=4` rc1 tokens + fix tokens (`count >=1 (GUIDE44 present)`,
  `AP_NONMETA not in phone`, `AP_META`, post-fix sha `7091c6ea…`) +
  verification `passes=100`/`OVERALL PASS` rc0 tokens),
  RELEASE30 PRESENT-carried §0 tokens (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 0`, `READINESS-CHAIN: PRESENT-L1-L5`),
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
  fixed 3 `test-guide36.py` / `test-guide34.py` /
  `test-photoform4.py`), residual count + rank order (confirm/no-reorder
  vs v34), tree-leaf count statement (`TREE-LEAVES: 14` + DT-01..DT-14
  == 14, DT lines verbatim vs `acpi/HANGSYNTH34-AUDIT.md` §5), §6
  DEVSESS1/DEVSESS2 sequence tokens (Download mode, detect, print-pit,
  pit-parse, bisect-first flash, photo intake, `SPEC-CURRENT`) +
  STOCKSESS1 rollback tokens (2/4, STOP-until-CP/CSC-supplied, Odin on
  Windows only, #502) + STOCKSESS2 tokens (`SPEC-CURRENT`, `STALE: 0`,
  rollback STOP unchanged) + WEBSTOCK2/GUIDE43 tokens
  (`SUPPLY-SOURCE-FOUND`, exact CP token, rollback STOP unchanged in
  substance) + SHAFIX50 tokens (`GUIDE43 L40 verbatim live`, carried) +
  PITGATE2 tokens (`size=389`, `BOOT-SIZE-NOT-FOUND`, parser sha,
  flash STOP unchanged if junk dump, carried) + PHONEREADY2 tokens
  (`RUNBOOK-STALE`, S1/S2 verbatim tokens, rows CURRENT, flash STOP
  unchanged, carried) + GUIDE44 tokens (`PHONE-READY.md:48-52`,
  `651c755c…`, S1/S2 fixed) + SHAFIX51 tokens (`LIVE-GUARD`, `FIXED`,
  `passes=100`), reclaim HOLD one-line
  `DISK-RECLAIM-TOKEN` (§3), live bounded checks (TEST-GUIDE :527-530
  exact lines working file only, no git ops, GUIDE43 + STOCK-READY L40
  fold + 42-line cap, FD12BUILD key tokens if checked, DEVSESS1 tokens,
  DEVSESS2 `SPEC-CURRENT` tokens, STOCKSESS1 tokens, STOCKSESS2 tokens,
  WEBSTOCK2 tokens, GUIDE43 tokens, SHAFIX50 + `test-hangsynth30.py`
  GUIDE43-L40 tokens live (carried), PITGATE2 tokens + live dump stat
  389 B / 0 `Entry #` + parser sha256 match (carried), PHONEREADY2
  landed tokens live (carried), GUIDE44 landed tokens live +
  PHONE-READY post-fold live (52 lines, sha, SUPPLY count 1, stale 0),
  SHAFIX51 landed tokens live + `test-phoneready2.py` post-fix sha
  live, RELEASE30 landed tokens live (carried §0),
  Downloads CP/CSC DXB1 count 0 live).
  No builds, no img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth35/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth35/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth35-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth35.py`,
`logs/phase-hangsynth35-*.log`. No git ops, no builds, no QEMU.
