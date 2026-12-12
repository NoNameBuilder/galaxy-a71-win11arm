# HANGSYNTH22-AUDIT — hang ruled-out registry v22 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits. Git read-only `rev-parse`/`show`/`log` only. Python harness
only (`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth22/`
(deleted at end, verified absent). Logs `logs/phase-hangsynth22-*.log`.
Base: `acpi/HANGSYNTH21-AUDIT.md` PRESENT (29382 B): `READINESS-CHAIN: PASS-L5`,
GUIDE40 `TEST-GUIDE.md:527-530` `APPLICABLE-4096` fold live (snapshot-or-absent
then landed at recheck), WEBPIT3 DEVICE-GATE BOOT `67108864` B sourced
(`16384×4096`, type8 UFS), thresholds all size-GO, flash STOP pending
same-session device print-pit, RELEASE19 `PASS: 0 BLOCKED: 7` / `CHANGED: 0`,
29 rows DEAD 27 LIVE 2, 4 residuals ranked unmodelled > EL3 > corruption >
joint memmap, 14-leaf tree DT-01..DT-14, DEVICE-GATE blockers PIT dump +
photo, thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group.
This file is a delta vs v21, not a full registry reprint: no v21 verdict
flips on boot-cause; counts carried unchanged.
v22 delta facts: GUIDE40 committed@HEAD verified via `git show` token
(`HEAD:TEST-GUIDE.md:527-530` verbatim, commit `a26d8df`), HEALTH36
`PASS: 8 FAIL-STATE: 4` with all 4 fails GUIDE40-edge, SHAFIX47 landed
FIXED for `test-guide39.py` + `test-safety1.py` (census 204, not
OBSOLETE-BY-DESIGN), SHAFIX48 ABSENT at snapshot (no disposition token
found, no new obsolete), PUSH102 landed commit `a26d8df`; boot-cause
effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 5
LIVE-RESIDUALS-V22: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:13:05+02:00 this lane
(`logs/phase-hangsynth22-snapshot.log`). Earlier snapshot at 02:11:57
had `SHAFIX47-AUDIT.md` + `PUSH102-AUDIT.md` ABSENT; both landed by the
02:12:52–02:13:05 recheck and are folded below as snapshot-or-absent
(absent at first snapshot, landed at recheck). A sibling landing after
02:13:05 is a successor-lane recheck, not folded here. Sibling audits
live at project root (not `acpi/`), except HANGSYNTH21 itself. Live
checks bounded forms only: `lexists`/names + named stat sizes + `git
rev-parse`/`git show` tokens, no img hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH21-AUDIT.md` | PRESENT (29382 B) at snapshot: `READINESS-CHAIN: PASS-L5`, D21-01 GUIDE40 fold live `TEST-GUIDE.md:527-530` (audit snapshot-or-absent then landed at its recheck), D21-02 WEBPIT3 DEVICE-GATE BOOT `67108864` B sourced size-GO STOP pending dump, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group; blockers PIT dump absent + photo absent |
| `GUIDE40-AUDIT.md` (sibling, root) | PRESENT (3864 B) at snapshot (`tmp/phase-guide40` ABSENT = lane cleaned): LANDED, committed@HEAD — `git show HEAD:GUIDE40-AUDIT.md` rc0 with `APPLICABLE-4096` token, folded §1 D22-01 |
| `HEALTH36-AUDIT.md` (sibling, root) | PRESENT (14557 B) at snapshot: LANDED, folded §1 D22-02 — `PASS: 8`, `FAIL-STATE: 4`, `TOTAL: 12`; 4 GUIDE40-edge FAILs `test-guide39.py` / `test-safety1.py` / `test-status22.py` / `test-hangsynth20.py`; SHAFIX47 then in flight there |
| `SHAFIX47-AUDIT.md` (sibling, root) | ABSENT at 02:11:57 snapshot, PRESENT at 02:13:05 recheck (7305 B, `tmp/phase-shafix47` ABSENT = lane cleaned; no `scripts/test-shafix47.py`, edits are to existing harnesses): LANDED, folded §1 D22-03 — `test-guide39.py` FIXED live-guard (not OBSOLETE-BY-DESIGN) + `test-safety1.py` census 204 FIXED, both PASS rc0 there |
| `SHAFIX48-AUDIT.md` (sibling, root) | ABSENT at snapshot (audit ABSENT, `scripts/test-shafix48.py` ABSENT, `tmp/phase-shafix48` PRESENT = lane in flight): no disposition token found as found, folded §1 D22-04 as snapshot-or-absent; no new obsolete from SHAFIX48 |
| `PUSH102-AUDIT.md` (sibling, root) | ABSENT at 02:11:57 snapshot, PRESENT at 02:13:05 recheck (6039 B, `scripts/test-push102.py` PRESENT 9757 B, `tmp/phase-push102` ABSENT = lane cleaned): LANDED, folded §1 D22-05 — commit `a26d8dfe18f47f12c175bfd148b911990c722da1` 13 files, `GUIDE40-AUDIT.md` + `TEST-GUIDE.md` in HEAD tree |

## 1. Delta table vs v21

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v21; v22 delta rows are sibling-landed/absent rows
and add no v21 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
GUIDE40@HEAD effect is commit-state only for the already-folded
`APPLICABLE-4096` guide block with DEVICE-GATE rule unchanged (D22-01);
HEALTH36 effect is harness-state only (D22-02); SHAFIX47 effect is
harness-fix state only, 2 of the 4 HEALTH36 GUIDE40-edge FAILs (§1a
note); SHAFIX48 absent = no disposition (D22-04); PUSH102 effect is
commit/push state only (D22-05); residuals/tree NO-CHANGE on every row;
harness/device effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D22-01 | GUIDE40 committed@HEAD (TEST-GUIDE applicable-4096) | GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED (v21 D21-01; living fold verified live, audit snapshot-or-absent then landed, no @HEAD commit verdict) | GUIDE40-COMMITTED-AT-HEAD-TESTGUIDE527-530-APPLICABLE4096-GATE-STOP-UNCHANGED | `GUIDE40-AUDIT.md` PRESENT (3864 B, `tmp/phase-guide40` ABSENT = lane cleaned): committed@HEAD verified read-only this lane — `git rev-parse HEAD` = `a26d8dfe18f47f12c175bfd148b911990c722da1` at snapshot, `git show HEAD:TEST-GUIDE.md` rc0 lines 527-530 verbatim (`:527` WEBPIT1/WEBPIT2/WEBPIT3 `16384` blocks, `:528` `APPLICABLE-4096` type8 UFS sourced, `:529` `BOOT_bytes=67108864 (16384×4096=67108864 B)` rejected `8388608`, `:530` flash STOP print-pit token), `git show HEAD:GUIDE40-AUDIT.md` rc0 `APPLICABLE-4096` token present, `git log -1 -- TEST-GUIDE.md` = `a26d8df work: guide40 applicable-4096 TEST-GUIDE, webpit3 BOOT 67108864, release19, health35, tmpimage9, push101 record`; working-tree TEST-GUIDE/GUIDE40 clean vs HEAD at snapshot; BOOT size `67108864` B sourced, thresholds all size-GO; boot-cause NONE; harness effect: @HEAD tokens asserted live here via `git show` (`67108864` token, `APPLICABLE-4096` token, TEST-GUIDE :527-530 exact lines at HEAD), no GUIDE40 harness edited by this row; device-gate effect: none on gate rule — committed guide carries sourced BOOT size + STOP words, gate still STOP pending same-session device print-pit + photo, web ≠ on-device dump; device effect: none |
| D22-02 | HEALTH36 landed (4 GUIDE40-edge FAILs) | — (no HEALTH36 in v21; GUIDE40 fold carried live, edge FAILs predicted only) | HEALTH36-PASS8-FAILSTATE4-GUIDE40EDGE | `HEALTH36-AUDIT.md` PRESENT (14557 B): `PASS: 8`, `FAIL-STATE: 4`, `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`; FAIL harnesses (4): `scripts/test-guide39.py` rc1 7 fails/16 (stale both-factor tokens), `scripts/test-safety1.py` rc1 7 fails/43 (census total=204 vs 205, TEST-GUIDE 86 vs 87), `scripts/test-status22.py` rc1 4 fails (`16384×512=8388608` + `size-GO under BOTH factors` gone), `scripts/test-hangsynth20.py` rc1 3 fails (TEST-GUIDE :527/:528/:529 exact lines changed, :530 unchanged PASS); all 4 share GUIDE40 `APPLICABLE-4096` fold at `TEST-GUIDE.md:527-530` as root cause, zero TRANSIENT-RACE/ENV there; `FAIL harnesses (4): scripts/test-guide39.py, scripts/test-safety1.py, scripts/test-status22.py, scripts/test-hangsynth20.py`; boot-cause NONE; harness effect: HEALTH36 count/FAIL tokens asserted live, no HEALTH36 harness edited by this row, SHAFIX follow-up state is D22-03/D22-04, not re-counted here; device-gate effect: none — harness-state only, §3 blockers/thresholds unchanged; device effect: none |
| D22-03 | SHAFIX47 disposition (guide39+safety1) | — (no SHAFIX47 in v21; GUIDE40 predicted safety1 rc1 + guide39 rc1, SHAFIX follow-up needed) | SHAFIX47-FIXED-GUIDE39-SAFETY1-CENSUS204-NOT-OBSOLETE | `SHAFIX47-AUDIT.md` ABSENT at 02:11:57 snapshot, PRESENT at 02:13:05 recheck (7305 B, `tmp/phase-shafix47` ABSENT = lane cleaned, no `scripts/test-shafix47.py` — edits to existing harnesses, snapshot-or-absent): disposition tokens as found — `## guide39 disposition — FIXED (live-guard, not OBSOLETE-BY-DESIGN)` (live TEST-GUIDE guard, tokens updated to GUIDE40 `APPLICABLE-4096`/`BOOT_bytes=67108864`, 16 checks preserved, PASS rc0 0 failures/16), `scripts/test-safety1.py` census refresh to measured `Census total: 204 lines` / `SAFE-CONSISTENT: 204` / `TEST-GUIDE.md: 86 token lines` / split 204/0/0 (PASS rc0 0 failures/43, ungated [] + `CONTRADICTION: 0` preserved); repro pre-fix was exactly the HEALTH36 D22-02 guide39/safety1 FAILs (7/16, 7/43); remaining HEALTH36 edges `test-status22.py` + `test-hangsynth20.py` are NOT in SHAFIX47 scope, no disposition token for them there; boot-cause NONE; harness effect: FIXED tokens asserted live here (`FIXED (live-guard, not OBSOLETE-BY-DESIGN)`, `Census total: 204 lines`, PASS rc0 counts), no SHAFIX47 harness edited by this row; device-gate effect: none — harness census/guard fix only, GUIDE40 fold + §3 gate unchanged; device effect: none |
| D22-04 | SHAFIX48 disposition | — (no SHAFIX48 in v21) | SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN | `SHAFIX48-AUDIT.md` ABSENT at snapshot (`scripts/test-shafix48.py` ABSENT, `tmp/phase-shafix48` PRESENT = lane in flight, snapshot-or-absent): no fixed token and no obsolete token found as found — disposition is ABSENT/no-token, not FIXED and not OBSOLETE-BY-DESIGN; therefore NO new obsolete added by SHAFIX48 at snapshot, §1a obsolete set unchanged exact4; pending scope (status22/hangsynth20 edges from D22-02) is successor-lane recheck, not claimed here; boot-cause NONE; harness effect: absent-state tokens asserted live here (`SHAFIX48-AUDIT.md` ABSENT, `scripts/test-shafix48.py` ABSENT at snapshot print), no SHAFIX48 harness edited or classified by this row; device-gate effect: none — no SHAFIX48 fact touches gate words; device effect: none |
| D22-05 | PUSH102 landed (commit a26d8df) | — (no PUSH102 in v21; PUSH101 record folded in a26d8df subject at HEAD) | PUSH102-LANDED-COMMIT-A26D8DF-13FILES-GUIDE40-IN-HEAD | `PUSH102-AUDIT.md` ABSENT at 02:11:57 snapshot, PRESENT at 02:13:05 recheck (6039 B, `scripts/test-push102.py` PRESENT 9757 B, `tmp/phase-push102` ABSENT = lane cleaned, snapshot-or-absent): commit `a26d8dfe18f47f12c175bfd148b911990c722da1` parent `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`, 13 files / 166750 B, subject `work: guide40 applicable-4096 TEST-GUIDE, webpit3 BOOT 67108864, release19, health35, tmpimage9, push101 record`, push `c33cb63..a26d8df main -> main` rc0, remote==HEAD there; `GUIDE40-AUDIT.md` + `scripts/test-guide40.py` + `TEST-GUIDE.md` among the 13 in commit+HEAD tree (corroborates D22-01 @HEAD), SHAFIX47/safety1/guide39 + HANGSYNTH21/HEALTH36 lane files explicitly NOT in that diff; boot-cause NONE; harness effect: PUSH102 commit tokens asserted live here (`a26d8dfe18f47f12c175bfd148b911990c722da1`, `166750`, 13-file token), no PUSH102 harness edited by this row; device-gate effect: none — commit/push state only, §3 gate unchanged; device effect: none |

Notes: v21 folded GUIDE40 as a living-guide fold with the audit itself
snapshot-or-absent at its snapshot then landed at recheck, and no @HEAD
commit verdict. v22 settles that: GUIDE40 is committed@HEAD at
`a26d8df` — `git show HEAD:TEST-GUIDE.md:527-530` carries the sourced
BOOT size `67108864` B (`16384×4096`, type8 UFS) with the 512 B candidate
noted rejected, thresholds all size-GO. That commit moves no threshold
and unlocks no flash: STOP pending same-session device print-pit + photo
unchanged, web ≠ on-device dump. HEALTH36 measured the 4 GUIDE40 edges;
SHAFIX47 then FIXED 2 of them (guide39 live-guard, safety1 census 204) —
explicitly not OBSOLETE-BY-DESIGN — leaving status22 + hangsynth20 with
no disposition token found at snapshot. SHAFIX48 was in flight (tmp
present, audit/harness absent), so it adds no fixed/obsolete disposition
and no new obsolete. PUSH102 is the commit that put GUIDE40 @HEAD.
A SHAFIX48 (or later) landing after 02:13:05 is a successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4) — health sweeps must expect FAIL-by-design for
these 4 (OBSOLETE-BY-DESIGN, FAIL-by-design, no edit, rc1 by design):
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

