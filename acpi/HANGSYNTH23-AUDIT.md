# HANGSYNTH23-AUDIT — hang ruled-out registry v23 delta update (host-only docs)

Scope: static synthesis only, from audits + sibling snapshot-or-absent
checks this lane. No emulation/QEMU, no builds/compiles, no device ops,
no Mu edits. Git read-only `rev-parse`/`show`/`log` only. Python harness
only (`nice -n 10`, ≤60 s). Scratch only `tmp/phase-hangsynth23/`
(deleted at end, verified absent). Logs `logs/phase-hangsynth23-*.log`.
Base: `acpi/HANGSYNTH22-AUDIT.md` PRESENT (30842 B at snapshot):
`READINESS-CHAIN: PASS-L5`, DELTA-ROWS 5 (D22-01 GUIDE40 committed@HEAD
`a26d8df`, D22-02 HEALTH36 `PASS: 8` `FAIL-STATE: 4`, D22-03 SHAFIX47
FIXED guide39+safety1 census 204 not-obsolete, D22-04 SHAFIX48
ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN no new obsolete, D22-05
PUSH102 landed `a26d8df` 13 files), 29 rows DEAD 27 LIVE 2, DEVICE-GATE
BOOT `67108864` B sourced size-GO thresholds all size-GO flash STOP
pending same-session device print-pit+photo, 4 residuals ranked
unmodelled > EL3 > corruption > joint memmap, 14-leaf tree DT-01..DT-14,
thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 /
seclog 1542144 / 1564672-group.
This file is a delta vs v22, not a full registry reprint: no v22 verdict
flips on boot-cause; counts carried unchanged.
v23 delta facts: SHAFIX48 landed, both dispositions FIXED live-guard
(not OBSOLETE-BY-DESIGN) — `scripts/test-status22.py` FIXED + 
`scripts/test-hangsynth20.py` FIXED, so obsolete set unchanged exact4;
HEALTH37 ABSENT at snapshot, PRESENT at recheck
(`PASS: 12` `FAIL-STATE: 0` `TOTAL: 12`, all 4 HEALTH36 edges PASS);
RELEASE20 landed `PASS: 0 BLOCKED: 7` /
`CHANGED: 0` / `UNCHANGED: 7`; boot-cause effect NONE on every row.

REGISTRY-CARRIED: 29 DEAD=27 LIVE=2
DELTA-ROWS: 4
LIVE-RESIDUALS-V23: 4
TREE-LEAVES: 14
READINESS-CHAIN: PASS-L5
DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot checked 2026-12-12T02:16:46+02:00 this lane
(`logs/phase-hangsynth23-snapshot.log`), rechecked 2026-12-12T02:17:49+02:00
before final write. `SHAFIX48-AUDIT.md` flipped
from ABSENT at the opening probe to PRESENT 7781 B before the snapshot
(lane landed in-flight, as v22 D22-04 predicted as a successor-lane
recheck); `HEALTH37-AUDIT.md` was ABSENT at snapshot, PRESENT 13175 B
at recheck, folded below as snapshot-or-absent. A sibling landing after
the recheck is a successor-lane recheck, not folded here. Sibling audits live at project root (not `acpi/`),
except HANGSYNTH22 itself. Live checks bounded forms only:
`lexists`/names + named stat sizes + `git rev-parse`/`git show` tokens,
no img hash/content read, no scan >10 MB.

