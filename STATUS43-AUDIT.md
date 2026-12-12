# STATUS43-AUDIT — status delta since STATUS42 (report only)

Lane STATUS43. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status43/`
(seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `show --stat` / `ls-tree` / `tag` / `remote` /
`ls-remote` / `rev-list`) only. Logs: `logs/phase-status43-*.log`.
Harness: `scripts/test-status43.py`.

Inventory snapshot `logs/phase-status43-inventory.log`, snapshot
2026-12-12T03:08:01+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `a74fa3aa` (§Git; actual
  `a74fa3aac9b4ef19c61e4896070187029e179c22` as found, HEADshort-as-found
  token `a74fa3aa`; attribution by `git log` subject quoted in C1 and by
  the 13-file bundle list in `show --stat` §Git; `PUSH125-AUDIT.md`
  PRESENT committed @HEAD, `PUSH124-AUDIT.md` PRESENT committed @HEAD
  parent, `STATUSRC1-AUDIT.md` PRESENT committed @HEAD,
  `RELEASE32-AUDIT.md` PRESENT committed @HEAD). Two commits landed
  since STATUS42 freeze (`3e1bd6fa`): `99f10af5` (PUSH124-subject bundle,
  parent), `a74fa3aa` (PUSH125-subject bundle, HEAD).
  `PUSH126-AUDIT.md` PRESENT at snapshot (3686 B; script PRESENT
  10243 B, logs count 4, `tmp/phase-push126` absent = lane cleaned),
  uncommitted at HEAD `a74fa3aa` — it is the lane file documenting the
  `a74fa3aa` commit itself (its Commit line names `a74fa3aa…` exactly,
  subject quoted in C1 from `git log`, not from that audit). A later
  HEAD move / PUSH127 landing is a successor-lane recheck, not folded.
- `STATUS42-AUDIT.md` PRESENT at snapshot (58610 B — `CLAIMS: 13`,
  `CHANGED: 3`, `UNCHANGED: 10`, disk `9041825792`, HEAD
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`);
  script PRESENT 20274 B, logs count 5, `tmp/phase-status42` absent
  = lane cleaned. Uncommitted at HEAD `a74fa3aa` (not in either new
  bundle); baseline for this delta.
- `STATUSRC1-AUDIT.md` PRESENT committed @HEAD (4800 B; script PRESENT
  2310 B, logs count 5, `tmp/phase-statusrc1` absent = lane cleaned) —
  new lane since STATUS42; verdict `STATUS41-CURRENT`, token
  `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`
  count 1 in `STATUS41-AUDIT.md` at `STATUS41-AUDIT.md:221` (that lane's
  Check 1). Folds no gate verdict flip.
- `RELEASE33-AUDIT.md` PRESENT at snapshot (33061 B; script PRESENT
  24409 B, logs count 6, `tmp/phase-release33` absent = lane cleaned) —
  new landed lane since STATUS42; `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (that lane's count,
  GUIDE45+SHAFIX52 counted once at G5 there); uncommitted at HEAD
  `a74fa3aa` (not in either new bundle).
- `RELEASE34-AUDIT.md` ABSENT at snapshot (audit ABSENT, script PRESENT
  24409 B as found, logs count 1, `tmp/phase-release34` absent) —
  snapshot-or-absent stated; no RELEASE34 verdict folded.
- `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (55161 B; script
  ABSENT, logs count 1, `tmp/phase-hangsynth38` PRESENT = lane in-flight)
  — `READINESS-CHAIN: PASS-L5` as found there; uncommitted at HEAD
  `a74fa3aa`. Folds no gate flip. `acpi/HANGSYNTH37-AUDIT.md` PRESENT
  landed (44858 B; script PRESENT 21005 B, logs count 5, tmp absent),
  `READINESS-CHAIN: PASS-L5`; `acpi/HANGSYNTH39-AUDIT.md` ABSENT.
