# RELEASE18-AUDIT — v0.2.0-alpha gate-state delta since RELEASE17 (report only)

Lane RELEASE18. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO
hashing (audit carries sha if landed). Scratch only
`tmp/phase-release18/` (deleted at end, verified absent). Logs
`logs/phase-release18-*.log`. Harness `scripts/test-release18.py`.
Sources read: `RELEASE17-AUDIT.md` (`PASS: 0 BLOCKED: 7`, chained
`CHANGED: 0` / `UNCHANGED: 7` / `BLOCKER-REFINED: 1` quoted inline
there, `READINESS-CHAIN: PRESENT-L1-L5`, G2 canonical fd12 count 0,
G3 `PIT-BOOT-OVERSIZE` wording refined G3-only by WEBPIT2 —
`FACTOR-CONFLICT`, exact-device `16384` blocks, stated factors
512 B and 4096 B both clearing `1564672` size-only — PASS still
needs device dump, live PIT dump `tmp/phase-flash-pit.txt` 389 B /
0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`),
sibling `WEBPIT3-AUDIT.md` snapshot-or-absent (ABSENT at this lane's
inventory snapshot — no audit, no script, no logs, no tmp dir at
snapshot; applicability verdict below),
sibling `GUIDE39-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot, landed since RELEASE17 snapshot — `TEST-GUIDE.md`
arithmetic fold: 4 inserted lines at `TEST-GUIDE.md:527-530` carrying
WEBPIT2 `FACTOR-CONFLICT` products `8388608` / `67108864`, flash STOP
pending same-session print-pit; its own safety1 census is stale rc1,
`total=205` vs expected 202, SHAFIX follow-up needed),
sibling `STATUS21-AUDIT.md` snapshot-or-absent (PRESENT at this lane's
inventory snapshot, landed since RELEASE17 snapshot — `CLAIMS: 13`,
`CHANGED: 2` HEAD+disk status claims only, `UNCHANGED: 11`; C8 flash
gate still GATED spec≠dump, C11 `PASS: 0 BLOCKED: 7` unchanged).

