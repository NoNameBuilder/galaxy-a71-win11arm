# STATUS45-AUDIT — status delta since STATUS44 (report only)

Lane STATUS45. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status45/`
(seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `show --stat` / `ls-tree` / `tag` / `remote` /
`ls-remote` / `rev-list`) only. Logs: `logs/phase-status45-*.log`.
Harness: `scripts/test-status45.py`.

Inventory snapshot `logs/phase-status45-inventory.log`, snapshot
2026-12-12T03:16:04+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `db1a2cbd` (§Git; actual
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` as found, HEADshort-as-found
  token `db1a2cbd`; attribution by `git log` subject quoted in C1 and by
  the 13-file bundle list in `show --stat` §Git; `GUIDE46-AUDIT.md`
  PRESENT committed @HEAD, `OUTCOME3-AUDIT.md` PRESENT committed @HEAD,
  `PUSH129-AUDIT.md` PRESENT committed @HEAD, `OUTCOME-AUDIT.md`
  PRESENT committed @HEAD in GUIDE46 fold form). Three commits landed
  since STATUS44 freeze (`66d94f14`): `18c2c157` (push127 bundle),
  `ff56483d` (push128 bundle, parent of HEAD), `db1a2cbd`.
  `PUSH129-AUDIT.md` PRESENT at snapshot (3917 B; script PRESENT
  10310 B, logs count 4, `tmp/phase-push129` absent = lane cleaned),
  committed @HEAD — it is the lane file documenting the `ff56483d`
  commit itself (its Commit line names
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` exactly, subject quoted
  in C1 from `git log`, not from that audit; its STEP0 HEAD was
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df`, token `18c2c157`).
  A later HEAD move is a successor-lane recheck, not folded.
