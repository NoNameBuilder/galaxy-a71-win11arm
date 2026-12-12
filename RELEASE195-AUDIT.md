# RELEASE195-AUDIT — v0.2.0-alpha gate-state delta since RELEASE194 (report only)

Lane RELEASE195. Report only: NO tagging, NO pushing, NO builds, NO
EMULATION/QEMU ever in this lane. Python harness only (`nice -n 10`, ≤60s);
git read-only (`rev-parse`/`tag -l`) only; img stat/listdir only, NO img
hashing. Scratch only `tmp/phase-release195/` (deleted at end, verified
absent). Logs `logs/phase-release195-*.log`. Harness
`scripts/test-release195.py`.
Sources read: `RELEASE194-AUDIT.md` (30265 B 163 lines at inventory snapshot this lane;
carries PASS: 0 BLOCKED: 7, CHANGED: 0, UNCHANGED: 7, chain `READINESS-CHAIN: PRESENT-L1-L5`,
G3 remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` applicable-4096 carried, PIT dump 389 B rc2
`BOOT-SIZE-NOT-FOUND`; RELEASE194 quoted RELEASE193 unchanged there),
`PHONEREADY38-AUDIT.md` (11001 B 132 lines at inventory snapshot this lane;
verdict `RUNBOOK-CURRENT` there, `STALE: 0` there form, PHONE-READY.md 52 lines sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
HEAD `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (`9e99e45`) quoted there;
landed token asserted live by harness),
`PHONEREADY39-AUDIT.md` (11744 B 143 lines at inventory snapshot this lane;
verdict `RUNBOOK-CURRENT` there, PHONE-READY.md 52 lines sha256
`651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there,
probe HEAD `5f90a4accbfacb0f80ce26c36d89a0763f912228` (`5f90a4a`) there;
landed token asserted live by harness),
`STOCKREADY41-AUDIT.md` (10772 B 144 lines at inventory snapshot this lane;
verdict `RUNBOOK-CURRENT` there, `STALE: 0` there form, STOCK-READY.md 42 lines sha256
`4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there,
HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (`f84f38c`) quoted there;
landed token asserted live by harness),
`STATUS173-AUDIT.md` sibling snapshot-or-absent (PRESENT 51137 B 471 lines at inventory snapshot this lane;
snapshot-or-absent printed only by harness, never asserted live).
Gate delta rule this lane: RELEASE194 verdict quoted per gate, then
current evidence checked in the same evidence form as `RELEASE194-AUDIT.md` §1, then
CHANGED/UNCHANGED on the verdict.
PHONEREADY38 `RUNBOOK-CURRENT`, PHONEREADY39 `RUNBOOK-CURRENT`, STOCKREADY41 `RUNBOOK-CURRENT`,
PHOTO-CURRENT form restated in PHONEREADY38/PHONEREADY39, STATUS173 snapshot-or-absent are evidence words only
(no photo landed, no dump landed, no patch landed, no doc edit folded
in any sibling lane since RELEASE194). Evidence words only at every
gate, counted nowhere new. PIT dump live still 389 B junk rc2
`BOOT-SIZE-NOT-FOUND` (§0 G3). Hence no gate flips.
HEALTH208 note (stated, not edited): HEALTH208 logged FAIL-STATE rc1 on
`scripts/test-release193.py` (`RESULT FAIL: 2 checks failed`, tokens
`f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` / `f84f38c`); SHAFIX88 recheck
classifies that HEALTH208 FAIL as TRANSIENT-RACE (audit/harness landing
during HEALTH208) with live PASS there. This lane states that only;
`scripts/test-release193.py` is not edited here and folds no gate flip.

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
patch, hardware flash, heimdall execution, download, or doc edit was
created or fabricated this lane (PHONEREADY38/PHONEREADY39/STOCKREADY41 are
sibling lanes' landed work observed read-only here; STATUS173 is
snapshot-or-absent sibling observed read-only here; HEALTH208/SHAFIX88
stated read-only here, test-release193.py not edited; `pit-parse` run
read-only on the existing junk dump, rc2,
`logs/phase-release195-inventory.log` plus harness log; parser sha
live-match rechecked).

## PHONEREADY38 / PHONEREADY39 / STOCKREADY41 / STATUS173 effect (verdicts unchanged)