Gate delta rule this lane: RELEASE17 verdict quoted per gate, then
current evidence checked in the same evidence form as
`RELEASE17-AUDIT.md` §1, then `CHANGED`/`UNCHANGED` on the verdict. A
refined blocker under an unchanged verdict is recorded in its own token
column and counted separately, not as a verdict change. G3 focus this
lane: WEBPIT3 applicability — a WEBPIT3 verdict refines wording only;
on-device PIT dump still required for PASS (web ≠ dump). At this
snapshot WEBPIT3 is ABSENT, so no WEBPIT3 verdict landed to fold and
G3 wording is unchanged in substance vs RELEASE17 (WEBPIT2
`FACTOR-CONFLICT` with both products `8388608` / `67108864` clearing
`1564672` size-only was already counted in RELEASE17; GUIDE39 folds
that same arithmetic into `TEST-GUIDE.md:527-530`, wording only, no
new dump, not re-counted here). G2 stays unchanged (canonical fd12
count 0 live, `G2-NOT-LANDED`). G3 stays unchanged (spec words ≠ dump
evidence: the live dump is still the 389 B junk capture, 0 BOOT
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
BLOCKER-REFINED: 0
READINESS-CHAIN: PRESENT-L1-L5
CHAIN-STATE-CHANGED: 0

No tag was created and nothing was pushed (report only). No build,
patch, hardware flash, heimdall execution, or doc edit was created or
fabricated this lane (GUIDE39/STATUS21 are sibling lanes' landed
work, observed read-only here by stat/token counts only; `pit-parse`
run read-only on the existing junk dump, rc2).

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory `logs/phase-release18-inventory.log`, checked
2026-12-12T02:03:31+02:00 this lane. Values are those snapshots, not a
live claim after them; HEAD and sibling state may move again (siblings
were landing mid-lane; STATUS21 mtime was moving at the snapshot and
`tmp/phase-webpit3` appeared after it — a landing after 02:03:31 is a
successor-lane recheck, not folded here).

| Input | Snapshot state this lane |
|---|---|
| HEAD | `6c2731a4b0c413f01c3b792b55fae87614217a1f` (`git rev-parse HEAD`, inventory log; RELEASE17 snapshot HEAD `166e9b1681b4465e3e829619feb18c0c58c8a820`); printed only by harness, not asserted live (volatile sibling landings) |
| Tag list | `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log); `v0.2.0-alpha ABSENT` — token `v0.2.0-alpha-absent` confirmed this lane |
| `RELEASE17-AUDIT.md` | PRESENT — carries `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (inline quote there), chain `READINESS-CHAIN: PRESENT-L1-L5`, G2 fd12 count 0, G3 `PIT-BOOT-OVERSIZE` wording refined by WEBPIT2 (`FACTOR-CONFLICT`, `16384` blocks, 512 B vs 4096 B no pick), PIT dump 389 B / 0 BOOT rc2 |
| `WEBPIT3-AUDIT.md` sibling | ABSENT at inventory snapshot this lane (snapshot-or-absent; audit ABSENT, `scripts/test-webpit3.py` ABSENT, `logs/phase-webpit3-*` count 0, `tmp/phase-webpit3` absent at snapshot — inventory log) — applicability verdict: no WEBPIT3 verdict landed to fold, so WEBPIT3 folds nothing this lane and G3 wording is unchanged in substance vs RELEASE17. Rule stated for the record: a WEBPIT3 verdict refines wording only — WEBPIT3 verdict refines wording only; on-device PIT dump still required for PASS (web ≠ dump), size-GO ≠ flash-GO, PASS still needs device PIT dump + photo gates G1/G4. Counted as no refinement (`BLOCKER-REFINED: 0` this lane, WEBPIT3-ABSENT-NO-FOLD) |
| `GUIDE39-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; landed since RELEASE17 snapshot where `TEST-GUIDE.md` was 657 lines) — `TEST-GUIDE.md` arithmetic fold: 4 inserted lines at `TEST-GUIDE.md:527-530`, `16384×512=8388608` B vs `16384×4096=67108864` B, `FACTOR-CONFLICT` (no pick), all listed thresholds size-GO under BOTH factors, flash gate STOP pending same-session print-pit, web PIT is not a device dump. Its harness rc0 PASS 16 checks; `test-safety1.py` rc1 FAIL (stale census, expected): `total=205` vs expected 202, TEST-GUIDE.md 87 vs 84 token lines, 7 failures / 43 checks — SHAFIX follow-up needed, `SHAFIX46-AUDIT.md` ABSENT at snapshot. Fold is wording propagation of WEBPIT2 arithmetic already counted in RELEASE17 — counted as no new refinement, not re-counted |
| `STATUS21-AUDIT.md` sibling | PRESENT at inventory snapshot this lane (snapshot-or-absent; landed since RELEASE17 snapshot) — `CLAIMS: 13`, `CHANGED: 2` (C1 HEAD + C7 disk status claims only), `UNCHANGED: 11`; C8 flash gate still GATED spec≠dump (`tmp/phase-flash-pit.txt` 389 B, 0 `Entry #` blocks); C11 `PASS: 0 BLOCKED: 7` unchanged; C13 chain `READINESS-CHAIN: PASS-L5` / release form `READINESS-CHAIN: PRESENT-L1-L5` unchanged. Status claims, not release gates — folds no gate `CHANGED` |
| PIT dump (live stat) | `tmp/phase-flash-pit.txt` PRESENT stat 389 B, 0 BOOT entries (junk failed capture, `Heimdall v2.2.2` header + `ERROR: Protocol initialisation failed!` only); `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt` rc2 `BOOT-SIZE-NOT-FOUND`, no `parsed_int` (inventory log re-run) |
| Feeds listdir (live) | `/home/signalss/a71/UniXNU/out/feeds` listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']` count 2 (inventory log); readlink token `readlink=mu_basecore-89034cbb` |
| Canonical script | PRESENT — `scripts/fd-build-windows11.sh`; `apply_patch` steps at lines 179–243, `windows-acpi` … `dwc3-host` (inventory log); fd12 count 0 |
| `patches/` | PRESENT — 54 `*.patch` files; fd12-named patches none (inventory log) |
| `out/` FD/img | PRESENT stat only (no hashing this lane): `out/Mu-a71-boot-bisect.img` 1517568 B, `out/Mu-a71-boot-pristine.img` 1488896 B, `out/Mu-a71-boot10.img` 1533952 B, `out/Mu-a71-boot-r09rev.img` 1564672 B, `out/Mu-a71-boot12-fd12.img` 1564672 B (inventory log) |
| Guides | PRESENT — `TEST-GUIDE.md` 661 lines, `BISECT-PROTOCOL.md` 543 lines at snapshot (inventory log; RELEASE17 snapshot 657 / 543, GUIDE39 added 4 lines) |
| Harness baseline | PRESENT as baseline snapshot only — `logs/phase-harnsweep-rc.log` present |

## 1. Gate delta table G1–G7 — RELEASE17 verdict vs current evidence (same forms)

Verdicts: `CLOSED-EVIDENCE-PRESENT` / `STILL-BLOCKED` /
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` / `BLOCKED-SNAPSHOT` (device gates).
Delta is on the verdict against RELEASE17; a refined blocker token under
an unchanged verdict does not count as `CHANGED`.

| Gate | RELEASE17 verdict (quote) | Current evidence check (RELEASE17 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | `BLOCKED-SNAPSHOT` | RELEASE17 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (STATUS21 C4 photo outstanding carried; GUIDE39/WEBPIT3-absent fold no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G2 | `STILL-BLOCKED` | RELEASE17 form: `patches/<fix>.patch` present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical steps still line 179 `apply_patch windows-acpi` … line 243 `apply_patch dwc3-host` (inventory log); 54 patches, none fd12-named; script fd12 count 0. Carried blocker: No hang-fix patch landed in canonical script. TEST-GUIDE wording ≠ landed patch: no patch/step/diff in the canonical script, so G2 itself is NOT refined by any spec fold (spec words ≠ dump/patch evidence) | UNCHANGED | none (`G2-NOT-LANDED` unchanged) | STILL-BLOCKED |
| G3 | `EVIDENCE-FORM-UNPRODUCIBLE-HERE` | RELEASE17 form: Build log + `sha256sum` of FD (`out/SILICIUM_UEFI-windows*.fd`, 3145728 B class) and of packed `out/Mu-a71-boot*.img`; historical boot11 sha `592331d9…` / FD11 `b6444567…` do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE17 (FD `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B embedded-only, img `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B, desc 89, heap `DXE Heap 0x9A917000+0x012E9000`); chain L1–L5 all PRESENT (§2); GUIDE39/STATUS21 landed since RELEASE17 snapshot fold no gate PASS (GUIDE39 TEST-GUIDE arithmetic fold, STATUS21 status snapshot), WEBPIT3 ABSENT at snapshot folds nothing; STATUS21 C8/C11/C13 confirm GATED spec≠dump + `PASS: 0 BLOCKED: 7` + chain unchanged (STATUS21's own snapshot folded WEBPIT2 — WEBPIT3 folded here directly as ABSENT). GUIDE39 fold live at `TEST-GUIDE.md:522-530`: `BOOT_bytes = parsed_int × F`, unknown → STOP all, `< 1564672` → STOP oversize class (`PIT-BOOT-OVERSIZE`), `≥ 1564672` → size-GO only (GO*) (bisect 1517568 B smallest Stage-1, pristine 1488896 B class-A only, boot10 1533952 B proven-fit), plus GUIDE39 inserted lines 527-530: Web PIT exact-device `16384` blocks, `FACTOR-CONFLICT` (no pick) `16384×512=8388608` B vs `16384×4096=67108864` B, all listed thresholds size-GO under BOTH factors — wording only, no new dump. WEBPIT3 focus: `WEBPIT3-AUDIT.md` ABSENT at snapshot — no WEBPIT3 verdict landed to fold; applicability verdict: a WEBPIT3 verdict refines wording only, on-device PIT dump still required for PASS (web ≠ dump). Vs RELEASE17 (WEBPIT2 landed `FACTOR-CONFLICT`, both products `8388608` / `67108864` ≥1564672 size-only, no pick, counted `BLOCKER-REFINED: 1` there) the blocker wording is unchanged in substance: GUIDE39 propagates the same WEBPIT2 arithmetic into TEST-GUIDE, already counted in RELEASE17 form, not re-counted here. Size-GO here is not flash-GO. Gate PASS only on actual PIT dump evidence — spec ≠ dump: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 `BOOT-SIZE-NOT-FOUND`, `BOOT_bytes` unknown → STOP all. RELEASE17 form still not fully met: `with G2 landed` unmet (`G2-NOT-LANDED` unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | none new (`PIT-BOOT-OVERSIZE` wording unchanged in substance vs RELEASE17: WEBPIT3 ABSENT at snapshot folds nothing, GUIDE39 arithmetic fold is WEBPIT2 wording already counted in RELEASE17 not re-counted; spec/web ≠ landed dump, PASS still needs device PIT dump + photo gates G1/G4); remaining exact tokens `G2-NOT-LANDED` (unchanged) + `PIT-BOOT-OVERSIZE` pending actual dump (`BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2, 0 BOOT entries, spec ≠ dump) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | `BLOCKED-SNAPSHOT` | RELEASE17 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress line; no device session recorded in sources read (STATUS21 C4 photo outstanding carried; GUIDE39/WEBPIT3-absent fold no photo) | UNCHANGED | none | BLOCKED-SNAPSHOT |
| G5 | `STILL-BLOCKED` | RELEASE17 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Living docs since RELEASE17 snapshot: `TEST-GUIDE.md:522-526` `BOOT_bytes = parsed_int × F` + STOP-all/oversize/GO* decision band, now 661 lines with GUIDE39 lines 527-530 arithmetic fold (inventory log); `GUIDE39-AUDIT.md` PRESENT, its own harness PASS 16 checks, guide38/pitgate1/webpit2 harnesses PASS per GUIDE39 audit — but `test-safety1.py` rc1 FAIL (stale census, expected) `total=205` vs expected 202 (TEST-GUIDE.md 87 vs 84 token lines), SHAFIX follow-up needed and `SHAFIX46-AUDIT.md` ABSENT at snapshot, so edited-doc harness set still does not all pass. RELEASE14's G5 refinement (safety1 census rc1 cleared, HEALTH25 PASS rc0 `43 checks`, SHAFIX45 census 202) was already counted in RELEASE14 and is not re-counted here; GUIDE39 census regression is remaining detail, not a refinement toward closure. Form still not fully met: stale absent-AP wording remains (`stock AP is absent` count 1 each guide, inventory log) | UNCHANGED | none new refined (RELEASE14 G5 safety1 refinement already counted there; remaining tokens stale `stock AP is absent` count 1 each guide + safety census 205 vs 202 stale, SHAFIX46 ABSENT at snapshot) | STILL-BLOCKED |
| G6 | `STILL-BLOCKED` | RELEASE17 form: Sweep rc log (per-script rc list, `logs/phase-harnsweep-rc.log` pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time sweep rc log and no baseline-vs-new delta note found in sources read (STATUS21 is a 13-claim status snapshot, not the full harnsweep gate form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none | STILL-BLOCKED |
| G7 | `STILL-BLOCKED` | RELEASE17 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites `STOCKAP-AUDIT.md` (count 0 both), neither records size `5853721210` (count 0 both) nor sha prefix `e965bdc6` (count 0 both) nor `_meta_OS13` (count 0 both); both guides state absent-AP wording (TEST-GUIDE `stock AP is absent` count 1; BISECT-PROTOCOL `stock AP is absent` count 1). AP has arrived per `APVERIFY-AUDIT.md` (5853721210 B, `e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00`, `_meta_OS13` name), so the size+sha256 branch applies and is unmet in the guides | UNCHANGED | none | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch,
no GenFw production run, no heimdall execution this lane; sibling
specs/folds observed read-only by stat/listdir/token counts only, NO
hashing — audit carries sha if landed).
Live check: expected-name `mu_basecore-8f10084c` symlink,
`bin/GenFw` stat via expected path, GenFds presence via expected path,
`out/Mu-a71-boot-r09rev.img` stat, boot12-fd12 img stat/listdir, PIT
dump stat. Old state quoted: RELEASE17 chain
`READINESS-CHAIN: PRESENT-L1-L5` with L1 PRESENT-SYMLINK, L2 PRESENT
335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS.
This lane's live tokens below are the 2026-12-12T02:03:31+02:00
inventory values (inventory log) plus the harness live rechecks.

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK` | Live: `mu_basecore-8f10084c` in feeds listdir `['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, `lexists=True`, `islink=True`, `readlink=mu_basecore-89034cbb`, resolves `isdir=True` (inventory log). HEAD via expected path == `cfb93724a06ff86ff5ba971413368a7809ee42a5` (`.git/HEAD` read via expected path). Symlink only — no real `8f10084c` dir fetched |
| L2 GenFw binary | `CHAIN-L2-GENFW-BINARY=PRESENT` | Live via expected path: `bin/GenFw` PRESENT (stat size 335784 B, exec=True; `bin` listdir incl. GenFw). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK` | Live via expected (symlink) path: `FfsInfStatement.py` PRESENT 56034 B, `Section.py` PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | `CHAIN-L4-R09-RETRY=PRESENT-BUILD` | Live stat only (no hashing this lane): `out/Mu-a71-boot-r09rev.img` PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: `R09FD4-AUDIT.md` PASS img sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, FD sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE17) |
| L5 FD12 build (log + sha) | `CHAIN-L5-FD12=PRESENT-PASS` | Live boot12-fd12 img stat: `out/Mu-a71-boot12-fd12.img` PRESENT stat 1564672 B, and `FD12BUILD-AUDIT.md` PRESENT PASS tokens carried (BUILD PASS rc0, FD sha `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7` 3145728 B, descriptor count 89 both methods, `DXE Heap` exact-name count 1 (`0x9A917000+0x012E9000`), packed img sha `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (live PIT dump 389 B junk rc2 `BOOT-SIZE-NOT-FOUND`, 0 BOOT entries; WEBPIT3 ABSENT at snapshot, GUIDE39 fold wording only, spec/web ≠ landed dump) |

Chain state: was `READINESS-CHAIN: PRESENT-L1-L5`, still
`READINESS-CHAIN: PRESENT-L1-L5` — L1 name resolves by symlink,
L2 GenFw binary PRESENT 335784B, L3 content reachable at the
expected path through that symlink; L4 R09 retry PRESENT-BUILD
(r09rev img present stat 1564672 B, audit-backed by quoted
`R09FD4-AUDIT.md` PASS tokens img `10cd638f…` / FD `36a8fc07…` /
desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS
tokens (FD `853c87ce…bb9dd7` / desc 89 / heap 1 / img
`5b82dc20…db15` 1564672 B). No BLOCKED-Ln label in the chain; chain
state unchanged since RELEASE17 (`CHAIN-STATE-CHANGED: 0`). G3
verdict unchanged (RELEASE17 form not fully met: `with G2 landed`
unmet + embedded-only FD + PIT gate pending a real dump, §1);
no blocker newly refined this lane, hence `BLOCKER-REFINED: 0`
under unchanged verdicts. G3's PIT-spec refinement was
counted in RELEASE13, WEBPIT1 source existence in RELEASE16,
WEBPIT2 `FACTOR-CONFLICT` in RELEASE17, and G5's safety1
refinement in RELEASE14; none is re-counted here.
WEBPIT3/GUIDE39 effect this lane: none newly counted — WEBPIT3
ABSENT at snapshot folds nothing (a WEBPIT3 verdict refines
wording only, on-device PIT dump still required for PASS,
web ≠ dump); GUIDE39 folds WEBPIT2 `FACTOR-CONFLICT` arithmetic
(`8388608` B ×512, `67108864` B ×4096, both ≥ `1564672` size-only,
no pick) into `TEST-GUIDE.md:527-530`, already counted in
RELEASE17 form; even so gate PASS still needs landed device PIT
dump evidence with a stated `F` plus photo gates G1/G4
(web/spec ≠ dump, on-device PIT dump required; size-GO ≠
flash-GO).

## 3. Counts

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — G2, G3, G5, G6, G7
- `CLOSED-EVIDENCE-PRESENT: 0` — closed-count token as found
- `STILL-BLOCKED: 4` — G2, G5, G6, G7 (exact missing artifacts in §1)
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (FD12BUILD PASS satisfies
  the L5 build-evidence link; PITGATE1 spec + GUIDE38/GUIDE39
  TEST-GUIDE wording + WEBPIT1 landed `NO-EVIDENCE` + WEBPIT2 landed
  `FACTOR-CONFLICT` already counted in RELEASE17 refine the PIT
  form; RELEASE17 form still not fully met — `with G2 landed` unmet,
  FD embedded-only, PIT gate pending actual dump `PIT-BOOT-OVERSIZE`
  / `BOOT-SIZE-NOT-FOUND`, live dump 389 B junk rc2 0 BOOT entries;
  WEBPIT3 ABSENT at snapshot folds nothing, GUIDE39 arithmetic fold
  `8388608` / `67108864` is wording only, both size-only clear,
  conflict unresolved no pick, spec/web ≠ landed dump, PASS needs
  on-device PIT dump + photo gates G1/G4)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (snapshot only, BLOCKED expected;
  device photo / DxeCore photo remain overall)
- `PASS: 0 BLOCKED: 7` — no gate closable this lane; tag gate unmet
- `CHANGED: 0` — no gate verdict changed since RELEASE17
- `UNCHANGED: 7` — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- `BLOCKER-REFINED: 0` — no blocker newly refined since RELEASE17.
  G3: not refined (WEBPIT3 ABSENT at snapshot — audit/script/logs/tmp
  absent in inventory log — folds no verdict; a WEBPIT3 verdict
  refines wording only, on-device PIT dump still required for PASS,
  web ≠ dump. GUIDE39 `TEST-GUIDE.md:527-530` arithmetic fold
  propagates WEBPIT2 `FACTOR-CONFLICT` already counted in RELEASE17
  (`16384`×512 = `8388608` B and `16384`×4096 = `67108864` B both
  ≥ `1564672` size-only GO, no pick) — wording in TEST-GUIDE only,
  substance unchanged, not re-counted). G5: not refined (GUIDE39
  edited TEST-GUIDE to 661 lines with own harness PASS 16, but
  safety1 census rc1 FAIL 205 vs 202 stale needs SHAFIX follow-up,
  SHAFIX46 ABSENT at snapshot; safety1-refinement counted in
  RELEASE14 not re-counted; remaining tokens stale
  `stock AP is absent` count 1 each guide + census 205 stale).
  G2: not refined (canonical fd12 count 0 live, `G2-NOT-LANDED`
  unchanged). STATUS21 `CHANGED: 2` are its C1 HEAD + C7 disk
  status claims, not release gates (its C11 carries
  `PASS: 0 BLOCKED: 7` unchanged), so it folds no gate `CHANGED`
  and no refinement. Verdicts unchanged, hence nothing counted
  under `CHANGED`.
- Tag state: `v0.1.0-alpha` only (`git tag -l 'v*'`, inventory log);
  `v0.2.0-alpha ABSENT` — `v0.2.0-alpha-absent` confirmed. No tag
  created, nothing pushed (report only).
- G3 chain: `CHAIN-L1-FEED-NAME=PRESENT-SYMLINK`,
  `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK`,
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD`, `CHAIN-L5-FD12=PRESENT-PASS`;
  chain state `READINESS-CHAIN: PRESENT-L1-L5` (unchanged since
  RELEASE17, `CHAIN-STATE-CHANGED: 0`).
- PIT dump live: `tmp/phase-flash-pit.txt` stat 389 B, 0 BOOT entries,
  `pit-parse` rc2 `BOOT-SIZE-NOT-FOUND` (inventory log) — no
  `BOOT_bytes` derivable, no size-GO claim for the device this lane.
  WEBPIT2/GUIDE39 `16384` blocks ×512 / ×4096 arithmetic (`8388608` /
  `67108864` B) is web-PIT/TEST-GUIDE size-only with unresolved
  conflict, not a device `BOOT_bytes` derivation.
- Disk (volatile, snapshot-only): re-measure live before any
  build/fetch decision. This lane inventory snapshot:
  `DF_FREE 8906633216`, margin `+1464713216` vs 7441920000 —
  snapshot only, not asserted by the harness (printed only).

## 4. Harness / seed / logs

- `scripts/test-release18.py` (stdlib only, `nice -n 10`, ≤60s, NO
  hashing, img/PIT stat/listdir only): summary tokens
  (`CLOSED-EVIDENCE-PRESENT: 0` closed-count token, `STILL-BLOCKED: 4`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0`), gate rows G1–G7 sequential with per-row delta
  and verdict counts derived from the §1 table and matched to the
  summary tokens, verbatim RELEASE17 evidence and blocker tokens per
  gate, `v0.2.0-alpha-absent` tag token, inventory HEAD token
  `6c2731a4b0c413f01c3b792b55fae87614217a1f`,
  GUIDE38/GUIDE39 gate-table token live (`TEST-GUIDE.md:522-530`
  `BOOT_bytes = parsed_int × F`, STOP all / oversize / GO* lines,
  `16384×512=8388608` arithmetic line),
  PIT dump live tokens (389 B, 0 BOOT entries, rc2
  `BOOT-SIZE-NOT-FOUND`, spec ≠ dump), WEBPIT3 snapshot-or-absent
  wording (ABSENT at snapshot, `WEBPIT3 verdict refines wording only`
  rule, on-device-dump-for-PASS rule, web ≠ dump, folds nothing),
  GUIDE39 snapshot-or-absent wording (PRESENT at snapshot, 4 inserted
  lines `TEST-GUIDE.md:527-530`, `8388608` / `67108864` products,
  `FACTOR-CONFLICT` no pick, safety census 205 vs 202 stale,
  SHAFIX46 ABSENT at snapshot, not re-counted),
  STATUS21 snapshot-or-absent wording (PRESENT at snapshot,
  `CLAIMS: 13`, C8/C11/C13 tokens),
  G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` +
  `BOOT-SIZE-NOT-FOUND`, the CHAIN token as found
  (`READINESS-CHAIN: PRESENT-L1-L5` plus the five L1–L5 tokens in §2,
  L2 token `CHAIN-L2-GENFW-BINARY=PRESENT` 335784B, L4 token
  `CHAIN-L4-R09-RETRY=PRESENT-BUILD` with 1564672 r09rev token, and
  L5 token as found `CHAIN-L5-FD12=PRESENT-PASS`), FD12BUILD/R09FD4
  PASS tokens quoted (not re-hashed live), and live rechecks (feeds
  listdir count 2 + symlink `readlink=mu_basecore-89034cbb`, HEAD via
  expected, GenFw bin PRESENT via expected path stat size 335784 +
  exec, wrapper 43 B stat, GenFds PRESENT-VIA-SYMLINK via expected
  path stat sizes, L4 r09rev PRESENT in `out/` listdir + stat size
  1564672 only no hash, L5 boot12-fd12 img stat + size 1564672
  asserted, bisect 1517568 + pristine 1488896 img stat asserted, PIT
  dump stat 389 asserted, TEST-GUIDE 522 gate-table token and 528
  arithmetic token asserted live, WEBPIT3/GUIDE39/STATUS21 presence
  printed only snapshot-or-absent, canonical fd12 count 0 live, tag
  list `v0.1.0-alpha` only asserted live; DF and HEAD printed
  snapshot-only, not asserted).
- Seed `--seed`: copies this audit to `tmp/phase-release18/`, flips the
  chain token as found (`READINESS-CHAIN: PRESENT-L1-L5` →
  `READINESS-CHAIN: BLOCKED-L5`, all occurrences) in the tmp copy;
  seeded verify must FAIL rc1; production audit untouched (bytes
  before/after); seed copy removed by the harness.
- Cleanup: `tmp/phase-release18/` removed, verified absent. Logs:
  `logs/phase-release18-*.log`.

Deliverables only: this audit, `scripts/test-release18.py`,
`logs/phase-release18-*.log`. No tag created, nothing pushed.