| Input | Snapshot state this lane |
|---|---|
| `acpi/HANGSYNTH22-AUDIT.md` | PRESENT (30842 B) at snapshot: `READINESS-CHAIN: PASS-L5`, DELTA-ROWS 5, D22-04 SHAFIX48 absent-inflight no disposition token, DEAD 27 LIVE 2, 4 residuals, 14-leaf tree; DEVICE-GATE BOOT `67108864` size-GO STOP pending print-pit+photo; thresholds pristine 1488896 / bisect 1517568 / boot10 1533952 / seclog 1542144 / 1564672-group |
| `SHAFIX48-AUDIT.md` (sibling, root) | PRESENT (7781 B) at snapshot (`scripts/test-shafix48.py` ABSENT — edits to existing harnesses only; `tmp/phase-shafix48` ABSENT = lane cleaned): LANDED, folded §1 D23-01+D23-02 — classification `LIVE-GUARD (both) → FIXED`, `OBSOLETE-BY-DESIGN considered, rejected`; `scripts/test-status22.py` FIXED + `scripts/test-hangsynth20.py` FIXED, post-fix/post-cleanup PASS rc0 each there |
| `HEALTH37-AUDIT.md` (sibling, root) | ABSENT at 02:16:46 snapshot (audit ABSENT, `scripts/test-health37.py` ABSENT, `tmp/phase-health37` PRESENT empty = lane in flight), PRESENT at 02:17:49 recheck (13175 B, `scripts/test-health37.py` PRESENT 2980 B, `tmp/phase-health37` PRESENT at recheck): LANDED, folded §1 D23-03 — `PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`; all 4 HEALTH36 GUIDE40-edge FAILs now PASS rc0 (`test-safety1.py` + `test-guide39.py` post-SHAFIX47, `test-status22.py` + `test-hangsynth20.py` post-SHAFIX48) |
| `RELEASE20-AUDIT.md` (sibling, root) | PRESENT (29858 B) at snapshot (`scripts/test-release20.py` PRESENT 21564 B, `tmp/phase-release20` ABSENT = lane cleaned): LANDED, folded §1 D23-04 — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`, `CHAIN-STATE-CHANGED: 0` |

## 1. Delta table vs v22

Old verdict → new verdict → audit evidence (one line each). `—` old means
the item arrived since v22; v23 delta rows are sibling-landed/absent rows
and add no v22 registry row, so carried counts above do not change.
Every row states boot-cause effect explicitly: NONE on every row;
SHAFIX48 effect is harness-fix state only (D23-01, D23-02); HEALTH37
effect is harness-state only (D23-03); RELEASE20 effect is release-gate state
only (D23-04); residuals/tree NO-CHANGE on every row; harness/device
effect per row.

| Row | Item | Old verdict | New verdict | Audit evidence |
|---|---|---|---|---|
| D23-01 | SHAFIX48 disposition status22 | SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN (v22 D22-04) | SHAFIX48-FIXED-STATUS22-LIVEGUARD-NOT-OBSOLETE | `SHAFIX48-AUDIT.md` PRESENT (7781 B, `tmp/phase-shafix48` ABSENT = lane cleaned, no `scripts/test-shafix48.py` — edits to existing harnesses, snapshot-or-absent): disposition quoted — heading `## Classification: LIVE-GUARD (both) → FIXED; OBSOLETE-BY-DESIGN considered, rejected`, `scripts/test-status22.py — LIVE-GUARD for TEST-GUIDE fail tokens`, hence FIXED not OBSOLETE-BY-DESIGN; fix minimal measured-live GUIDE40 tokens only — `SOURCES` and `live_checks()` tokens `16384×512=8388608` → `16384×4096=67108864` and `size-GO under BOTH factors` → `APPLICABLE-4096` (both verbatim at `TEST-GUIDE.md:528-529`), `AUDIT_TOKENS` unchanged; repro pre-fix was exactly HEALTH36/v22 D22-02 status22 FAILs (rc1, 4 fails: `FAIL missing source token '16384×512=8388608' in TEST-GUIDE.md`, `FAIL missing source token 'size-GO under BOTH factors' in TEST-GUIDE.md`, `RESULT FAIL (4 fails)`); post-fix `RESULT PASS` rc0 + post-cleanup PASS rc0 there (`logs/phase-shafix48-postfix.log`, `logs/phase-shafix48-postcleanup.log`); boot-cause NONE; harness effect: FIXED tokens asserted live here (`LIVE-GUARD (both)`, `16384×4096=67108864`, `APPLICABLE-4096`, `OBSOLETE-BY-DESIGN considered, rejected`), no SHAFIX48 harness edited by this row; device-gate effect: none — harness live-guard token fix only, GUIDE40 fold + §3 gate unchanged; device effect: none |
| D23-02 | SHAFIX48 disposition hangsynth20 | SHAFIX48-ABSENT-SNAPSHOT-INFLIGHT-NO-DISPOSITION-TOKEN (v22 D22-04) | SHAFIX48-FIXED-HANGSYNTH20-LIVEGUARD-NOT-OBSOLETE | `SHAFIX48-AUDIT.md` PRESENT (7781 B, `tmp/phase-shafix48` ABSENT = lane cleaned, no `scripts/test-shafix48.py` — edits to existing harnesses, snapshot-or-absent): disposition quoted — heading `## Classification: LIVE-GUARD (both) → FIXED; OBSOLETE-BY-DESIGN considered, rejected`, `scripts/test-hangsynth20.py — LIVE-GUARD for TEST-GUIDE lines`, hence FIXED not OBSOLETE-BY-DESIGN; fix minimal measured-live GUIDE40 tokens only — `TG_LINES[527]`, `[528]`, `[529]` → GUIDE40 lines verbatim (530 unchanged), docstring live-lines wording updated, `TOKENS`/`EXPECTED`/`check()` audit assertions unchanged; repro pre-fix was exactly HEALTH36/v22 D22-02 hangsynth20 FAILs (rc1, 3 fails at `TEST-GUIDE.md:527`/`:528`/`:529` exact lines, :530 PASS, `RESULT FAIL: 3 checks failed`); post-fix `RESULT PASS` rc0 + post-cleanup PASS rc0 there (`logs/phase-shafix48-postfix.log`, `logs/phase-shafix48-postcleanup.log`); boot-cause NONE; harness effect: FIXED tokens asserted live here (`LIVE-GUARD (both)`, `TG_LINES[527]`, `OBSOLETE-BY-DESIGN considered, rejected`), no SHAFIX48 harness edited by this row; device-gate effect: none — harness live-guard line fix only, GUIDE40 fold + §3 gate unchanged; device effect: none |
| D23-03 | HEALTH37 landed (all edges PASS) | — (no HEALTH37 in v22; HEALTH36 PASS8 FAILSTATE4 GUIDE40-edge at v22 D22-02, SHAFIX47 fixed 2 edges D22-03, SHAFIX48 edges D23-01/D23-02 here) | HEALTH37-PASS12-FAILSTATE0-TOTAL12-ALL4EDGES-PASS | `HEALTH37-AUDIT.md` ABSENT at 02:16:46 snapshot (audit ABSENT, `scripts/test-health37.py` ABSENT, `tmp/phase-health37` PRESENT empty = lane in flight), PRESENT at 02:17:49 recheck (13175 B, `scripts/test-health37.py` PRESENT 2980 B, `tmp/phase-health37` PRESENT at recheck, snapshot-or-absent): counts as found — `PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`, `TRANSIENT-RACE: 0`, `ENV: 0`, `ABSENT: 0`, `TOTAL: 12`, `FAIL harnesses (0): (none)`; delta vs HEALTH36 quoted there (`PASS: 8`/`FAIL-STATE: 4`/`TOTAL: 12` → `PASS +4, FAIL-STATE −4, TOTAL ±0`); all 4 HEALTH36 edges PASS rc0 there — `scripts/test-safety1.py` post-SHAFIX47 (`RESULT PASS: 0 failure(s), 43 checks`, census 204) + `scripts/test-guide39.py` post-SHAFIX47 (`RESULT PASS: 0 failure(s), 16 checks`) + `scripts/test-status22.py` post-SHAFIX48 (`RESULT PASS`) + `scripts/test-hangsynth20.py` post-SHAFIX48 (`RESULT PASS`), none reclassified obsolete; TRIAGE2 obsolete-4 excluded/not-run there, unchanged; boot-cause NONE; harness effect: HEALTH37 count tokens asserted live here (`PASS: 12`, `FAIL-STATE: 0`, `TOTAL: 12`), no HEALTH37 harness edited by this row; device-gate effect: none — harness-state only, §3 blockers/thresholds unchanged; device effect: none |
| D23-04 | RELEASE20 landed (gate-state delta) | — (no RELEASE20 in v22; RELEASE19 PASS0 BLOCKED7 CHANGED0 carried at v22 base) | RELEASE20-PASS0-BLOCKED7-CHANGED0-UNCHANGED7 | `RELEASE20-AUDIT.md` PRESENT (29858 B, `scripts/test-release20.py` PRESENT 21564 B, `tmp/phase-release20` ABSENT = lane cleaned, snapshot-or-absent): counts as found — `GATE-CRITERIA: 7`, `HOST-GATES-CHECKED: 5`, `CLOSED-EVIDENCE-PRESENT: 0`, `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`, `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, `CHAIN-STATE-CHANGED: 0`; chain token there `READINESS-CHAIN: PRESENT-L1-L5` (release wording; §2 PASS-L5 build-chain verdict unchanged here, no release gate PASS); G3 tokens there BOOT `67108864` B sourced size-GO STOP pending dump, rejected `8388608` B; boot-cause NONE; harness effect: RELEASE20 count tokens asserted live here (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`), no RELEASE20 harness edited by this row; device-gate effect: none — gate-state report only, §3 blockers/thresholds unchanged, flash still STOP; device effect: none |

