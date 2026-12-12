# RELEASE29-AUDIT — v0.2.0-alpha gate-state delta since RELEASE28 (report only)

Lane RELEASE29. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s each);
git read-only (`rev-parse`/`tag -l`/`log`) only; img
stat/listdir only, NO hashing (audit carries sha if landed). Scratch only
`tmp/phase-release29/` (deleted at end, verified absent). Logs
`logs/phase-release29-*.log`. Harness `scripts/test-release29.py`.
Sources read: `RELEASE28-AUDIT.md` PRESENT (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7`, `BLOCKER-REFINED: 1` G7-only WEBSTOCK2,
chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE` applicable-4096 carried, PIT dump 389 B rc2
`BOOT-SIZE-NOT-FOUND`), `SHAFIX50-AUDIT.md` PRESENT (hangsynth30 FIXED
GUIDE43 L40, `LIVE-GUARD → FIXED`), sibling `PITGATE2-AUDIT.md`
snapshot-or-absent (PRESENT at inventory snapshot, see §0), sibling
`STATUS37-AUDIT.md` snapshot-or-absent (ABSENT at inventory snapshot,
see §0).

Gate delta rule this lane: RELEASE28 verdict quoted per gate, then
current evidence checked in the same evidence form as `RELEASE28-AUDIT.md`
§1, then CHANGED/UNCHANGED on the verdict. A refined blocker under an
unchanged verdict is recorded in its own token column and counted
separately, not as a verdict change. This lane counts one new refinement:
SHAFIX50 clears the hangsynth30 G5 sub-blocker (`LIVE-GUARD → FIXED`
GUIDE43 L40 pin, post-fix PASS — parallel to hangsynth25 counted once
in RELEASE25; harness PASS words only, both-guides gate form still
unmet, §1 G5). PITGATE2 restates the already-carried PIT tokens (live
dump still 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, §1 G3) and folds no new
refinement. GUIDE43 audit is now PRESENT (was ABSENT at the RELEASE28
snapshot) but its STOCK-READY L40 fold was already counted once at G7
in RELEASE28, not re-counted. STATUS37 ABSENT at snapshot folds
nothing. No photo landed, no patch landed, both living guides
unchanged (661/543). Hence no gate flips; one G5 sub-blocker refinement.

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 1
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, download, or doc edit was
created or fabricated this lane (SHAFIX50/PITGATE2 are sibling lanes'
landed work observed read-only here by stat/token counts only;
`pit-parse` run read-only on the existing junk dump, rc2,
`logs/phase-release29-pitparse.log`; hangsynth30 re-run read-only,
PASS rc0, `logs/phase-release29-hangsynth30.log`).

## SHAFIX50 / PITGATE2 / STATUS37 effect (G5 words only, verdicts unchanged)

SHAFIX50 quote: "Classification: LIVE-GUARD → FIXED" and
"`scripts/test-hangsynth30.py` — LIVE-GUARD for the STOCK-READY L40
fail" and repro "`FAIL  live: STOCK-READY.md:40 GUIDE42 L40 verbatim
live`" / "`RESULT FAIL: 1 checks failed`" (rc1, GUIDE43 in-place L40
edit superseded the GUIDE42 verbatim pin) → post-fix "`RESULT PASS`,
rc0" with L40 pin updated to the measured GUIDE43 line only (3 lines
changed in `scripts/test-hangsynth30.py`; audit-token asserts vs
`acpi/HANGSYNTH30-AUDIT.md` preserved). Effect: the G5 harness-pass
subform for hangsynth30 is restored — words/state only at the gate:
both living guides are unchanged (661/543, all new-token counts 0,
§1 G5), so the RELEASE28 G5 form (edited docs in both guides) is still
unmet and the verdict stays STILL-BLOCKED. Counted once here at G5,
parallel to RELEASE25 counting the hangsynth25 clearance once under G5.
Live re-run this lane: `scripts/test-hangsynth30.py` RESULT PASS rc0
(`logs/phase-release29-hangsynth30.log`, incl. `live:
STOCK-READY.md:40 GUIDE43 L40 verbatim live`).