PHONEREADY39: PRESENT at inventory snapshot this lane (11744 B 143 lines at snapshot). Verdict there: `RUNBOOK-CURRENT`, PHONE-READY.md 52 lines sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there, probe HEAD `5f90a4accbfacb0f80ce26c36d89a0763f912228` (`5f90a4a`) there, supply + AP tokens CURRENT there, PHOTO-CURRENT form restated there (form only, PHOTO-INTAKE.md 48 lines sha256 `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there). No photo landed, no dump landed, no patch, no doc edit. Landed token asserted live by harness.
Effect: evidence words only at every gate, counted nowhere new.

PHONEREADY38: PRESENT at inventory snapshot this lane (11001 B 132 lines at snapshot). Verdict there: `RUNBOOK-CURRENT`, PHONE-READY.md 52 lines sha256 `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe` there, HEAD `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (`9e99e45`) quoted there, supply + AP tokens CURRENT there. No photo landed, no dump landed, no patch, no doc edit. Landed token asserted live by harness.
Effect: evidence words only at every gate, counted nowhere new.

STOCKREADY41: PRESENT at inventory snapshot this lane (10772 B 144 lines at snapshot). Verdict there: `RUNBOOK-CURRENT`, `STALE: 0` there, STOCK-READY.md 42 lines sha256 `4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0` there, HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (`f84f38c`) quoted there, `SLOT-ORDER-PROVEN` + `SUPPLY-SOURCE-FOUND` there. No photo landed, no dump landed, no patch, no doc edit. Landed token asserted live by harness.
Effect: evidence words only at every gate, counted nowhere new.

STATUS173: PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot). Snapshot-or-absent printed only by harness, never asserted live. Settled snapshot there carries PASS: 0 BLOCKED: 7 form, photo outstanding, flash GATED/STOP; folds no gate flip this lane; a landing after the snapshot is a successor-lane recheck, not folded here. HEALTH208 FAIL on scripts/test-release193.py stated above (SHAFIX88 recheck TRANSIENT-RACE there); stated only, not edited, folds no gate flip.
Effect: evidence words only at every gate, counted nowhere new.

## 0. Snapshot inventory (snapshot-or-absent, stated each)

Snapshot inventory logs/phase-release195-inventory.log, checked
2026-12-12 this lane. Values are that snapshot, not a live claim after
it; HEAD and sibling state may move again (concurrent lanes landing;
a landing after the snapshot is a successor-lane recheck, not
folded here). HEAD printed only by harness/inventory, not asserted live
(volatile sibling landing; HEAD move folds no gate flip).