- `STATUS44-AUDIT.md` PRESENT at snapshot (35904 B — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `9022808064`, HEAD
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`);
  script PRESENT 15741 B, logs count 5, `tmp/phase-status44` absent
  = lane cleaned. Uncommitted at HEAD `db1a2cbd` (not in any new
  bundle); baseline for this delta.
- `RELEASE35-AUDIT.md` PRESENT at snapshot (36701 B; script PRESENT
  26147 B, logs count 5, `tmp/phase-release35` absent) — new landed
  lane since STATUS44, where `RELEASE34-AUDIT.md` was latest; gate
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1` (that lane's count, G5 GUIDE46 fold counted
  once there); uncommitted at HEAD `db1a2cbd`. Folds no gate verdict flip.
- `OUTCOME3-AUDIT.md` PRESENT at snapshot (6277 B; script PRESENT
  4910 B, logs count 5, `tmp/phase-outcome3` absent = lane cleaned) —
  sibling snapshot-or-absent, committed @HEAD `db1a2cbd` (blob
  `8a743239333ebabe768f5bfe2316d7c3250f39da`), verdict
  `OUTCOME-CURRENT` as found there (post-GUIDE46 revalidation).
  `GUIDE46-AUDIT.md` PRESENT committed @HEAD (4518 B; script PRESENT
  3702 B, logs count 9, `tmp/phase-guide46` absent) — OUTCOME fold
  counted at G5 in RELEASE35, verdicts unchanged. Words/harness only
  plus the folded `OUTCOME-AUDIT.md` lines (§Git OUTCOME@HEAD check).
- `acpi/HANGSYNTH39-AUDIT.md` PRESENT at snapshot (54427 B; script
  PRESENT 15569 B, logs count 4, `tmp/phase-hangsynth39` absent) —
  new since STATUS44 ABSENT; `READINESS-CHAIN: PASS-L5` as found
  there; uncommitted at HEAD `db1a2cbd`. Snapshot-or-absent, folds
  no gate flip. `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot
  (55271 B; script PRESENT 25841 B, logs count 5, tmp absent),
  `READINESS-CHAIN: PASS-L5`; uncommitted at HEAD `db1a2cbd`.
  `acpi/HANGSYNTH37-AUDIT.md` PRESENT committed in parent chain
  (44858 B carried), `READINESS-CHAIN: PASS-L5`.
- `RELEASE34-AUDIT.md` PRESENT committed @HEAD parent chain (32838 B;
  script PRESENT 24745 B, logs count 5, `tmp/phase-release34` absent)
  — carried lane, now in the `ff56483d` bundle; `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 0` (that lane's count).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS44 claim → current evidence token → verdict)

| # | STATUS44 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `66d94f14`, full `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`; parent `a74fa3aac9b4ef19c61e4896070187029e179c22`, grandparent `99f10af58291a209d548079b0be723a8c8e86e9a`. Subject `work: push126 record, status41/42, release33, hangsynth37, assets39`, 10 files changed, 3802 insertions(+) (`STATUS44-AUDIT.md` C1) | HEAD short `db1a2cbd`, full `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (HEADshort-as-found token `db1a2cbd`); parent `ff56483d7290681bc24d6e169fa31a1ce10124b4` (token `ff56483d`), grandparent `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (token `18c2c157`); STATUS44 HEAD `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` (token `66d94f14`) is now great-grandparent. HEAD subject (quoted): `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`, 13 files changed, 1724 insertions(+), 135 deletions(-). Parent subject: `work: push128 record, status43, release34, health61 clean, assets40/41`, 12 files changed, 3273 insertions(+). Grandparent subject: `work: push127 record, status42 bisect@HEAD, bisect3 spec-current, devsess4 spec-current, tmpimage28/29`, 10 files changed, 1695 insertions(+). Attribution verified: HEAD `db1a2cbd` bundle is the 13-file list in `show --stat` §Git (`GUIDE46-AUDIT.md` + `OUTCOME3-AUDIT.md` + `PUSH129-AUDIT.md` + `OUTCOME-AUDIT.md` fold + `OUTCOME2-AUDIT.md` + `HEALTH62-AUDIT.md` + `ASSETS42-AUDIT.md` + their scripts); `PUSH129-AUDIT.md` (present, committed @HEAD) names commit `ff56483d7290681bc24d6e169fa31a1ce10124b4` with parent `18c2c157e88fc3a32bead2d06fbc8dc8801627df` and that subject — the push128 commit STATUS44 did not fold, now folded here, plus the `18c2c157` push127 commit and the GUIDE46-fold `db1a2cbd` commit containing it. Three commits landed since STATUS44 freeze: `18c2c157`, `ff56483d`, `db1a2cbd`. `BISECT@HEAD` GUIDE45 form YES at HEAD `db1a2cbd` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS44). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form. `OUTCOME@HEAD` GUIDE46 form YES at HEAD `db1a2cbd` (blob `74611f380e021ed249bc37bda2df85a14659f77d`, §Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS44-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS44 carried) | UNCHANGED |
| C3 | Remote equality restored at STATUS44 snapshot: `git ls-remote origin HEAD = 66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` == local HEAD full SHA `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS44-AUDIT.md` C3) | Equality relation unchanged, SHA token moved with C1: `git ls-remote origin HEAD = db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` == local HEAD full SHA `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` at snapshot 2026-12-12T03:16:04+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later push landing is a successor-lane recheck, not folded here | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS44-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE35 G1/G4 device gates remain blocked form as found there; HANGSYNTH39 folds no photo; OUTCOME3/GUIDE46/PUSH129 landings fold no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS44-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS44; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS44-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `9022808064` margin `+1580888064` vs gate `7441920000`, delta `-6811648` vs STATUS43 (`STATUS44-AUDIT.md` C7) | STATUS45 live `9012002816` margin `+1570082816` at 2026-12-12T03:16:04+02:00 snapshot (inventory log; §Disk). STATUS44 `9022808064` / `1580888064` carried; delta `-10805248` vs STATUS44 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS44-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `db1a2cbd` identical to STATUS44 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 (inventory log); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS44-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `db1a2cbd` (no new bundle touches PHONE-READY, §Git); RELEASE35/HANGSYNTH39 snapshot tokens likewise fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS44-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE35 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH39 device-session synthesis is not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE34-AUDIT.md` PRESENT latest landed, gate `CHANGED: 0`, `BLOCKER-REFINED: 0` (`STATUS44-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE35-AUDIT.md` PRESENT at snapshot (36701 B, tmp absent, logs count 5), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (that lane's count — GUIDE46 fold counted once at G5 there). `RELEASE34-AUDIT.md` PRESENT committed in parent chain carried (32838 B), `BLOCKER-REFINED: 0` that lane's count, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS44-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS44 carried + live readlink this lane). No fetch verdict since STATUS44 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH37/HANGSYNTH38 (`STATUS44-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH39-AUDIT.md` PRESENT at snapshot (new since STATUS44, script PRESENT 15569 B at snapshot) and `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot and `acpi/HANGSYNTH37-AUDIT.md` PRESENT committed in parent chain, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE34/RELEASE35 PRESENT (`CHAIN-STATE-CHANGED: 0`). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS44. L5 PASS-BUILD
(STATUS44) stands; RELEASE35 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH39 carries the
same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS44 snapshot (03:10:38, HEAD `66d94f14`):
`RELEASE35-AUDIT.md` PRESENT landed since STATUS44 (36701 B;
script PRESENT 26147 B, logs count 5, tmp absent; `PASS: 0 BLOCKED: 7`,
gate `CHANGED: 0`, `BLOCKER-REFINED: 1` that lane's count; uncommitted
at HEAD);
`acpi/HANGSYNTH39-AUDIT.md` PRESENT at snapshot (54427 B; script
PRESENT 15569 B, logs count 4, tmp absent;
`READINESS-CHAIN: PASS-L5`; uncommitted at HEAD) — new since
STATUS44 ABSENT snapshot;
`acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (55271 B; script
PRESENT 25841 B, logs count 5, tmp absent);
`OUTCOME3-AUDIT.md` PRESENT committed @HEAD (6277 B; script PRESENT
4910 B, logs count 5, tmp absent; `OUTCOME-CURRENT` post-GUIDE46
revalidation) — snapshot-or-absent, folds no gate flip;
`GUIDE46-AUDIT.md` PRESENT committed @HEAD (4518 B; script PRESENT
3702 B, logs count 9, tmp absent; OUTCOME fold in HEAD bundle);
`PUSH129-AUDIT.md` PRESENT committed @HEAD (3917 B; script PRESENT
10310 B, logs count 4, tmp absent; names commit `ff56483d…` itself,
subject quoted C1, STEP0 HEAD `18c2c157…`);
`PUSH128-AUDIT.md` PRESENT committed in parent chain (3628 B);
`STATUS44-AUDIT.md` PRESENT (35904 B — prior lane);
`RELEASE34-AUDIT.md` PRESENT committed in parent chain (32838 B —
landed in the `ff56483d` bundle since STATUS44 snapshot).
HEAD moved three times and the disk value moved among STATUS44 claims
(§Delta C1+C7 only, `CHANGED: 2`, `UNCHANGED: 11`).
No gate verdict folded by any sibling (RELEASE35 gate verdicts
unchanged; PUSH129 bundle words only, CP/CSC files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `db1a2cbd`; HEAD full
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (inventory log), parent
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` (token `ff56483d`,
  subject
  `work: push128 record, status43, release34, health61 clean, assets40/41`,
  12 files changed, 3273 insertions(+)), whose parent is
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (token `18c2c157`,
  subject
  `work: push127 record, status42 bisect@HEAD, bisect3 spec-current, devsess4 spec-current, tmpimage28/29`,
  10 files changed, 1695 insertions(+)), whose parent is STATUS44
  HEAD `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` (token `66d94f14`).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`.
  Bundle = ASSETS42/GUIDE46/HEALTH62/OUTCOME/OUTCOME2/OUTCOME3/PUSH129
  audits + their test scripts, 13 files changed, 1724 insertions(+),
  135 deletions(-) (inventory `show --stat`).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS44 headline HEAD was `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`
  — HEAD moved three times since (C1 CHANGED). Attribution:
  subject quoted above; PUSH129-AUDIT (present, committed @HEAD)
  names commit `ff56483d7290681bc24d6e169fa31a1ce10124b4` with parent
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` and that subject —
  snapshot-or-absent, HEAD attribution rests on `git log` +
  `show --stat`, corroborated by that audit.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` == local HEAD full SHA
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED,
  equality relation carried from STATUS44, SHA token moved with C1).
- PUSH129 sibling snapshot-or-absent: `PUSH129-AUDIT.md` PRESENT at
  snapshot (audit PRESENT 3917 B, `scripts/test-push129.py` PRESENT
  10310 B, `logs/phase-push129-*` count 4, `tmp/phase-push129`
  absent = lane cleaned), committed @HEAD `db1a2cbd`; it names
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` as its commit, parent
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df`, STEP0 HEAD `18c2c157…`.
  No PUSH129 verdict folded beyond C1 attribution via `git log`.
- RELEASE35 sibling: `RELEASE35-AUDIT.md` PRESENT at snapshot
  (36701 B; `scripts/test-release35.py` PRESENT 26147 B;
  `logs/phase-release35-*` count 5; `tmp/phase-release35` absent) —
  landed since STATUS44 snapshot,
  `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`,
  folds no verdict flip (C11).
  Uncommitted at HEAD `db1a2cbd`.
- RELEASE34 sibling carried: `RELEASE34-AUDIT.md` PRESENT committed
  in parent chain (32838 B; `scripts/test-release34.py` PRESENT
  24745 B; logs count 5; `tmp/phase-release34` absent) — gate
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` carried,
  now committed in the `ff56483d` bundle.
- HANGSYNTH39 sibling snapshot-or-absent:
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT at snapshot (54427 B; own script
  `scripts/test-hangsynth39.py` PRESENT 15569 B;
  `logs/phase-hangsynth39-*` count 4; `tmp/phase-hangsynth39` absent),
  `READINESS-CHAIN: PASS-L5` as found there. Uncommitted at HEAD
  `db1a2cbd`. Folds no verdict flip. New since STATUS44 ABSENT snapshot.
  HANGSYNTH38 carried: PRESENT at snapshot (55271 B),
  `READINESS-CHAIN: PASS-L5`, uncommitted at HEAD `db1a2cbd`.
  HANGSYNTH37 carried: PRESENT committed in parent chain (44858 B),
  `READINESS-CHAIN: PASS-L5`.
- OUTCOME3 sibling snapshot-or-absent: `OUTCOME3-AUDIT.md` PRESENT at
  snapshot (6277 B; `scripts/test-outcome3.py` PRESENT 4910 B;
  `logs/phase-outcome3-*` count 5; `tmp/phase-outcome3` absent at
  snapshot), committed @HEAD `db1a2cbd` blob
  `8a743239333ebabe768f5bfe2316d7c3250f39da`. Verdict
  `OUTCOME-CURRENT` (post-GUIDE46 revalidation); words/harness only;
  folds no gate verdict flip; presence printed snapshot-only by the
  harness, not asserted live.
- GUIDE46 sibling snapshot-or-absent: `GUIDE46-AUDIT.md` PRESENT
  committed @HEAD (4518 B; `scripts/test-guide46.py` PRESENT 3702 B;
  `logs/phase-guide46-*` count 9; `tmp/phase-guide46` absent),
  committed in HEAD bundle `db1a2cbd`. Its fold is
  `OUTCOME-AUDIT.md` §0 37→48 + §2 boot12-fd12 row (OUTCOME@HEAD
  check below); gates preserved there, counted once at G5 in
  RELEASE35; folds no gate verdict flip here.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `db1a2cbd`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`),
  189 lines @HEAD, `PRESENT (landed, 48 lines)` count 1 @HEAD,
  `PRESENT (landed, 37 lines)` count 0 @HEAD,
  `DECISION-ROWS: 27` count 1 @HEAD, `67108864` count 0 @HEAD,
  `out/Mu-a71-boot12-fd12.img` count 3 @HEAD,
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  count 1 @HEAD, `1564672` count 26 @HEAD (inventory log) —
  YES @HEAD GUIDE46 form. Worktree form at snapshot identical
  (189 lines, same counts, worktree == HEAD). OUTCOME@HEAD YES
  folds no flash/release verdict (67108864 still correctly absent,
  web-only).
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `db1a2cbd`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`),
  52 lines @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD, `CP-PRESENT: NO` count 1 @HEAD,
  `It is not present locally yet` count 0 @HEAD (inventory log) —
  YES @HEAD GUIDE44 form (same blob as at STATUS44 HEAD `66d94f14`).
  Worktree form at snapshot identical (52 lines, same counts).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `db1a2cbd` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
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
  committed, blob UNCHANGED at HEAD `db1a2cbd`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS44 HEAD `66d94f14`). Worktree 661 lines; tokens PRESENT —
  `BOOT_bytes=67108864` count 1, `APPLICABLE-4096` count 1,
  `8388608` count 3, `FACTOR-CONFLICT` count 0 carried,
  stale `stock AP is absent` count 1, `_meta_OS13` count 0,
  `5853721210` count 0 (inventory log). Gate verdict itself remains
  GATED/STOP. TEST-GUIDE@HEAD gate tokens PRESENT at HEAD — YES
  applicable at HEAD (STATUS44: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `db1a2cbd`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  `CP-PRESENT: NO` count 1 @HEAD, `CSC-PRESENT: NO` count 2 @HEAD,
  `HOME_CSC-PRESENT: NO` count 1 @HEAD, `slot readiness 2/4` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS44.
  Worktree form at snapshot identical (42 lines, same counts).
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T03:16:04+02:00):
  `STATUS44-AUDIT.md` PRESENT (35904 B) — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`, disk `9022808064`;
  baseline for this delta.
  `RELEASE35-AUDIT.md` PRESENT (36701 B; script PRESENT 26147 B,
  logs count 5, tmp absent) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 1` that lane's count, uncommitted at HEAD.
  `OUTCOME3-AUDIT.md` PRESENT committed @HEAD (6277 B; script PRESENT
  4910 B, logs count 5, tmp absent) — `OUTCOME-CURRENT`.
  `GUIDE46-AUDIT.md` PRESENT committed @HEAD (4518 B; script PRESENT
  3702 B, logs count 9, tmp absent) — OUTCOME fold @HEAD.
  `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot (55271 B; script
  PRESENT 25841 B, logs count 5, tmp absent) —
  `READINESS-CHAIN: PASS-L5`, uncommitted at HEAD.
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT at snapshot (54427 B; script
  PRESENT 15569 B, logs count 4, tmp absent) —
  `READINESS-CHAIN: PASS-L5`, uncommitted at HEAD.
  `acpi/HANGSYNTH37-AUDIT.md` PRESENT committed in parent chain
  (44858 B carried) — `READINESS-CHAIN: PASS-L5`.
  `PUSH129-AUDIT.md` PRESENT committed @HEAD (3917 B) — commit
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` parent, STEP0 HEAD
  `18c2c157…`.
  `PUSH128-AUDIT.md` PRESENT committed in parent chain (3628 B).
  `OUTCOME2-AUDIT.md` PRESENT committed @HEAD (13588 B; script PRESENT
  3320 B as found, logs count 7, tmp absent at snapshot) — folds
  no gate flip, snapshot-or-absent.
  `RELEASE34-AUDIT.md` PRESENT committed in parent chain (32838 B) —
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` that lane's count.
  `RELEASE33-AUDIT.md` PRESENT committed in parent chain (33061 B) —
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` that lane's count.
  `STATUS43-AUDIT.md` PRESENT committed in parent chain (40773 B;
  script PRESENT 15736 B, logs count 5, tmp absent) — `CLAIMS: 13`,
  `CHANGED: 3`, `UNCHANGED: 10`, disk `9029619712`, HEAD
  `a74fa3aac9b4ef19c61e4896070187029e179c22` that lane's snapshot.
  `scripts/test-status44.py` PRESENT (15741 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS44 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. RELEASE35 device gates
   remain blocked form as found there. Photo/PIT-device
   blockers unchanged by RELEASE35/HANGSYNTH39/OUTCOME3/GUIDE46/PUSH129
   sibling landings (words/harness/bundle only).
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
   Those folds are committed @HEAD parent chain / @HEAD blobs unchanged
   (STOCK-READY blob `a53d8384…`, PHONE-READY blob `bdc8512f…`,
   BISECT blob `1953befa…`, CP-absent tokens count 1 @HEAD) — commit
   landing only, no new files on disk. A 4-slot Odin load per the
   `SLOT-ORDER-PROVEN`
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
presence does not satisfy a real-dir link. STATUS44 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS45 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH39-AUDIT.md` PRESENT at snapshot and `acpi/HANGSYNTH38-AUDIT.md` PRESENT at snapshot and `acpi/HANGSYNTH37-AUDIT.md` PRESENT committed in parent chain: `READINESS-CHAIN: PASS-L5`; RELEASE34/RELEASE35 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS44,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH39,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE35, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS44 live `9022808064`, margin `+1580888064`;
  STATUS44 inventory-end `9022689280`, margin `+1580769280` (derived);
  STATUS43 live `9029619712`, margin `+1587699712`;
  STATUS42 live `9041825792`, margin `+1599905792`;
  STATUS41 live `9059377152`, margin `+1617457152`.
- Live at STATUS45 inventory start: `DF_FREE 9012002816`, margin
  `+1570082816` vs gate `7441920000` at 2026-12-12T03:16:04+02:00
  snapshot (inventory log). Trend vs STATUS44 start:
  `9012002816-9022808064=-10805248` free (delta token `-10805248`).
  Second snapshot at inventory end: `9011793920`, margin `+1569873920`,
  delta vs start `-208896` (volatile within-lane), delta vs STATUS44
  start `-11014144`. STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS45
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS44→45 delta `-10805248` folds no growth claim;
  re-measure live before any build.
- RELEASE35/OUTCOME3/GUIDE46/PUSH129 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  New commits landed in window (HEAD `db1a2cbd`), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH35 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS45 snapshot
  2026-12-12T03:16:04+02:00 remaining-hours note: LIVE remaining
  `17.18` h to the fd10 20:26 crossing (`17:10` remaining, 61831 s),
  `17.18` h to the pack10 20:26 crossing (`17:10` remaining, 61845 s),
  `18.68` h to the 21:56 crossing (`18:40` remaining, 67246 s)
  today 2026-12-12 (+02:00). No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE35 landed form, RELEASE34 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE35-AUDIT.md` PRESENT
at snapshot (36701 B, uncommitted at HEAD `db1a2cbd`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` — that lane's
snapshot counts GUIDE46 fold counted once at G5, no gate flip;
RELEASE34's `BLOCKER-REFINED: 0` likewise carried,
not re-counted). `RELEASE34-AUDIT.md` PRESENT committed in parent chain
carried, folds nothing new.
SHAFIX49/SHAFIX50/SHAFIX51 harness subforms likewise carried, verdict
unchanged. `RELEASE32-AUDIT.md` PRESENT committed in parent chain
carried same `PASS: 0 BLOCKED: 7`.
Neither the new HEAD (`db1a2cbd`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor DEVSESS/STOCKSESS spec-current nor
HANGSYNTH39 nor SHAFIX52/SHAFIX53 harness fixes
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status45.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `db1a2cbd` + full SHA
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` as found, parent token
  `ff56483d` + full SHA `ff56483d7290681bc24d6e169fa31a1ce10124b4`
  carried,
  grandparent token `18c2c157` + full SHA
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` carried,
  STATUS44 HEAD token `66d94f14` carried,
  PUSH129-AUDIT PRESENT token + `ff56483d…` commit token carried,
  RELEASE35-AUDIT PRESENT token + `BLOCKER-REFINED: 1` subform,
  RELEASE34-AUDIT PRESENT committed token + `BLOCKER-REFINED: 0` subform carried,
  HANGSYNTH39-AUDIT PRESENT token + `PASS-L5` subform,
  OUTCOME3-AUDIT PRESENT snapshot token + `OUTCOME-CURRENT` subform,
  GUIDE46-AUDIT PRESENT committed token,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  `16384` token carried in gate text,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote-equality token
  (`ls-remote origin HEAD = db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` == HEAD),
  disk tokens `9012002816` / `1570082816` / `-10805248` /
  `9011793920` / `1569873920` / `-208896` / `-11014144` /
  `9022808064` / `1580888064` / `9022689280` / `1580769280` /
  `9029619712` / `1587699712` / `9041825792` / `1599905792` /
  `9059377152` / `1617457152` / `7441920000`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `17.18` / `18.68` / `17:10` / `18:40` / `61831` /
  `61845` / `67246`,
  snapshot time `2026-12-12T03:16:04+02:00`), named-source tokens per
  source file (STATUS44, RELEASE35, RELEASE34, RELEASE33, PUSH129, PUSH128,
  OUTCOME3, GUIDE46, HANGSYNTH39, HANGSYNTH38, HANGSYNTH37, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate, OUTCOME-AUDIT GUIDE46
  fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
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
  RELEASE35/HANGSYNTH38/HANGSYNTH39/OUTCOME3/GUIDE46/PUSH129).
- Seed `--seed`: copies this audit to `tmp/phase-status45/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status45/` removed at lane end, verified absent.
  Logs: `logs/phase-status45-*.log`.
  Deliverables only: `STATUS45-AUDIT.md`, `scripts/test-status45.py`,
  `logs/phase-status45-*.log`.
