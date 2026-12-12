# RELEASE21-AUDIT — v0.2.0-alpha gate-state delta since RELEASE20 (report only)

Lane RELEASE21. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s each);
git read-only (`rev-parse`/`tag -l`/`status`) only; img stat/listdir
only, NO hashing (audit carries sha if landed). Scratch only
`tmp/phase-release21/` (deleted at end, verified absent). Logs
`logs/phase-release21-*.log`. Harness `scripts/test-release21.py`.
Sources read: `RELEASE20-AUDIT.md` PRESENT (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7`, chain `READINESS-CHAIN: PRESENT-L1-L5`,
G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G5 `STILL-BLOCKED` with safety1 rc1 stale census
`total=204` vs expected 205 live remaining detail, PIT dump 389 B /
0 BOOT entries rc2 `BOOT-SIZE-NOT-FOUND`), `SHAFIX47-AUDIT.md` (safety1
census 204 + guide39 fixed live-guard, `TEST-GUIDE.md` not edited there),
`SHAFIX48-AUDIT.md` (status22 + hangsynth20 FIXED live-guard post
GUIDE40, edited only those two harness scripts), sibling
`HEALTH37-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot — `PASS: 12`, `FAIL-STATE: 0`, safety1/guide39/
status22/hangsynth20 all PASS rc0 post SHAFIX47/48), sibling
`STATUS26-AUDIT.md` snapshot-or-absent (PRESENT at successor recheck
this lane — `CLAIMS: 13`, `CHANGED: 2` C1 HEAD + C7 disk status claims
only, `UNCHANGED: 11`; C11 `PASS: 0 BLOCKED: 7` unchanged, C13 chain
unchanged, SHAFIX47/SHAFIX48 folds fold no gate verdict).