PITGATE2 quote: "Flash STOP unchanged: live dump is still 389B junk,
parser rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes`
unknown → STOP all candidates" and "`tmp/phase-flash-pit.txt` stat …
size=389" and "Web BOOT `67108864` clears every candidate size
arithmetically but does not govern — measured-dump-governs rule".
Effect: a PIT-gate refresh restating carried tokens (389 B junk 0
`Entry #` blocks rc2, `APPLICABLE-4096`, `BOOT_bytes=67108864`,
`PIT-BOOT-OVERSIZE` pending actual dump, parser sha
`d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`
matching PITPARSE5). No new dump, no `parsed_int`, so G3 is not
refined (§1 G3).

STATUS37 snapshot-or-absent: `STATUS37-AUDIT.md` ABSENT at inventory
snapshot (audit ABSENT, `scripts/test-status37.py` ABSENT,
`logs/phase-status37-*` count 1 inventory-only, `tmp/phase-status37`
present at probe — sibling lane in flight). Effect: folds nothing;
no status claims quoted, no gate verdict change (§1). A later landing
is a successor-lane recheck, not folded here.

GUIDE43 snapshot update: `GUIDE43-AUDIT.md` is PRESENT at this
snapshot (was ABSENT at the RELEASE28 snapshot, where its script +
STOCK-READY L40 fold were present and counted once at G7). The audit
landing changes snapshot form only; the fold itself (third doc only,
both guides still 0 for SUPPLY/WEBSTOCK2/CP-name) is unchanged, so G7
is not re-refined (§1 G7).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release29-inventory.log`, checked
2026-12-12T02:48:59+02:00 this lane. Values are that snapshot, not a
live claim after it; HEAD and sibling state may move again (a landing
after the snapshot is a successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `d70d53af101727418b31ff8ac7774d4b31f17714` (`git rev-parse HEAD`, inventory log; RELEASE28 snapshot HEAD `89853522153b77d73100e099cfa066f9b43da329` carried as grandparent of snapshot HEAD, parent `77aab12020539101096e68872dcdd302ceebc2d6`); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE28-AUDIT.md` | PRESENT 34461 B 336 lines — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`, chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` applicable-4096 (dump 389 B junk rc2, 0 BOOT entries), G7 WEBSTOCK2 `SUPPLY-SOURCE-FOUND` refinement counted once there |
| `SHAFIX50-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 5938 B 99 lines, `scripts/test-hangsynth30.py` PRESENT 21402 B 358 lines post-fix, no `scripts/test-shafix50.py`, `logs/phase-shafix50-*` count 6, `tmp/phase-shafix50` absent) — `LIVE-GUARD → FIXED` GUIDE43 L40, hangsynth30 repro FAIL rc1 → post-fix `RESULT PASS` rc0, HEAD `77aab12020539101096e68872dcdd302ceebc2d6` at its lane; refinines G5 harness-pass subform only (§1 G5) |
| `PITGATE2-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 7765 B 161 lines, `scripts/test-pitgate2.py` PRESENT 7456 B 184 lines, `logs/phase-pitgate2-*` count 6, `tmp/phase-pitgate2` absent) — verdict "Flash STOP unchanged", dump `size=389`, `BOOT-SIZE-NOT-FOUND` count 6, `67108864` count 8, `APPLICABLE-4096`, `PIT-BOOT-OVERSIZE`, `SPEC-CURRENT`, `measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` count 2; restates carried PIT form, folds no new refinement (§1 G3) |
| `STATUS37-AUDIT.md` sibling | ABSENT at inventory snapshot — snapshot-or-absent stated (audit ABSENT, `scripts/test-status37.py` ABSENT, `logs/phase-status37-*` count 1 inventory-only, `tmp/phase-status37` present at probe); folds nothing this lane |
| `GUIDE43-AUDIT.md` carried | PRESENT at inventory snapshot (audit PRESENT 5640 B 92 lines — was ABSENT at the RELEASE28 snapshot; `scripts/test-guide43.py` PRESENT 5388 B 139 lines, `logs/phase-guide43-*` count 9, `tmp/phase-guide43` absent) — STOCK-READY L40 fold already counted once at G7 in RELEASE28, not re-counted here |
| `STATUS36-AUDIT.md` carried | PRESENT 41305 B 551 lines — carried via PITGATE2 §3 (its PIT fold agrees: size=389, 0 `Entry #`, `BOOT-SIZE-NOT-FOUND`, `APPLICABLE-4096`, `BOOT_bytes=67108864`, flash STOP pending same-session device print-pit); status claims, not release gates |
| `SHAFIX49-AUDIT.md` carried | PRESENT 5265 B 94 lines — `LIVE-GUARD → FIXED` GUIDE42 L40 live pin, hangsynth25 post-fix PASS rc0; counted once in RELEASE25 under G5, not re-counted here |
| `HEALTH46-AUDIT.md` carried | PRESENT 13870 B 243 lines — clean `PASS: 12` / `FAIL-STATE: 0` / `TOTAL: 12`, hangsynth25 PASS rc0; counted once in RELEASE25 under G5, not re-counted here |
| `STOCKZIP1-AUDIT.md` carried | PRESENT 12219 B 254 lines — verdict `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present (BL, AP); counted once in RELEASE23 under G7 (not re-counted here); live DL count re-verified 0 this lane (§1 G7) |
| `DEVSESS1-AUDIT.md` carried | PRESENT 14658 B 293 lines — §§0-6 sequence spec only, parser `parsed_int` only (no multiplication, operator computes `BOOT_bytes = parsed_int × F`), `F = 4096`, `APPLICABLE-4096`, bisect first `1517568` B; spec ≠ evidence, no dump/photo executed; DEVSESS1 count 0 in both guides |
| `DEVSESS2-AUDIT.md` carried | PRESENT 14871 B 105 lines — `SPEC-CURRENT`: 0 stale DEVSESS1 core tokens at `b6042383062a6455b8b85cbc05b0f2b918824f1a` (parent `d70cea05a5043b663fe39578218da6fc434b43ac`); counted in RELEASE26, not re-counted here; spec ≠ evidence, execution gated |
| `WEBSTOCK1-AUDIT.md` carried | PRESENT 10786 B 212 lines — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` counted once in RELEASE22, not re-counted; map BL→BL AP→AP CP→CP CSC/HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data; §3 Heimdall direct .lz4 `NO-EVIDENCE`, §4 CP/CSC not verified on disk (subform since refined by STOCKZIP1 in RELEASE23, and by WEBSTOCK2 in RELEASE28) |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only, 0 `Entry #` blocks); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (live re-run this lane, `logs/phase-release29-pitparse.log`) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps carried (RELEASE28 positions), `windows-acpi` … `dwc3-host`; fd12 count 0 live this lane |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-seclog.img` 1542144 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Downloads CP/CSC (live) | CP/CSC DXB1 count 0 in `~/Downloads` listdir (inventory log; DXB1 files present are BL and AP only, quoted from STOCKZIP1/STOCKSESS1, counted in RELEASE23, not re-counted); live count 0 verifies the carried `DL_CP_CSC_DXB1_COUNT=0` token if quoted |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE28 snapshot 661 / 543); both: `stock AP is absent` count 1, `STOCKAP-AUDIT.md` count 0, `5853721210` count 0, `e965bdc6` count 0, `_meta_OS13` count 0, `WEBSTOCK1` count 0, `SLOT-ORDER-PROVEN` count 0, `DEVSESS1` count 0, `DEVSESS2` count 0, `STOCKSESS1` count 0, `STOCKSESS2` count 0, `STOCKZIP1` count 0, `CP-PRESENT: NO` count 0, `slot readiness 2/4` count 0, `SUPPLY-SOURCE-FOUND` count 0, `WEBSTOCK2` count 0, `CP_A715FXXSBDXB1_CP26043001` count 0 each guide; Odin count TEST-GUIDE 1 / BISECT-PROTOCOL 0. `STOCK-READY.md` 42 lines 4742 B: `SLOT-ORDER-PROVEN` count 1, `WEBSTOCK1` count 1, `CP-PRESENT: NO` count 1, `CSC-PRESENT: NO` count 2, `HOME_CSC-PRESENT: NO` count 1, `slot readiness 2/4` count 1, `SUPPLY-SOURCE-FOUND` count 1, `WEBSTOCK2` count 1, exact CP name count 1, `CSC_OXM_A715FOXMBDXB1` count 2, `HOME_CSC_OXM_A715FOXMBDXB1` count 1, `need same-package CP+CSC files for 4-slot load` present there, size/sha/`_meta_OS13` present there — third doc only, not both guides |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (carried from RELEASE28, not re-run; 803.2s vs ≤60s cap) |

## 1. Gate delta table G1–G7 — RELEASE28 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE28; a refined blocker token under
an unchanged verdict does not count as CHANGED. This lane counts one new
refinement: SHAFIX50 hangsynth30 clearance refines the G5 harness-pass
subform (post-fix PASS, GUIDE43 L40 pin) under an unchanged G5 verdict.
PITGATE2 restates carried PIT subforms, GUIDE43 audit landing folds the
already-counted G7 fold, STATUS37 is absent — none re-counted.

| Gate | RELEASE28 verdict (quote) | Current evidence check (RELEASE28 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE28 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (SHAFIX50 is a harness-pin lane, PITGATE2 is a dump-stat lane, STATUS37 absent at snapshot — none supplies a photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE28 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical script fd12 count 0 live (inventory log); 54 patches, none fd12-named; `apply_patch windows-acpi` … `apply_patch dwc3-host` carried. Carried blocker: No hang-fix patch landed in canonical script. SHAFIX50 edits a test harness pin only, PITGATE2/STATUS37 supply no patch | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE28 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE28 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2). DEVSESS2 `SPEC-CURRENT` carried: live at `TEST-GUIDE.md:522-530` `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class `PIT-BOOT-OVERSIZE`, `≥ 1564672` → size-GO only GO*; `APPLICABLE-4096` line 528; `BOOT_bytes=67108864` line 529 `16384×4096=67108864` B, rejected 512B candidate 8388608 B rejected not applicable; line 530 flash gate STOP pending same-session device print-pit. PITGATE2 restates exactly this form live (dump `size=389`, parser sha `d3ed18c8…271b572` match, measured-dump-governs). Gate PASS only on actual PIT dump evidence — spec ≠ dump, spec ≠ evidence: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all. RELEASE28 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump. PITGATE2/SHAFIX50 supply no dump | UNCHANGED | none new (live dump 389 B junk rc2 0 BOOT entries unchanged; remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, spec ≠ dump)) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE28 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress= line; no device session recorded in sources read (SHAFIX50/PITGATE2 supply no session; STATUS37 absent) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE28 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs unchanged since RELEASE28 snapshot: `TEST-GUIDE.md` 661 lines / `BISECT-PROTOCOL.md` 543 lines, gate table `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` STOP-all/oversize/GO* band intact; both-guides counts unchanged (WEBSTOCK1 0, SLOT-ORDER-PROVEN 0, STOCKAP-AUDIT.md 0, size `5853721210` 0, sha `e965bdc6` 0, `_meta_OS13` 0, DEVSESS1 0, DEVSESS2 0, STOCKSESS1 0, STOCKSESS2 0, STOCKZIP1 0, `CP-PRESENT: NO` 0, `slot readiness 2/4` 0, `SUPPLY-SOURCE-FOUND` 0, `WEBSTOCK2` 0 each guide; stale `stock AP is absent` count 1 each guide). New subform evidence: SHAFIX50 `LIVE-GUARD → FIXED` updates the hangsynth30 live pin to the measured GUIDE43 STOCK-READY L40 line (repro FAIL `STOCK-READY.md:40 GUIDE42 L40 verbatim live` rc1 → post-fix `RESULT PASS` rc0; live re-run this lane PASS rc0, `logs/phase-release29-hangsynth30.log`) — harness PASS words only, counted once here in parallel to the RELEASE25 hangsynth25 clearance (which is carried, not re-counted). Form still not fully met: edited-docs-in-both-guides form unmet (guides 661/543, new-token counts 0). STATUS37 absent folds nothing | UNCHANGED | refined (counted once, G5 only): hangsynth30 sub-blocker cleared by SHAFIX50 (`LIVE-GUARD → FIXED` GUIDE43 L40, post-fix PASS rc0, live re-run PASS rc0) — harness PASS words only, not a verdict change (both-guides edited form still unmet). Remaining tokens: guides unchanged 661/543, stale `stock AP is absent` count 1 each guide, GUIDE42/STOCKZIP1/CP/STOCKSESS1/STOCKSESS2/WEBSTOCK2 tokens 0 in both guides, STOCK-READY third doc only | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE28 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time full sweep rc log and no baseline-vs-new delta note found in sources read (SHAFIX50/PITGATE2 are single-lane harnesses, STATUS37 absent — none is the G6 form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE28 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (`stock AP is absent` count 1 each). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides. RELEASE28 counted WEBSTOCK2 `SUPPLY-SOURCE-FOUND` + GUIDE43 STOCK-READY L40 fold once under G7 (files still NOT on disk, live Downloads CP/CSC DXB1 count 0). This lane GUIDE43 audit lands PRESENT (snapshot form change only — same STOCK-READY L40 fold, already counted, not re-counted); SHAFIX50 touches only the hangsynth30 pin to that same GUIDE43 line (harness words, counted at G5); PITGATE2/STATUS37 supply no supply evidence. Live Downloads CP/CSC DXB1 count 0 this lane re-verifies `DL_CP_CSC_DXB1_COUNT=0`, `CP-PRESENT: NO` retained at STOCK-READY L40. Form still not fully met: map not documented in both guides, CP/CSC files absent on disk, Heimdall `.lz4` direct `NO-EVIDENCE` (WEBSTOCK1 §3 carried). Quote against the quote above: the gate text requires both-guides documentation (or the size+sha256 branch in the guides); a third-doc fold + harness pin supplies neither, so the verdict stays STILL-BLOCKED | UNCHANGED | none new (WEBSTOCK2/GUIDE43 fold counted once at G7 in RELEASE28, not re-counted; GUIDE43 audit PRESENT is snapshot form only). Remaining tokens: both-guides counts WEBSTOCK1 0 / SLOT-ORDER-PROVEN 0 / STOCKAP 0 / size 0 / sha 0 / `_meta_OS13` 0 / DEVSESS1 0 / DEVSESS2 0 / STOCKSESS1 0 / STOCKSESS2 0 / STOCKZIP1 0 / CP 0 / SUPPLY 0, stale `stock AP is absent` count 1 each guide, CP/CSC files absent on disk | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
audits observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE28 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:48:59+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE28) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; `APPLICABLE-4096` guide wording + DEVSESS1/DEVSESS2 spec only, spec ≠ dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE28 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE28 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
SHAFIX50 folds harness words only and PITGATE2 restates PIT words
only (§3, §1 G3/G5). Even so gate PASS still needs landed device PIT
dump evidence with a stated `F` plus photo gates G1/G4 (web/spec ≠
dump, on-device PIT dump required; size-GO ≠ flash-GO).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38/GUIDE39/GUIDE40
  TEST-GUIDE wording + PITGATE2 restatement refine the PIT form as
  carried; DEVSESS1 §§0-6 restates that form in one sequence —
  parser `parsed_int` only, `F = 4096` `APPLICABLE-4096`, bisect-first
  `1517568` — and DEVSESS2 re-validates it `SPEC-CURRENT` 0 stale,
  without executing it; PITGATE2 live parser sha match + candidate
  stat sizes restate, do not execute, the dump; RELEASE28 form still
  not fully met — `with G2 landed` unmet, FD embedded-only, PIT gate
  pending actual dump `PIT-BOOT-OVERSIZE` / `BOOT-SIZE-NOT-FOUND`,
  live dump 389 B junk rc2 0 BOOT entries; `67108864` B guide
  arithmetic is wording only, web ≠ landed dump, PASS needs on-device
  PIT dump + photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- CHANGED count in summary is 0 — no gate verdict changed since RELEASE28
