# RELEASE19-AUDIT — v0.2.0-alpha gate-state delta since RELEASE18 (report only)

Lane RELEASE19. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release19/` (deleted at end, verified absent). Logs
`logs/phase-release19-*.log`. Harness `scripts/test-release19.py`.
Sources read: `RELEASE18-AUDIT.md` (`PASS: 0 BLOCKED: 7`,
`CHANGED: 0` / `UNCHANGED: 7` / `BLOCKER-REFINED: 0`, chain
`READINESS-CHAIN: PRESENT-L1-L5`, G2 canonical fd12 count 0, G3
`PIT-BOOT-OVERSIZE` wording unchanged in substance vs RELEASE17
(WEBPIT2 `FACTOR-CONFLICT`, exact-device `16384` blocks, stated
factors 512 B and 4096 B both clearing `1564672` size-only),
WEBPIT3 ABSENT at its snapshot, live PIT dump `tmp/phase-flash-pit.txt`
389 B / 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`),
sibling `WEBPIT3-AUDIT.md` (LANDED since RELEASE18 snapshot —
`APPLICABLE-4096` applicability verdict: 4096 applicable,
BOOT `16384 * 4096` = `67108864` B, 512 B candidate rejected
`8388608` B, thresholds GO under both regardless, flash gate
still STOP pending on-device dump; script ABSENT at snapshot,
logs count 0, `tmp/phase-webpit3` present in-flight),
sibling `STATUS22-AUDIT.md` snapshot-or-absent (PRESENT at this
lane's inventory snapshot, landed since RELEASE18 snapshot —
`CLAIMS: 13`, `CHANGED: 3` HEAD+disk+TEST-GUIDE@HEAD status claims
only, `UNCHANGED: 10`; C8 flash gate still GATED spec≠dump,
C11 `PASS: 0 BLOCKED: 7` unchanged, C13 chain unchanged),
sibling `acpi/HANGSYNTH20-AUDIT.md` snapshot-or-absent (PRESENT at
this lane's inventory snapshot at `acpi/HANGSYNTH20-AUDIT.md`, root
`HANGSYNTH20-AUDIT.md` ABSENT — WEBPIT3 folded at recheck
`WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS`, RELEASE18
folded at recheck2 `RELEASE18-LANDED-PASS0-BLOCKED7-CHANGED0`,
boot-cause effect NONE on every row, residuals/tree unchanged).