| Input | Snapshot state this lane |
|---|---|
| Tag list | v0.1.0-alpha only (git tag -l 'v*', live this lane); v0.2.0-alpha ABSENT — token v0.2.0-alpha-absent confirmed this lane |
| RELEASE194-AUDIT.md | PRESENT 30265 B 163 lines — PASS: 0 BLOCKED: 7 quoted in header, CHANGED: 0 there, UNCHANGED: 7 there, chain READINESS-CHAIN: PRESENT-L1-L5, G3 remaining G2-NOT-LANDED + PIT-BOOT-OVERSIZE applicable-4096 (dump 389 B junk rc2, 0 BOOT entries); PHONEREADY38/PHONEREADY39/STOCKREADY41/STATUS173 folded here as snapshot states only, not re-counted; release194 lane logs carried as history |
| PHONEREADY39-AUDIT.md | PRESENT at inventory snapshot this lane (11744 B 143 lines at snapshot); RUNBOOK-CURRENT there, PHONE-READY.md 52 lines sha 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe there, probe HEAD 5f90a4accbfacb0f80ce26c36d89a0763f912228 (5f90a4a) there; landed token asserted live by harness |
| PHONEREADY38-AUDIT.md | PRESENT at inventory snapshot this lane (11001 B 132 lines at snapshot); RUNBOOK-CURRENT there, PHONE-READY.md 52 lines sha 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe there, HEAD 9e99e450a89a692f4df4c74cdd0f9071b978b7bf (9e99e45) quoted there; landed token asserted live by harness |
| STOCKREADY41-AUDIT.md | PRESENT at inventory snapshot this lane (10772 B 144 lines at snapshot); RUNBOOK-CURRENT there, STALE: 0 there, STOCK-READY.md 42 lines sha 4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0 there, HEAD f84f38cf356fcb10d8dc0ec121b129b1e02f12b5 (f84f38c) quoted there; landed token asserted live by harness |
| STATUS173-AUDIT.md sibling | PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot); snapshot-or-absent printed only by harness (never asserted live) |
| PIT dump (live stat) | tmp/phase-flash-pit.txt PRESENT stat 389 B junk, 0 BOOT entries (junk failed capture, 0 Entry # blocks), size=389, mtime_ns=1797012606081462440; python3 scripts/pit-parse.py tmp/phase-flash-pit.txt rc2 BOOT-SIZE-NOT-FOUND, no parsed_int (live re-run this lane, inventory log); parser sha live d3ed18c89c1a7d74db42a33df319368edc69b17f398a007ed116186be271b572 (6666 B class) byte-identical |
| Feeds listdir (live) | /home/signalss/a71/UniXNU/out/feeds listdir ['mu_basecore-89034cbb', 'mu_basecore-8f10084c'] count 2 (inventory log); readlink token readlink=mu_basecore-89034cbb |
| Canonical script | PRESENT — scripts/fd-build-windows11.sh; apply_patch steps carried (carried positions), windows-acpi … dwc3-host; fd12 count 0 live this lane |
| patches/ | PRESENT — 54 *.patch files; fd12-named patches none (inventory log) |
| out/ FD/img | PRESENT stat only (no hashing this lane): out/Mu-a71-boot-bisect.img 1517568 B, out/Mu-a71-boot-pristine.img 1488896 B, out/Mu-a71-boot-r09rev.img 1564672 B, out/Mu-a71-boot12-fd12.img 1564672 B (inventory log; harness rechecks bisect/pristine/r09rev/boot12-fd12) |
| Downloads CP/CSC (live) | Downloads CP/CSC DXB1 count 0 in ~/Downloads listdir (harness live; DXB1 files present are BL and AP only); live count 0 verifies the carried DL_CP_CSC_DXB1_COUNT=0 token if quoted |
| Guides | PRESENT — TEST-GUIDE.md 661 lines (UNCHANGED vs RELEASE194 snapshot 661; stale stock AP is absent count 1, 5853721210 count 0, _meta_OS13 count 0, AP-PRESENT: YES count 0) / BISECT-PROTOCOL.md 543 lines post-GUIDE45 (stale stock AP is absent count 0, 5853721210 count 1, _meta_OS13 count 1, AP-PRESENT: YES count 1). Both guides still: SPEC-CURRENT count 0, PHOTO-CURRENT count 0, RUNBOOK-CURRENT count 0, RELEASE194 count 0, RELEASE195 count 0, PHONEREADY39 count 0, PHONEREADY38 count 0, PHONEREADY39 count 0, STOCKREADY41 count 0, STATUS173 count 0 each guide (live-verified this lane, inventory log + harness). STOCK-READY.md 42 lines: SLOT-ORDER-PROVEN count 1, CP-PRESENT: NO count 1, slot readiness 2/4 count 1 — third doc only, not both guides |

Harness therefore asserts the per-guide AP tokens live (TEST-GUIDE
stale/unmet vs BISECT GUIDE45-folded), the both-guides stable-zero
subset live, and prints volatile HEAD/sibling presence only
(PHONEREADY38 RUNBOOK-CURRENT token asserted live; PHONEREADY39 RUNBOOK-CURRENT token asserted live; STOCKREADY41 RUNBOOK-CURRENT token asserted live; HEALTH208 FAIL + SHAFIX88 TRANSIENT-RACE tokens asserted live as stated-not-edited; STATUS173 sibling is as stated in this §0 snapshot, printed only snapshot-or-absent, never asserted live).

## 1. Gate delta table G1–G7 — RELEASE194 verdict vs current evidence (same forms)

Verdicts: CLOSED-EVIDENCE-PRESENT / STILL-BLOCKED /
EVIDENCE-FORM-UNPRODUCIBLE-HERE / BLOCKED-SNAPSHOT (device gates).
Delta is on the verdict against RELEASE194; a refined blocker token
under an unchanged verdict does not count as CHANGED. This lane
counts no new refinement: PHONEREADY39 `PHOTO-CURRENT` re-validation only (no photo landed, no dump landed, no patch landed, no doc edit); PHONEREADY38 `RUNBOOK-CURRENT` re-validation only (no photo landed, no dump landed, no patch landed, no doc edit); STOCKREADY41 `RUNBOOK-CURRENT` re-validation only (no photo landed, no dump landed, no patch landed, no doc edit); STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot). G7 supply/AP tokens
already counted in RELEASE28 (and
GUIDE44/GUIDE45/GUIDE46 folds counted at G5 in RELEASE31/33/35) are
not re-counted at G7.