Notes: v22 folded SHAFIX48 as absent-inflight with no disposition token
and no new obsolete (D22-04). v23 settles status22 + hangsynth20: both
are FIXED live-guards per SHAFIX48, explicitly OBSOLETE-BY-DESIGN
considered and rejected with the TRIAGE2 decision rule quoted there
(SNAPSHOT-CENSUS pins vs LIVE-GUARD living-doc assertions). That closes
the last 2 of the 4 HEALTH36 GUIDE40-edge FAILs (SHAFIX47 fixed the
other 2 at v22 D22-03) as harness-state facts only: GUIDE40 @HEAD fold
unchanged, BOOT `67108864` B thresholds all size-GO, flash STOP pending
same-session device print-pit + photo unchanged, web ≠ on-device dump.
HEALTH37 then measured all 4 HEALTH36 edges PASS (PASS 12 / FAIL-STATE
0 / TOTAL 12 at recheck), corroborating D23-01/D23-02 fixes on a live
sweep. RELEASE20 is a report-only gate delta with no gate verdict
changed. A sibling landing after the 02:17:49 recheck is a
successor-lane recheck.

### 1a. TRIAGE2 fixed-vs-obsolete table (health-sweep expectation)

Fixed set (exact 3) — expect PASS rc0 on health sweeps:
`scripts/test-guide36.py`, `scripts/test-guide34.py`,
`scripts/test-photoform4.py`.

