# RELEASE20-AUDIT — v0.2.0-alpha gate-state delta since RELEASE19 (report only)

Lane RELEASE20. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`log`/`tag -l`/`status`) only; img stat/listdir
only, NO hashing (audit carries sha if landed). Scratch only
`tmp/phase-release20/` (deleted at end, verified absent). Logs
`logs/phase-release20-*.log`. Harness `scripts/test-release20.py`.
Sources read: `RELEASE19-AUDIT.md` (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7` / `BLOCKER-REFINED: 2`, chain
`READINESS-CHAIN: PRESENT-L1-L5`, G3 `BLOCKER-REFINED APPLICABLE-4096
67108864B` — WEBPIT3 landed verdict `APPLICABLE-4096`, BOOT
`16384 * 4096` = `67108864` B, 512 candidate `8388608` B rejected,
`TEST-GUIDE.md:528` then still `FACTOR-CONFLICT` no-pick, live PIT dump
`tmp/phase-flash-pit.txt` 389 B / 0 BOOT entries, pit-parse rc2
`BOOT-SIZE-NOT-FOUND`; G5 refinement SHAFIX46 census 205 cleared),
sibling `GUIDE40-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot — `TEST-GUIDE.md:527-530` WEBPIT3 applicable fold,
see §0/§1 G3 actual quote; safety1/guide39 harness stale rc1 expected
per its audit), sibling `STATUS23-AUDIT.md` snapshot-or-absent
(PRESENT at this lane's inventory snapshot — `CLAIMS: 13`,
`CHANGED: 3` C1 HEAD + C7 disk + C8 TEST-GUIDE worktree fold status
claims only, `UNCHANGED: 10`; C8 gate still GATED/STOP, C11
`PASS: 0 BLOCKED: 7` unchanged, C13 chain unchanged; its snapshot had
`GUIDE40-AUDIT.md` ABSENT with the fold in-flight in the worktree),
sibling `acpi/HANGSYNTH21-AUDIT.md` snapshot-or-absent (PRESENT at
this lane's inventory snapshot at `acpi/HANGSYNTH21-AUDIT.md` — D21-01
GUIDE40 fold live in guide with gate STOP unchanged, D21-02 WEBPIT3
BOOT `67108864` B sourced size-GO STOP pending dump, D21-03 RELEASE19
landed `PASS: 0 BLOCKED: 7` / `CHANGED: 0`; boot-cause effect NONE on
every row; its snapshot had `GUIDE40-AUDIT.md` ABSENT, fold verified
live).