| Gate | RELEASE194 verdict (quote) | Current evidence check (RELEASE194 form) | Delta | New blocker token | Current verdict |
|---|---|---|---|---|---|
| G1 | BLOCKED-SNAPSHOT | RELEASE194 form: Photo file + full transcription report (all visible lines, last line first); class letter recorded. Carried blocker: No photo received/transcribed, outcome class unrecorded. No photo/transcription record in sources read (PHONEREADY39 PHOTO-CURRENT — photo-form only, no photo landed; PHONEREADY38 RUNBOOK-CURRENT — runbook-form only, no photo landed; STOCKREADY41 RUNBOOK-CURRENT — runbook-form only, no photo landed; STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot) — no photo landed; siblings supply no photo, gate text unchanged) | UNCHANGED | none (PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 = evidence words only at G1; no photo) | BLOCKED-SNAPSHOT |
| G2 | STILL-BLOCKED | RELEASE194 form: patches/<fix>.patch present + canonical script step line (grep token) + script diff showing the step in the canonical file, not a tmp copy. Canonical script fd12 count 0 live (inventory log); 54 patches, none fd12-named; apply_patch windows-acpi … apply_patch dwc3-host carried. Carried blocker: No hang-fix patch landed in canonical script. PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 supply no patch | UNCHANGED | none (G2-NOT-LANDED unchanged) | STILL-BLOCKED |
| G3 | EVIDENCE-FORM-UNPRODUCIBLE-HERE | RELEASE194 form: Build log + sha256sum of FD (out/SILICIUM_UEFI-windows*.fd, 3145728 B class) and of packed out/Mu-a71-boot*.img; historical boot11 sha 592331d9… / FD11 b6444567… do not count as FD12+. FD12BUILD PASS tokens carried from RELEASE194 (FD 853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7 3145728 B embedded-only, img 5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15 1564672 B, desc 89, heap DXE Heap 0x9A917000+0x012E9000); chain L1–L5 all PRESENT (§2). APPLICABLE-4096 line 528 at TEST-GUIDE.md:528; BOOT_bytes=67108864 line 529 16384×4096=67108864 B, rejected 512B candidate 8388608 B rejected not applicable; line 530 flash gate STOP pending same-session device print-pit. Gate PASS only on actual PIT dump evidence — spec ≠ dump, spec ≠ evidence: live dump is 389 B junk, 0 BOOT entries, pit-parse rc2 BOOT-SIZE-NOT-FOUND, no parsed_int, BOOT_bytes unknown → STOP all. PHONEREADY39 restates PHOTO-CURRENT form only (no dump landed, live dump 389B rc2 STOP MATCH carried); PHONEREADY38 restates RUNBOOK-CURRENT form only (no dump landed); STOCKREADY41 restates RUNBOOK-CURRENT form only (no dump landed); STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot) folds no dump; RELEASE194 form still not fully met: with G2 landed unmet (G2-NOT-LANDED unchanged, above), FD embedded-only, PIT oversize gate unresolved pending a real same-session dump | UNCHANGED | none new (PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 = evidence words only at G3; live dump 389 B junk rc2 0 BOOT entries unchanged; remaining exact tokens G2-NOT-LANDED (unchanged) + PIT-BOOT-OVERSIZE pending actual dump (BOOT-SIZE-NOT-FOUND, spec ≠ dump)) | EVIDENCE-FORM-UNPRODUCIBLE-HERE |
| G4 | BLOCKED-SNAPSHOT | RELEASE194 form: Photo + transcription containing the MemoryBaseAddress line verbatim with hex, outcome class B-family recorded. Carried blocker: No DxeCore-pass photo with MemoryBaseAddress= line; no device session recorded in sources read (PHONEREADY39 PHOTO-CURRENT — photo-form only, no DxeCore photo; PHONEREADY38 RUNBOOK-CURRENT — runbook-form only, no DxeCore photo; STOCKREADY41 RUNBOOK-CURRENT — runbook-form only, no DxeCore photo; STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot) — no photo landed; siblings supply no session; sibling lanes restate gate words only, no photo landed, gate text unchanged) | UNCHANGED | none (PHOTO-CURRENT form = evidence words only at G4) | BLOCKED-SNAPSHOT |
| G5 | STILL-BLOCKED | RELEASE194 form: Edited docs in tree + their harnesses pass (tokens for new sha/order present). Prior subforms (counted once at G5 in RELEASE35/RELEASE33/RELEASE31, not re-counted): GUIDE46 edits OUTCOME-AUDIT.md in place (189 lines, DECISION-ROWS: 27 unchanged, gates preserved) and its harness scripts/test-guide46.py passes 9/9; GUIDE45+SHAFIX52 (BISECT-PROTOCOL.md:62,67-69,74-75, 543 lines, LIVE-GUARD → FIXED, passes=53) and GUIDE44+SHAFIX51 (PHONE-READY.md:48-52, 52 lines, sha256 651c755c…fa90ebe, LIVE-GUARD → FIXED, passes=100). NEW this lane: none — PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 edit no guide (both-guides PHOTOREC36/PHONEREADY38/PHONEREADY39/STOCKREADY41/STATUS173/RELEASE194/RELEASE195/SPEC-CURRENT/PHOTO-CURRENT/RUNBOOK-CURRENT counts 0 live; PHONE-READY.md untouched 52 lines sha256 651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe; STOCK-READY.md untouched 42 lines sha256 4e1572be9caf541584428f22cf5f42f943918b53126749a43ecbabeb579143b0). Form still not fully met: both-guides edited-docs form unmet — TEST-GUIDE.md unchanged 661 lines stale (stock AP is absent 1, 5853721210 0, _meta_OS13 0, AP-PRESENT: YES 0), BISECT-PROTOCOL.md 543 lines folded for AP wording only, OUTCOME-AUDIT.md folded for §0/§2 snapshot tokens only; gate table TEST-GUIDE.md:522-526 BOOT_bytes = parsed_int × F STOP-all/oversize/GO band intact | UNCHANGED | none new (PHONEREADY39 PHOTO-CURRENT re-validation only, no doc edit; PHONEREADY38 RUNBOOK-CURRENT re-validation only, no doc edit; STOCKREADY41 RUNBOOK-CURRENT re-validation only, no doc edit; STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot), no doc edit; GUIDE46 counted once at G5 in RELEASE35). Remaining tokens: TEST-GUIDE unchanged 661 stale 1, both-guides tokens 0, STOCK-READY/PHONE-READY third docs only | STILL-BLOCKED |
| G6 | STILL-BLOCKED | RELEASE194 form: Sweep rc log (per-script rc list, logs/phase-harnsweep-rc.log pattern) + delta note naming any baseline-vs-new difference; baseline snapshot: 117/187 pass, 70 fail, 198 glob, elapsed 803.2s. Baseline rc log PRESENT — that file is the baseline snapshot itself, not a gate-time re-run; no gate-time full sweep rc log and no baseline-vs-new delta note found in sources read (siblings' lane-local runs are not the G6 form). Not re-run here: 803.2s vs this lane ≤60s cap | UNCHANGED | none (no gate-time sweep form; sibling re-validations = evidence words only at G6) | STILL-BLOCKED |
| G7 | STILL-BLOCKED | RELEASE194 form: Documented path in both guides + snapshot state stated (AP still absent at spec time, see §0); if AP has arrived by gate time, record its size+sha256 instead. Neither guide cites STOCKAP-AUDIT.md (count 0 both), neither records sha prefix e965bdc6 (count 0 both); BISECT now records size 5853721210 (1) / _meta_OS13 (1) / AP-PRESENT: YES (1) via GUIDE45, TEST-GUIDE still 0/0/0 with stale stock AP is absent count 1. AP has arrived per APVERIFY-AUDIT.md (5853721210 B, e965bdc606de7264cd3dde91b5f372d8e5274ff9cc818bf7a30adcd2cf837d00, _meta_OS13 name), so the size+sha256 branch applies and is unmet in both guides jointly. RELEASE28 counted WEBSTOCK2 SUPPLY-SOURCE-FOUND + GUIDE43 STOCK-READY L40 fold once under G7 (files still NOT on disk, live Downloads CP/CSC DXB1 count 0). GUIDE44 folded S1/S2 into PHONE-READY.md:48-52 — counted once at G5 in RELEASE31, not here; GUIDE45 folded AP-present into BISECT :62,67-69,74-75 — counted once at G5 in RELEASE33, not here; GUIDE46 folded a boot-img asset row into OUTCOME §2 — counted once at G5 in RELEASE35, not here; PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 supply no new supply evidence and edit no guide (PHONEREADY39 re-validates PHOTO-CURRENT form only; PHONEREADY38 re-validates RUNBOOK-CURRENT + SLOT-ORDER-PROVEN form only; STOCKREADY41 re-validates RUNBOOK-CURRENT + SLOT-ORDER-PROVEN form only; STATUS173 snapshot-or-absent only). Live Downloads CP/CSC DXB1 count 0 this lane re-verifies DL_CP_CSC_DXB1_COUNT=0, CP-PRESENT: NO retained at STOCK-READY L40 and stated absent-on-disk at PHONE-READY :52. Form still not fully met: map not documented in both guides, CP/CSC files absent on disk, Heimdall .lz4 direct NO-EVIDENCE (WEBSTOCK1 §3 carried). Quote against the quote above: the gate text requires both-guides documentation (or the size+sha256 branch in the guides); a one-guide fold supplies neither jointly, so the verdict stays STILL-BLOCKED | UNCHANGED | none new at G7 (WEBSTOCK2/GUIDE43 fold counted once at G7 in RELEASE28; GUIDE44 propagation counted once at G5 in RELEASE31; GUIDE45 propagation counted once at G5 in RELEASE33; GUIDE46 fold counted once at G5 in RELEASE35; PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 counted nowhere new). Remaining tokens: both-guides counts 0, TEST-GUIDE size/meta/APYES 0 + stale stock AP is absent 1, CP/CSC files absent on disk | STILL-BLOCKED |

## 2. G3 build-prerequisite chain L1–L5 (live-token check)

Tokens from audits + live checks this lane (no new builds, no fetch, no GenFw production run, no heimdall execution this lane; sibling audits observed read-only by stat/listdir/token counts only, NO img hashing — audit carries sha if landed). Live check: expected-name mu_basecore-8f10084c symlink, bin/GenFw stat via expected path, GenFds presence via expected path, out/Mu-a71-boot-r09rev.img stat, boot12-fd12 img stat/listdir, PIT dump stat. Old state quoted: RELEASE194 chain READINESS-CHAIN: PRESENT-L1-L5 with L1 PRESENT-SYMLINK, L2 PRESENT 335784B, L3 PRESENT-VIA-SYMLINK, L4 PRESENT-BUILD, L5 PRESENT-PASS. This lane's live tokens below are the inventory values (inventory log) plus the harness live rechecks. (PHONEREADY39 PHOTO-CURRENT there is form-only; PHONEREADY38 RUNBOOK-CURRENT there is form-only; STOCKREADY41 RUNBOOK-CURRENT there is form-only; STATUS173 snapshot-or-absent there is form-only; RELEASE chain token as found remains PRESENT-L1-L5.)

| Link | State token | Audit + live evidence |
|---|---|---|
| L1 feed name (expected path) | CHAIN-L1-FEED-NAME=PRESENT-SYMLINK | Live: mu_basecore-8f10084c in feeds listdir ['mu_basecore-89034cbb', 'mu_basecore-8f10084c'], lexists=True, islink=True, readlink=mu_basecore-89034cbb, resolves isdir=True (inventory log). HEAD via expected path == cfb93724a06ff86ff5ba971413368a7809ee42a5 (direct .git/HEAD read via expected path). Symlink only — no real 8f10084c dir fetched |
| L2 GenFw binary | CHAIN-L2-GENFW-BINARY=PRESENT | Live via expected path: bin/GenFw PRESENT (stat size 335784 B, exec=True; bin listdir incl. GenFw). Wrapper BaseTools/BinWrappers/PosixLike/GenFw 43 B also present via expected. Token as found this lane: PRESENT 335784 |
| L3 GenFds at expected path | CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK | Live via expected (symlink) path: FfsInfStatement.py PRESENT 56034 B, Section.py PRESENT 6664 B. Same found tree through the symlink, not a real-dir fetch |
| L4 R09 retry | CHAIN-L4-R09-RETRY=PRESENT-BUILD | Live stat only (no hashing this lane): out/Mu-a71-boot-r09rev.img PRESENT size 1564672 B (1564672 r09rev token); sha quoted from audit, not re-hashed: R09FD4-AUDIT.md PASS img sha 10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d, FD sha 36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa, descriptor count 87 both methods. Token as found this lane: PRESENT-BUILD (same token as RELEASE194) |
| L5 FD12 build (log + sha) | CHAIN-L5-FD12=PRESENT-PASS | Live boot12-fd12 img stat: out/Mu-a71-boot12-fd12.img PRESENT stat 1564672 B, and FD12BUILD-AUDIT.md PRESENT PASS tokens carried (BUILD PASS rc0, FD sha 853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7 3145728 B, descriptor count 89 both methods, DXE Heap exact-name count 1 (0x9A917000+0x012E9000), packed img sha 5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15 1564672 B). L5 PASS rests on landed-audit tokens quoted here, not img presence alone. Token as found this lane: PRESENT-PASS — G3 gate itself stays blocked on §1 remaining tokens G2-NOT-LANDED + PIT-BOOT-OVERSIZE (live PIT dump 389 B junk rc2 BOOT-SIZE-NOT-FOUND, 0 BOOT entries; APPLICABLE-4096 guide wording + spec only, spec ≠ dump) |

Chain state: was READINESS-CHAIN: PRESENT-L1-L5, still READINESS-CHAIN: PRESENT-L1-L5 — L1 name resolves by symlink, L2 GenFw binary PRESENT 335784B, L3 content reachable at the expected path through that symlink; L4 R09 retry PRESENT-BUILD (r09rev img present stat 1564672 B, audit-backed by quoted R09FD4-AUDIT.md PASS tokens img 10cd638f… / FD 36a8fc07… / desc 87); L5 FD12 build PRESENT-PASS on quoted FD12BUILD PASS tokens (FD 853c87ce…bb9dd7 / desc 89 / heap 1 / img 5b82dc20…db15 1564672 B). No BLOCKED-Ln label in the chain; chain state unchanged since RELEASE194 (CHAIN-STATE-CHANGED: 0). G3 verdict unchanged (RELEASE194 form not fully met: with G2 landed unmet + embedded-only FD + PIT gate pending a real dump, §1); PHONEREADY39 restates PHOTO-CURRENT words only (§1 G3); PHONEREADY38 restates RUNBOOK-CURRENT words only (§1 G3); STOCKREADY41 restates RUNBOOK-CURRENT words only (§1 G3); STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot) restates nothing new for gates. Even so gate PASS still needs landed device PIT dump evidence with a stated F plus photo gates G1/G4 (spec ≠ dump, on-device PIT dump required; size-GO ≠ flash-GO).