- `PUSH125-AUDIT.md` PRESENT committed @HEAD (3934 B; script PRESENT
  10439 B, logs count 4, `tmp/phase-push125` absent = lane cleaned) —
  its STEP0 HEAD was `3e1bd6fa…` (STATUS42 HEAD) and its commit is
  `99f10af58291a209d548079b0be723a8c8e86e9a` (HEAD parent, subject
  quoted in C1). `PUSH124-AUDIT.md` PRESENT committed @HEAD parent
  (3641 B; script PRESENT 10283 B, logs count 3, tmp absent) — was
  ABSENT/in-flight at STATUS42 freeze; now landed in the `99f10af5`
  bundle. `PUSH127-AUDIT.md` ABSENT at snapshot (audit ABSENT, script
  ABSENT, logs count 0, tmp absent) — snapshot-or-absent.
- `RELEASE32-AUDIT.md` PRESENT committed @HEAD (33390 B; script PRESENT
  22438 B, logs count 6, `tmp/phase-release32` absent) — carried lane;
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` (that lane's count).
- `SHAFIX53-AUDIT.md` PRESENT committed @HEAD (5732 B; logs count 9,
  tmp absent) — STATUS41-token race `ALREADY-RESOLVED`, no edit there;
  `HEALTH60-AUDIT.md` PRESENT committed @HEAD (15571 B; logs count 18,
  tmp absent). Both in the `a74fa3aa` bundle; words only.

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS42 claim → current evidence token → verdict)

| # | STATUS42 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `3e1bd6fa`, full `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`; parent `b8e4ece84c0993c56f4427569741788a10cbe5e0`, grandparent `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`. Subject `work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`, 11 files changed, 1816 insertions(+), 6 deletions(-) (`STATUS42-AUDIT.md` C1) | HEAD short `a74fa3aa`, full `a74fa3aac9b4ef19c61e4896070187029e179c22` (HEADshort-as-found token `a74fa3aa`); parent `99f10af58291a209d548079b0be723a8c8e86e9a` (token `99f10af5`), grandparent `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (token `3e1bd6fa`, STATUS42 HEAD). HEAD subject (quoted): `work: push125 record, shafix53 status41 race, statusrc1 current, health60 race-classed, assets38, release32`, 13 files changed, 2693 insertions(+). Parent subject: `work: push124 record, shafix52 bisectproto guard, status41, hangsynth35/36, release31`, 12 files changed, 4314 insertions(+), 2 deletions(-). Attribution verified: HEAD `a74fa3aa` bundle is the 13-file list in `show --stat` §Git (`PUSH125-AUDIT.md` + `RELEASE32-AUDIT.md` + `SHAFIX53-AUDIT.md` + `STATUSRC1-AUDIT.md` + `HEALTH60-AUDIT.md` + `ASSETS38-AUDIT.md` + `TMPIMAGE27-AUDIT.md` + their scripts); parent `99f10af5…` bundle is the 12-file list §Git (`PUSH124-AUDIT.md` + `STATUS41-AUDIT.md` + `RELEASE31-AUDIT.md` + `acpi/HANGSYNTH35-AUDIT.md` + `acpi/HANGSYNTH36-AUDIT.md` + scripts). Two commits landed since STATUS42 freeze: `99f10af5`, `a74fa3aa`. `BISECT@HEAD` GUIDE45 form YES at HEAD `a74fa3aa` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS42). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS42-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS42 carried) | UNCHANGED |
| C3 | Remote lag 1 at STATUS42 snapshot: `git ls-remote origin HEAD = b8e4ece84c0993c56f4427569741788a10cbe5e0` (parent) != local HEAD `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (`STATUS42-AUDIT.md` C3) | Equality restored at freeze: `git ls-remote origin HEAD = a74fa3aac9b4ef19c61e4896070187029e179c22` == local HEAD full SHA `a74fa3aac9b4ef19c61e4896070187029e179c22` at snapshot 2026-12-12T03:08:01+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later push landing is a successor-lane recheck, not folded here | CHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS42-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE33 G1/G4 device gates remain `BLOCKED-SNAPSHOT` form as found there; GUIDE45/SHAFIX52/SHAFIX53/STATUSRC1 fold BISECT words + harness + race classification only, no photo; HANGSYNTH37/HANGSYNTH38 fold no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS42-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS42; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS42-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `9041825792` margin `+1599905792` vs gate `7441920000`, delta `-17551360` vs STATUS41 (`STATUS42-AUDIT.md` C7) | STATUS43 live `9029619712` margin `+1587699712` at 2026-12-12T03:08:01+02:00 snapshot (inventory log; §Disk). STATUS42 `9041825792` / `1599905792` carried; delta `-12206080` vs STATUS42 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS42-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `a74fa3aa` identical to STATUS42 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 (inventory log); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS42-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `a74fa3aa` (neither new bundle touches PHONE-READY, §Git); RELEASE33/HANGSYNTH37/HANGSYNTH38 snapshot tokens likewise fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS42-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE33 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH37/HANGSYNTH38 device-session syntheses are not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE32-AUDIT.md` PRESENT latest landed, gate `CHANGED: 0`, `BLOCKER-REFINED: 0` (`STATUS42-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE33-AUDIT.md` PRESENT at snapshot (33061 B, tmp absent, logs count 6), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (that lane's count: GUIDE45+SHAFIX52 counted once at G5 there, the recheck STATUS42 predicted, not a verdict flip). `RELEASE32-AUDIT.md` PRESENT committed @HEAD carried (33390 B), `BLOCKER-REFINED: 0` that lane's count, not re-counted. `RELEASE34-AUDIT.md` ABSENT at snapshot (audit ABSENT, script PRESENT 24409 B, logs count 1) — snapshot-or-absent, folds nothing. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`). RELEASE33/HANGSYNTH37/HANGSYNTH38 folds fold no release-gate verdict | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS42-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS42 carried + live readlink this lane). No fetch verdict since STATUS42 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH36 (`STATUS42-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH37 PRESENT and in `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (in-flight, script ABSENT), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE32/RELEASE33 PRESENT (`CHAIN-STATE-CHANGED: 0`). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS42. L5 PASS-BUILD
(STATUS42) stands; RELEASE33 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH38 carries the
same `PASS-L5` fact, succeeding HANGSYNTH37 at STATUS42 freeze.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS42 snapshot (03:01:58, HEAD `3e1bd6fa`):
`RELEASE33-AUDIT.md` PRESENT landed (33061 B; script PRESENT
24409 B, logs count 6, tmp absent; `PASS: 0 BLOCKED: 7`, gate
`CHANGED: 0`, `BLOCKER-REFINED: 1` that lane's count; uncommitted at HEAD);
`RELEASE34-AUDIT.md` ABSENT at snapshot (audit ABSENT, script PRESENT
24409 B, logs count 1, tmp absent) — snapshot-or-absent;
`acpi/HANGSYNTH37-AUDIT.md` PRESENT landed (44858 B; script PRESENT
21005 B, logs count 5, tmp absent; `READINESS-CHAIN: PASS-L5`);
`acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (55161 B; script ABSENT,
logs count 1, tmp PRESENT = in-flight; `READINESS-CHAIN: PASS-L5`;
uncommitted at HEAD) — snapshot-or-absent/in-flight;
`acpi/HANGSYNTH39-AUDIT.md` ABSENT at snapshot;
`STATUSRC1-AUDIT.md` PRESENT committed @HEAD (4800 B; script PRESENT
2310 B, logs count 5, tmp absent; verdict `STATUS41-CURRENT`, 7091
token at `STATUS41-AUDIT.md:221`);
`SHAFIX53-AUDIT.md` PRESENT committed @HEAD (5732 B; logs count 9,
tmp absent; STATUS41 race already-resolved, no edit);
`HEALTH60-AUDIT.md` PRESENT committed @HEAD (15571 B; logs count 18,
tmp absent);
`PUSH125-AUDIT.md` PRESENT committed @HEAD (3934 B; script PRESENT
10439 B, logs count 4, tmp absent; STEP0 HEAD `3e1bd6fa…`, commit
`99f10af58291a209d548079b0be723a8c8e86e9a`);
`PUSH124-AUDIT.md` PRESENT committed @HEAD parent (3641 B; script
PRESENT 10283 B, logs count 3, tmp absent; was ABSENT at STATUS42);
`PUSH126-AUDIT.md` PRESENT at snapshot (3686 B; script PRESENT
10243 B, logs count 4, tmp absent; names commit `a74fa3aa…` itself,
uncommitted at HEAD);
`PUSH127-AUDIT.md` ABSENT at snapshot (audit/script ABSENT, logs 0);
`STATUS42-AUDIT.md` PRESENT (58610 B — prior lane);
`RELEASE32-AUDIT.md` PRESENT committed @HEAD (33390 B).
HEAD moved two times and the remote-equality relation flipped among
STATUS42 claims (§Delta C1+C3+C7 only, `CHANGED: 3`, `UNCHANGED: 10`).
No gate verdict folded by any sibling (RELEASE33 gate verdicts
unchanged; STATUSRC1/SHAFIX53 race classification words only;
PUSH124/PUSH125/PUSH126 bundles words only, CP/CSC files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `a74fa3aa`; HEAD full
  `a74fa3aac9b4ef19c61e4896070187029e179c22` (inventory log), parent
  `99f10af58291a209d548079b0be723a8c8e86e9a` (token `99f10af5`, subject
  `work: push124 record, shafix52 bisectproto guard, status41, hangsynth35/36, release31`,
  12 files changed, 4314 insertions(+), 2 deletions(-)), whose parent is
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (token `3e1bd6fa`,
  STATUS42 HEAD, subject
  `work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push125 record, shafix53 status41 race, statusrc1 current, health60 race-classed, assets38, release32`.
  Bundle = ASSETS38/HEALTH60/PUSH125/RELEASE32/SHAFIX53/STATUSRC1/
  TMPIMAGE27 audits + their test scripts, 13 files changed,
  2693 insertions(+) (inventory `show --stat`).
  TEST-GUIDE not in either new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in either new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in either new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in either new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS42 headline HEAD was `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`
  — HEAD moved twice since (C1 CHANGED). Attribution:
  subjects quoted above; PUSH125-AUDIT commit token
  `99f10af58291a209d548079b0be723a8c8e86e9a` matches HEAD parent (its
  STEP0 HEAD was `3e1bd6fa…` match); PUSH126-AUDIT (present, uncommitted)
  names HEAD `a74fa3aa…` as its commit with the HEAD subject quoted
  above — snapshot-or-absent, HEAD attribution rests on `git log` +
  `show --stat`, not on that uncommitted audit.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `a74fa3aac9b4ef19c61e4896070187029e179c22` == local HEAD full SHA
  `a74fa3aac9b4ef19c61e4896070187029e179c22` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 CHANGED, equality
  restored vs STATUS42 lag 1).
- PUSH125 sibling: `PUSH125-AUDIT.md` PRESENT committed @HEAD
  (3934 B; `scripts/test-push125.py` PRESENT 10439 B;
  `logs/phase-push125-*` count 4; `tmp/phase-push125` absent) — its
  commit `99f10af58291a209d548079b0be723a8c8e86e9a` is HEAD parent
  (STEP0 HEAD `3e1bd6fa…` match, subject quoted C1; its audit file is
  itself committed in the HEAD `a74fa3aa` bundle). Folds no claim flip
  beyond C1/C3.
- PUSH124 sibling: `PUSH124-AUDIT.md` PRESENT committed @HEAD parent
  (3641 B; `scripts/test-push124.py` PRESENT 10283 B;
  `logs/phase-push124-*` count 3; `tmp/phase-push124` absent) — was
  ABSENT at STATUS42 freeze; now in the `99f10af5` bundle (§Git).
- PUSH126 sibling snapshot-or-absent: `PUSH126-AUDIT.md` PRESENT at
  snapshot (audit PRESENT 3686 B, `scripts/test-push126.py` PRESENT
  10243 B, `logs/phase-push126-*` count 4, `tmp/phase-push126`
  absent), uncommitted at HEAD `a74fa3aa`; it names `a74fa3aa…` as its
  commit. No PUSH126 verdict folded beyond C1 attribution via `git log`.
  `PUSH127-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT,
  logs count 0, tmp absent).
- STATUSRC1 sibling: `STATUSRC1-AUDIT.md` PRESENT committed @HEAD
  (4800 B; `scripts/test-statusrc1.py` PRESENT 2310 B;
  `logs/phase-statusrc1-*` count 5; `tmp/phase-statusrc1` absent) —
  verdict `STATUS41-CURRENT`; token
  `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`
  count 1 in `STATUS41-AUDIT.md` at `STATUS41-AUDIT.md:221`. Folds no
  gate flip.
- RELEASE33 sibling: `RELEASE33-AUDIT.md` PRESENT at snapshot
  (33061 B; `scripts/test-release33.py` PRESENT 24409 B;
  `logs/phase-release33-*` count 6; `tmp/phase-release33` absent) —
  landed since STATUS42 snapshot,
  `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`,
  folds no verdict flip (C11).
  Uncommitted at HEAD `a74fa3aa`.
- RELEASE34 sibling snapshot-or-absent: `RELEASE34-AUDIT.md` ABSENT at
  snapshot (audit ABSENT, `scripts/test-release34.py` PRESENT 24409 B
  as found, `logs/phase-release34-*` count 1, `tmp/phase-release34`
  absent). No RELEASE34 verdict folded; a later RELEASE34 landing is a
  successor-lane recheck.
- RELEASE32 sibling carried: `RELEASE32-AUDIT.md` PRESENT committed
  @HEAD (33390 B carried; `scripts/test-release32.py` PRESENT 22438 B;
  logs count 6; `tmp/phase-release32` absent) — gate
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` carried.
- HANGSYNTH38 sibling snapshot-or-absent/in-flight:
  `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (55161 B; own script
  `scripts/test-hangsynth38.py` ABSENT; `logs/phase-hangsynth38-*`
  count 1; `tmp/phase-hangsynth38` PRESENT = lane in-flight),
  `READINESS-CHAIN: PASS-L5` as found there. Uncommitted at HEAD
  `a74fa3aa`. Folds no verdict flip.
  HANGSYNTH37 carried: PRESENT landed (44858 B), `READINESS-CHAIN: PASS-L5`.
  HANGSYNTH36 carried: PRESENT committed @HEAD parent chain (50734 B),
  `READINESS-CHAIN: PASS-L5` (in the `99f10af5` bundle).
- SHAFIX53 sibling: `SHAFIX53-AUDIT.md` PRESENT committed @HEAD
  (5732 B; `logs/phase-shafix53-*` count 9; `tmp/phase-shafix53`
  absent) — classification `ALREADY-RESOLVED (TRANSIENT-RACE at
  HEALTH60 turn) → NO EDIT` for the STATUS41 7091 token (see STATUSRC1
  above; token at `STATUS41-AUDIT.md:221`). Folds no gate flip.
- HEALTH60 sibling: `HEALTH60-AUDIT.md` PRESENT committed @HEAD
  (15571 B; `logs/phase-health60-*` count 18; `tmp/phase-health60`
  absent) — recorded the transient FAIL form at its turn, superseded by
  SHAFIX53/STATUSRC1 classification above. Words only.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `a74fa3aa`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`),
  52 lines @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD, `CP-PRESENT: NO` count 1 @HEAD,
  `It is not present locally yet` count 0 @HEAD (inventory log) —
  YES @HEAD GUIDE44 form (same blob as at STATUS42 HEAD `3e1bd6fa`).
  Worktree form at snapshot identical (52 lines, same counts).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `a74fa3aa` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`), 543 lines @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `stock AP present` count 1 @HEAD,
  `stock AP is absent` count 0 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD,
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  count 1 @HEAD, `present locally yet` count 0 @HEAD,
  `Until it arrives` count 0 @HEAD (inventory log). BOOT gate `:63`
  preserved verbatim. Worktree form at snapshot identical (543 lines).
  BISECT@HEAD YES folds no flash/release verdict (both-guides form
  still unmet via TEST-GUIDE, C11).
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `a74fa3aa`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS42 HEAD `3e1bd6fa`). Worktree 661 lines; tokens PRESENT —
  `BOOT_bytes=67108864` count 1, `APPLICABLE-4096` count 1,
  `8388608` count 3, `FACTOR-CONFLICT` count 0 carried,
  stale `stock AP is absent` count 1, `_meta_OS13` count 0,
  `5853721210` count 0 (inventory log). Gate verdict itself remains
  GATED/STOP. TEST-GUIDE@HEAD gate tokens PRESENT at HEAD — YES
  applicable at HEAD (STATUS42: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `a74fa3aa`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  `CP-PRESENT: NO` count 1 @HEAD, `CSC-PRESENT: NO` count 2 @HEAD,
  `HOME_CSC-PRESENT: NO` count 1 @HEAD, `slot readiness 2/4` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS42.
  Worktree form at snapshot identical (42 lines, same counts).
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T03:08:01+02:00):
  `STATUS42-AUDIT.md` PRESENT (58610 B) — `CLAIMS: 13`, `CHANGED: 3`,
  `UNCHANGED: 10`, `CHAIN-L5=PASS-BUILD`, HEAD
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, disk `9041825792`;
  baseline for this delta.
  `STATUSRC1-AUDIT.md` PRESENT committed @HEAD (4800 B) — verdict
  `STATUS41-CURRENT`, 7091 token at `STATUS41-AUDIT.md:221`.
  `RELEASE33-AUDIT.md` PRESENT (33061 B; script PRESENT 24409 B,
  logs count 6, tmp absent) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 1` that lane's count, uncommitted at HEAD.
  `RELEASE34-AUDIT.md` ABSENT at snapshot (script PRESENT 24409 B,
  logs count 1, tmp absent) — snapshot-or-absent.
  `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (55161 B; script
  ABSENT, logs count 1, tmp PRESENT in-flight) —
  `READINESS-CHAIN: PASS-L5`, uncommitted at HEAD.
  `acpi/HANGSYNTH37-AUDIT.md` PRESENT landed (44858 B; script PRESENT
  21005 B, logs count 5, tmp absent) — `READINESS-CHAIN: PASS-L5`.
  `acpi/HANGSYNTH39-AUDIT.md` ABSENT at snapshot.
  `PUSH125-AUDIT.md` PRESENT committed @HEAD (3934 B) — commit
  `99f10af58291a209d548079b0be723a8c8e86e9a` @HEAD parent.
  `PUSH124-AUDIT.md` PRESENT committed @HEAD parent (3641 B) — was
  ABSENT at STATUS42 freeze.
  `PUSH126-AUDIT.md` PRESENT at snapshot (3686 B; script PRESENT
  10243 B, logs count 4, tmp absent) — uncommitted at HEAD, names
  `a74fa3aa…` as its commit.
  `PUSH127-AUDIT.md` ABSENT at snapshot.
  `RELEASE32-AUDIT.md` PRESENT committed @HEAD (33390 B) — `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 0` that lane's count.
  `SHAFIX53-AUDIT.md` PRESENT committed @HEAD (5732 B) — STATUS41 race
  already-resolved, no edit.
  `HEALTH60-AUDIT.md` PRESENT committed @HEAD (15571 B) — transient
  FAIL form at its turn, words only.
  `DEVSESS4-AUDIT.md` PRESENT at snapshot (18891 B) — carried snapshot
  only, folds nothing here.
  `STOCKSESS3-AUDIT.md` PRESENT at snapshot (9773 B) — carried snapshot
  only, folds nothing here.
  `RELEASE31-AUDIT.md` PRESENT committed @HEAD parent chain (31873 B carried) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 words only.
  `scripts/test-status42.py` PRESENT (20274 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS42 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. RELEASE33 device gates
   G1/G4 remain `BLOCKED-SNAPSHOT` form as found there. Photo/PIT-device
   blockers unchanged by RELEASE33/STATUSRC1/SHAFIX53/HEALTH60/
   HANGSYNTH37/HANGSYNTH38/PUSH124/PUSH125/PUSH126 sibling landings
   (words/harness/bundle only).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!` form;
   head `Heimdall v2.2.2`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse — spec ready, execution gated user+device, no dump landed.
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT3 carried
   (`APPLICABLE-4096`, BOOT `67108864` B) — and still: even a resolved
   factor applied to a web PIT is not a device dump, so flash stays STOP
   until a same-session on-device print-pit.
   Web BOOT `67108864` size-GO ≠ flash GO, STOP pending dump
   (token `size-GO ≠ flash GO`).
   At HEAD, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane.
3. **Stock-restore slot-order proven, CP/CSC files missing on disk
   (user-supply gated, words only here; source found)** —
   `WEBSTOCK1-AUDIT.md` PRESENT with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence). `STOCKZIP1-AUDIT.md` PRESENT
   verifies file presence on disk: `BL-PRESENT: YES`, `AP-PRESENT: YES`,
   `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0` — 2 of 4 slots file-present (token
   `slot readiness 2/4`). GUIDE43/GUIDE44/GUIDE45 folds
   (`SUPPLY-SOURCE-FOUND`, source found) name at source, for
   `A715FXXSBDXB1`:
   `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   — `user download same-package needed`; files still missing on disk
   (live Downloads CP/CSC DXB1 count 0 this lane, inventory log).
   Those folds are committed @HEAD parent chain / @HEAD (STOCK-READY
   blob `a53d8384…`, PHONE-READY blob `bdc8512f…`, BISECT blob
   `1953befa…`, CP-absent tokens count 1 @HEAD) — commit landing only,
   no new files on disk. A 4-slot Odin load per the `SLOT-ORDER-PROVEN`
   map still lacks the CP and CSC/HOME_CSC files from the same
   `A715FXXSBDXB1` firmware package: **those files are missing on disk
   and must be supplied by the user** (same-package CP + CSC/HOME_CSC
   files for exact build `A715FXXSBDXB1`, supply source `WEBSTOCK2`
   `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND`, source found; words only here — this lane
   supplies no file and claims no download; token
   `CP/CSC user-supply-needed`).
   Heimdall `.lz4` direct `NO-EVIDENCE` carried. Slot-order proven ≠ files
   present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS42 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS43 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH37-AUDIT.md` PRESENT and `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE32/RELEASE33 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS42,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH37/HANGSYNTH38,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE33, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS42 live `9041825792`, margin `+1599905792`;
  STATUS42 inventory-end `9041821696`, margin `+1599901696` (derived);
  STATUS41 live `9059377152`, margin `+1617457152`;
  STATUS40 live `9063702528`, margin `+1621782528`.
- Live at STATUS43 inventory start: `DF_FREE 9029619712`, margin
  `+1587699712` vs gate `7441920000` at 2026-12-12T03:08:01+02:00
  snapshot (inventory log). Trend vs STATUS42 start:
  `9029619712-9041825792=-12206080` free (delta token `-12206080`).
  Second snapshot at inventory end: `9029537792`, margin `+1587617792`,
  delta vs start `-81920` (volatile within-lane). STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS43
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS42→43 delta `-12206080` folds no growth claim;
  re-measure live before any build.
- RELEASE33/STATUSRC1/SHAFIX53 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  New commits landed in window (HEAD `a74fa3aa`), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH35 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS43 snapshot
  2026-12-12T03:08:01+02:00 remaining-hours note: LIVE remaining
  `17.31` h to the fd10 20:26 crossing (`17:18` remaining), `17.31` h
  to the pack10 20:26 crossing (`17:18` remaining), `18.81` h to
  the 21:56 crossing (`18:48` remaining) today 2026-12-12 (+02:00).
  No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE33 landed form, RELEASE32 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE33-AUDIT.md` PRESENT
at snapshot (33061 B, uncommitted at HEAD `a74fa3aa`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` — that lane's
snapshot counts GUIDE45+SHAFIX52 once at G5, the recheck STATUS42
predicted; RELEASE32's `BLOCKER-REFINED: 0` likewise carried, not
re-counted). `RELEASE32-AUDIT.md` PRESENT committed @HEAD carried,
folds nothing new. `RELEASE34-AUDIT.md` ABSENT at snapshot
(script PRESENT 24409 B, logs count 1) — snapshot-or-absent, folds
nothing; a RELEASE34 recheck is a successor-lane task.
SHAFIX49/SHAFIX50/SHAFIX51 harness subforms likewise carried, verdict
unchanged. `RELEASE31-AUDIT.md` PRESENT committed @HEAD parent chain
carried same `PASS: 0 BLOCKED: 7`.
Neither new HEADs (`99f10af5`, `a74fa3aa`, subjects quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
committed @HEAD, blobs `bdc8512f…` / `1953befa…` / `a53d8384…`,
TEST-GUIDE blob unchanged) nor DEVSESS/STOCKSESS spec-current nor
HANGSYNTH37/HANGSYNTH38 nor SHAFIX52/SHAFIX53 harness fixes
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status43.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `a74fa3aa` + full SHA
  `a74fa3aac9b4ef19c61e4896070187029e179c22` as found, parent token
  `99f10af5` + full SHA `99f10af58291a209d548079b0be723a8c8e86e9a`
  (PUSH125 commit) carried, STATUS42 HEAD token `3e1bd6fa` + full SHA
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` carried,
  PUSH125-AUDIT PRESENT committed token + PUSH124-AUDIT PRESENT
  committed token + PUSH126 PRESENT-at-snapshot token + PUSH127 ABSENT
  snapshot token,
  STATUSRC1-AUDIT PRESENT token + `STATUS41-CURRENT` + 7091-at-`:221`
  subforms, SHAFIX53-AUDIT PRESENT token,
  RELEASE33-AUDIT PRESENT token + `BLOCKER-REFINED: 1` subform,
  RELEASE34-AUDIT ABSENT snapshot token,
  HANGSYNTH38-AUDIT PRESENT token + `PASS-L5` subform,
  HANGSYNTH37-AUDIT PRESENT token + `PASS-L5` subform,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  `16384` token carried in gate text,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, remote-equality token
  (`ls-remote origin HEAD = a74fa3aac9b4ef19c61e4896070187029e179c22` == HEAD),
  disk tokens `9029619712` / `1587699712` / `-12206080` /
  `9029537792` / `1587617792` / `-81920` / `9041825792` / `1599905792` /
  `9041821696` / `1599901696` / `9059377152` / `1617457152` /
  `7441920000`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `17.31` / `18.81` / `17:18` / `18:48`,
  snapshot time `2026-12-12T03:08:01+02:00`), named-source tokens per
  source file (STATUS42, STATUSRC1, STATUS41-at-`:221` 7091 token via
  STATUSRC1 audit, RELEASE33, RELEASE32, PUSH125, HANGSYNTH37,
  HANGSYNTH38, STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE
  gate, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2, STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only; PIT gate
  stat/`Entry #` count, TEST-GUIDE gate token, STOCK-READY slot-order
  + CP/CSC token, PHONE-READY GUIDE44 S1/S2 tokens asserted live
  (52 lines), BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  BOOT gate line `:63`, stale absent tokens absent), Downloads CP/CSC
  DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote printed
  snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes
  RELEASE34/HANGSYNTH38/PUSH126/PUSH127).
- Seed `--seed`: copies this audit to `tmp/phase-status43/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status43/` removed at lane end, verified absent.
  Logs: `logs/phase-status43-*.log`.
  Deliverables only: `STATUS43-AUDIT.md`, `scripts/test-status43.py`,
  `logs/phase-status43-*.log`.
