# RELEASE22-AUDIT — v0.2.0-alpha gate-state delta since RELEASE21 (report only)

Lane RELEASE22. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s each);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release22/` (deleted at end, verified absent). Logs
`logs/phase-release22-*.log`. Harness `scripts/test-release22.py`.
Sources read: `RELEASE21-AUDIT.md` PRESENT (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7`, `BLOCKER-REFINED: 1` G5 refined by
SHAFIX47/48, chain `READINESS-CHAIN: PRESENT-L1-L5`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, PIT dump 389 B / 0 BOOT entries rc2
`BOOT-SIZE-NOT-FOUND`), sibling `WEBSTOCK1-AUDIT.md` snapshot-or-absent
(PRESENT at this lane's inventory snapshot, mtime 2026-12-12T02:20:56 —
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, Odin slot-assignment verdict for
exact `SM-A715F`; was ABSENT at STATUS27/HEALTH38 snapshots), sibling
`HEALTH38-AUDIT.md` snapshot-or-absent (PRESENT — clean
`PASS: 12`, `FAIL-STATE: 0`, `TOTAL: 12`, delta vs HEALTH37 PASS ±0),
sibling `STATUS27-AUDIT.md` snapshot-or-absent (PRESENT — `CLAIMS: 13`,
`CHANGED: 2` C1 HEAD + C7 disk status claims only, `UNCHANGED: 11`; C11
`PASS: 0 BLOCKED: 7` carries, WEBSTOCK1 ABSENT at its freeze so its
stock-restore slot-order item is a successor-lane recheck folded here),
sibling `acpi/HANGSYNTH23-AUDIT.md` snapshot-or-absent (PRESENT —
`READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
boot-cause NONE, folds no release-gate verdict here).

Gate delta rule this lane: RELEASE21 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE21-AUDIT.md` §1, then CHANGED/UNCHANGED on the verdict. A
refined blocker under an unchanged verdict is recorded in its own token
column and counted separately, not as a verdict change. This lane's one
new refinement is the WEBSTOCK1 stock-restore slot-order sub-evidence
under G7 (§1 G7, §Stock-restore gates): STATUS27 carried it ABSENT with
no slot-order verdict landed; WEBSTOCK1 now lands
`SLOT-ORDER-PROVEN` in tree (assignment map BL→BL, AP→AP, CP→CP,
CSC/HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data, S1
strong-exact-secondary). It refines the slot-order subform of the
stock-restore path only: neither guide is edited by WEBSTOCK1
(WEBSTOCK1/SLOT-ORDER-PROVEN counts 0 in both guides, §0), CP/CSC
exact-build packages are still not verified on disk per WEBSTOCK1 §4,
and Heimdall `.lz4` direct restore stays `NO-EVIDENCE` per its §3, so
both stock-restore-related gate forms (G5 edited-docs, G7
documented-path-in-both-guides) are still not met and no verdict flips.
HEALTH38 (delta ±0 vs HEALTH37), STATUS27 (C1/C7 status claims, C11
carried), and HANGSYNTH23 (PASS-L5 build-chain, boot-cause NONE) fold no
gate verdict and no new refinement (G5's SHAFIX47/48 refinement was
counted once in RELEASE21, not re-counted). G3 stays unchanged (live
dump still 389 B junk, 0 BOOT entries, pit-parse rc2
`BOOT-SIZE-NOT-FOUND`; WEBSTOCK1 slot order is not PIT dump evidence).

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
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (WEBSTOCK1/HEALTH38/STATUS27/HANGSYNTH23 are sibling
lanes' landed work, observed read-only here by stat/token counts only;
`pit-parse` run read-only on the existing junk dump, rc2,
`logs/phase-release22-pitparse.log`).

## Stock-restore gates vs WEBSTOCK1 verdict (gate text quoted)

Original gate definitions (`RELEASE-AUDIT.md` G5/G7, carried verbatim
through RELEASE21 §1 forms):

- G5 criterion: "`TEST-GUIDE.md` and `BISECT-PROTOCOL.md` updated: new
  FD12+ sha/size/order/gate wording in both; no stale "boot11 only" or
  absent-AP wording contradicting the new state" — evidence form:
  "Edited docs in tree + their harnesses pass (tokens for new sha/order
  present)".
