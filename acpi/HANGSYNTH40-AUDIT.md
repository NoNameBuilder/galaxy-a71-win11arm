# HANGSYNTH40-AUDIT — hang ruled-out registry v40 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no scans >10 MB,
no device ops, no Mu edits, no git ops. Python harness only
(`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth40/` (deleted at
end, verified absent). Logs `logs/phase-hangsynth40-*.log`.
Base: `acpi/HANGSYNTH39-AUDIT.md` PRESENT (54427 B, 632 lines at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2 (D39-01 DEVSESS4 SPEC-CURRENT
0 stale @`99f10af`, D39-02 OUTCOME2 rows MATCH 27/27 narrow `OUTCOME-STALE`),
29 rows DEAD 27 LIVE 2 (registry carried), DEVICE-GATE BOOT `67108864` B
sourced size-GO thresholds all size-GO flash STOP pending same-session
device print-pit+photo, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, thresholds pristine 1488896 /
bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group,
obsolete set exact4 unchanged by DEVSESS4/OUTCOME2/RELEASE34 at v39
(hereafter carried).
This file is a delta vs v39, not a full registry reprint: no v39 verdict
flips on boot-cause; counts carried unchanged.
v40 delta facts: OUTCOME3 LANDED — `OUTCOME-AUDIT.md` re-validated
`OUTCOME-CURRENT`: 0 stale items remain live (both OUTCOME2 narrow stale
items closed by GUIDE46 fold — §0 `PRESENT (landed, 48 lines)` live,
stale `37 lines` count 0, §2 `out/Mu-a71-boot12-fd12.img` row live with
1564672 B + FD12BUILD sha; decision rows R01–R27 intact 27/27,
`67108864` still absent-and-correctly-absent web-only; see §1 D40-01,
prior stale quoted verbatim there); PHOTOREC3 PRESENT at snapshot —
`PHOTO-INTAKE.md` re-validated `PHOTO-CURRENT`: 0 stale tokens in 48-line
form, 2 verbatim MISSING context gaps (no dedicated fd12 §5 field; no
standalone `(A1)` §5 label) do not flip verdict (see §1 D40-02); RELEASE35
PRESENT at snapshot (carried §0, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
`BLOCKER-REFINED: 1` GUIDE46-at-G5 counted once there, no delta row, no
gate flip); boot-cause effect NONE on every row; flash STOP unchanged.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 2
LIVE-RESIDUALS-V40: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked this lane (probe log `logs/phase-hangsynth40-probe.log`):
`OUTCOME3-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (landed, folded §1 D40-01);
`GUIDE46-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (fold source for D40-01);
`PHOTOREC3-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (landed, folded §1 D40-02);
`RELEASE35-AUDIT.md` is PRESENT at snapshot with its tmp scratch ABSENT
= lane cleaned at freeze (carried here §0, no delta row — its verdicts
unchanged, `CHANGED: 0`, `BLOCKER-REFINED: 1`, see table). A landing
or cleanup after the snapshot is a successor-lane recheck, not folded
here; in particular OUTCOME3's verdict is quoted as its snapshot verdict
(§1 D40-01) and PHOTOREC3's two MISSING context gaps are quoted as its
snapshot verdict (§1 D40-02). `BISECT-PROTOCOL.md` at snapshot
is the GUIDE45 post-fix form (37320 B, 543 lines, sha256
`6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`):
`stock AP present (`AP-PRESENT: YES`)` count 1, `AP-PRESENT: YES`
count 1, meta AP name count 1, `locally now (5853721210 B)` count 1,
`stock AP is absent` count 0, `present locally yet` count 0, `Until it
arrives` count 0, non-meta AP name count 0, `67108864` count 0.
`TEST-GUIDE.md` at snapshot still carries the non-meta AP name count 1,
`_meta_OS13` count 0, `stock AP is absent` count 1 (carried context,
outside OUTCOME3/PHOTOREC3 scope). `PHOTO-INTAKE.md` at snapshot is
48 lines (3329 B, sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb`) live.
`OUTCOME-AUDIT.md` live (29778 B, 189 lines): `PRESENT (landed, 48 lines)`
count 1, stale `37 lines` count 0, §2 boot12-fd12 row present,
`67108864` count 0, `DECISION-ROWS: 27` count 1. All §0 siblings except
OUTCOME3/PHOTOREC3 (folded §1) are carried §0. Sibling audits live at
project root (not `acpi/`), except HANGSYNTH39 itself. Live checks
bounded forms only: `lexists`/names + named stat sizes + named-token
reads, no img hash/content read, no scan >10 MB, no git ops.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH39-AUDIT.md` | PRESENT (54427 B, 632 lines) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 2, D39-01 DEVSESS4-SPEC-CURRENT-0-STALE-99F10AF-FLASH-STOP-UNCHANGED, D39-02 OUTCOME2-ROWS-MATCH-27/27-NARROW-STALE-FLASH-STOP-UNCHANGED, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree, obsolete set exact4; DEVICE-GATE BOOT `67108864` size-GO STOP; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; RELEASE34 PRESENT-carried §0 there (now RELEASE35 PRESENT-carried here) |
| `OUTCOME3-AUDIT.md` (sibling, root) | PRESENT (6277 B, 79 lines) at snapshot (`scripts/test-outcome3.py` PRESENT 4910 B, `logs/phase-outcome3-*` count 5, `tmp/phase-outcome3` ABSENT = lane cleaned, snapshot-or-absent): verdict folded §1 D40-01 — "`OUTCOME-CURRENT`: 0 stale items remain in `OUTCOME-AUDIT.md` live"; both OUTCOME2 narrow stale items resolved by GUIDE46 fold (§0 48-line token live, §2 boot12-fd12 row live); `GUIDE46-AUDIT.md` itself PRESENT (4518 B, 80 lines, `scripts/test-guide46.py` PRESENT 3702 B, `logs/phase-guide46-*` count 9, `tmp/phase-guide46` ABSENT) as the fold source inside D40-01 |
| `PHOTOREC3-AUDIT.md` (sibling, root) | PRESENT (11387 B, 100 lines) at snapshot (`scripts/test-photorec3.py` PRESENT 6080 B, `logs/phase-photorec3-*` count 5, `tmp/phase-photorec3` ABSENT = lane cleaned at freeze, snapshot-or-absent): verdict folded §1 D40-02 — "`PHOTO-CURRENT`: 0 stale tokens in `PHOTO-INTAKE.md` live (48 lines)"; 2 verbatim MISSING context gaps (no dedicated fd12 §5 field; no standalone `(A1)` §5 label) do not flip verdict; supplies form words only, no device photo |
| `RELEASE35-AUDIT.md` (sibling, root) | PRESENT (36701 B, 322 lines) at snapshot (`scripts/test-release35.py` PRESENT 26147 B, `logs/phase-release35-*` count 5, `tmp/phase-release35` ABSENT = lane cleaned, snapshot-or-absent) — carried here §0, no delta row: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0`; GUIDE46 fold counted once at its G5 there (`BLOCKER-REFINED: 1`), not re-counted here; folds no hang-registry gate flip, boot-cause NONE |

## 1. Delta table vs v39

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v39; the v40 delta rows add no v39 registry row,
so carried counts above do not change. Every row states boot-cause
effect explicitly: NONE on every row; OUTCOME3/GUIDE46 effect is closure
words only (D40-01, `OUTCOME-CURRENT` 0 stale, prior OUTCOME2 stale
items quoted resolved, flash STOP unchanged); PHOTOREC3 effect is
photo-form words only (D40-02, `PHOTO-CURRENT` 0 stale, 2 MISSING
context gaps quoted, flash STOP unchanged); residuals/tree NO-CHANGE
on every row; harness/device effect per row. RELEASE35 (PRESENT §0)
adds no delta row: RELEASE35 gate verdicts are unchanged (`CHANGED: 0`),
its sole refinement `BLOCKER-REFINED: 1` is the GUIDE46 edited-doc
subform counted once at RELEASE35 G5 (D40-01 here is the hang-registry
closure words for the same fold, not a second gate count).

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D40-01 | OUTCOME3 revalidation of OUTCOME-AUDIT.md post-GUIDE46 fold (closure words only, flash STOP unchanged) | OUTCOME2 `OUTCOME-STALE` narrow (D39-02, carried): decision rows R01–R27 MATCH 27/27 live BISECT/PHOTO but §0 snapshot PHOTO "37 lines" vs live 48 and §2 asset-gate missing `out/Mu-a71-boot12-fd12.img` row at its snapshot | OUTCOME3-OUTCOME-CURRENT-0-STALE-GUIDE46-CLOSED-FLASH-STOP-UNCHANGED | `OUTCOME3-AUDIT.md` PRESENT (6277 B at snapshot, `scripts/test-outcome3.py` PRESENT 4910 B, `logs/phase-outcome3-*` count 5, `tmp/phase-outcome3` ABSENT = lane cleaned, snapshot-or-absent): verdict quoted — "`OUTCOME-CURRENT`: 0 stale items remain in `OUTCOME-AUDIT.md` live. Both OUTCOME2 narrow stale items are resolved by the GUIDE46 fold (§0 48-line token live, §2 boot12-fd12 row live); decision rows R01–R27 intact (27/27); `67108864` still absent-and-correctly-absent (web-only candidate, no dump claim in OUTCOME)"; GUIDE46 fold source quoted there (`GUIDE46-AUDIT.md` PRESENT 4518 B, `scripts/test-guide46.py` PRESENT 3702 B, `logs/phase-guide46-*` count 9, `tmp/phase-guide46` ABSENT): ONLY edited source `OUTCOME-AUDIT.md` in-place, 1 line modified (§0) + 1 line added (§2 row) only, NO decision-row R01–R27 changes (`DECISION-ROWS: 27` == R-row count 27, `AMBIGUITY-ROWS: 8`, `NOFLASH-ROWS: 6` live there), gates preserved (§2 gate rule, oversize-flag wording, pit-parse `img size must be ≤ BOOT size else STOP` untouched), `67108864` NOT added (web-only, no dump claim invented); stale quoted if any: prior STALE 1 — "`PHOTO-INTAKE.md` \| PRESENT (landed, 37 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source" → live `OUTCOME-AUDIT.md:52` "`PRESENT (landed, 48 lines)`" count 1, `37 lines` count 0 live, PHOTO live 48 lines; prior MISSING 2 — "`OUTCOME-AUDIT.md` §2 gate table `:131-141` lists 9 imgs (bisect..r09rev)" with no `out/Mu-a71-boot12-fd12.img` §2 row → live row `OUTCOME-AUDIT.md:142` "\| `out/Mu-a71-boot12-fd12.img` \| 1564672 \| `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` \| ⚠ oversize-flag (>1533952 B, fit NOT claimed); Stage 3 late flash candidate, device-gated; pit gate still required \|" (full sha + 1564672 B match FD12BUILD lines 18-20/200, R27 short token `5b82dc20…ae5db15` live at `:107`); context carried not stale: `67108864` 0× OUTCOME/BISECT/PHOTO live (web candidate in DEVSESS4/BISECT3 only, correctly absent), PHOTO no FD12 §5 field / BISECT Stage-3 no FD12 row = live-source gap not row stale (see D40-02 for PHOTO side); OUTCOME3/GUIDE46 effect closure words only, boot-cause NONE; harness effect: no harness edited by OUTCOME3 (`scripts/test-outcome3.py` added by that lane, corroborates D40-01; `scripts/test-guide46.py` added by GUIDE46 lane), no obsolete-4/fixed-3 addition (§1a) — `test-outcome3.py` is not `scripts/test-outcome4.py` in the obsolete-4 set; device-gate effect: none in substance — flash STOP unchanged same junk-dump grounds (`size=389`, `BOOT-SIZE-NOT-FOUND` rc2, no `parsed_int`, `BOOT_bytes` unknown → STOP, `67108864` size-GO only, measured pit-parse ≤ governs; §2 fd12 row restates L5 asset, pit gate still required, not a flash GO); device effect: none |
| D40-02 | PHOTOREC3 revalidation of PHOTO-INTAKE.md form vs live BISECT/OUTCOME/DEVSESS (photo-form words only, flash STOP unchanged) | PHOTO form carried from PHOTOFORM4-era folds with OUTCOME §0 snapshot then stale ("37 lines" D39-02) and no PHOTO-vs-live-BISECT/OUTCOME/DEVSESS revalidation verdict since GUIDE46/OUTCOME3 | PHOTOREC3-PHOTO-CURRENT-0-STALE-2-MISSING-CONTEXT-FLASH-STOP-UNCHANGED | `PHOTOREC3-AUDIT.md` PRESENT (11387 B at snapshot, `scripts/test-photorec3.py` PRESENT 6080 B, `logs/phase-photorec3-*` count 5, `tmp/phase-photorec3` ABSENT = lane cleaned at freeze, snapshot-or-absent): verdict quoted — "`PHOTO-CURRENT`: 0 stale tokens in `PHOTO-INTAKE.md` live (48 lines); every §1–§5 field token matches live BISECT Stage 1/1.5/2/3, OUTCOME R22/R25–R27, DEVSESS4 rows 29–32, and the PITGATE2 STOP gate"; live form tokens there: §1 PIT gate `BOOT-SIZE-NOT-FOUND` + "img size ≤ BOOT size checked: yes/no/not-checked — if no, STOP" MATCH PITGATE2 STOP rc2, §2 `MemoryBaseAddress=` / `Exception at` discriminator lines verbatim (1-line SEC era; ~47-line DXE era), §3/§4 FD2 A/B/C/D branches + next steps MATCH BISECT, §5 A1a/A1b/A2/B1/B2 sub-branches + R08→R11→R09 rows live; stale quoted if any: NO STALE item live against `PHOTO-INTAKE.md` there; MISSING 1 — dedicated fd12 §5 field verbatim absent: `PHOTO-INTAKE.md` 0× `fd12` / 0× `boot12-fd12` live while `BISECT-PROTOCOL.md:26` `3-FD12` row and `OUTCOME-AUDIT.md:107` R27 "(FD12 outcome by last line — pass / same-ASSERT / different→(C))" … "boot12-fd12 branches words-only, no next asset named" live — context not stale (generic §1/§2/§3 fields record an fd12 flash per R27 "state §2 fields per branch", no §5 next-step pointer to fill); MISSING 2 — standalone `(A1)` §5 label verbatim absent: PHOTO §5 carries `(A2)`/`(A1a)`/`(A1b)` but no standalone `(A1)` field vs `BISECT-PROTOCOL.md:295` "(A1) Pristine passes DxeCore lines" — composite not stale (DEVSESS4 row 30 ruled MATCH, `SPEC-CURRENT`); context only: BISECT Stage-2 `(D-later)`/`(D-different)` have no §3 tick of their own, recorded via §3 (B)/(C) + §4 map-by-last-line; `67108864` 0× in PHOTO live correctly absent (web candidate only); PHOTOREC3 effect photo-form words only, boot-cause NONE — no device photo supplied, residual rank 1 unchanged (§4); harness effect: no harness edited by PHOTOREC3 (`scripts/test-photorec3.py` added by that lane, corroborates D40-02), no obsolete-4/fixed-3 addition (§1a); device-gate effect: none in substance — flash STOP unchanged (PITGATE2 dump 389 B junk rc2, `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, measured-dump-governs; form revalidation is spec wording only); device effect: none |

Notes: OUTCOME3/GUIDE46 (D40-01) closes exactly the two OUTCOME2 narrow
stale items quoted at D39-02: the GUIDE46 in-place fold changed only
the §0 count token (37→48) and added the §2 fd12 row, touching no
decision row and no gate; `OUTCOME-CURRENT` is therefore a closure
verdict, not a decision change. The `67108864` absence stays correctly
absent (web-only, never a GO) and the PHOTO/BISECT FD12-field gap stays
a context note (ruled on the PHOTO side at D40-02). PHOTOREC3 (D40-02)
re-validates the 48-line PHOTO form field-by-field against live
BISECT/OUTCOME/DEVSESS4/PITGATE2: `PHOTO-CURRENT` with 0 stale, and its
two MISSING items (fd12 §5 field, standalone `(A1)` label) are
classified context/composite there — neither supplies photo text, so
residual rank 1 is unchanged despite the CURRENT form verdict.
Neither lane supplies device/photo evidence. Flash STOP unchanged on
every row (junk dump governs, not doc/harness wording) and rollback
STOP unchanged in substance (CP/CSC files still absent 2/4).
RELEASE35 PRESENT (§0) adds no delta row: `CHANGED: 0` with
`BLOCKER-REFINED: 1` counted once at its G5 for the GUIDE46 edited-doc
fold (same fold as D40-01 closure words here; counted once per registry,
not re-counted as a gate flip). Either landing/cleanup after the
snapshot is a successor-lane recheck.

## 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by OUTCOME3 /
GUIDE46 / PHOTOREC3 / RELEASE35(PRESENT-carried) — DEVSESS4 / OUTCOME2 /
RELEASE34 / BISECT3 / SHAFIX52 / SHAFIX53 / RELEASE33 likewise add none, none adds or removes an obsolete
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

Notes: Obsolete-4 set restated verbatim for v40 health sweeps (carried
from v39/v38/v37/v36/v35/v34/v33/v32/v31/v30 §1a, no change — OUTCOME3 /
GUIDE46 / PHOTOREC3 / RELEASE35-PRESENT add no obsolete and remove none,
exact set only):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX52 disposition (D38-02, carried) is FIXED evidence, not an
addition: `scripts/test-bisectproto.py` LIVE-GUARD FIXED
(`passes=53 fails=0` rc0) — not in the obsolete-4 set, not added to
the TRIAGE2 fixed-3 set above. SHAFIX53 disposition (D38-03, carried)
is NO-EDIT evidence, not an addition: `scripts/test-status41.py`
ALREADY-RESOLVED rc0 untouched — not in the obsolete-4 set, not added
to the fixed-3 set. DEVSESS4 disposition (D39-01, carried) likewise
adds no harness to either set (`scripts/test-devsess4.py` is its own
lane corroboration, spec words only). OUTCOME2 disposition (D39-02,
carried) likewise adds no harness to either set (`scripts/test-outcome2.py`
is its own lane corroboration; it is not `scripts/test-outcome4.py`
in the obsolete-4 set, which stays exact4). OUTCOME3/GUIDE46
disposition (D40-01) likewise adds no harness to either set
(`scripts/test-outcome3.py` / `scripts/test-guide46.py` are their own
lane corroborations, closure words only; neither is in the obsolete-4
set). PHOTOREC3 disposition (D40-02) likewise adds no harness to
either set (`scripts/test-photorec3.py` is its own lane
corroboration, form words only). Obsolete set updated exact list
(v40): `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` (exact 4, no
OUTCOME3 file in set, no GUIDE46 file in set, no PHOTOREC3 file in
set, no RELEASE35 file in set, no DEVSESS4 file in set, no OUTCOME2
file in set, no RELEASE34 file in set, no BISECT3 file in set, no
SHAFIX52 file in set, no SHAFIX53 file in set, no RELEASE33 file in
set, no GUIDE45 file in set) — unchanged by OUTCOME3 / GUIDE46 /
PHOTOREC3 / RELEASE35.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v39 (`READINESS-CHAIN: PASS-L5`, v39 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. OUTCOME3/GUIDE46 (D40-01, closure words only —
the §2 fd12 row restates the L5 asset in OUTCOME only) and PHOTOREC3
(D40-02, photo-form words only) fold no chain link; DEVSESS4
(D39-01, carried), OUTCOME2 (D39-02, carried), BISECT3 (D38-01,
carried), SHAFIX52 (D38-02, carried) and SHAFIX53 (D38-03, carried)
likewise; RELEASE35 release form
`READINESS-CHAIN: PRESENT-L1-L5` (`CHAIN-STATE-CHANGED: 0`) is the
same FD12BUILD PASS fact in release form, as was RELEASE34's.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v39), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D40 rows are closure/photo-form words
facts; RELEASE35 §0 carries the same chain fact unchanged).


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
D40-01; PHOTOREC3 form words only, D40-02).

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

## 4. Live residuals v40 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V40: 4 — order CONFIRMED same as v39 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. The v40
delta rows are closure/photo-form words facts with boot-cause NONE
and device effect none; they supply no device/photo evidence, so no
residual promotes or demotes. RELEASE35 §0 carries no device evidence
either. PHOTOREC3's `PHOTO-CURRENT` verdict re-validates the blank
form only — no photo text is supplied by it — so residual rank 1 is
unchanged; OUTCOME3/GUIDE46 closure is doc-snapshot words, also not
photo evidence.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v40 row supplies photo text; PHOTOREC3 §1–§5 form-field MATCHes and OUTCOME3/GUIDE46 closure quotes are spec wording only, still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v40 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: PITGATE2 junk-dump naming (D33-02 carried) proves dump words only; OUTCOME3/PHOTOREC3 dispositions prove closure/form words only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v40 row adds margin evidence, no rank change without photo.

## 5. Decision tree v40 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v39 §5 / v38 §5 (DT-01..DT-14 carried, no leaf added/removed/reworded). Leaf text below verbatim from `acpi/HANGSYNTH39-AUDIT.md` §5 (OUTCOME3 D40-01 rows intact, PHOTOREC3 D40-02 form CURRENT, no leaf reworded; GUIDE46 §2/PHOTO snapshot closure items are not DT-10 spec tokens, PHOTOREC3 MISSING fd12/(A1) context gaps reword no leaf):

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
14 leaves unchanged). D40 rows stock no new asset and reword no leaf;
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

## 7. Harness / seed / logs

- `scripts/test-hangsynth40.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (2) + sequential D40 numbering, old/new
  verdict pairs, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (D40-01 OUTCOME3 `OUTCOME-CURRENT` 0 stale +
  GUIDE46 closure + "37 lines" stale quoted resolved + §2 fd12-row
  MISSING quoted now live at `:142` + `DECISION-ROWS: 27` +
  `67108864` absent-and-correctly-absent; D40-02 PHOTOREC3
  `PHOTO-CURRENT` 0 stale + 48 lines + MISSING fd12 §5 field quoted +
  MISSING standalone `(A1)` label quoted),
  RELEASE35 PRESENT-carried §0 tokens (`PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`,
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
  OUTCOME3/GUIDE46 closure + PHOTOREC3 form are evidence in §1a, not
  additions to either set), residual count + rank order
  (confirm/no-reorder vs v39), tree-leaf count statement
  (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH39-AUDIT.md` §5), §6 DEVSESS1/DEVSESS2/DEVSESS3/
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
  PHONEREADY3 tokens (`RUNBOOK-CURRENT`, `STALE list: empty`) +
  GUIDE45 tokens (`AP-PRESENT: YES` form, 543 lines, TEST-GUIDE
  context carried) + BISECT3/SHAFIX52/SHAFIX53 tokens (`SPEC-CURRENT`
  0 stale, passes=53, ALREADY-RESOLVED NO EDIT) + OUTCOME2 tokens
  (R01–R27 MATCH 27/27, `DECISION-ROWS: 27`, narrow `OUTCOME-STALE`,
  carried) + OUTCOME3/GUIDE46 tokens (`OUTCOME-CURRENT`,
  `PRESENT (landed, 48 lines)`, §2 fd12 row) + PHOTOREC3 tokens
  (`PHOTO-CURRENT`, MISSING fd12 §5 / `(A1)` context),
  reclaim HOLD one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks
  (BISECT post-GUIDE45 form: 543 lines, AP-PRESENT: YES count 1, meta
  count 1, stale 0 each, gate line present, `67108864` count 0;
  TEST-GUIDE non-meta carried; PHOTO-INTAKE 48 lines; DEVSESS3
  context-flag tokens live; DEVSESS4 landed tokens live +
  `test-devsess4.py` present; OUTCOME2 landed tokens live +
  `test-outcome2.py` present (carried); OUTCOME3 landed tokens live
  (`OUTCOME-CURRENT`) + `test-outcome3.py` present; GUIDE46 landed
  tokens live + `test-guide46.py` present; PHOTOREC3 landed tokens
  live (`PHOTO-CURRENT`) + `test-photorec3.py` present; OUTCOME live
  GUIDE46 fold tokens (`PRESENT (landed, 48 lines)` 1, `37 lines` 0,
  §2 fd12 row sha, `67108864` 0, `DECISION-ROWS: 27`); PHONE-READY
  post-fold live (52 lines, sha, SUPPLY count 1, stale 0); RELEASE35
  landed tokens live (carried §0); PIT dump stat 389 B / 0 `Entry #` +
  parser sha256 match, Downloads CP/CSC DXB1 count 0 live). No builds,
  no img hashing, no scans >10 MB, no git.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth40/`, flips
  token `PASS-L5` → `PASS-L9` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth40/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth40-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth40.py`,
`logs/phase-hangsynth40-*.log`. No git ops, no builds, no QEMU.