## 3. Counts

- GATE-CRITERIA count is 7 in summary above
- HOST-GATES-CHECKED count is 5 — G2, G3, G5, G6, G7
- CLOSED-EVIDENCE-PRESENT count is 0 — closed-count token as found
- STILL-BLOCKED count is 4 — G2, G5, G6, G7 (exact missing artifacts in §1)
- EVIDENCE-FORM-UNPRODUCIBLE-HERE count is 1 — G3 (FD12BUILD PASS satisfies the L5 build-evidence link; live dump 389 B junk rc2 0 BOOT entries; RELEASE194 form still not fully met — with G2 landed unmet, FD embedded-only, PIT gate pending actual dump PIT-BOOT-OVERSIZE / BOOT-SIZE-NOT-FOUND; 67108864 B guide arithmetic is wording only, PASS needs on-device PIT dump + photo gates G1/G4; PHONEREADY39/PHONEREADY38/STOCKREADY41/STATUS173 restate live-token/snapshot forms only)
- DEVICE-SNAPSHOT-BLOCKED count is 2 — G1, G4 (snapshot only, BLOCKED expected; device photo / DxeCore photo remain overall)
- PASS and BLOCKED counts in summary are 0 and 7 respectively — no gate closable this lane; tag gate unmet
- CHANGED count in summary is 0 — no gate verdict changed since RELEASE194
- UNCHANGED count in summary is 7 — G1, G2, G3, G4, G5, G6, G7 verdicts unchanged
- BLOCKER-REFINED count is 0 — no blocker newly refined since RELEASE194: PHONEREADY39 PHOTO-CURRENT only (no gate flip). PHONEREADY38 RUNBOOK-CURRENT only (no gate flip). STOCKREADY41 RUNBOOK-CURRENT only (no gate flip). STATUS173 PRESENT at inventory snapshot this lane (51137 B 471 lines at snapshot) (no gate flip). RELEASE194-quoted STOP MATCH / Flash STOP unchanged only (no gate flip). G5 verdict still STILL-BLOCKED (both-guides form unmet). G7: not refined (counted once in RELEASE28/31/33/35; files still NOT on disk, DL CP/CSC DXB1 count 0 live). G3: not refined (live dump 389 B junk rc2 0 BOOT entries unchanged, parser sha live-MATCH). G1/G4: not refined (no photo). G2: not refined (canonical fd12 count 0 live, G2-NOT-LANDED unchanged). G6: not refined (no gate-time sweep form). Verdicts unchanged, hence nothing counted under the CHANGED summary.
- Tag state: v0.1.0-alpha only (git tag -l 'v*', live); v0.2.0-alpha ABSENT — v0.2.0-alpha-absent confirmed. No tag created, nothing pushed (report only).
- G3 chain: CHAIN-L1-FEED-NAME=PRESENT-SYMLINK, CHAIN-L2-GENFW-BINARY=PRESENT, CHAIN-L3-GENFDS-AT-EXPECTED=PRESENT-VIA-SYMLINK, CHAIN-L4-R09-RETRY=PRESENT-BUILD, CHAIN-L5-FD12=PRESENT-PASS; chain state READINESS-CHAIN: PRESENT-L1-L5 (unchanged since RELEASE194, CHAIN-STATE-CHANGED: 0).
- PIT dump live: tmp/phase-flash-pit.txt stat 389 B, 0 BOOT entries, pit-parse rc2 BOOT-SIZE-NOT-FOUND (live re-run this lane) — no parsed_int, no BOOT_bytes derivable, no size-GO claim for the device this lane. 16384 blocks ×4096 arithmetic (67108864 B verdict factor, 512 rejected 8388608 B) is web-PIT size-only with the applicability verdict landed and folded into the guide, not a device BOOT_bytes derivation. Parser emits raw parsed_int only, operator computes bytes. measured-dump-governs rule restated live this lane.