- UNCHANGED count in summary is 7 — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — one blocker newly refined since RELEASE28,
  under unchanged verdicts, counted once at G5: SHAFIX50 clears the
  hangsynth30 harness-pass sub-blocker (`LIVE-GUARD → FIXED` GUIDE43
  L40 pin, repro FAIL rc1 → post-fix `RESULT PASS` rc0, live re-run
  this lane PASS rc0) — harness PASS words only: both living guides
  still 661/543 with all new-token counts 0, stale `stock AP is absent`
  count 1 each guide, so the G5 both-guides edited-docs form is still
  unmet. G7: not newly refined (WEBSTOCK2/GUIDE43 fold counted once in
  RELEASE28; GUIDE43 audit landing PRESENT is snapshot form only,
  files still NOT on disk, DL CP/CSC DXB1 count 0 live). G3: not
  refined (PITGATE2 restates carried form; live dump 389 B junk rc2
  0 BOOT entries unchanged). G2: not refined (canonical fd12 count 0
  live, `G2-NOT-LANDED` unchanged). G6: not refined (no gate-time
  sweep form; STATUS37 absent). Verdicts unchanged, hence nothing
  counted under the CHANGED summary.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE28, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (live re-run this lane) — no
  `parsed_int`, no `BOOT_bytes` derivable, no size-GO claim for the
  device this lane. `16384` blocks ×4096 arithmetic (`67108864` B
  verdict factor, 512 rejected `8388608` B) is web-PIT size-only with
  the applicability verdict landed and folded into the guide, not a
  device `BOOT_bytes` derivation. DEVSESS1 §2.1 / DEVSESS2 row 14
  restate the rule: parser emits raw `parsed_int` only, operator
  computes bytes.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8777592832`, margin `+1335672832` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release29.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, CHANGED/UNCHANGED summary counts,
  `BLOCKER-REFINED: 1` G5-only), gate rows G1–G7 sequential with per-row
  delta and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE28 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, `PRESENT-L1-L5` token,
  `BOOT-SIZE-NOT-FOUND` token, inventory HEAD token
  `d70d53af101727418b31ff8ac7774d4b31f17714` (RELEASE28 HEAD
  `89853522153b77d73100e099cfa066f9b43da329` carried as grandparent,
  parent `77aab12020539101096e68872dcdd302ceebc2d6`),
  GUIDE38/GUIDE39/GUIDE40 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `APPLICABLE-4096` line 528 + `BOOT_bytes=67108864` line 529,
  `FACTOR-CONFLICT` count 0 in guide),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump) + live parser rc2 recheck,
  SHAFIX50 PRESENT tokens (`LIVE-GUARD → FIXED`, hangsynth30 FIXED
  GUIDE43 L40, repro FAIL rc1, post-fix `RESULT PASS`, logs count 6,
  tmp absent),
  PITGATE2 PRESENT tokens (Flash STOP unchanged, `size=389`,
  `67108864` / `APPLICABLE-4096` / `SPEC-CURRENT` /
  `measured-dump-governs`, parser sha full token, logs count 6, tmp
  absent),
  STATUS37 snapshot-or-absent tokens (audit ABSENT, script ABSENT,
  logs count 1, tmp present at probe — printed only, not asserted live),
  GUIDE43 now-PRESENT tokens (audit PRESENT this snapshot, was ABSENT
  at RELEASE28 snapshot, fold already counted at G7 in RELEASE28),
  STATUS36 carried via PITGATE2 tokens,
  SHAFIX49/HEALTH46 carried tokens (`LIVE-GUARD → FIXED` GUIDE42 L40,
  hangsynth25 post-fix PASS, counted once in RELEASE25, not re-counted),
  DEVSESS1/DEVSESS2 carried tokens (§§0-6 sequence, parser `parsed_int`
  only, `F = 4096`, `APPLICABLE-4096`, bisect first `1517568`,
  spec ≠ evidence, verdict PASS still needs executed dump+photo),
  STOCKZIP1 carried tokens (`CP-PRESENT: NO`, `CSC-PRESENT: NO`,
  `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present, counted once
  in RELEASE23, not re-counted),
  WEBSTOCK1 carried tokens (`SLOT-ORDER-PROVEN` counted once in
  RELEASE22, not re-counted; CP/CSC-not-verified token),
  RELEASE28 carried tokens (G7 WEBSTOCK2 `SUPPLY-SOURCE-FOUND`
  refinement counted there, G3 applicable-4096 refinement carried,
  `BLOCKER-REFINED: 1` RELEASE28 form noted in text, not re-counted),
  G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `BOOT-SIZE-NOT-FOUND`, the CHAIN token as found
  (`READINESS-CHAIN: PRESENT-L1-L5` plus the five L1–L5 tokens in §2,
  L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and
  L5 token as found `CHAIN-L5-FD12=PRESENT-PASS`), `16384` token,
  `67108864` token, FD12BUILD/R09FD4 PASS tokens quoted (not re-hashed
  live), and live rechecks (feeds listdir count 2 + symlink
  `readlink=mu_basecore-89034cbb`, HEAD via expected, GenFw bin PRESENT
  via expected path stat size 335784 + exec, wrapper 43 B stat, GenFds
  PRESENT-VIA-SYMLINK via expected path stat sizes, L4 r09rev PRESENT
  in `out/` listdir + stat size 1564672 only no hash, L5 boot12-fd12
  img stat + size 1564672 asserted, bisect 1517568 + pristine 1488896
  img stat asserted, PIT dump stat 389 asserted + pit-parse rc2
  `BOOT-SIZE-NOT-FOUND` live, TEST-GUIDE 522 gate-table token and 528
  `APPLICABLE-4096` token + 529 `BOOT_bytes=67108864` token asserted
  live, STOCK-READY 42 lines + L40 CP/CSC/`slot readiness 2/4` tokens
  + L40 `SUPPLY-SOURCE-FOUND` / `WEBSTOCK2` / exact-name tokens + L10/L37
  ≤BOOT gates asserted live, both-guides WEBSTOCK1/SLOT/STOCKAP/size/sha/
  DEVSESS1/DEVSESS2/STOCKSESS1/STOCKSESS2/STOCKZIP1/CP/slot-readiness/
  SUPPLY/WEBSTOCK2/CP-name counts 0 + stale absent-AP count 1 asserted
  live, Downloads CP/CSC DXB1 count 0 asserted live,
  RELEASE28/SHAFIX50/PITGATE2/GUIDE43/STATUS36/DEVSESS1/WEBSTOCK1
  presence printed only snapshot-or-absent, STATUS37 audit absence
  printed only snapshot-or-absent, canonical fd12 count 0 live, tag
  list `v0.1.0-alpha` only asserted live; DF and HEAD printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release29/`, flips
  token `BOOT-SIZE-NOT-FOUND` → `BOOT-SIZE-FOUND` (all occurrences)
  in the tmp copy; seeded verify must FAIL rc1; production audit
  untouched (bytes before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release29/` removed, verified absent. Logs:
  `logs/phase-release29-*.log`.

Deliverables only: this audit, `scripts/test-release29.py`,
`logs/phase-release29-*.log`. No tag created, nothing pushed.