Obsolete set (exact 4, updated exact list — unchanged by SHAFIX48,
both its files FIXED not OBSOLETE-BY-DESIGN) — health sweeps must
expect FAIL-by-design for these 4 (OBSOLETE-BY-DESIGN, FAIL-by-design,
no edit, rc1 by design):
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

Notes: Obsolete-4 set restated verbatim for v23 health sweeps (carried
from v22 §1a, no change — SHAFIX48 adds no obsolete and removes none):
`scripts/test-guide35.py`, `scripts/test-outcome4.py`,
`scripts/test-specx2.py`, `scripts/test-guide33.py` — expect
FAIL-by-design (rc1 by design, no edit), `OBSOLETE-BY-DESIGN`.
SHAFIX48 dispositions (D23-01/D23-02) are FIXED evidence, not additions:
`scripts/test-status22.py` FIXED live-guard + `scripts/test-hangsynth20.py`
FIXED live-guard (SHAFIX48 classification `LIVE-GUARD (both) → FIXED`,
`OBSOLETE-BY-DESIGN considered, rejected`) — neither file is in the
obsolete-4 set, and neither is added to the TRIAGE2 fixed-3 set above;
likewise SHAFIX47 fixes (v22 D22-03) remain separate delta facts.
HEALTH37/RELEASE20 rows (D23-03/D23-04) are §3 gate/guide/harness
facts only: §3 blockers unchanged.