Notes: Obsolete-4 set restated verbatim for v22 health sweeps (carried
from v21 §1a, no change): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` — expect FAIL-by-design (rc1 by design, no
edit), `OBSOLETE-BY-DESIGN`. No new obsolete from SHAFIX48 (D22-04:
SHAFIX48 ABSENT at snapshot, no disposition token found). SHAFIX47
dispositions (D22-03) are delta-row facts, separate from this TRIAGE2
table: `test-guide39.py` + `test-safety1.py` FIXED per SHAFIX47
(live-guard / census 204, PASS rc0 there), neither added to nor removed
from the exact fixed-3 / obsolete-4 sets above.
GUIDE40@HEAD/HEALTH36/SHAFIX47/SHAFIX48/PUSH102 rows (D22-01..D22-05)
are §3 gate/guide/harness facts only: §3 blockers unchanged.

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v21 (`READINESS-CHAIN: PASS-L5`, v21 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence.

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v21), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D22 rows are guide/harness/commit
facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v21 + committed GUIDE40 fold
at HEAD (D22-01); this lane flashes nothing. PASS-L5 (§2) is build
readiness only, asset only, not a fix, no device evidence. Device-gate
blockers (both open, tokens): PIT dump absent on host (`no PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit
UNKNOWN) and photo absent (`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion, `PITGATE1-AUDIT.md` §1.1); GO iff
`BOOT_bytes ≥ img_size`; `F` unstated/unclear → STOP — do not flash on
an unstated conversion. Exit-2 fallback: `BOOT-SIZE-NOT-FOUND` exit 2,
`Exit: 0 found, 2 not found`; eyeball alone does not unlock a flash —
GO needs fresh same-session capture, print-pit rc 0, pit-parse rc 0,
stated `F` next to `parsed_int`.

DEVICE-GATE restated: BOOT `67108864` size-GO all, flash STOP pending
device print-pit+photo. Thresholds carried unchanged (one line each):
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

GUIDE40@HEAD effect on this gate (D22-01): `git show HEAD:TEST-GUIDE.md:527-530`
verbatim — "Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT
`16384` blocks (wrong-device SM-A716 excluded)." / "`APPLICABLE-4096`
(type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1
BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864 (16384×4096=67108864
B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not
applicable." / "Flash gate STOP pending same-session device print-pit:
`heimdall print-pit > tmp/phase-flash-pit.txt` + pit-parse rc0 + stated
F; web PIT is not a device dump." No new thresholds; gate rule unchanged.
Boot-cause NONE; thresholds all size-GO. Flash STOP pending same-session
device print-pit+photo regardless — even a sourced factor applied to a
web PIT (firmware meta, no Samsung provenance hash) is not a device
dump, size-GO only, not flash-GO, web ≠ on-device dump; GO needs fresh
same-session `heimdall print-pit > tmp/phase-flash-pit.txt` rc0 +
pit-parse rc0 + stated `F`, and if any raw field differs from the web
S1 entry the arithmetic is void. §3 thresholds and blockers unchanged.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D22-01..D22-05.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v22 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V22: 4 — order CONFIRMED same as v21 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v22
delta rows are guide/harness/commit facts with boot-cause NONE and
device effect none; none supplies device/photo evidence, so no residual
promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v22 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v22 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: guide/harness/commit facts (D22-01..D22-05) prove gate/doc/harness facts only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v22 row adds margin evidence, no rank change without photo.

## 5. Decision tree v22 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v21 §5 / v20 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH21-AUDIT.md` §5:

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
14 leaves unchanged). D22 rows stock no new asset and reword no leaf;
the TRIAGE2 obsolete set (§1a) is a health-sweep expectation, not a
DT-10 spec token, so no leaf text changes for it.