Gate delta rule this lane: RELEASE18 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE18-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict. A
refined blocker under an unchanged verdict is recorded in its own token
column and counted separately, not as a verdict change. G3 focus this
lane: WEBPIT3 has now LANDED — applicability verdict
`APPLICABLE-4096` (4096 applicable, 512 rejected, not still-conflict):
the 4096B rule's stated condition (PIT Device Type `8`) is met by
this exact BOOT entry (`16384` blocks) and by the SM-A715F UFS
storage, while the 512B Samsung header's condition for SM7150 is
nowhere established. WEBPIT3 verdict refines `PIT-BOOT-OVERSIZE`
wording only (unresolved `FACTOR-CONFLICT` → applicable-4096 on web
evidence); on-device PIT dump still required for PASS (web ≠ dump),
size-GO ≠ flash-GO, PASS still needs device PIT dump + photo gates
G1/G4. `TEST-GUIDE.md:528` live still carries the no-pick
`FACTOR-CONFLICT` text (WEBPIT3 not folded into the guide).
G2 stays unchanged (canonical fd12 count 0 live, `G2-NOT-LANDED`;
HANGSYNTH20 is a registry synthesis with boot-cause NONE, not a
landed patch). G3 stays unchanged as a verdict (spec words ≠ dump
evidence: the live dump is still the 389 B junk capture, 0 BOOT
entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`). G5 blocker refined
under an unchanged verdict: SHAFIX46 landed since RELEASE18
snapshot and `test-safety1.py` PASS rc0 live this lane clears the
GUIDE39 census regression (`total=205` vs expected 202) named in
RELEASE18; stale absent-AP wording remains, so G5 stays blocked.

GATE-CRITERIA: 7
HOST-GATES-CHECKED: 5
CLOSED-EVIDENCE-PRESENT: 0
STILL-BLOCKED: 4
EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1
DEVICE-SNAPSHOT-BLOCKED: 2
PASS: 0 BLOCKED: 7
CHANGED: 0
UNCHANGED: 7
BLOCKER-REFINED: 2
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (WEBPIT3/STATUS22/HANGSYNTH20/SHAFIX46 are
sibling lanes' landed work, observed read-only here by stat/token
counts only; `pit-parse` run read-only on the existing junk dump, rc2;
`test-safety1.py` re-run read-only this lane, rc0, inventory log).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release19-inventory.log`, checked
2026-12-12T02:06:43+02:00 this lane. Values are those snapshots, not a
live claim after them; HEAD and sibling state may move again (siblings
were landing mid-lane; STATUS22 and the HANGSYNTH20 RELEASE18-recheck2
update landed during this lane's opening window — a landing after
02:06:43 is a successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` (`git rev-parse HEAD`, inventory log; RELEASE18 snapshot HEAD `6c2731a4b0c413f01c3b792b55fae87614217a1f`); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE18-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`, chain `READINESS-CHAIN: PRESENT-L1-L5`, G2 fd12 count 0, G3 `PIT-BOOT-OVERSIZE` wording unchanged in substance vs RELEASE17 (WEBPIT2 `FACTOR-CONFLICT`, `16384` blocks, 512 B vs 4096 B no pick), WEBPIT3 ABSENT at its snapshot, PIT dump 389 B / 0 BOOT rc2 |
| `WEBPIT3-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; audit PRESENT 12531 B, `scripts/test-webpit3.py` ABSENT, `logs/phase-webpit3-*` count 0, `tmp/phase-webpit3` present in-flight with `reparse.txt` — inventory log) — applicability verdict: `APPLICABLE-4096` — the 4096B rule's stated condition (PIT Device Type `8`) is met by this exact BOOT entry and by the SM-A715F's sourced UFS storage, while the 512B Samsung header's condition for SM7150 is nowhere established (Exynos-derived tree). BOOT = `16384 * 4096` = `67108864` B; rejected candidate `16384 * 512` = `8388608` B; thresholds GO under both candidates regardless (min candidate 8388608 > 1564672); flash gate still STOP pending an on-device dump. Basis tokens: samloader-rs `8 => Self::UFS`, `DeviceType::UFS => 4096`, SM-A715F `UFS 2.1`, S1 BOOT entry `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`, `A71_EUR_OPEN.pit`. Rule: a WEBPIT3 verdict refines wording only — WEBPIT3 verdict refines wording only; on-device PIT dump still required for PASS (web ≠ dump), size-GO ≠ flash-GO, PASS still needs device PIT dump + photo gates G1/G4. Counted as one refinement (`BLOCKER-REFINED: 2` this lane includes G3 WEBPIT3) |
| `STATUS22-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; audit PRESENT 31621 B at snapshot, `scripts/test-status22.py` ABSENT at snapshot, `tmp/phase-status22` present in-flight with `inventory.py`, `logs/phase-status22-*` count 1 — inventory log) — `CLAIMS: 13`, `CHANGED: 3` (C1 HEAD + C7 disk + C8 TEST-GUIDE@HEAD fold status claims only), `UNCHANGED: 10`; C8 flash gate still GATED spec≠dump (`tmp/phase-flash-pit.txt` 389 B, 0 `Entry #` blocks) with WEBPIT3 `APPLICABLE-4096` noted as refined factor evidence under an unchanged STOP verdict and `TEST-GUIDE.md:528` at HEAD still carrying no-pick `FACTOR-CONFLICT` (WEBPIT3 not folded into the guide); C11 `PASS: 0 BLOCKED: 7` unchanged; C13 chain `READINESS-CHAIN: PASS-L5` / release form `READINESS-CHAIN: PRESENT-L1-L5` unchanged. Status claims, not release gates — folds no gate `CHANGED` |
| `acpi/HANGSYNTH20-AUDIT.md` sibling | PRESENT at inventory snapshot this lane at `acpi/HANGSYNTH20-AUDIT.md` (snapshot-or-absent; root `HANGSYNTH20-AUDIT.md` ABSENT) — v20 delta: GUIDE39 `TEST-GUIDE.md:527-530` fold gate STOP unchanged (D20-01), WEBPIT3 landed at recheck `WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS` with verbatim `APPLICABLE-4096` verdict quoted (D20-02), RELEASE18 landed at recheck2 02:05:58 `RELEASE18-LANDED-PASS0-BLOCKED7-CHANGED0` (D20-03, superseding its earlier absent-at-snapshot state); boot-cause effect NONE on every row; REGISTRY-CARRIED 29 DEAD 27 LIVE 2, 4 residuals and 14-leaf tree unchanged. Registry synthesis only — folds no gate `CHANGED`, no patch landed (G2 unchanged), oversize factor applicability refined on web evidence only with gate STOP regardless (corroborates G3 refinement, §1) |
| `SHAFIX46-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (landed since RELEASE18 snapshot where it was ABSENT) — superseding safety census: `Census total: 205 lines`, per-file 87/17/84/7/10, `SAFE-CONSISTENT: 205`, `CONTRADICTION: 0`; `scripts/test-safety1.py` PASS rc0 per its audit and re-run live this lane rc0 (`RESULT PASS: 0 failure(s), 43 checks`, inventory log), clearing the RELEASE18-named GUIDE39 census regression `total=205` vs expected 202. G5 sub-blocker cleared — counted as refinement under an unchanged G5 verdict (§1), stale absent-AP wording remains |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (inventory log re-run) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; unchanged counts vs RELEASE18 snapshot 661 / 543) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE18 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE18; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE18 verdict (quote) | Current evidence check (RELEASE18 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE18 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS22 C4 photo outstanding carried; WEBPIT3/HANGSYNTH20/SHAFIX46 folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE18 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. HANGSYNTH20 (PRESENT at snapshot) is a ruled-out registry synthesis with boot-cause NONE — spec/registry words ≠ landed patch, so G2 itself is NOT refined by any registry fold (spec words ≠ dump/patch evidence) | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE18 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE18 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2); WEBPIT3/STATUS22/HANGSYNTH20/SHAFIX46 landed since RELEASE18 snapshot fold no gate PASS (WEBPIT3 applicability verdict, STATUS22 status snapshot, HANGSYNTH20 registry synthesis, SHAFIX46 safety census); STATUS22 C8/C11/C13 confirm GATED spec≠dump + `PASS: 0 BLOCKED: 7` + chain unchanged (STATUS22's own snapshot folded WEBPIT3 `APPLICABLE-4096` as refined factor evidence under an unchanged STOP verdict — WEBPIT3 folded here directly as PRESENT). GUIDE39 fold live at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`), `≥ 1564672` → size-GO only (GO*) (bisect 1517568 B smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B proven-fit), plus GUIDE39 lines 527-530: Web PIT exact-device `16384` blocks, `FACTOR-CONFLICT` (no pick) `16384×512=8388608` B vs `16384×4096=67108864` B, all listed thresholds size-GO under BOTH factors — guide wording unchanged live this lane (WEBPIT3 not folded into TEST-GUIDE). WEBPIT3 focus: `WEBPIT3-AUDIT.md` PRESENT at snapshot — applicability verdict `APPLICABLE-4096` (4096 applicable, 512 rejected, not still-conflict): 4096B condition (PIT Device Type `8`) met by this exact BOOT entry `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)` and by SM-A715F `UFS 2.1` storage (`8 => Self::UFS`, `DeviceType::UFS => 4096`), 512B Exynos-derived S-LK header condition for SM7150 nowhere established; BOOT = `16384 * 4096` = `67108864` B under the verdict factor, rejected `16384 * 512` = `8388608` B, thresholds GO under both candidates regardless (min candidate 8388608 > 1564672, margins 6823936 / 65544192). Vs RELEASE18 (WEBPIT2 landed `FACTOR-CONFLICT` counted there via RELEASE17, both products `8388608` / `67108864` ≥1564672 size-only, no pick; WEBPIT3 ABSENT at RELEASE18 snapshot folded nothing) the blocker wording is refined in substance by the landed WEBPIT3 verdict: unresolved conflict → applicable-4096 on web evidence. A WEBPIT3 verdict refines `PIT-BOOT-OVERSIZE` wording only; on-device PIT dump still required for PASS (web ≠ dump). Size-GO here is not flash-GO. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE18 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | refined wording only, verdict unchanged (`PIT-BOOT-OVERSIZE` wording refined by WEBPIT3 `APPLICABLE-4096`: 4096 applicable `67108864` B, 512 rejected `8388608` B, not still-conflict, thresholds GO under both; spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4); remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2, 0 BOOT entries, spec ≠ dump) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE18 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS22 C4 photo outstanding carried; WEBPIT3/HANGSYNTH20/SHAFIX46 folds add no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE18 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs since RELEASE18 snapshot: `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` + STOP-all/oversize/GO* decision band, still 661 lines with GUIDE39 lines 527-530 (inventory log, unchanged counts); `SHAFIX46-AUDIT.md` PRESENT at snapshot (landed since RELEASE18 where ABSENT) — superseding census `Census total: 205 lines`, per-file 87/17/84/7/10, `SAFE-CONSISTENT: 205`, and `test-safety1.py` PASS rc0 per its audit plus live re-run this lane rc0 (`RESULT PASS: 0 failure(s), 43 checks`, inventory log), clearing the GUIDE39 census regression RELEASE18 named as remaining detail (`total=205` vs expected 202, SHAFIX46 ABSENT then). Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log), so edited-doc form is still not fully met despite the cleared safety sub-blocker. RELEASE14's G5 refinement (safety1 census rc1 cleared at census 202) was already counted in RELEASE14; the GUIDE39 regression and its SHAFIX46 clearing are new since RELEASE18 and counted here as this lane's G5 refinement, not a re-count of RELEASE14 | UNCHANGED | refined sub-blocker, verdict unchanged (safety census sub-blocker cleared by SHAFIX46: `Census total: 205 lines` + live safety1 rc0 PASS this lane; remaining token stale `stock AP is absent` count 1 each guide) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE18 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read (STATUS22 is a 13-claim status snapshot, HANGSYNTH20 a registry synthesis — neither is the full harnsweep gate form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE18 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
specs/folds observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE18 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:06:43+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE18) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; WEBPIT3 PRESENT `APPLICABLE-4096` wording-only refinement, spec/web ≠ landed dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE18 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE18 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
two blockers newly refined this lane, hence `BLOCKER-REFINED: 2`
under unchanged verdicts. G3's PIT-spec refinement was
counted in RELEASE13, WEBPIT1 source existence in RELEASE16,
WEBPIT2 `FACTOR-CONFLICT` in RELEASE17, and G5's safety1
refinement at census 202 in RELEASE14; none is re-counted here.
WEBPIT3/GUIDE39 effect this lane: WEBPIT3 PRESENT folds its
applicability verdict (`APPLICABLE-4096`, 4096 applicable
`67108864` B for `16384` blocks, 512 rejected `8388608` B, both
≥ `1564672` size-only, no longer still-conflict on web evidence,
`TEST-GUIDE.md:528` guide text still `FACTOR-CONFLICT` no pick) —
a WEBPIT3 verdict refines wording only, on-device PIT dump still
required for PASS, web ≠ dump; GUIDE39 folds WEBPIT2
`FACTOR-CONFLICT` arithmetic into `TEST-GUIDE.md:527-530`, already
counted in RELEASE17 form and not re-counted here; even so gate
PASS still needs landed device PIT dump evidence with a stated `F`
plus photo gates G1/G4 (web/spec ≠ dump, on-device PIT dump
required; size-GO ≠ flash-GO).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38/GUIDE39
  TEST-GUIDE wording + WEBPIT1 landed `NO-EVIDENCE` + WEBPIT2 landed
  `FACTOR-CONFLICT` already counted in RELEASE17 + WEBPIT3 landed
  `APPLICABLE-4096` counted this lane refine the PIT form;
  RELEASE18 form still not fully met — `with G2 landed` unmet,
  FD embedded-only, PIT gate pending actual dump `PIT-BOOT-OVERSIZE`
  / `BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2 0 BOOT entries;
  WEBPIT3 `APPLICABLE-4096` arithmetic `67108864` B verdict factor
  (512 rejected `8388608` B, not still-conflict) is wording only,
  both size-only clear, spec/web ≠ landed dump, PASS needs
  on-device PIT dump + photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE18
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 2` — two blockers newly refined since RELEASE18,
  both under unchanged verdicts. G3: refined wording only (WEBPIT3
  PRESENT at snapshot — audit PRESENT 12531 B, script ABSENT, logs
  count 0, tmp in-flight, inventory log — applicability verdict
  `APPLICABLE-4096`: 4096 applicable for `16384` blocks /
  Device Type `8` / SM-A715F `UFS 2.1`, BOOT `67108864` B, 512
  rejected `8388608` B, not still-conflict, thresholds GO under
  both candidates regardless; a WEBPIT3 verdict refines wording
  only, on-device PIT dump still required for PASS, web ≠ dump;
  `TEST-GUIDE.md:528` still `FACTOR-CONFLICT` no pick live).
  GUIDE39 `TEST-GUIDE.md:527-530` arithmetic fold propagates WEBPIT2
  `FACTOR-CONFLICT` already counted in RELEASE17
  (`16384`×512 = `8388608` B and `16384`×4096 = `67108864` B both
  ≥ `1564672` size-only GO, no pick) — wording in TEST-GUIDE only,
  substance unchanged, not re-counted. G5: refined sub-blocker
  (SHAFIX46 PRESENT at snapshot, `Census total: 205 lines`,
  `SAFE-CONSISTENT: 205`, live `test-safety1.py` rc0 PASS this lane
  clears the GUIDE39 census regression `total=205` vs expected 202
  named in RELEASE18 where SHAFIX46 was ABSENT; RELEASE14 safety1
  refinement at census 202 not re-counted; remaining token stale
  `stock AP is absent` count 1 each guide). G2: not refined
  (canonical fd12 count 0 live, `G2-NOT-LANDED` unchanged;
  HANGSYNTH20 registry synthesis boot-cause NONE is not a patch).
  STATUS22 `CHANGED: 3` are its C1 HEAD + C7 disk + C8
  TEST-GUIDE@HEAD status claims, not release gates (its C11 carries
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
  RELEASE18, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (inventory log) — no
  `BOOT_bytes` derivable, no size-GO claim for the device this lane.
  WEBPIT3 `16384` blocks ×4096 arithmetic (`67108864` B verdict
  factor, 512 rejected `8388608` B) is web-PIT size-only with the
  applicability verdict landed, not a device `BOOT_bytes` derivation.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8898064384`, margin `+1456144384` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release19.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 2`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE18 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`,
  GUIDE38/GUIDE39 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `16384×512=8388608` arithmetic line, still `FACTOR-CONFLICT` no pick
  in guide),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump), WEBPIT3 PRESENT-at-snapshot
  applicability tokens (`APPLICABLE-4096`, 4096 applicable,
  `67108864` verdict factor, `8388608` rejected, not still-conflict,
  `WEBPIT3 verdict refines wording only` rule,
  on-device-dump-for-PASS rule, web ≠ dump, Device Type `8`,
  `8 => Self::UFS`, `DeviceType::UFS => 4096`, `UFS 2.1`, `103435`,
  `A71_EUR_OPEN.pit`, thresholds GO under both),
  GUIDE39 carried tokens (4 inserted lines `TEST-GUIDE.md:527-530`,
  `8388608` / `67108864` products, `FACTOR-CONFLICT` no pick in guide,
  already counted in RELEASE17 not re-counted),
  STATUS22 PRESENT-at-snapshot tokens (`CLAIMS: 13`, `CHANGED: 3`
  C1/C7/C8 status claims, C8/C11/C13 tokens),
  HANGSYNTH20 PRESENT-at-snapshot tokens
  (`WEBPIT3-LANDED-APPLICABLE-4096-GATE-STOP-REGARDLESS`,
  `RELEASE18-LANDED-PASS0-BLOCKED7-CHANGED0`, boot-cause NONE),
  SHAFIX46 PRESENT tokens (`Census total: 205 lines`,
  `SAFE-CONSISTENT: 205`, live safety1 rc0 PASS),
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
  dump stat 389 asserted, TEST-GUIDE 522 gate-table token and 528
  arithmetic token asserted live (still `FACTOR-CONFLICT`),
  WEBPIT3/STATUS22/HANGSYNTH20/SHAFIX46 presence printed only
  snapshot-or-absent, canonical fd12 count 0 live, tag list
  `v0.1.0-alpha` only asserted live; DF and HEAD printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release19/`, flips the
  chain token as found (`READINESS-CHAIN: PRESENT-L1-L5` →
  `READINESS-CHAIN: BLOCKED-L5`, all occurrences) in the tmp copy;
  seeded verify must FAIL rc1; production audit untouched (bytes
  before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release19/` removed, verified absent. Logs:
  `logs/phase-release19-*.log`.

Deliverables only: this audit, `scripts/test-release19.py`,
`logs/phase-release19-*.log`. No tag created, nothing pushed.