- G7 criterion: "Stock recovery path documented (STOCKAP
  snapshot-or-absent): exact-variant AP filename, Download Mode +
  stock-restore path, and the absent-AP warning stated consistently in
  `TEST-GUIDE.md` §recovery/`BISECT-PROTOCOL.md` Safety, citing
  `STOCKAP-AUDIT.md`" — evidence form: "Documented path in both guides +
  snapshot state stated (AP still absent at spec time, see §0); if AP
  has arrived by gate time, record its size+sha256 instead".

WEBSTOCK1 effect on those forms: the slot-assignment map is now proven
in tree (`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, S1 exact `SM-A715F` +
exact build `A715FXXSBDXB1` matching on-disk BL/AP filenames, map
BL→BL / AP→AP / CP→CP / CSC→CSC / HOME_CSC→CSC slot), which is the
order sub-evidence the stock-restore path needed and STATUS27 left
ABSENT. But WEBSTOCK1 edits no guide: live counts are WEBSTOCK1 0,
SLOT-ORDER-PROVEN 0, STOCKAP-AUDIT.md 0, size `5853721210` 0, sha prefix
`e965bdc6` 0, `_meta_OS13` 0 in both guides, and stale
`stock AP is absent` count 1 each guide (§0) — so G5's edited-docs form
and G7's both-guides-documented form (incl. the
size+sha256-recorded branch, AP having arrived per APVERIFY) remain
unmet. WEBSTOCK1 §4 also records CP/CSC/HOME_CSC packages matching the
exact build are not verified on disk (local docs verify only BL+AP
zips), so a 4-slot load still lacks files, and its §3 records
NO-EVIDENCE for Heimdall flashing the `.lz4` AP tar directly. Verdict
effect: none on G5 or G7 (both UNCHANGED, STILL-BLOCKED, §1); token
effect: one refined sub-blocker counted under G7 (§3), not a re-count
of RELEASE21's G5 refinement (not a re-count of RELEASE21).
Slot order proven ≠ documented in both guides ≠ files on disk ≠ flash GO.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release22-inventory.log`, checked
2026-12-12T02:21:38+02:00 this lane. Values are that snapshot, not a
live claim after it; HEAD and sibling state may move again (a landing
after the snapshot is a successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (`git rev-parse HEAD`, inventory log; RELEASE21 snapshot HEAD `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE21-AUDIT.md` | PRESENT 28892 B 295 lines — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G5 SHAFIX47/48), chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, dump 389 B junk rc2, 0 BOOT entries) |
| `WEBSTOCK1-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 10786 B 212 lines, `scripts/test-webstock1.py` PRESENT 3345 B, `logs/phase-webstock1-*` count 4, `tmp/phase-webstock1` absent) — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (top, once), S1 Samfrew exact SM-A715F/A715FXXSBDXB1 full fetch, map BL→BL AP→AP CP→CP CSC/HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data; `boot.img.lz4` present in AP tar per local context; §3 Heimdall direct .lz4 `NO-EVIDENCE`, §4 CP/CSC/HOME_CSC exact-build packages not verified on disk. Was ABSENT at STATUS27/HEALTH38 snapshots |
| `HEALTH38-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 9783 B 182 lines, `scripts/test-health38.py` PRESENT 2819 B, `logs/phase-health38-*` count 18, `tmp/phase-health38` absent) — `PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`, `ABSENT: 0`, `TOTAL: 12`, clean 12/12; delta vs HEALTH37 PASS ±0 FAIL-STATE ±0 TOTAL ±0 at bf52108b; safety1/guide39/status22/hangsynth20 all PASS rc0 (RELEASE21 G5 refinement stands, no new subform change) |
| `STATUS27-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 34228 B 445 lines, `scripts/test-status27.py` PRESENT 13623 B, `logs/phase-status27-*` count 3, `tmp/phase-status27` absent) — `CLAIMS: 13`, status `CHANGED: 2` (C1 HEAD + C7 disk), `UNCHANGED: 11`; C4 photo outstanding, C8 flash GATED/STOP blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, C11 `PASS: 0 BLOCKED: 7` carried, C13 chain carried; WEBSTOCK1 ABSENT at its 2026-12-12T02:19:48 freeze (successor recheck folded here). Status claims, not release gates — folds no gate verdict change |
| `acpi/HANGSYNTH23-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 30566 B 341 lines, `scripts/test-hangsynth23.py` PRESENT 16255 B, `logs/phase-hangsynth23-*` count 6, `tmp/phase-hangsynth23` absent) — `READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`, `DELTA-ROWS: 4`, boot-cause NONE on every row; RELEASE20 fold `PASS: 0 BLOCKED: 7` gate delta only. Build-chain/registry state, not a release-gate PASS — folds no gate verdict change |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only, 0 `Entry #` blocks); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (live re-run this lane, `logs/phase-release22-pitparse.log`) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE21 snapshot 661 / 543); both: `stock AP is absent` count 1, `STOCKAP-AUDIT.md` count 0, `5853721210` count 0, `e965bdc6` count 0, `_meta_OS13` count 0, `WEBSTOCK1` count 0, `SLOT-ORDER-PROVEN` count 0; Odin count TEST-GUIDE 1 (generic Download Mode recovery line, no slot map) / BISECT-PROTOCOL 0 |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present (carried from RELEASE21, not re-run; 803.2s vs ≤60s cap) |