Gate delta rule this lane: RELEASE19 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE19-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict. A
refined blocker under an unchanged verdict is recorded in its own token
column and counted separately, not as a verdict change. G3 focus this
lane: GUIDE40 folded the already-landed WEBPIT3 `APPLICABLE-4096`
verdict into `TEST-GUIDE.md:527-530` — TEST-GUIDE wording only,
verdict unchanged (actual guide quote in §1: `APPLICABLE-4096`
type8 UFS sourced, `BOOT_bytes=67108864`, rejected `8388608`,
flash STOP line 530 unchanged). Per the RELEASE18/GUIDE39 precedent
(guide propagation of WEBPIT2 arithmetic already counted in RELEASE17
was not re-counted), GUIDE40 propagation of WEBPIT3 already counted
in RELEASE19 is not re-counted as a new refinement. G5: GUIDE40 edit
reopened the safety census stale state (`total=204` vs expected 205
per GUIDE40 audit, live safety1 rc1 FAIL this lane) — remaining detail
under an unchanged verdict, not a refinement toward closure (RELEASE18
precedent for the GUIDE39 census regression). G2 stays unchanged
(canonical fd12 count 0 live, `G2-NOT-LANDED`; HANGSYNTH21 is a
registry synthesis with boot-cause NONE, not a landed patch). G3 stays
unchanged as a verdict (spec/guide words ≠ dump evidence: live dump
still 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`).

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 0
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (GUIDE40/STATUS23/HANGSYNTH21 are sibling lanes'
landed work, observed read-only here by stat/token counts only;
`pit-parse` run read-only on the existing junk dump, rc2;
`test-safety1.py` re-run read-only this lane, rc1 expected stale
census, inventory/safety log).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release20-inventory.log`, checked
2026-12-12T02:09:53+02:00 this lane. Values are those snapshots, not a
live claim after them; HEAD and sibling state may move again (HEAD
moved during this lane's opening window — a landing after 02:09:53 is
a successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` (`git rev-parse HEAD`, inventory log; RELEASE19 snapshot HEAD `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`, STATUS23 snapshot HEAD `4957a0e296c01e4cf7a63f2428174331b262ce6c`); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE19-AUDIT.md` | PRESENT 31576 B — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, chain `READINESS-CHAIN: PRESENT-L1-L5`, G3 `BLOCKER-REFINED APPLICABLE-4096 67108864B` (WEBPIT3 verdict, BOOT `67108864` B, rejected `8388608` B), `TEST-GUIDE.md:528` then `FACTOR-CONFLICT` no-pick, PIT dump 389 B / 0 BOOT rc2, G5 SHAFIX46 census 205 refinement |
| `GUIDE40-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; audit PRESENT 3864 B, `scripts/test-guide40.py` PRESENT 4733 B, `logs/phase-guide40-*` count 10, `tmp/phase-guide40` absent, `TEST-GUIDE.md` worktree `M TEST-GUIDE.md` — inventory log) — exact-match replace at `TEST-GUIDE.md:527-530` (line 530 unchanged verbatim): line 527 adds WEBPIT3, line 528 `APPLICABLE-4096` (type8 UFS sourced), line 529 `BOOT_bytes=67108864` with rejected 512B candidate `8388608` noted rejected; `FACTOR-CONFLICT` absent from folded block and count 0 in live `TEST-GUIDE.md`; its harness results: test-guide40 rc0 PASS 22 checks, test-guide38 rc0, test-webpit3 rc0, test-guide39 rc1 FAIL stale both-factor tokens expected, test-safety1 rc1 FAIL stale census `total=204` vs expected 205 (TEST-GUIDE.md 86 vs 87 token lines) expected, SHAFIX follow-up needed. Wording propagation of WEBPIT3 already counted in RELEASE19 — counted as no new refinement (§3) |
| `STATUS23-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; audit PRESENT 28906 B, `scripts/test-status23.py` PRESENT 11319 B, `logs/phase-status23-*` count 6, `tmp/phase-status23` absent — inventory log) — `CLAIMS: 13`, `CHANGED: 3` (C1 HEAD + C7 disk + C8 TEST-GUIDE worktree fold status claims only), `UNCHANGED: 10`; C8 gate still GATED/STOP with worktree fold CHANGED but HEAD blob then unchanged; C11 `PASS: 0 BLOCKED: 7` unchanged; C13 chain unchanged. Its snapshot had `GUIDE40-AUDIT.md` ABSENT (fold in-flight) — GUIDE40 PRESENT here supersedes that snapshot state. Status claims, not release gates — folds no gate `CHANGED` |
| `acpi/HANGSYNTH21-AUDIT.md` sibling | PRESENT at inventory snapshot this lane at `acpi/HANGSYNTH21-AUDIT.md` (snapshot-or-absent; audit PRESENT 29279 B; `tmp/phase-hangsynth21` present empty at snapshot) — v21 delta: D21-01 `GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED` (living guide fold verified live there, gate STOP unchanged), D21-02 WEBPIT3 BOOT size `67108864` B sourced size-GO STOP pending dump, D21-03 `RELEASE19-LANDED-PASS0-BLOCKED7-CHANGED0`; boot-cause effect NONE on every row; REGISTRY-CARRIED 29 DEAD 27 LIVE 2, 4 residuals and 14-leaf tree unchanged. Registry synthesis only — folds no gate `CHANGED`, no patch landed (G2 unchanged). Its snapshot had `GUIDE40-AUDIT.md` ABSENT at 02:08:20 — PRESENT here is the successor state, same fold verified live in both |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only, 0 `Entry #` blocks); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (inventory log re-run) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE19 snapshot 661 / 543; GUIDE40 replaced lines in place, no count change) |
| Safety harness (live) | `scripts/test-safety1.py` re-run this lane rc1 FAIL expected stale census (`RESULT FAIL: 7 failure(s), 43 checks`, `logs/phase-release20-safety1.log`); GUIDE40 audit carries `total=204` vs expected 205, TEST-GUIDE.md 86 vs 87 token lines — SHAFIX follow-up needed, not edited here |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE19 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE19; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE19 verdict (quote) | Current evidence check (RELEASE19 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE19 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS23 C4 photo outstanding carried; HANGSYNTH21 photo absent; GUIDE40 folds no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE19 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. HANGSYNTH21 (PRESENT at snapshot) is a ruled-out registry synthesis with boot-cause NONE — spec/registry words ≠ landed patch, so G2 itself is NOT refined by any registry fold (spec words ≠ dump/patch evidence) | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE19 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE19 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2); GUIDE40/STATUS23/HANGSYNTH21 landed since RELEASE19 snapshot fold no gate PASS (GUIDE40 TEST-GUIDE fold, STATUS23 status snapshot, HANGSYNTH21 registry synthesis); STATUS23 C8/C11/C13 confirm GATED spec≠dump + `PASS: 0 BLOCKED: 7` + chain unchanged (its C8 worktree fold now landed as GUIDE40 PRESENT here). GUIDE40 fold live at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`), `≥ 1564672` → size-GO only (GO*) (bisect 1517568 B smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B proven-fit), plus GUIDE40 actual lines 527-530: `Web PIT (WEBPIT1/WEBPIT2/WEBPIT3): exact-device SM-A715F BOOT 16384 blocks (wrong-device SM-A716 excluded).` / `APPLICABLE-4096 (type8 UFS sourced): samloader-rs type8=UFS/4096B, SM-A715F UFS2.1 + S1 BOOT DeviceType 8; S-LK 512B Exynos lk3rd context not SM7150; heimdall libpit no block-size field.` / `BOOT_bytes=67108864 (16384×4096=67108864 B); rejected 512B candidate 8388608 B (16384×512) noted as rejected, not applicable.` / `Flash gate STOP pending same-session device print-pit: heimdall print-pit > tmp/phase-flash-pit.txt + pit-parse rc0 + stated F; web PIT is not a device dump.` GUIDE40 focus: TEST-GUIDE wording only — GUIDE40 propagates WEBPIT3 `APPLICABLE-4096` (4096 applicable `67108864` B, 512 rejected `8388608` B, not still-conflict, thresholds GO under both regardless min candidate 8388608 > 1564672) into the living guide, replacing the RELEASE19-era `FACTOR-CONFLICT` no-pick line 528 (live `FACTOR-CONFLICT` count 0 in TEST-GUIDE). Vs RELEASE19 (WEBPIT3 PRESENT `APPLICABLE-4096` counted `BLOCKER-REFINED: 2` there, guide still no-pick) the guide wording now matches the landed verdict, but substance is unchanged: a GUIDE40 verdict refines wording only; on-device PIT dump still required for PASS (web ≠ dump). Size-GO here is not flash-GO. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE19 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | none new (GUIDE40 TEST-GUIDE wording only, verdict unchanged: `APPLICABLE-4096` guide fold propagates WEBPIT3 already counted in RELEASE19, not re-counted; spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4); remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2, 0 BOOT entries, spec ≠ dump) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE19 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS23 C4 photo outstanding carried; HANGSYNTH21/GUIDE40 folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE19 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs since RELEASE19 snapshot: `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` + STOP-all/oversize/GO* decision band, still 661 lines, now with GUIDE40 lines 527-530 applicable fold (inventory log, unchanged counts); `GUIDE40-AUDIT.md` PRESENT at snapshot — its own harness PASS 22 checks, guide38/webpit3 PASS per its audit, but test-guide39 rc1 FAIL stale both-factor tokens expected and `test-safety1.py` rc1 FAIL stale census `total=204` vs expected 205 (TEST-GUIDE.md 86 vs 87 token lines) expected, SHAFIX follow-up needed; live safety1 re-run this lane rc1 congruent (`RESULT FAIL: 7 failure(s), 43 checks`, safety log). Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log), plus the reopened safety census stale state, so edited-doc form is still not fully met. RELEASE19's G5 refinement (SHAFIX46 census 205 clearing the GUIDE39 regression) was already counted in RELEASE19; the GUIDE40 census regression is remaining detail, not a refinement toward closure (RELEASE18 precedent: GUIDE39 census regression counted no refinement there) | UNCHANGED | none new refined (GUIDE40 census regression remaining detail, verdict unchanged: safety1 rc1 `total=204` vs expected 205 live this lane; remaining token stale `stock AP is absent` count 1 each guide) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE19 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read (STATUS23 is a 13-claim status snapshot, HANGSYNTH21 a registry synthesis — neither is the full harnsweep gate form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE19 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
specs/folds observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE19 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:09:53+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE19) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; GUIDE40 PRESENT `APPLICABLE-4096` guide wording only, spec/web ≠ landed dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE19 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE19 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
no blocker newly refined this lane, hence `BLOCKER-REFINED: 0`
under unchanged verdicts. G3's PIT-spec refinement was
counted in RELEASE13, WEBPIT1 source existence in RELEASE16,
WEBPIT2 `FACTOR-CONFLICT` in RELEASE17, WEBPIT3 `APPLICABLE-4096`
in RELEASE19, and G5's SHAFIX46 census clearing in RELEASE19;
none is re-counted here.
GUIDE40 effect this lane: GUIDE40 PRESENT folds its guide lines
(`APPLICABLE-4096`, 4096 applicable `67108864` B for `16384` blocks,
512 rejected `8388608` B, both ≥ `1564672` size-only, no longer
`FACTOR-CONFLICT` in the living guide) — GUIDE40 TEST-GUIDE wording
only, on-device PIT dump still required for PASS, web ≠ dump;
GUIDE39/GUIDE40 arithmetic folds propagate already-counted WEBPIT2/
WEBPIT3 verdicts into `TEST-GUIDE.md:527-530` and are not re-counted
here; even so gate PASS still needs landed device PIT dump evidence
with a stated `F` plus photo gates G1/G4 (web/spec ≠ dump, on-device
PIT dump required; size-GO ≠ flash-GO).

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
  RELEASE19 form still not fully met — `with G2 landed` unmet,
  FD embedded-only, PIT gate pending actual dump `PIT-BOOT-OVERSIZE`
  / `BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2 0 BOOT entries;
  GUIDE40 `67108864` B guide arithmetic is wording only,
  both size-only clear, spec/web ≠ landed dump, PASS needs
  on-device PIT dump + photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE19
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 0` — no blocker newly refined since RELEASE19,
  all under unchanged verdicts. G3: not refined (GUIDE40 PRESENT at
  snapshot — audit PRESENT 3864 B, script PRESENT, logs count 10,
  tmp absent, worktree `M TEST-GUIDE.md`, inventory log — guide fold
  `APPLICABLE-4096` at `TEST-GUIDE.md:528` with `BOOT_bytes=67108864`
  at line 529 and rejected `8388608` noted, thresholds GO under both
  candidates regardless; a GUIDE40 fold is TEST-GUIDE wording only
  propagating WEBPIT3 `APPLICABLE-4096` already counted in RELEASE19,
  not re-counted per RELEASE18/GUIDE39 precedent; on-device PIT dump
  still required for PASS, web ≠ dump; live `FACTOR-CONFLICT` count
  0 in TEST-GUIDE). G5: not refined (GUIDE40 census regression
  `total=204` vs expected 205 live safety1 rc1 this lane is remaining
  detail; RELEASE19 SHAFIX46 refinement at census 205 not re-counted;
  remaining token stale `stock AP is absent` count 1 each guide).
  G2: not refined (canonical fd12 count 0 live, `G2-NOT-LANDED`
  unchanged; HANGSYNTH21 registry synthesis boot-cause NONE is not a
  patch). STATUS23 `CHANGED: 3` are its C1 HEAD + C7 disk + C8
  TEST-GUIDE worktree fold status claims, not release gates (its C11
  carries `PASS: 0 BLOCKED: 7` unchanged), so it folds no gate
  `CHANGED`. Verdicts unchanged, hence nothing counted under
  `CHANGED`.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE19, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (inventory log) — no
  `BOOT_bytes` derivable, no size-GO claim for the device this lane.
  GUIDE40/WEBPIT3 `16384` blocks ×4096 arithmetic (`67108864` B verdict
  factor, 512 rejected `8388608` B) is web-PIT size-only with the
  applicability verdict landed and now folded into the guide, not a
  device `BOOT_bytes` derivation.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8889593856`, margin `+1447673856` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release20.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE19 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`,
  GUIDE38/GUIDE39/GUIDE40 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `APPLICABLE-4096` line 528 + `BOOT_bytes=67108864` line 529,
  `FACTOR-CONFLICT` count 0 in guide),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump), GUIDE40 PRESENT-at-snapshot
  tokens (`APPLICABLE-4096`, `BOOT_bytes=67108864`, `67108864` token,
  rejected `8388608`, type8 UFS sourced, flash-STOP print-pit token),
  WEBPIT3 carried tokens (`APPLICABLE-4096`, 4096 applicable,
  `67108864` verdict factor, `8388608` rejected, not still-conflict,
  on-device-dump-for-PASS rule, web ≠ dump, Device Type `8`,
  `8 => Self::UFS`, `DeviceType::UFS => 4096`, `UFS 2.1`, `103435`,
  `A71_EUR_OPEN.pit`, thresholds GO under both),
  STATUS23 PRESENT-at-snapshot tokens (`CLAIMS: 13`, `CHANGED: 3`
  C1/C7/C8 status claims, C8/C11/C13 tokens),
  HANGSYNTH21 PRESENT-at-snapshot tokens
  (`GUIDE40-TESTGUIDE527-530-APPLICABLE4096-FOLD-GATE-STOP-UNCHANGED`,
  `RELEASE19-LANDED-PASS0-BLOCKED7-CHANGED0`, boot-cause NONE),
  SHAFIX46/GUIDE40 safety tokens (`total=204` vs expected 205,
  live safety1 rc1 FAIL this lane),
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
  asserted live, GUIDE40/STATUS23/HANGSYNTH21 presence printed only
  snapshot-or-absent, canonical fd12 count 0 live, tag list
  `v0.1.0-alpha` only asserted live; DF and HEAD printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release20/`, flips
  token `67108864` → `67108865` (all occurrences) in the tmp copy;
  seeded verify must FAIL rc1; production audit untouched (bytes
  before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release20/` removed, verified absent. Logs:
  `logs/phase-release20-*.log`.

Deliverables only: this audit, `scripts/test-release20.py`,
`logs/phase-release20-*.log`. No tag created, nothing pushed.
