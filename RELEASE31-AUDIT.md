# RELEASE31-AUDIT — v0.2.0-alpha gate-state delta since RELEASE30 (report only)

Lane RELEASE31. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s each);
git read-only (`rev-parse`/`tag -l`/`log`) only; img
stat/listdir only, NO img hashing (audit carries sha if landed; parser
script sha live-match is the PITGATE2-authorized recheck). Scratch only
`tmp/phase-release31/` (deleted at end, verified absent). Logs
`logs/phase-release31-*.log`. Harness `scripts/test-release31.py`.
Sources read: `RELEASE30-AUDIT.md` PRESENT (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, PITGATE2 folded,
chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 remaining
`G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` applicable-4096 carried, PIT dump
389 B rc2 `BOOT-SIZE-NOT-FOUND`), `GUIDE44-AUDIT.md` PRESENT
(PHONE-READY S1/S2 fold `:48-52`, 52 lines kept), `PHONEREADY2-AUDIT.md`
PRESENT (`RUNBOOK-STALE(list)` S1/S2 pre-fold list), sibling
`SHAFIX51-AUDIT.md` snapshot-or-absent (PRESENT at inventory snapshot,
see §0), sibling `STATUS39-AUDIT.md` snapshot-or-absent (PRESENT at
inventory snapshot, see §0).