## 1. Gate delta table G1–G7 — RELEASE21 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE21; a refined blocker token under
an unchanged verdict does not count as CHANGED.

| Gate | RELEASE21 verdict (quote) | Current evidence check (RELEASE21 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE21 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS27 C4 photo outstanding carried; WEBSTOCK1/HEALTH38/HANGSYNTH23 folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE21 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. WEBSTOCK1/HEALTH38/STATUS27/HANGSYNTH23 are audits/reports only, no patch landed | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE21 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE21 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2); WEBSTOCK1/HEALTH38/STATUS27/HANGSYNTH23 since RELEASE21 snapshot fold no gate PASS (slot-order web verdict, health snapshot, status snapshot, registry PASS-L5). GUIDE40 fold live at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`), `≥ 1564672` → size-GO only (GO*) (bisect 1517568 B smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B proven-fit), lines 527-530: `Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT 16384 blocks (wrong-device SM-A716 excluded).` / `APPLICABLE-4096 (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.` / `BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.` / `Flash gate STOP pending same-session device print-pit: heimdall print-pit > tmp/phase-flash-pit.txt + pit-parse rc0 + stated F; web PIT is not a device dump.` Vs RELEASE21 the guide wording is unchanged (661 lines, blob carried): spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE21 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump. WEBSTOCK1 slot order does not supply PIT evidence (different form: Odin file→slot map, not device BOOT size) | UNCHANGED | none new (live dump 389 B junk rc2 0 BOOT entries unchanged; remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, spec ≠ dump)) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE21 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS27 C4 carried; sibling folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE21 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs unchanged since RELEASE21 snapshot: `TEST-GUIDE.md` 661 lines / `BISECT-PROTOCOL.md` 543 lines, gate table `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` STOP-all/oversize/GO* band intact; HEALTH38 PRESENT clean 12/12 (`PASS: 12` `FAIL-STATE: 0` `TOTAL: 12`, delta vs HEALTH37 ±0) confirms the RELEASE21-counted SHAFIX47/48 harness-pass subform stands (safety1/guide39/status22/hangsynth20 PASS rc0 there) with no new subform change since RELEASE21 — not re-counted. Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log); WEBSTOCK1 not edited into either guide (WEBSTOCK1/SLOT-ORDER-PROVEN counts 0 both, size/sha/`_meta_OS13` counts 0 both), so the edited-docs-in-both-guides form is still unmet despite the in-tree slot-order audit. STATUS27 C11 carries `PASS: 0 BLOCKED: 7` | UNCHANGED | none new (RELEASE21 G5 refinement stands via HEALTH38 clean 12/12, not re-counted; remaining token stale `stock AP is absent` count 1 each guide, WEBSTOCK1 tokens 0 in guides) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE21 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read (HEALTH38 is a 12-harness health snapshot, STATUS27 a 13-claim status snapshot — neither is the full harnsweep gate form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE21 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides. New since RELEASE21: `WEBSTOCK1-AUDIT.md` PRESENT in tree with `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` — complete Odin assignment map for exact SM-A715F (BL→BL, AP→AP, CP→CP, CSC→CSC erases, HOME_CSC→CSC slot keeps data; S1 strong-exact-secondary, S2/S3 corroborate; assignment sense only, no temporal loading order claimed). That lands the slot-order sub-evidence STATUS27 carried ABSENT, refining the stock-restore path subform. Form still not fully met: map is in WEBSTOCK1 audit only, not documented in both guides (WEBSTOCK1 count 0, SLOT-ORDER-PROVEN count 0, Odin slot map absent in both guides), CP/CSC/HOME_CSC exact-build packages not verified on disk (WEBSTOCK1 §4), Heimdall `.lz4` direct `NO-EVIDENCE` (WEBSTOCK1 §3) | UNCHANGED | refined sub-blocker, verdict unchanged (WEBSTOCK1 `SLOT-ORDER-PROVEN` landed in tree since RELEASE21/STATUS27-ABSENT: slot-assignment sub-evidence now strong-sourced; remaining tokens: both-guides counts WEBSTOCK1 0 / SLOT-ORDER-PROVEN 0 / STOCKAP 0 / size 0 / sha 0 / `_meta_OS13` 0, stale `stock AP is absent` count 1 each guide, CP/CSC files unverified on disk) | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
audits observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE21 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:21:38+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE21) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; `APPLICABLE-4096` guide wording only, spec/web ≠ landed dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE21 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE21 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
one blocker newly refined this lane (G7 slot-order, §1), hence the
refined count in §3 under unchanged verdicts. G5's SHAFIX47/48
refinement was counted in RELEASE21 and is not re-counted here;
WEBSTOCK1's slot-order landing is new since RELEASE21 (ABSENT at
STATUS27 freeze) and counted once here under G7. Even so gate PASS
still needs landed device PIT dump evidence with a stated `F` plus
photo gates G1/G4 (web/spec ≠ dump, on-device PIT dump required;
size-GO ≠ flash-GO; slot-order map ≠ PIT dump ≠ guide fold).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38/GUIDE39/GUIDE40
  TEST-GUIDE wording + WEBPIT1/WEBPIT2/WEBPIT3 folds refine the PIT
  form as counted in RELEASE13/17/19; RELEASE21 form still not fully
  met — `with G2 landed` unmet, FD embedded-only, PIT gate pending
  actual dump `PIT-BOOT-OVERSIZE` / `BOOT-SIZE-NOT-FOUND`, live dump
  389 B junk rc2 0 BOOT entries; `67108864` B guide arithmetic is
  wording only, web ≠ landed dump, PASS needs on-device PIT dump +
  photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- CHANGED count in summary is 0 — no gate verdict changed since RELEASE21
  (STATUS27 status `CHANGED: 2` are its C1 HEAD + C7 disk status claims,
  not release gates; its C11 carries `PASS: 0 BLOCKED: 7` unchanged)
- UNCHANGED count in summary is 7 — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — one blocker newly refined since RELEASE21,
  under an unchanged verdict. G7: refined sub-blocker only
  (WEBSTOCK1 PRESENT at snapshot with
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` — slot-assignment map
  BL→BL/AP→AP/CP→CP/CSC→CSC/HOME_CSC→CSC slot strong-sourced for exact
  SM-A715F since STATUS27 carried WEBSTOCK1 ABSENT; guides not edited
  there, counts in guides WEBSTOCK1 0 / SLOT-ORDER-PROVEN 0 /
  STOCKAP-AUDIT.md 0 / size `5853721210` 0 / sha `e965bdc6` 0 /
  `_meta_OS13` 0, stale `stock AP is absent` count 1 each guide,
  CP/CSC/HOME_CSC exact-build packages not verified on disk per
  WEBSTOCK1 §4, Heimdall `.lz4` direct NO-EVIDENCE per §3 — verdict
  unchanged, refinement is sub-blocker only, counted once here).
  G5: not newly refined (SHAFIX47/48 sub-blocker was counted in
  RELEASE21; HEALTH38 clean 12/12 delta ±0 vs HEALTH37 confirms it
  stands, not re-counted; guides unchanged). G3: not refined (live
  dump 389 B junk rc2 0 BOOT entries unchanged, on-device PIT dump
  still required for PASS, web/spec ≠ dump; WEBSTOCK1 slot order is a
  different evidence form). G2: not refined (canonical fd12 count 0
  live, `G2-NOT-LANDED` unchanged). HANGSYNTH23 PASS-L5 is build-chain
  state, STATUS27 C1/C7 are status claims — neither folds a gate change.
  Verdicts unchanged, hence nothing counted under the CHANGED summary.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE21, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (live re-run this lane) — no
  `BOOT_bytes` derivable, no size-GO claim for the device this lane.
  `16384` blocks ×4096 arithmetic (`67108864` B verdict factor, 512
  rejected `8388608` B) is web-PIT size-only with the applicability
  verdict landed and folded into the guide, not a device `BOOT_bytes`
  derivation.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8856391680`, margin `+1414471680` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release22.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, CHANGED/UNCHANGED summary counts,
  `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE21 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (RELEASE21 HEAD
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` carried),
  GUIDE38/GUIDE39/GUIDE40 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `APPLICABLE-4096` line 528 + `BOOT_bytes=67108864` line 529,
  `FACTOR-CONFLICT` count 0 in guide),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump),
  WEBSTOCK1 PRESENT-at-snapshot tokens (`SLOT-ORDER-PROVEN` verdict,
  S1 exact-device quote, assignment map BL→BL/AP→AP/CP→CP/
  CSC+HOME_CSC→CSC slot, CSC erases / HOME_CSC keeps data,
  `boot.img.lz4`, `A715FXXSBDXB1`, Heimdall #502 `NO-EVIDENCE`,
  CP/CSC-not-verified-on-disk token, guides-counts-0 tokens),
  HEALTH38 PRESENT-at-snapshot tokens (clean `PASS: 12`,
  `FAIL-STATE: 0`, `TOTAL: 12`, delta ±0 vs HEALTH37),
  STATUS27 PRESENT-at-snapshot tokens (`CLAIMS: 13`, status
  `CHANGED: 2` C1/C7 claims carried inline, C4/C8/C11/C13 tokens,
  WEBSTOCK1-ABSENT-at-its-freeze successor token),
  HANGSYNTH23 PRESENT-at-snapshot tokens (`READINESS-CHAIN: PASS-L5`,
  registry carried 29 DEAD=27 LIVE=2, boot-cause NONE),
  RELEASE21 carried tokens (G5 SHAFIX47/48 refinement counted there,
  not re-counted; `BLOCKER-REFINED: 1` RELEASE21 form noted in text),
  G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `BOOT-SIZE-NOT-FOUND`, the CHAIN token as found
  (`READINESS-CHAIN: PRESENT-L1-L5` plus the five L1–L5 tokens in §2,
  L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and
  L5 token as found `CHAIN-L5-FD12=PRESENT-PASS`), `16384` token,
  FD12BUILD/R09FD4 PASS tokens quoted (not re-hashed live), and live
  rechecks (feeds listdir count 2 + symlink `readlink=mu_basecore-89034cbb`,
  HEAD via expected, GenFw bin PRESENT via expected path stat size
  335784 + exec, wrapper 43 B stat, GenFds PRESENT-VIA-SYMLINK via
  expected path stat sizes, L4 r09rev PRESENT in `out/` listdir + stat
  size 1564672 only no hash, L5 boot12-fd12 img stat + size 1564672
  asserted, bisect 1517568 + pristine 1488896 img stat asserted, PIT
  dump stat 389 asserted, TEST-GUIDE 522 gate-table token and
  528 `APPLICABLE-4096` token + 529 `BOOT_bytes=67108864` token
  asserted live, both-guides WEBSTOCK1/SLOT/STOCKAP/size/sha counts 0 +
  stale absent-AP count 1 asserted live, WEBSTOCK1/HEALTH38/STATUS27/
  HANGSYNTH23 presence printed only snapshot-or-absent, canonical fd12
  count 0 live, tag list `v0.1.0-alpha` only asserted live; DF and HEAD
  printed snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release22/`, flips
  token `67108864` → `67108865` (all occurrences) in the tmp copy;
  seeded verify must FAIL rc1; production audit untouched (bytes
  before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release22/` removed, verified absent. Logs:
  `logs/phase-release22-*.log`.

Deliverables only: this audit, `scripts/test-release22.py`,
`logs/phase-release22-*.log`. No tag created, nothing pushed.