Gate delta rule this lane: RELEASE20 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE20-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict. A
refined blocker under an unchanged verdict is recorded in its own token
column and counted separately, not as a verdict change. G5 focus this
lane: SHAFIX47/48 harness fixes changed the FAIL-state counts (HEALTH37
`FAIL-STATE: 0` vs HEALTH36 4 FAIL-STATE; safety1 GUIDE39/STATUS22/
HANGSYNTH20-path harnesses now PASS rc0 live this lane, §0/§1) — that
changes the harness-pass subform of the G5 evidence form at RELEASE20
snapshot (there safety1 rc1 `total=204` vs expected 205 was remaining
detail), so the cleared safety sub-blocker counts as one refinement
under an unchanged verdict by the RELEASE19/SHAFIX46 precedent (a
harness-only census fix clearing a named census regression counted
refined there, docs edited only in the harness in that lane too).
Docs themselves were not edited by SHAFIX47/48 (`TEST-GUIDE.md` not
edited in SHAFIX47; `Edited ONLY` the two harness scripts in SHAFIX48)
and stale absent-AP wording remains in both guides, so the full G5
form is still not met and no gate verdict changes. STATUS26 C11 quote:
`SHAFIX47/SHAFIX48 folds fold no gate verdict` — verdict unchanged,
refinement is a sub-blocker token only. G2 stays unchanged (canonical
fd12 count 0 live, `G2-NOT-LANDED`). G3 stays unchanged as a verdict
(spec/guide words ≠ dump evidence: live dump still 389 B junk, 0 BOOT
entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`).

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
fabricated this lane (SHAFIX47/SHAFIX48/HEALTH37/STATUS26 are sibling
lanes' landed work, observed read-only here by stat/token counts only;
`pit-parse` run read-only on the existing junk dump, rc2;
`test-safety1.py`, `test-guide39.py`, `test-status22.py`,
`test-hangsynth20.py` re-run read-only this lane, all rc0 PASS,
inventory/safety logs).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release21-inventory.log`, checked
2026-12-12T02:17:05+02:00 this lane, with successor recheck
2026-12-12T02:18:45+02:00 for siblings landed mid-window. Values are
those snapshots, not a live claim after them; HEAD and sibling state
may move again (HEALTH37 and STATUS26 landed during this lane's
opening window — a landing after the recheck is a successor-lane
recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (`git rev-parse HEAD`, inventory log; RELEASE20 snapshot HEAD `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE20-AUDIT.md` | PRESENT 29858 B 294 lines — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, dump 389 B junk rc2, 0 BOOT entries), G5 safety1 rc1 `total=204` vs expected 205 remaining detail |
| `SHAFIX47-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 7305 B 144 lines, `tmp/phase-shafix47` absent) — census total 204 lines, per-file 86/17/84/7/10, `SAFE-CONSISTENT: 204`, contradiction 0, coverage all 204 censused lines; `scripts/test-safety1.py` PASS rc0 per its audit, guide39 live-guard FIXED to GUIDE40 tokens PASS rc0; edited only `scripts/test-safety1.py` and `scripts/test-guide39.py`, `TEST-GUIDE.md` not edited there |
| `SHAFIX48-AUDIT.md` sibling | PRESENT at inventory snapshot (audit PRESENT 7781 B 125 lines, `tmp/phase-shafix48` absent) — status22 + hangsynth20 classified LIVE-GUARD → FIXED (OBSOLETE-BY-DESIGN considered, rejected); post-fix `RESULT PASS` rc0 each per its audit; edited only `scripts/test-status22.py` and `scripts/test-hangsynth20.py` |
| `HEALTH37-AUDIT.md` sibling | PRESENT at inventory snapshot (snapshot-or-absent; audit PRESENT 13175 B 237 lines, `scripts/test-health37.py` PRESENT 2980 B, `logs/phase-health37-*` count 18 at recheck, `tmp/phase-health37` absent) — `PASS: 12`, `FAIL-STATE: 0`, `OBSOLETE-BY-DESIGN: 0`, `TOTAL: 12`; safety1 `RESULT PASS: 0 failure(s), 43 checks`, guide39 `RESULT PASS: 0 failure(s), 16 checks`, status22 and hangsynth20 `RESULT PASS`, all rc0 post SHAFIX47/48 (delta vs HEALTH36 PASS 8 FAIL-STATE 4, delta PASS +4 FAIL-STATE −4) |
| `STATUS26-AUDIT.md` sibling | PRESENT at successor recheck (snapshot-or-absent; audit PRESENT 32013 B 410 lines at 02:18:45 stat, `scripts/test-status26.py` PRESENT 12691 B, `logs/phase-status26-*` count 4 at recheck, `tmp/phase-status26` absent) — `CLAIMS: 13`, status `CHANGED: 2` (C1 HEAD + C7 disk), `UNCHANGED: 11`; C8 flash gate still GATED/STOP, C11 `PASS: 0 BLOCKED: 7` unchanged with SHAFIX47/SHAFIX48 folds fold no gate verdict, C13 chain unchanged. Status claims, not release gates — folds no gate `CHANGED` |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only, 0 `Entry #` blocks); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (live re-run this lane, `logs/phase-release21-pitparse.log`) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE20 snapshot 661 / 543) |
| Safety/guide harnesses (live) | `scripts/test-safety1.py` re-run this lane rc0 PASS (`RESULT PASS: 0 failure(s), 43 checks`, `logs/phase-release21-safety1.log`), `scripts/test-guide39.py` rc0 PASS (`RESULT PASS: 0 failure(s), 16 checks`), `scripts/test-status22.py` rc0 PASS, `scripts/test-hangsynth20.py` rc0 PASS — all post SHAFIX47/48 live-guard fixes, congruent with HEALTH37 PASS rc0 runs |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE20 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE20; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE20 verdict (quote) | Current evidence check (RELEASE20 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE20 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS26 C4 photo outstanding carried; HEALTH37/SHAFIX47/SHAFIX48 folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE20 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. SHAFIX47/48 are harness-expectation fixes only, no patch landed | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE20 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE20 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2); HEALTH37/STATUS26/SHAFIX47/SHAFIX48 since RELEASE20 snapshot fold no gate PASS (health snapshot, status snapshot, harness live-guard fixes); STATUS26 C8/C11/C13 confirm GATED spec≠dump + `PASS: 0 BLOCKED: 7` + chain unchanged. GUIDE40 fold live at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`), `≥ 1564672` → size-GO only (GO*) (bisect 1517568 B smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B proven-fit), lines 527-530: `Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT 16384 blocks (wrong-device SM-A716 excluded).` / `APPLICABLE-4096 (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.` / `BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.` / `Flash gate STOP pending same-session device print-pit: heimdall print-pit > tmp/phase-flash-pit.txt + pit-parse rc0 + stated F; web PIT is not a device dump.` Vs RELEASE20 the guide wording and applicable verdict are unchanged (already counted in RELEASE19 there, GUIDE40 propagation not re-counted): spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE20 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | none new (guide wording unchanged since RELEASE20, verdict unchanged: `APPLICABLE-4096` already counted in RELEASE19, not re-counted; spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4); remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2, 0 BOOT entries, spec ≠ dump) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE20 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS26 C4 photo outstanding carried; HEALTH37/SHAFIX folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE20 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs since RELEASE20 snapshot: `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` + STOP-all/oversize/GO* decision band, still 661 lines (inventory log, unchanged counts, blob unchanged per STATUS26 C8); `SHAFIX47-AUDIT.md` PRESENT — census 204 superseding (TEST-GUIDE.md 86 token lines, total 204, per-file 86/17/84/7/10) with `test-safety1.py` PASS rc0 per its audit and live re-run this lane rc0 (`RESULT PASS: 0 failure(s), 43 checks`, safety log), clearing the RELEASE20-named GUIDE40 census regression (`total=204` vs expected 205, safety1 rc1 there); `test-guide39.py` PASS rc0 live (GUIDE40 live tokens `APPLICABLE-4096`, `BOOT_bytes=67108864`); `SHAFIX48-AUDIT.md` PRESENT — status22 + hangsynth20 LIVE-GUARD → FIXED, both PASS rc0 per its audit and live re-run this lane rc0; HEALTH37 PRESENT — 12/12 PASS rc0, FAIL-STATE 0, confirming all four flips at run turn. Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log), and SHAFIX47/48 edited harnesses only (docs not edited there), so edited-doc form is still not fully met despite the cleared safety sub-blocker. RELEASE19 precedent (SHAFIX46 harness-only census fix clearing the GUIDE39 regression counted refined there) applies: the GUIDE40 regression clearing is new since RELEASE20 and counted here as this lane's single G5 refinement, not a re-count of RELEASE19; STATUS26 C11 quote `SHAFIX47/SHAFIX48 folds fold no gate verdict` — verdict unchanged | UNCHANGED | refined sub-blocker, verdict unchanged (safety census sub-blocker cleared by SHAFIX47: census 204 `SAFE-CONSISTENT: 204` + live safety1 rc0 PASS this lane, guide39/status22/hangsynth20 rc0 PASS live, HEALTH37 FAIL-STATE 0; remaining token stale `stock AP is absent` count 1 each guide) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE20 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read (HEALTH37 is a 12-harness health snapshot, STATUS26 a 13-claim status snapshot — neither is the full harnsweep gate form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE20 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
specs/folds observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE20 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:17:05+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE20) |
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
state unchanged since RELEASE20 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE20 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
one blocker newly refined this lane (G5, §1), hence the refined
count in §3 under unchanged verdicts. G3's PIT-spec refinement was
counted in RELEASE13, WEBPIT1 source existence in RELEASE16,
WEBPIT2 `FACTOR-CONFLICT` in RELEASE17, WEBPIT3 `APPLICABLE-4096`
in RELEASE19, and G5's SHAFIX46 census clearing in RELEASE19;
none is re-counted here.
SHAFIX47/48 effect this lane: harness live-guard fixes only —
safety1 census tokens updated to measured census 204 and guide39
tokens updated to GUIDE40 live wording (`APPLICABLE-4096`,
`BOOT_bytes=67108864`), status22 tokens and hangsynth20 live lines
updated to GUIDE40 lines (both FIXED, not obsolete-by-design);
docs not edited in those lanes, on-device PIT dump still required
for G3 PASS, web ≠ dump; even so gate PASS still needs landed device
PIT dump evidence with a stated `F` plus photo gates G1/G4
(web/spec ≠ dump, on-device PIT dump required; size-GO ≠ flash-GO).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38/GUIDE39/GUIDE40
  TEST-GUIDE wording + WEBPIT1 landed `NO-EVIDENCE` + WEBPIT2 landed
  `FACTOR-CONFLICT` already counted in RELEASE17 + WEBPIT3 landed
  `APPLICABLE-4096` counted in RELEASE19 refine the PIT form;
  RELEASE20 form still not fully met — `with G2 landed` unmet,
  FD embedded-only, PIT gate pending actual dump `PIT-BOOT-OVERSIZE`
  / `BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2 0 BOOT entries;
  `67108864` B guide arithmetic is wording only,
  both size-only clear, spec/web ≠ landed dump, PASS needs
  on-device PIT dump + photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE20
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 1` — one blocker newly refined since RELEASE20,
  under an unchanged verdict. G5: refined sub-blocker only
  (SHAFIX47 PRESENT at snapshot, census 204 `SAFE-CONSISTENT: 204`,
  live `test-safety1.py` rc0 PASS this lane clears the GUIDE40 census
  regression `total=204` vs expected 205 named in RELEASE20 where
  safety1 was rc1; guide39 PASS rc0 live; SHAFIX48 status22 +
  hangsynth20 FIXED live-guard PASS rc0 live; HEALTH37 PRESENT
  confirms `PASS: 12` with `FAIL-STATE: 0` at run turn — the
  FAIL-state counts changed, the harness-pass subform of the G5
  evidence form changed, docs did not (`TEST-GUIDE.md` not edited in
  SHAFIX47, edited only harness scripts in SHAFIX48), and STATUS26
  C11 quote `SHAFIX47/SHAFIX48 folds fold no gate verdict` holds:
  verdict unchanged, refinement is sub-blocker only, counted once
  here by the RELEASE19/SHAFIX46 precedent, not a re-count of
  RELEASE19; remaining token stale `stock AP is absent` count 1
  each guide). G3: not refined (guide wording unchanged since
  RELEASE20, `APPLICABLE-4096` already counted in RELEASE19 not
  re-counted; live dump 389 B junk rc2 0 BOOT entries, on-device PIT
  dump still required for PASS, web ≠ dump). G2: not refined
  (canonical fd12 count 0 live, `G2-NOT-LANDED` unchanged; harness
  fixes are not a patch). STATUS26 status `CHANGED: 2` are its C1
  HEAD + C7 disk status claims, not release gates (its C11 carries
  `PASS: 0 BLOCKED: 7` unchanged), so it folds no gate `CHANGED`.
  Verdicts unchanged, hence nothing counted under `CHANGED`.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE20, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (live re-run this lane) — no
  `BOOT_bytes` derivable, no size-GO claim for the device this lane.
  `16384` blocks ×4096 arithmetic (`67108864` B verdict
  factor, 512 rejected `8388608` B) is web-PIT size-only with the
  applicability verdict landed and folded into the guide, not a
  device `BOOT_bytes` derivation.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8869994496`, margin `+1428074496` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release21.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE20 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`,
  GUIDE38/GUIDE39/GUIDE40 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `APPLICABLE-4096` line 528 + `BOOT_bytes=67108864` line 529,
  `FACTOR-CONFLICT` count 0 in guide),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump),
  SHAFIX47 PRESENT-at-snapshot tokens (census 204,
  `SAFE-CONSISTENT: 204`, per-file 86/17/84/7/10,
  `TEST-GUIDE.md` not edited there),
  SHAFIX48 PRESENT-at-snapshot tokens (status22 + hangsynth20 FIXED
  live-guard, edited only those scripts),
  HEALTH37 PRESENT-at-snapshot tokens (`PASS: 12`, `FAIL-STATE: 0`,
  `OBSOLETE-BY-DESIGN: 0`, TOTAL 12, harness-pass quotes),
  STATUS26 PRESENT-at-snapshot tokens (`CLAIMS: 13`, status
  `CHANGED: 2` C1/C7 claims, C8/C11/C13 tokens,
  `SHAFIX47/SHAFIX48 folds fold no gate verdict`),
  WEBPIT3 carried tokens (`APPLICABLE-4096`, 4096 applicable,
  `67108864` verdict factor, `8388608` rejected, not still-conflict,
  on-device-dump-for-PASS rule, web ≠ dump, Device Type `8`,
  `8 => Self::UFS`, `DeviceType::UFS => 4096`, `UFS 2.1`, `103435`,
  `A71_EUR_OPEN.pit`, thresholds GO under both),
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
  asserted live, SHAFIX47/SHAFIX48/HEALTH37/STATUS26 presence printed
  only snapshot-or-absent, canonical fd12 count 0 live, tag list
  `v0.1.0-alpha` only asserted live; DF and HEAD printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release21/`, flips
  token `67108864` → `67108865` (all occurrences) in the tmp copy;
  seeded verify must FAIL rc1; production audit untouched (bytes
  before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release21/` removed, verified absent. Logs:
  `logs/phase-release21-*.log`.

Deliverables only: this audit, `scripts/test-release21.py`,
`logs/phase-release21-*.log`. No tag created, nothing pushed.