## 6. Next-device-test sequence (words only — main-agent/user only)

No lane execution: no Download mode, no print-pit/pit-parse/flash, no
photo taken here. Sequence for the main agent / user, per
`BISECT-PROTOCOL.md` + `PHOTO-INTAKE.md` + `PITGATE1-AUDIT.md`:

1. **Download mode.** Phone off → recovery → `adb reboot download`
   or buttons fallback onto the blue SM-A715F Download screen;
   `heimdall detect` positive only — stop if no device.
2. **print-pit (same session, before any flash).**
   `heimdall print-pit > tmp/phase-flash-pit.txt` (`TEST-GUIDE.md:530`);
   require rc 0, non-empty file with `--- Entry #` lines — else stop,
   report exact output, do not flash.
3. **pit-parse gate.** `python3 scripts/pit-parse.py
   tmp/phase-flash-pit.txt`; state `F` + `BOOT_bytes = parsed_int × F`
   next to `parsed_int`, compare per §3 threshold
   (`≥ 1488896` pristine / `≥ 1517568` bisect / `≥ 1533952` boot10-context /
   `≥ 1542144` seclog / `≥ 1564672` 1564672-group) else STOP.
   GUIDE40@HEAD sourced web arithmetic only: BOOT `67108864` B
   (`16384×4096`, `APPLICABLE-4096`, type8 UFS sourced) — thresholds all
   size-GO; rejected 512 B candidate 8388608 B also size-GO, noted
   rejected. Closes nothing for flash: gate still STOP pending
   same-session device print-pit+photo regardless, web ≠ on-device dump.