Obsolete set updated exact list (v23): `scripts/test-guide35.py`,
`scripts/test-outcome4.py`, `scripts/test-specx2.py`,
`scripts/test-guide33.py` (exact 4, no SHAFIX48 file in set).

## 2. Readiness chain L1..L5 (all-present)

Chain was PASS-L5 at v22 (`READINESS-CHAIN: PASS-L5`, v22 §2) and remains
PASS-L5 unchanged as found this lane: L1 name closed by symlink, L2 binary
produced (335784), L3 content reachable through that symlink, L4 PASS on
R09FD4 tokens, L5 PASS on FD12BUILD tokens. PASS rule for L5 (binding,
unchanged): L5 PASS is claimed only with `FD12BUILD-AUDIT.md` sha+desc
tokens quoted from a landed audit (FD sha256 + descriptor count 89) —
those tokens are quoted here, so PASS is claimed on them only; the fd12
img name/stat alone (RELEASE11 PRESENT-UNVERIFIED state) never suffices,
img-alone ≠ PASS. PASS-L5 here is the build-readiness chain only: flash
remains PIT-gated + photo-gated (§3), no device evidence. RELEASE20
wording `READINESS-CHAIN: PRESENT-L1-L5` / `CHAIN-STATE-CHANGED: 0` is
the release-gate chain token, not a PASS-L5 flip (D23-04).

| Link | State token | Evidence (sourced) |
|---|---|---|
| L1 exact-name dir | L1 exact-name dir PRESENT-SYMLINK | FEEDRESTORE7 `SYMLINK_CREATED=1`, expected path `mu_basecore-8f10084c` readlink target token `mu_basecore-89034cbb`, HEAD via symlink `cfb93724a06ff86ff5ba971413368a7809ee42a5`; board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972 schema1 (token `e2485a67`); symlink only, no real dir fetched (`FETCH_ATTEMPT=0`) |
| L2 GenFw binary | L2 GenFw binary PRESENT | GENFW3 `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`; FD12BUILD B2 recheck GenFw exists/exec/size 335784 via expected path |
| L3 feed GenFds | L3 feed GenFds PRESENT-VIA-SYMLINK | Via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B and `Section.py` PRESENT 6664 B, presence+strings only (FD12SPEC4 rows 6–7 YES-SYMLINK); FD12BUILD MODE-A build log supplies actual-build closure |
| L4 R09 retry | L4 R09 retry PASS | `R09FD4-AUDIT.md` PASS rc0 MODE-A: FD sha256 `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa` 3145728 B, descriptor count 87 both methods, img `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d` 1564672 B, STOP-v2 S1/S2/S3 absent |
| L5 FD12 | L5 FD12 PASS | `FD12BUILD-AUDIT.md` PRESENT BUILD PASS rc0 MODE-A: FD sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, Heap 1 exact / Upper 0 absent, WLAN 1, 207 memmap-fwregions APPLY (R09-applied), img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, STOP-v2 S1/S2/S3 absent; PASS on FD sha + desc89 audit tokens only — RELEASE11 img-alone state was PRESENT-UNVERIFIED, never PASS |

Chain state: was `READINESS-CHAIN: PASS-L5` (v22), still
`READINESS-CHAIN: PASS-L5` as found — L1–L5 sourced PRESENT/PASS above,
all-present, no link moved this lane (D23 rows are harness/health/release
facts).

## 3. DEVICE-GATE (sourced quotes only)