Gate delta rule this lane: RELEASE30 verdict quoted per gate, then
current evidence checked in the same evidence form as `RELEASE30-AUDIT.md`
§1, then CHANGED/UNCHANGED on the verdict. A refined blocker under an
unchanged verdict is recorded in its own token column and counted
separately, not as a verdict change. This lane counts one new refinement:
GUIDE44 folds the PHONEREADY2 S1/S2 tokens into `PHONE-READY.md:48-52`
in place (edited doc in tree) and SHAFIX51 clears the phoneready2
harness-pass sub-blocker post-fold (`LIVE-GUARD → FIXED`, post-fix PASS
100/0) — evidence-form words only, counted once at G5, parallel to
SHAFIX50 counted once in RELEASE29; both living guides are unchanged
661/543 with those token counts still 0, so the G5 both-guides form and
every gate verdict stay unmet/unchanged (§1 G5). The same supply/AP
tokens are NOT re-counted at G7 (already counted once under G7 in
RELEASE28 via WEBSTOCK2/GUIDE43 STOCK-READY fold; RELEASE30 stated the
PHONEREADY2 restatement was not re-counted there; GUIDE44 propagates
them to the phone doc, files still NOT on disk, §1 G7). PITGATE2 is
already folded (live dump still 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`,
§1 G3); STATUS39 folds no gate verdict (its C11 carries RELEASE30
`PASS: 0 BLOCKED: 7` unchanged). No photo landed, no patch landed.
Hence no gate flips; one G5 sub-blocker refinement.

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
created or fabricated this lane (GUIDE44/SHAFIX51/STATUS39 are sibling
lanes' landed work observed read-only here by stat/token counts only;
`pit-parse` run read-only on the existing junk dump, rc2,
`logs/phase-release31-pitparse.log`; parser sha live-match rechecked).

## GUIDE44 / SHAFIX51 / STATUS39 effect (G5 words only, verdicts unchanged)

GUIDE44 quote: "S1+S2 folded in place at PHONE-READY `:48-52` only
(5 lines replaced, 52 lines kept): supply-source-found +
CP/CSC-still-absent tokens added, stale AP-absent wording replaced
with on-disk AP-PRESENT: YES form" and "No gate loosening (BOOT gate +
STOP tokens untouched, safety1 census unchanged PASS)". Effect: the
PHONEREADY2 pre-fold `RUNBOOK-STALE(list)` S1/S2 phone-doc words gap is
closed in place in `PHONE-READY.md` — live this lane: 52 lines, 4724 B,
sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
`SUPPLY-SOURCE-FOUND` count 1, `CP-PRESENT: NO` count 1,
`slot readiness 2/4` count 1, `AP-PRESENT: YES` count 1, `_meta_OS13`
count 1, `It is not present locally yet` count 0, non-meta AP name
count 0 (inventory log; `:48-52` form in GUIDE44 §Fix S1/S2 "After").
It clears no both-guides token (TEST-GUIDE/BISECT counts still 0, §1
G5/G7) and loosens no flash gate, so no verdict flips; counted once
with SHAFIX51 under G5 below, not re-counted at G7.

SHAFIX51 quote: "Classification: LIVE-GUARD → FIXED" and phoneready2
post-fix "`RESULT passes=100 fails=0 scratch_absent=True`, `OVERALL
PASS`, rc0" for the edited `scripts/test-phoneready2.py`, with
`PHONE-READY.md` sha256 `651c755c…` unchanged by that lane. Effect:
the GUIDE44-edited phone doc's own harness now passes post-fold —
the G5 evidence subform (edited doc in tree + its harness pass)
cleared since RELEASE30, where PHONEREADY2 tokens on `PHONE-READY.md`
were still absent (RELEASE30 §0 later-check noted the in-flight fold
as a successor-lane recheck, not folded there). Counted once at G5.

STATUS39 snapshot-or-absent: `STATUS39-AUDIT.md` PRESENT at inventory
snapshot (audit PRESENT 46260 B 607 lines, `scripts/test-status39.py`
PRESENT 16592 B 411 lines, `logs/phase-status39-*` count 5,
`tmp/phase-status39` absent; inventory log). Its own claims carry
status counts inline (13 claims, HEAD/disk changed only) and its C11
carries RELEASE30 `PASS: 0 BLOCKED: 7` / gate `CHANGED: 0` unchanged;
it states GUIDE44 "Folds no gate flip (see §Device-gate item 3)" — no
status-token change quoted into a gate verdict here (§1). A successor
lane rechecks its later state, not folded as a refinement here.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release31-inventory.log`, checked
2026-12-12 this lane. Values are that snapshot, not a live claim after
it; HEAD and sibling state may move again (a landing after the snapshot
is a successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `d588535fab70649c2aecb8de506a7b6cf8a80d44` (`git rev-parse HEAD`, inventory log; RELEASE30 snapshot HEAD `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` carried as prior snapshot; STATUS39 snapshot HEAD `7c05f151f2e9d278df7400ed230eb3ccae8faa78` carried); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE30-AUDIT.md` | PRESENT 31567 B 322 lines — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` applicable-4096 (dump 389 B junk rc2, 0 BOOT entries); PITGATE2 folded there |
| `GUIDE44-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 6788 B 125 lines, `scripts/test-guide44.py` PRESENT 4785 B 139 lines, `logs/phase-guide44-*` count 13, `tmp/phase-guide44` absent) — PHONE-READY S1/S2 fold `:48-52` in place, 52 lines kept, 4724 B, sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; BOOT gate + STOP tokens untouched; counted once at G5 with SHAFIX51 (§1 G5), not at G7 |
| `PHONEREADY2-AUDIT.md` carried | PRESENT 14801 B 148 lines — pre-fold `RUNBOOK-STALE(list)` S1/S2 list (CP/CSC supply-source ABSENT in `PHONE-READY.md`, AP non-meta name/`It is not present locally yet` stale vs on-disk `_meta_OS13`, flash STOP unchanged 389 B rc2); GUIDE44 post-dates that freeze and folds S1/S2 in `PHONE-READY.md` |
| `SHAFIX51-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 6797 B 109 lines, edited `scripts/test-phoneready2.py` PRESENT 9476 B 244 lines post-fix, no dedicated `scripts/test-shafix51.py` — deliverable is the edited phoneready2 script, ABSENT token stated, `logs/phase-shafix51-*` count 7, `tmp/phase-shafix51` absent) — `LIVE-GUARD → FIXED`, phoneready2 post-fix passes=100 fails=0; counted once at G5 with GUIDE44 (§1 G5) |
| `STATUS39-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 46260 B 607 lines, `scripts/test-status39.py` PRESENT 16592 B 411 lines, `logs/phase-status39-*` count 5, `tmp/phase-status39` absent) — status delta since STATUS38, C11 carries RELEASE30 gate counts unchanged, GUIDE44 folds no gate flip there; folds nothing into gate verdicts here |
| `PITGATE2-AUDIT.md` carried | PRESENT 7765 B 161 lines — "Flash STOP unchanged", dump size=389, `BOOT-SIZE-NOT-FOUND`, `67108864`/`APPLICABLE-4096`/`measured-dump-governs`, parser sha `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572`; already folded in RELEASE30, restated live here (§1 G3) |
| `SHAFIX50-AUDIT.md` carried | PRESENT 5938 B 99 lines — `LIVE-GUARD → FIXED` GUIDE43 L40 live pin, hangsynth30 post-fix PASS rc0; counted once in RELEASE29 under G5, not re-counted here |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only, 0 `Entry #` blocks); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (live re-run this lane, `logs/phase-release31-pitparse.log`); parser sha live `d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572` (6666 B) byte-identical to PITGATE2 §2 → MATCH |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps carried (RELEASE30 positions), `windows-acpi` … `dwc3-host`; fd12 count 0 live this lane |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-seclog.img` 1542144 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Downloads CP/CSC (live) | CP/CSC DXB1 count 0 in `~/Downloads` listdir (inventory log; DXB1 files present are BL and AP only); live count 0 verifies the carried `DL_CP_CSC_DXB1_COUNT=0` token if quoted; meta AP present on disk (`_meta_OS13` name, carried) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE30 snapshot 661 / 543); both: `stock AP is absent` count 1, `STOCKAP-AUDIT.md` count 0, `5853721210` count 0, `e965bdc6` count 0, `_meta_OS13` count 0, `WEBSTOCK1` count 0, `SLOT-ORDER-PROVEN` count 0, `DEVSESS1` count 0, `DEVSESS2` count 0, `STOCKSESS1` count 0, `STOCKSESS2` count 0, `STOCKZIP1` count 0, `CP-PRESENT: NO` count 0, `slot readiness 2/4` count 0, `SUPPLY-SOURCE-FOUND` count 0, `WEBSTOCK2` count 0, `CP_A715FXXSBDXB1_CP26043001` count 0 each guide; Odin count TEST-GUIDE 1 / BISECT-PROTOCOL 0. `STOCK-READY.md` 42 lines 4742 B: `SLOT-ORDER-PROVEN` count 1, `WEBSTOCK1` count 1, `CP-PRESENT: NO` count 1, `CSC-PRESENT: NO` count 2, `HOME_CSC-PRESENT: NO` count 1, `slot readiness 2/4` count 1, `SUPPLY-SOURCE-FOUND` count 1, `WEBSTOCK2` count 1, exact CP name count 1 — third doc only, not both guides. `PHONE-READY.md` 52 lines 4724 B post-GUIDE44: `SUPPLY-SOURCE-FOUND` count 1, `_meta_OS13` count 1, `AP-PRESENT: YES` count 1, `CP-PRESENT: NO` count 1, `slot readiness 2/4` count 1, `It is not present locally yet` count 0, `5853721210` count 1, `67108864` count 0 — phone doc only, not both guides (GUIDE44 S1/S2) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (carried from RELEASE30, not re-run; 803.2s vs ≤60s cap) |

## 1. Gate delta table G1–G7 — RELEASE30 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE30; a refined blocker token under
an unchanged verdict does not count as CHANGED. This lane counts one new
refinement: GUIDE44+SHAFIX51 (phone-doc fold + phoneready2 harness fix)
counted once at G5 (evidence-form words only); G7 supply/AP tokens
already counted in RELEASE28 are not re-counted; STATUS39 folds no
verdict.

| Gate | RELEASE30 verdict (quote) | Current evidence check (RELEASE30 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE30 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (GUIDE44 is a phone-doc words lane, SHAFIX51 a harness lane, STATUS39 C4 photo outstanding carried — none supplies a photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE30 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical script fd12 count 0 live (inventory log); 54 patches, none fd12-named; `apply_patch windows-acpi` … `apply_patch dwc3-host` carried. Carried blocker: No hang-fix patch landed in canonical script. GUIDE44/SHAFIX51/STATUS39 supply no patch | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE30 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE30 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2). DEVSESS2 `SPEC-CURRENT` carried: live at `TEST-GUIDE.md:522-530` `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class `PIT-BOOT-OVERSIZE`, `≥ 1564672` → size-GO only GO*; `APPLICABLE-4096` line 528; `BOOT_bytes=67108864` line 529 `16384×4096=67108864` B, rejected 512B candidate 8388608 B rejected not applicable; line 530 flash gate STOP pending same-session device print-pit. PITGATE2 restates exactly this form live (dump `size=389`, parser sha `d3ed18c8…271b572` match, measured-dump-governs; GUIDE44 leaves BOOT gate + STOP tokens untouched). Gate PASS only on actual PIT dump evidence — spec ≠ dump, spec ≠ evidence: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, `BOOT_bytes` unknown → STOP all. RELEASE30 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump. GUIDE44/SHAFIX51/STATUS39 supply no dump | UNCHANGED | none new (live dump 389 B junk rc2 0 BOOT entries unchanged; remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, spec ≠ dump)) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE30 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress= line; no device session recorded in sources read (GUIDE44/SHAFIX51 supply no session; STATUS39 C4 carried) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE30 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). New subform cleared since RELEASE30: GUIDE44 edits `PHONE-READY.md:48-52` in place (52 lines, 4724 B, sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`; `SUPPLY-SOURCE-FOUND` 1, `AP-PRESENT: YES` 1, `_meta_OS13` 1, stale `It is not present locally yet` 0) and SHAFIX51 fixes `scripts/test-phoneready2.py` (`LIVE-GUARD → FIXED`, post-fix passes=100 fails=0, live phoneready2 tokens in that lane; GUIDE44 harness PASS carried) — evidence-form words only, counted once here. Form still not fully met: both-guides edited-docs form unmet — living docs unchanged since RELEASE30 snapshot: `TEST-GUIDE.md` 661 lines / `BISECT-PROTOCOL.md` 543 lines, gate table `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` STOP-all/oversize/GO* band intact; both-guides counts unchanged (WEBSTOCK1 0, SLOT-ORDER-PROVEN 0, STOCKAP-AUDIT.md 0, size `5853721210` 0, sha `e965bdc6` 0, `_meta_OS13` 0, DEVSESS1 0, DEVSESS2 0, STOCKSESS1 0, STOCKSESS2 0, STOCKZIP1 0, `CP-PRESENT: NO` 0, `slot readiness 2/4` 0, `SUPPLY-SOURCE-FOUND` 0, `WEBSTOCK2` 0 each guide; stale `stock AP is absent` count 1 each guide). Carried subform: SHAFIX50 `LIVE-GUARD → FIXED` hangsynth30 (counted once in RELEASE29, not re-counted) | UNCHANGED | GUIDE44+SHAFIX51 phone-doc fold + phoneready2 harness fix counted once at G5 (evidence-form words only; not a verdict change). Remaining tokens: guides unchanged 661/543, stale `stock AP is absent` count 1 each guide, GUIDE42/STOCKZIP1/CP/STOCKSESS1/STOCKSESS2/WEBSTOCK2 tokens 0 in both guides, STOCK-READY/PHONE-READY third docs only | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE30 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time full sweep rc log and no baseline-vs-new delta note found in sources read (GUIDE44/SHAFIX51/STATUS39 are single-lane harnesses/audits — none is the G6 form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE30 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (`stock AP is absent` count 1 each). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides. RELEASE28 counted WEBSTOCK2 `SUPPLY-SOURCE-FOUND` + GUIDE43 STOCK-READY L40 fold once under G7 (files still NOT on disk, live Downloads CP/CSC DXB1 count 0). GUIDE44 now folds the same S1/S2 supply/AP tokens into `PHONE-READY.md:48-52` (52 lines: supply-source 1, `AP-PRESENT: YES` 1, `_meta_OS13` 1, stale wording 0) — same already-counted tokens propagated to a phone doc, not both guides, no file landed, so NOT re-counted at G7 (counted once at G5 with SHAFIX51 as edited-doc+harness subform); SHAFIX51/STATUS39 supply no supply evidence. Live Downloads CP/CSC DXB1 count 0 this lane re-verifies `DL_CP_CSC_DXB1_COUNT=0`, `CP-PRESENT: NO` retained at STOCK-READY L40 and now also stated absent-on-disk at PHONE-READY `:52`. Form still not fully met: map not documented in both guides, CP/CSC files absent on disk, Heimdall `.lz4` direct `NO-EVIDENCE` (WEBSTOCK1 §3 carried). Quote against the quote above: the gate text requires both-guides documentation (or the size+sha256 branch in the guides); a phone-doc fold supplies neither, so the verdict stays STILL-BLOCKED | UNCHANGED | none new at G7 (WEBSTOCK2/GUIDE43 fold counted once at G7 in RELEASE28; GUIDE44 phone-doc propagation of the same tokens counted once at G5, not here). Remaining tokens: both-guides counts WEBSTOCK1 0 / SLOT-ORDER-PROVEN 0 / STOCKAP 0 / size 0 / sha 0 / `_meta_OS13` 0 / DEVSESS1 0 / DEVSESS2 0 / STOCKSESS1 0 / STOCKSESS2 0 / STOCKZIP1 0 / CP 0 / SUPPLY 0, stale `stock AP is absent` count 1 each guide, CP/CSC files absent on disk | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
audits observed read-only by stat/listdir/token counts only, NO
img hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE30 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the inventory values (inventory log)
plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE30) |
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
state unchanged since RELEASE30 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE30 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
GUIDE44 folds phone-doc words only and SHAFIX51 fixes a harness pin
only (§3, §1 G5). Even so gate PASS still needs landed device PIT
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
  stat sizes restate, do not execute, the dump; GUIDE44 leaves the
  BOOT gate untouched, does not execute it; RELEASE30 form still
  not fully met — `with G2 landed` unmet, FD embedded-only, PIT gate
  pending actual dump `PIT-BOOT-OVERSIZE` / `BOOT-SIZE-NOT-FOUND`,
  live dump 389 B junk rc2 0 BOOT entries; `67108864` B guide
  arithmetic is wording only, web ≠ landed dump, PASS needs on-device
  PIT dump + photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- CHANGED count in summary is 0 — no gate verdict changed since RELEASE30
- UNCHANGED count in summary is 7 — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — one blocker newly refined since RELEASE30,
  under unchanged verdicts, counted once at G5: GUIDE44 folds
  PHONEREADY2 S1/S2 into `PHONE-READY.md:48-52` (edited doc in tree,
  52 lines kept, sha256 `651c755c…90ebe`) and SHAFIX51 clears the
  phoneready2 harness-pass sub-blocker (`LIVE-GUARD → FIXED`,
  post-fix passes=100 fails=0) — evidence-form words only: both
  living guides still 661/543 with all new-token counts 0, stale
  `stock AP is absent` count 1 each guide, so the G5 both-guides
  edited-docs form is still unmet. G7: not newly refined (WEBSTOCK2/
  GUIDE43 fold counted once in RELEASE28; GUIDE44 propagates the same
  supply/AP tokens to `PHONE-READY.md`, files still NOT on disk,
  DL CP/CSC DXB1 count 0 live — counted once at G5 above, not here).
  G3: not refined (live dump 389 B junk rc2 0 BOOT entries unchanged,
  GUIDE44 BOOT gate untouched). G2: not refined (canonical fd12
  count 0 live, `G2-NOT-LANDED` unchanged). G6: not refined (no
  gate-time sweep form; STATUS39 folds no sweep). Verdicts unchanged,
  hence nothing counted under the CHANGED summary.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE30, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (live re-run this lane) — no
  `parsed_int`, no `BOOT_bytes` derivable, no size-GO claim for the
  device this lane. `16384` blocks ×4096 arithmetic (`67108864` B
  verdict factor, 512 rejected `8388608` B) is web-PIT size-only with
  the applicability verdict landed and folded into the guide, not a
  device `BOOT_bytes` derivation. DEVSESS1 §2.1 / DEVSESS2 row 14
  restate the rule: parser emits raw `parsed_int` only, operator
  computes bytes.

## 4. Harness / seed / logs

- `scripts/test-release31.py` (stdlib only, `nice -n 10`, ≤60s, NO
  img hashing, img/PIT stat/listdir only; parser script sha live-match
  only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, CHANGED/UNCHANGED summary counts derived from
  the §1 table, `BLOCKER-REFINED: 1` G5-only GUIDE44+SHAFIX51 form),
  gate rows G1–G7 sequential with per-row delta and verdict counts
  derived from the §1 table and matched to the summary tokens,
  verbatim RELEASE30 evidence and blocker tokens per gate,
  `v0.2.0-alpha-absent` tag token, `PRESENT-L1-L5` token,
  `BOOT-SIZE-NOT-FOUND` token, inventory HEAD token
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (RELEASE30 HEAD
  `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` carried, STATUS39 HEAD
  `7c05f151f2e9d278df7400ed230eb3ccae8faa78` carried),
  GUIDE44 PRESENT tokens (S1/S2 fold `:48-52`, phone sha
  `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`,
  BOOT gate untouched, logs count 13, tmp absent),
  SHAFIX51 snapshot-or-absent tokens (audit PRESENT 6797 B,
  `LIVE-GUARD → FIXED`, passes=100, edited phoneready2 script, no
  dedicated `scripts/test-shafix51.py`, logs count 7, tmp absent),
  STATUS39 snapshot-or-absent tokens (audit PRESENT 46260 B, script
  PRESENT 16592 B, logs count 5, tmp absent; folds no gate flip),
  PHONEREADY2 pre-fold `RUNBOOK-STALE(list)` tokens,
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump) + live parser rc2 + sha recheck,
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
  `BOOT-SIZE-NOT-FOUND` live + parser sha live-match,
  TEST-GUIDE 522 gate-table token and 528 `APPLICABLE-4096` token + 529
  `BOOT_bytes=67108864` token asserted live, STOCK-READY 42 lines + L40
  CP/CSC/`slot readiness 2/4` tokens, PHONE-READY 52 lines + GUIDE44
  S1/S2 tokens asserted live (`SUPPLY-SOURCE-FOUND` ≥1, meta AP,
  `AP-PRESENT: YES`, stale `It is not present locally yet` 0, non-meta
  AP name 0, `67108864` 0), both-guides
  WEBSTOCK1/SLOT/STOCKAP/size/sha/DEVSESS1/DEVSESS2/STOCKSESS1/
  STOCKSESS2/STOCKZIP1/CP/slot-readiness/SUPPLY/WEBSTOCK2/CP-name
  counts 0 + stale absent-AP count 1 asserted live, Downloads CP/CSC
  DXB1 count 0 asserted live, RELEASE30/GUIDE44/PHONEREADY2/SHAFIX51/
  STATUS39 presence printed only snapshot-or-absent, canonical fd12
  count 0 live, tag list `v0.1.0-alpha` only asserted live; HEAD
  printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release31/`, flips
  token `BOOT-SIZE-NOT-FOUND` → `BOOT-SIZE-FOUND` (all occurrences)
  in the tmp copy; seeded verify must FAIL rc1; production audit
  untouched (bytes before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release31/` removed, verified absent. Logs:
  `logs/phase-release31-*.log`.

Deliverables only: this audit, `scripts/test-release31.py`,
`logs/phase-release31-*.log`. No tag created, nothing pushed.