4. **Flash candidate order (one flash at a time, stop + report between
   stages; protocol order, not pure size — §3).** Stage 1 bisect first
   → outcome A: pristine, then seclog; outcome B: boot11 → memmaprev →
   B1 sequence `R08→R11→R09`; FD12 canonical is a separate Stage-3 late
   candidate, not immediate next flash. Each flash: sha/size verify,
   battery ≥50%, rc 0 required, no blind retry. Next candidate = fresh
   session. Disk reclaim (§3 token) is coordinator-approved words only.
5. **Photo intake.** Whole screen top-to-bottom as soon as it freezes,
   transcribe hex-verbatim last-first, one `PHOTO-INTAKE.md` form per
   flash+boot: §1 record, §2 transcription (`MemoryBaseAddress=` yes/no,
   `Exception at` 1-line SEC vs ~47-line DXE), §3 exactly one outcome
   class, §5 Stage-3 sub-branch verbatim; power off VolDn+Power 10 s,
   stop and report before any next stage.

## 7. Harness / seed / logs

- `scripts/test-hangsynth22.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (5) + sequential D22 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (GUIDE40-COMMITTED-AT-HEAD-TESTGUIDE527-530-APPLICABLE4096-GATE-STOP-UNCHANGED
  + `67108864` token + `APPLICABLE-4096` token + `git show` @HEAD lines
  asserted live; HEALTH36-PASS8-FAILSTATE4-GUIDE40EDGE + 4 FAIL tokens;
  SHAFIX47-FIXED-GUIDE39-SAFETY1-CENSUS204-NOT-OBSOLETE +
  `FIXED (live-guard, not OBSOLETE-BY-DESIGN)` + `Census total: 204 lines`
  tokens; SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN + no-new-obsolete
  token; PUSH102-LANDED-COMMIT-A26D8DF-13FILES-GUIDE40-IN-HEAD +
  `a26d8dfe18f47f12c175bfd148b911990c722da1` token), chain token
  `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with L1..L5 links and the
  rule PASS-only-with-FD12BUILD-sha+desc enforced in code (img-alone ≠
  PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12 FD sha `853c87ce…`
  full + desc 89, DEVICE-GATE quotes (pit-parse `BOOT-SIZE-NOT-FOUND`,
  exit 2, `BOOT_bytes = parsed_int × F`, oversize 1564672 / +30720 /
  fit UNKNOWN, `no PIT dump on host`, `no device photo evidence`,
  `MemoryBaseAddress=`), thresholds `≥ 1488896` / `≥ 1517568` /
  `≥ 1533952` / `≥ 1542144` / `≥ 1564672` in §3, BOOT `67108864`
  size-GO all + flash STOP pending device print-pit+photo tokens,
  obsolete-4 harness set restated (`OBSOLETE-BY-DESIGN`, exact obsolete
  4 `test-guide35.py` / `test-outcome4.py` / `test-specx2.py` /
  `test-guide33.py`, exact fixed 3 `test-guide36.py` / `test-guide34.py`
  / `test-photoform4.py`, SHAFIX48 no-new-obsolete token), residual
  count + rank order (confirm/no-reorder vs v21), tree-leaf count
  statement (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines verbatim
  vs `acpi/HANGSYNTH21-AUDIT.md` §5), §6 sequence tokens (Download mode,
  print-pit, pit-parse, flash order, photo intake), reclaim HOLD
  one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks (TEST-GUIDE
  :527-530 exact lines working + `git show HEAD:`, GUIDE40@HEAD token,
  HEALTH36/SHAFIX47/PUSH102/FD12BUILD key tokens, SHAFIX48
  snapshot-or-absent print). No builds, no img hashing, no scans >10 MB.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth22/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth22/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth22-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth22.py`,
`logs/phase-hangsynth22-*.log`. No git ops beyond read-only show, no
builds, no QEMU.