## 4. Harness / seed / logs

- scripts/test-release195.py (stdlib only, nice -n 10, ≤60s, NO img hashing, img/PIT stat/listdir only; parser script sha live-match only): summary tokens (CLOSED-EVIDENCE-PRESENT: 0 closed-count token, STILL-BLOCKED: 4, EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1, DEVICE-SNAPSHOT-BLOCKED: 2, PASS: 0 BLOCKED: 7, CHANGED/UNCHANGED summary counts derived from the §1 table, BLOCKER-REFINED: 0 restatement-only form), gate rows G1–G7 sequential with per-row delta and verdict counts derived from the §1 table and matched to the summary tokens, verbatim RELEASE194 evidence and blocker tokens per gate, PRESENT-L1-L5 token, PHOTO-CURRENT token (restated in PHONEREADY38/PHONEREADY39 there), RUNBOOK-CURRENT token (PHONEREADY38/PHONEREADY39/STOCKREADY41), BOOT-SIZE-NOT-FOUND token, v0.2.0-alpha-absent tag token, RELEASE194 PRESENT tokens (30265 B 163 lines), PHONEREADY38 tokens (11001 B 132 lines, RUNBOOK-CURRENT asserted live), PHONEREADY39 tokens (11744 B 143 lines, RUNBOOK-CURRENT asserted live), STOCKREADY41 tokens (10772 B 144 lines, RUNBOOK-CURRENT asserted live), STATUS173 snapshot-or-absent token (PRESENT at inventory snapshot this lane, printed only, never asserted live), HEALTH208/SHAFIX88 tokens (HEALTH208 FAIL-STATE on scripts/test-release193.py stated, SHAFIX88 TRANSIENT-RACE recheck asserted live; test-release193.py not edited), PIT dump live tokens (389B, 389 B, 0 BOOT entries, rc2 BOOT-SIZE-NOT-FOUND, spec ≠ dump) + live parser rc2 + sha recheck, G3 remaining tokens G2-NOT-LANDED + PIT-BOOT-OVERSIZE + BOOT-SIZE-NOT-FOUND, the CHAIN token as found (READINESS-CHAIN: PRESENT-L1-L5 plus the five L1–L5 tokens in §2, L2 token CHAIN-L2-GENFW-BINARY=PRESENT 335784B, L4 token CHAIN-L4-R09-RETRY=PRESENT-BUILD with 1564672 r09rev token, and L5 token as found CHAIN-L5-FD12=PRESENT-PASS), 16384 token, 67108864 token, FD12BUILD/R09FD4 PASS tokens quoted (not re-hashed live), and live rechecks (feeds listdir count 2 + symlink readlink=mu_basecore-89034cbb, HEAD via expected, GenFw bin PRESENT via expected path stat size 335784 + exec, wrapper 43 B stat, GenFds PRESENT-VIA-SYMLINK via expected path stat sizes, L4 r09rev PRESENT in out/ listdir + stat size 1564672 only no hash, L5 boot12-fd12 img stat + size 1564672 asserted, bisect 1517568 + pristine 1488896 img stat asserted, PIT dump stat 389 asserted + pit-parse rc2 BOOT-SIZE-NOT-FOUND live + parser sha live-match, TEST-GUIDE 522 gate-table token and 528 APPLICABLE-4096 token + 529 BOOT_bytes=67108864 token asserted live, both-guides stable-zero counts 0 asserted live, Downloads CP/CSC DXB1 count 0 asserted live, RELEASE194 presence+tokens asserted live, PHONEREADY38 RUNBOOK-CURRENT token asserted live, PHONEREADY39 RUNBOOK-CURRENT token asserted live, STOCKREADY41 RUNBOOK-CURRENT token asserted live, HEALTH208 FAIL token + SHAFIX88 TRANSIENT-RACE token asserted live, STATUS173 presence printed only snapshot-or-absent, canonical fd12 count 0 live, tag list v0.1.0-alpha only asserted live; HEAD printed snapshot-only, not asserted).
- Seed --seed: copies this audit to tmp/phase-release195/, flips token PRESENT-L1-L5 token in the tmp copy; seeded verify must FAIL rc1; production audit untouched (bytes before/after); seed copy removed by the harness.
- Cleanup: tmp/phase-release195/ removed, verified absent. Logs: logs/phase-release195-*.log.

Deliverables only: this audit, scripts/test-release195.py, logs/phase-release195-*.log. No tag created, nothing pushed.