Flash gate words from living docs read via v22 + committed GUIDE40 fold
at HEAD; this lane flashes nothing. PASS-L5 (§2) is build readiness
only, asset only, not a fix, no device evidence. Device-gate blockers
(both open, tokens): PIT dump absent on host (`no PIT dump on host`,
`BOOT-SIZE-NOT-FOUND` exit 2, `BOOT block count UNKNOWN`, fit UNKNOWN)
and photo absent (`no device photo evidence`). Gate arithmetic:
`BOOT_bytes = parsed_int × F` (F = stated unit→bytes factor; parser
does no multiplication/conversion, `PITGATE1-AUDIT.md` §1.1); GO iff
`BOOT_bytes ≥ img_size`; `F` unstated/unclear → STOP — do not flash on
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

GUIDE40@HEAD effect on this gate (carried from v22 D22-01):
`git show HEAD:TEST-GUIDE.md:527-530` verbatim — "Web PIT
(WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT `16384` blocks
(wrong-device SM-A716 excluded)." / "`APPLICABLE-4096` (type8 UFS
sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT
DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall
libpit no block-size field." / "BOOT_bytes=67108864
(16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512)
noted as rejected, not applicable." / "Flash gate STOP pending
same-session device print-pit: `heimdall print-pit >
tmp/phase-flash-pit.txt` + pit-parse rc0 + stated F; web PIT is not a device dump." No new thresholds; gate rule unchanged. SHAFIX48 rows
(D23-01/D23-02) assert these GUIDE40 lines live in fixed harnesses;
RELEASE20 G3 (D23-04) carries the same `67108864` sourced size-GO STOP
pending dump verdict. Boot-cause NONE; thresholds all size-GO. Flash
STOP pending same-session device print-pit+photo regardless — even a
sourced factor applied to a web PIT (firmware meta, no Samsung
provenance hash) is not a device dump, size-GO only, not flash-GO,
web ≠ on-device dump; GO needs fresh same-session
`heimdall print-pit > tmp/phase-flash-pit.txt` rc0 + pit-parse rc0 +
stated `F`, and if any raw field differs from the web S1 entry the
arithmetic is void. §3 thresholds and blockers unchanged.

Photo discriminators (form fields, verbatim): `MemoryBaseAddress=`
line — "`DxeMain: MemoryBaseAddress=0x... MemoryLength=0x...` visible
⇒ both GCD stages passed"; "1-line `Exception at` only = SEC era;
~47-line dump ending ASSERT = DXE era." Photo blocker token: no device
photo evidence on host at snapshot, photo-gated, none supplied by
D23-01..D23-04.

DISK-RECLAIM-TOKEN: HOLD-now reclaimable 0 B; crossings fd10 2026-12-12T20:26:37+02:00 / drivers2 2026-12-12T21:56:52+02:00 / pack10 2026-12-12T20:26:51+02:00; conditional total 1366644356 B after guards G1-G6; DF_FREE_NOW 8911900672 margin +1469980672 vs gate 7441920000

## 4. Live residuals v23 ranked (confirmed, no reorder)

LIVE-RESIDUALS-V23: 4 — order CONFIRMED same as v22 §4:
unmodelled photo text > EL3 freeze > corruption > joint memmap. All v23
delta rows are harness/health/release facts with boot-cause NONE and
device effect none; none supplies device/photo evidence, so no residual
promotes or demotes.

1. **Unmodelled photo text — RANK 1.** Unchanged: no v23 row supplies photo text; still needs a verbatim photo host audits cannot supply.
2. **EL3 CNTVCR freeze — RANK 2.** Unchanged: no v23 row touches the timer poll or pre-`Sec.c:180` window; still needs EL3 `CNTCR.EN=0`, host-unprovable either way.
3. **Live corruption — RANK 3.** Unchanged: harness/health/release facts (D23-01..D23-04) prove harness/gate-state facts only; flashed-vs-packed device readback remains unproven.
4. **Joint memmap interaction outside modelled margins — RANK 4.** Unchanged rank: no v23 row adds margin evidence, no rank change without photo.

## 5. Decision tree v23 (14 leaves unchanged, leaf text verbatim)

TREE-LEAVES: 14 — 14 leaves unchanged from v22 §5 / v21 §5 (DT-01..DT-14
carried, no leaf added/removed/reworded). Leaf text below verbatim
from `acpi/HANGSYNTH22-AUDIT.md` §5:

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
14 leaves unchanged). D23 rows stock no new asset and reword no leaf;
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

- `scripts/test-hangsynth23.py` (stdlib only, `nice -n 10`): delta-row
  count vs `DELTA-ROWS` token (4) + sequential D23 numbering, old/new
  verdict pairs per row, per-row boot-cause NONE + harness/device-gate/
  device effect tokens (SHAFIX48-FIXED-STATUS22-LIVEGUARD-NOT-OBSOLETE +
  `LIVE-GUARD (both)` + `16384×4096=67108864` + `APPLICABLE-4096` tokens;
  SHAFIX48-FIXED-HANGSYNTH20-LIVEGUARD-NOT-OBSOLETE + `TG_LINES[527]`
  token; HEALTH37-PASS12-FAILSTATE0-TOTAL12-ALL4EDGES-PASS +
  `PASS: 12`/`FAIL-STATE: 0`/`TOTAL: 12` tokens; RELEASE20-PASS0-BLOCKED7-CHANGED0-UNCHANGED7 +
  `PASS: 0 BLOCKED: 7`/`CHANGED: 0`/`UNCHANGED: 7`/`BLOCKER-REFINED: 0`
  tokens), chain token `READINESS-CHAIN: PASS-L5` + `PASS-L5` token with
  L1..L5 links and the rule PASS-only-with-FD12BUILD-sha+desc enforced
  in code (img-alone ≠ PASS, RELEASE11 PRESENT-UNVERIFIED token), FD12
  FD sha `853c87ce…` full + desc 89, DEVICE-GATE quotes (pit-parse
  `BOOT-SIZE-NOT-FOUND`, exit 2, `BOOT_bytes = parsed_int × F`,
  oversize 1564672 / +30720 / fit UNKNOWN, `no PIT dump on host`,
  `no device photo evidence`, `MemoryBaseAddress=`), thresholds
  `≥ 1488896` / `≥ 1517568` / `≥ 1533952` / `≥ 1542144` / `≥ 1564672`
  in §3, BOOT `67108864` size-GO all + flash STOP pending device
  print-pit+photo tokens, obsolete-4 harness set restated
  (`OBSOLETE-BY-DESIGN`, exact obsolete 4 `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`, exact
  fixed 3 `test-guide36.py` / `test-guide34.py` / `test-photoform4.py`,
  SHAFIX48 both-FIXED-not-obsolete token), residual count + rank order
  (confirm/no-reorder vs v22), tree-leaf count statement
  (`TREE-LEAVES: 14` + DT-01..DT-14 == 14, DT lines verbatim vs
  `acpi/HANGSYNTH22-AUDIT.md` §5), §6 sequence tokens (Download mode,
  print-pit, pit-parse, flash order, photo intake), reclaim HOLD
  one-line `DISK-RECLAIM-TOKEN` (§3), live bounded checks (TEST-GUIDE
  :527-530 exact lines working + `git show HEAD:`, SHAFIX48/HEALTH37/
  RELEASE20/FD12BUILD key tokens, HEALTH37 snapshot-or-absent print). No builds,
  no img hashing, no scans >10 MB.
- Seed `--seed`: copies this audit to `tmp/phase-hangsynth23/`, flips
  token `67108864` → `67108865` (all occurrences in the tmp copy);
  seeded verify must FAIL rc1; production audit untouched (sha256
  before/after in harness); seed copy removed by the harness.
- Cleanup: `tmp/phase-hangsynth23/` removed, verified absent;
  harness re-run PASS post-cleanup. Logs:
  `logs/phase-hangsynth23-*.log`.

Deliverables only: this audit, `scripts/test-hangsynth23.py`,
`logs/phase-hangsynth23-*.log`. No git ops beyond read-only show, no
builds, no QEMU.
