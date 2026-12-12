# STATUS47-AUDIT — status delta since STATUS46 (report only)

Lane STATUS47. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status47/`
(inventory + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `show --stat` / `ls-tree` / `tag` / `remote` /
`ls-remote` / `rev-list` / `show`) only. Logs: `logs/phase-status47-*.log`.
Harness: `scripts/test-status47.py`.

Inventory snapshot `logs/phase-status47-inventory.log`, snapshot
2026-12-12T03:25:02+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `ce99d7d2` (§Git; actual
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` as found, HEADshort-as-found
  token `ce99d7d2`; attribution by `git log` subject quoted in C1 and by
  the 13-file bundle list in `show --stat` §Git; `STATUS45-AUDIT.md`
  PRESENT committed @HEAD, `acpi/HANGSYNTH40-AUDIT.md` PRESENT committed
  @HEAD, `PHONEREADY4-AUDIT.md` PRESENT committed @HEAD).
  Two commits landed since STATUS46 freeze (`79b8ffe5`): `67ce7cfc`
  (push132 bundle, parent of HEAD), `ce99d7d2` (push133 bundle).
  `PUSH134-AUDIT.md` ABSENT at snapshot (script PRESENT 9938 B, 206
  lines; logs count 1, `tmp/phase-push134` PRESENT empty at snapshot =
  lane in-flight), uncommitted at HEAD `ce99d7d2` — its harness names
  commit `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` with parent
  `67ce7cfc66987afd50232f12793205ddcb69a432` (STEP0 actual HEAD
  `67ce7cfc66987afd50232f12793205ddcb69a432`, token `67ce7cfc`; subject
  quoted in C1 from `git log`, not from that harness). A later HEAD move
  (`PUSH134` landing) is a successor-lane recheck, not folded.
- `STATUS46-AUDIT.md` PRESENT at snapshot (40355 B, 521 lines —
  `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `9000046592`, HEAD
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd`); script PRESENT 17426 B,
  logs count 5, `tmp/phase-status46` absent = lane cleaned. Uncommitted
  at HEAD `ce99d7d2` (absent from HEAD tree, §Git); baseline for this delta.
- `RELEASE37-AUDIT.md` PRESENT at snapshot (36117 B, 327 lines; script
  PRESENT 26342 B, logs count 1, `tmp/phase-release37` PRESENT empty at
  snapshot = lane in-flight at freeze) — new landed-form lane since
  STATUS46, where `RELEASE36-AUDIT.md` was latest present; gate
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0` (that lane's count, STATUS46 re-validation counted
  nowhere new there); uncommitted at HEAD `ce99d7d2` (absent from HEAD
  tree, §Git). Folds no gate verdict flip.
  `RELEASE36-AUDIT.md` PRESENT at snapshot (35236 B, 315 lines; script
  PRESENT 26297 B, logs count 5, `tmp/phase-release36` absent = lane
  cleaned) — carried lane, still uncommitted at HEAD `ce99d7d2`;
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` (that lane's count).
  `RELEASE35-AUDIT.md` PRESENT committed in parent chain (36701 B;
  script PRESENT 26147 B, logs count 5, `tmp/phase-release35` absent);
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` (that lane's count).
- `acpi/HANGSYNTH41-AUDIT.md` PRESENT at snapshot (62236 B, 706 lines;
  script PRESENT 17309 B at snapshot, logs count 0,
  `tmp/phase-hangsynth41` PRESENT with `build.py` = lane in-flight at
  freeze) — new since STATUS46 freeze, where `acpi/HANGSYNTH40-AUDIT.md`
  was latest present; `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 3` as found
  there (D41-01 PHONEREADY4 `RUNBOOK-CURRENT`, D41-02 STOCKREADY2
  `RUNBOOK-CURRENT`, D41-03 SHAFIX54 status45-race no-edit; boot-cause
  effect NONE); uncommitted at HEAD `ce99d7d2`. Snapshot-or-absent,
  folds no gate flip.
  `acpi/HANGSYNTH40-AUDIT.md` PRESENT committed @HEAD (58416 B, 680
  lines; script PRESENT 17309 B, logs count 5, `tmp/phase-hangsynth40`
  absent), `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 2` (that lane).
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD (54427 B; script
  PRESENT 15569 B, logs count 4, `tmp/phase-hangsynth39` absent),
  `READINESS-CHAIN: PASS-L5`.
- `PITGATE3-AUDIT.md` ABSENT at snapshot (script PRESENT 7527 B, 187
  lines; logs count 1 `phase-pitgate3-live.log`, `tmp/phase-pitgate3`
  PRESENT empty at snapshot = lane in-flight) — sibling snapshot-or-absent,
  uncommitted at HEAD `ce99d7d2`; no audit verdict to fold. Its live log
  at snapshot: PIT size 389, entry_count 0, parser rc2
  `BOOT-SIZE-NOT-FOUND` (§Device-gate). `PITGATE2-AUDIT.md` PRESENT
  committed/carried (7765 B; script PRESENT 7456 B, logs count 6,
  `tmp/phase-pitgate2` absent).
- `PHONEREADY4-AUDIT.md` PRESENT committed @HEAD (7381 B, 93 lines; script
  PRESENT 8950 B, logs count 6, `tmp/phase-phoneready4` absent = lane
  cleaned) — was snapshot-or-absent uncommitted at STATUS46 HEAD, now in
  the `ce99d7d2` bundle; verdict `RUNBOOK-CURRENT` as found there
  (PHONE-READY `:48-52` S1/S2 GUIDE44 fold still live, cap 52 lines; its
  measured HEAD was `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`). Static
  revalidation only, no doc edit, no photo landed; folds no gate flip.
  `STOCKREADY2-AUDIT.md` PRESENT committed @HEAD (5881 B; script PRESENT
  8236 B, logs count 4, `tmp/phase-stockready2` absent) — `RUNBOOK-CURRENT`,
  `STALE: 0` as found there, modified pair in the `ce99d7d2` bundle.
- `OUTCOME@HEAD` GUIDE46 form blob `74611f380e021ed249bc37bda2df85a14659f77d`
  UNCHANGED at HEAD `ce99d7d2` (§Git, same blob as STATUS46).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS46 claim → current evidence token → verdict)

| # | STATUS46 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `79b8ffe5`, full `79b8ffe5996e591fda3bd304638d98c3d291a3cd`; parent `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`, grandparent `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`. Subject `work: push131 record, status45, health63, assets44, hangsynth38/39`, 8 files changed, 3059 insertions(+) (`STATUS46-AUDIT.md` C1) | HEAD short `ce99d7d2`, full `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (HEADshort-as-found token `ce99d7d2`); parent `67ce7cfc66987afd50232f12793205ddcb69a432` (token `67ce7cfc`), grandparent `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (token `79b8ffe5`); STATUS46 HEAD `79b8ffe5996e591fda3bd304638d98c3d291a3cd` is now grandparent. HEAD subject (quoted): `work: push133 record, shafix54 status45 race, statusrc2, phoneready4+stockready2 current, stocksess4, hangsynth40`, 13 files changed, 2215 insertions(+), 105 deletions(-). Parent subject: `work: push132 record, status45, release35, health64 status45fail noted, photorec3 current, assets45`, 8 files changed, 1331 insertions(+). Grandparent subject: `work: push131 record, status45, health63, assets44, hangsynth38/39`, 8 files changed, 3059 insertions(+). Attribution verified: HEAD `ce99d7d2` bundle is the 13-file list in `show --stat` §Git (`PUSH133-AUDIT.md` + `SHAFIX54-AUDIT.md` + `STATUSRC2-AUDIT.md` + `PHONEREADY4-AUDIT.md` + `STOCKREADY2-AUDIT.md` + `STOCKSESS4-AUDIT.md` + `acpi/HANGSYNTH40-AUDIT.md` + their scripts); `PUSH134` harness (script present, audit absent at snapshot) names commit `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` with parent `67ce7cfc66987afd50232f12793205ddcb69a432` and that subject — the push133 commit STATUS46 did not fold, now folded here, plus the `67ce7cfc` push132 commit and the `79b8ffe5` commit containing it. Two commits landed since STATUS46 freeze: `67ce7cfc`, `ce99d7d2`. `BISECT@HEAD` GUIDE45 form YES at HEAD `ce99d7d2` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS46). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form. `OUTCOME@HEAD` GUIDE46 form YES at HEAD `ce99d7d2` (blob `74611f380e021ed249bc37bda2df85a14659f77d`, §Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS46-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS46 carried) | UNCHANGED |
| C3 | Remote equality at STATUS46 snapshot: `git ls-remote origin HEAD = 79b8ffe5996e591fda3bd304638d98c3d291a3cd` == local HEAD full SHA `79b8ffe5996e591fda3bd304638d98c3d291a3cd`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS46-AUDIT.md` C3) | Equality relation unchanged, SHA token moved with C1: `git ls-remote origin HEAD = ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` == local HEAD full SHA `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` at snapshot 2026-12-12T03:25:02+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later push landing (`PUSH134` commit push) is a successor-lane recheck, not folded here | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS46-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE37 G1/G4 device gates remain blocked form as found there; PHOTOREC3 `PHOTO-CURRENT` (in `67ce7cfc` bundle) re-validates the blank PHOTO form only; PHONEREADY4/STOCKREADY2 `RUNBOOK-CURRENT` re-validate runbook steps only; HANGSYNTH41/PITGATE3-snapshot/PUSH134-snapshot fold no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS46-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS46; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS46-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `9000046592` margin `+1558126592` vs gate `7441920000`, delta `-11956224` vs STATUS45 (`STATUS46-AUDIT.md` C7) | STATUS47 live `8989274112` margin `+1547354112` at 2026-12-12T03:25:02+02:00 snapshot (inventory log; §Disk). STATUS46 `9000046592` / `1558126592` carried; delta `-10772480` vs STATUS46 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS46-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `ce99d7d2` identical to STATUS46 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 (inventory log); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate; PITGATE3 live log at snapshot same size=389/entry_count=0/parser rc2 `BOOT-SIZE-NOT-FOUND`) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS46-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `ce99d7d2` (no new bundle touches PHONE-READY, §Git); PHONEREADY4 `RUNBOOK-CURRENT` PRESENT committed @HEAD re-validates S1/S2 `:48-52` live (52 lines, sha `651c755c…fa90ebe` there) with no U-gap reopening; STOCKREADY2 `RUNBOOK-CURRENT` (`STALE: 0`) likewise; RELEASE37/HANGSYNTH41 snapshot tokens likewise fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS46-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE37 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH41 device-session synthesis is not a FLASHDRY G1–G3 closure; PHONEREADY4/STOCKREADY2 runbook revalidations are not a FLASHDRY G1–G3 closure; PITGATE3 audit absent at snapshot folds no G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE36-AUDIT.md` PRESENT latest present, gate `CHANGED: 0`, `BLOCKER-REFINED: 0` (`STATUS46-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE37-AUDIT.md` PRESENT at snapshot (36117 B, tmp PRESENT empty, logs count 1), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` (that lane's count — STATUS46 re-validation counted nowhere new there). `RELEASE36-AUDIT.md` PRESENT carried (35236 B, still uncommitted at HEAD), `BLOCKER-REFINED: 0` that lane's count, not re-counted. `RELEASE35-AUDIT.md` PRESENT committed in parent chain carried (36701 B), `BLOCKER-REFINED: 1` that lane's count, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS46-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS46 carried + live readlink this lane). No fetch verdict since STATUS46 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH38/HANGSYNTH39/HANGSYNTH40 (`STATUS46-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH41-AUDIT.md` PRESENT at snapshot (new since STATUS46, script PRESENT 17309 B at snapshot) and `acpi/HANGSYNTH40-AUDIT.md` PRESENT committed @HEAD and `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE35/RELEASE36/RELEASE37 PRESENT (`CHAIN-STATE-CHANGED: 0`). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS46. L5 PASS-BUILD
(STATUS46) stands; RELEASE37 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH41 carries the
same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS46 snapshot (03:21:11, HEAD `79b8ffe5`):
`RELEASE37-AUDIT.md` PRESENT at snapshot (36117 B, 327 lines;
script PRESENT 26342 B at snapshot, logs count 1, tmp PRESENT empty
= in-flight; `PASS: 0 BLOCKED: 7`,
gate `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane's count; uncommitted
at HEAD);
`acpi/HANGSYNTH41-AUDIT.md` PRESENT at snapshot (62236 B, 706 lines;
script PRESENT 17309 B at snapshot, logs count 0, tmp PRESENT
`build.py` = in-flight; `READINESS-CHAIN: PASS-L5`,
`DELTA-ROWS: 3`; uncommitted at HEAD) — new since STATUS46, where
HANGSYNTH40 was latest present;
`PITGATE3-AUDIT.md` ABSENT at snapshot (script PRESENT 7527 B;
logs count 1 live, tmp PRESENT empty = in-flight; live log PIT
size=389 entry_count=0 parser rc2 `BOOT-SIZE-NOT-FOUND`; uncommitted
at HEAD) — snapshot-or-absent, folds no verdict;
`PUSH134-AUDIT.md` ABSENT at snapshot (script PRESENT 9938 B;
logs count 1 seed, tmp PRESENT empty = in-flight at snapshot;
harness names commit `ce99d7d2…` itself, STEP0 HEAD `67ce7cfc…`;
uncommitted at HEAD);
`PHONEREADY4-AUDIT.md` PRESENT committed @HEAD (7381 B);
`STOCKREADY2-AUDIT.md` PRESENT committed @HEAD (5881 B);
`PUSH133-AUDIT.md` PRESENT committed @HEAD (4020 B; script PRESENT
10576 B, logs count 4, tmp absent; names commit `67ce7cfc…` parent);
`PUSH132-AUDIT.md` PRESENT committed in parent chain (3724 B);
`STATUS46-AUDIT.md` PRESENT (40355 B — prior lane, uncommitted at HEAD);
`RELEASE36-AUDIT.md` PRESENT (35236 B — carried, uncommitted at HEAD);
`RELEASE35-AUDIT.md` PRESENT committed in parent chain (36701 B).
HEAD moved twice and the disk value moved among STATUS46 claims
(§Delta C1+C7 only, `CHANGED: 2`, `UNCHANGED: 11`).
No gate verdict folded by any sibling (RELEASE37 gate verdicts
unchanged; PUSH133/PUSH134 bundle words only, CP/CSC files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `ce99d7d2`; HEAD full
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (inventory log), parent
  `67ce7cfc66987afd50232f12793205ddcb69a432` (token `67ce7cfc`,
  subject
  `work: push132 record, status45, release35, health64 status45fail noted, photorec3 current, assets45`,
  8 files changed, 1331 insertions(+)), whose parent is
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (token `79b8ffe5`,
  subject
  `work: push131 record, status45, health63, assets44, hangsynth38/39`,
  8 files changed, 3059 insertions(+)), whose parent is
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (token `6fddf1ff`).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push133 record, shafix54 status45 race, statusrc2, phoneready4+stockready2 current, stocksess4, hangsynth40`.
  Bundle = PUSH133/SHAFIX54/STATUSRC2/PHONEREADY4/STOCKREADY2/
  STOCKSESS4/HANGSYNTH40 audits + their test scripts, 13 files
  changed, 2215 insertions(+), 105 deletions(-) (inventory
  `show --stat`).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS46 headline HEAD was `79b8ffe5996e591fda3bd304638d98c3d291a3cd`
  — HEAD moved twice since (C1 CHANGED). Attribution:
  subject quoted above; PUSH134 harness (script present, audit absent
  at snapshot) names commit `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618`
  with parent `67ce7cfc66987afd50232f12793205ddcb69a432` and that
  subject — snapshot-or-absent, HEAD attribution rests on `git log` +
  `show --stat`, corroborated by that harness.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` == local HEAD full SHA
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED,
  equality relation carried from STATUS46, SHA token moved with C1).
- PUSH134 sibling snapshot-or-absent: `PUSH134-AUDIT.md` ABSENT at
  snapshot (audit absent, `scripts/test-push134.py` PRESENT 9938 B,
  `logs/phase-push134-*` count 1, `tmp/phase-push134` PRESENT empty at
  snapshot = lane in-flight), uncommitted at HEAD `ce99d7d2` (absent
  from HEAD tree); its harness names
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` as its COMMIT, parent
  `67ce7cfc66987afd50232f12793205ddcb69a432` (STEP0 actual HEAD
  `67ce7cfc66987afd50232f12793205ddcb69a432`, token `67ce7cfc`).
  No PUSH134 verdict folded beyond C1 attribution via `git log`.
- RELEASE37 sibling: `RELEASE37-AUDIT.md` PRESENT at snapshot
  (36117 B, 327 lines; `scripts/test-release37.py` PRESENT 26342 B at
  snapshot; `logs/phase-release37-*` count 1; `tmp/phase-release37`
  PRESENT empty at snapshot = in-flight at freeze) —
  new since STATUS46 snapshot,
  `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
  folds no verdict flip (C11).
  Uncommitted at HEAD `ce99d7d2`.
- RELEASE36 sibling carried: `RELEASE36-AUDIT.md` PRESENT (35236 B;
  `scripts/test-release36.py` PRESENT 26297 B; logs count 5;
  `tmp/phase-release36` absent) — gate
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` carried,
  still uncommitted at HEAD `ce99d7d2`.
- RELEASE35 sibling carried: `RELEASE35-AUDIT.md` PRESENT committed
  in parent chain (36701 B; `scripts/test-release35.py` PRESENT
  26147 B; logs count 5; `tmp/phase-release35` absent) — gate
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` carried.
- HANGSYNTH41 sibling snapshot-or-absent:
  `acpi/HANGSYNTH41-AUDIT.md` PRESENT at snapshot (62236 B, 706 lines;
  own script `scripts/test-hangsynth41.py` PRESENT 17309 B at
  snapshot; `logs/phase-hangsynth41-*` count 0;
  `tmp/phase-hangsynth41` PRESENT `build.py` = in-flight),
  `READINESS-CHAIN: PASS-L5` as found there. Uncommitted at HEAD
  `ce99d7d2`. Folds no verdict flip. New since STATUS46 freeze.
  HANGSYNTH40 carried: PRESENT committed @HEAD (58416 B, 680 lines),
  `READINESS-CHAIN: PASS-L5`.
  HANGSYNTH39 carried: PRESENT committed @HEAD (54427 B),
  `READINESS-CHAIN: PASS-L5`.
- PITGATE3 sibling snapshot-or-absent: `PITGATE3-AUDIT.md` ABSENT at
  snapshot (audit absent, `scripts/test-pitgate3.py` PRESENT 7527 B;
  `logs/phase-pitgate3-*` count 1; `tmp/phase-pitgate3` PRESENT empty
  at snapshot = lane in-flight), verdict `BOOT-SIZE-NOT-FOUND` only in
  its live log at snapshot (parser rc2 on size=389 junk dump);
  uncommitted at HEAD `ce99d7d2`; presence printed snapshot-only by
  the harness, not asserted live (volatile in-flight lane PITGATE3).
  PITGATE2 carried: `PITGATE2-AUDIT.md` PRESENT (7765 B; script
  PRESENT 7456 B, logs count 6, tmp absent).
- PHONEREADY4 sibling committed: `PHONEREADY4-AUDIT.md` PRESENT
  committed @HEAD (7381 B; `scripts/test-phoneready4.py` PRESENT
  8950 B; `logs/phase-phoneready4-*` count 6; `tmp/phase-phoneready4`
  absent = lane cleaned), verdict `RUNBOOK-CURRENT` (S1/S2 live in
  PHONE-READY `:48-52`, cap 52, measured HEAD
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` there); words only, no
  doc edit; folds no gate verdict flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `ce99d7d2`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`),
  189 lines @HEAD, `PRESENT (landed, 48 lines)` count 1 @HEAD,
  `PRESENT (landed, 37 lines)` count 0 @HEAD,
  `DECISION-ROWS: 27` count 1 @HEAD, `67108864` count 0 @HEAD,
  `out/Mu-a71-boot12-fd12.img` count 3 @HEAD,
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  count 1 @HEAD, `1564672` count 26 @HEAD (inventory log) —
  YES @HEAD GUIDE46 form. Worktree form at snapshot identical
  (189 lines, same counts). OUTCOME@HEAD YES
  folds no flash/release verdict (67108864 still correctly absent,
  web-only).
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `ce99d7d2`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`),
  52 lines @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD, `CP-PRESENT: NO` count 1 @HEAD,
  `It is not present locally yet` count 0 @HEAD (inventory log) —
  YES @HEAD GUIDE44 form (same blob as at STATUS46 HEAD `79b8ffe5`).
  Worktree form at snapshot identical (52 lines, same counts).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `ce99d7d2` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`), 543 lines @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `stock AP present` count 1 @HEAD,
  `stock AP is absent` count 0 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD,
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  count 1 @HEAD, `present locally yet` count 0 @HEAD,
  `Until it arrives` count 0 @HEAD (inventory log). BOOT gate `:63`
  preserved verbatim. Worktree form at snapshot identical (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `ce99d7d2`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS46 HEAD `79b8ffe5`). Worktree 661 lines; tokens PRESENT —
  `BOOT_bytes=67108864` count 1, `APPLICABLE-4096` count 1,
  `8388608` count 3, `FACTOR-CONFLICT` count 0 carried,
  stale `stock AP is absent` count 1, `_meta_OS13` count 0,
  `5853721210` count 0 (inventory log). Gate verdict itself remains
  GATED/STOP. TEST-GUIDE@HEAD gate tokens PRESENT at HEAD — YES
  applicable at HEAD (STATUS46: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `ce99d7d2`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  `CP-PRESENT: NO` count 1 @HEAD, `CSC-PRESENT: NO` count 2 @HEAD,
  `HOME_CSC-PRESENT: NO` count 1 @HEAD, `slot readiness 2/4` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS46.
  Worktree form at snapshot identical (42 lines, same counts).
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T03:25:02+02:00):
  `STATUS46-AUDIT.md` PRESENT (40355 B) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd`, disk `9000046592`;
  baseline for this delta, uncommitted at HEAD.
  `RELEASE37-AUDIT.md` PRESENT at snapshot (36117 B; script PRESENT
  26342 B at snapshot, logs count 1, tmp PRESENT empty) —
  gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`
  that lane's count, uncommitted at HEAD.
  `PHONEREADY4-AUDIT.md` PRESENT committed @HEAD (7381 B; script PRESENT
  8950 B, logs count 6, tmp absent) — `RUNBOOK-CURRENT`.
  `PUSH134-AUDIT.md` ABSENT at snapshot (script PRESENT 9938 B;
  logs count 1, tmp PRESENT empty) — harness names commit
  `ce99d7d2…` itself, STEP0 HEAD `67ce7cfc…`, uncommitted at HEAD.
  `PITGATE3-AUDIT.md` ABSENT at snapshot (script PRESENT 7527 B;
  logs count 1, tmp PRESENT empty) — live log PIT size=389 rc2
  `BOOT-SIZE-NOT-FOUND`, uncommitted at HEAD.
  `acpi/HANGSYNTH41-AUDIT.md` PRESENT at snapshot (62236 B; script
  PRESENT 17309 B at snapshot, logs count 0, tmp PRESENT `build.py`) —
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 3`,
  uncommitted at HEAD.
  `acpi/HANGSYNTH40-AUDIT.md` PRESENT committed @HEAD (58416 B; script
  PRESENT 17309 B, logs count 5, tmp absent) —
  `READINESS-CHAIN: PASS-L5`.
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD (54427 B; script
  PRESENT 15569 B, logs count 4, tmp absent) —
  `READINESS-CHAIN: PASS-L5`.
  `PUSH133-AUDIT.md` PRESENT committed @HEAD (4020 B) — commit
  `67ce7cfc…` as its parent token (parent of HEAD).
  `PUSH132-AUDIT.md` PRESENT committed in parent chain (3724 B).
  `RELEASE36-AUDIT.md` PRESENT (35236 B) — carried,
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` that lane's count,
  uncommitted at HEAD.
  `RELEASE35-AUDIT.md` PRESENT committed in parent chain (36701 B) —
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` that lane's count.
  `RELEASE34-AUDIT.md` PRESENT committed in parent chain (32838 B) —
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` that lane's count.
  `STATUS45-AUDIT.md` PRESENT committed @HEAD (39727 B; script
  PRESENT 16823 B, logs count 5, tmp absent) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `9012002816`, HEAD
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` that lane's snapshot.
  `STATUS44-AUDIT.md` PRESENT committed in parent chain (35904 B per
  STATUS46 snapshot list) — `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`.
  `PUSH131-AUDIT.md` PRESENT committed in parent chain (3711 B per
  STATUS46 snapshot list).
  `PUSH130-AUDIT.md` PRESENT committed in parent chain (3963 B per
  STATUS46 snapshot list).
  `acpi/HANGSYNTH38-AUDIT.md` PRESENT committed @HEAD (55271 B per
  STATUS46 snapshot list) — `READINESS-CHAIN: PASS-L5`.
  HANGSYNTH40 D40-01 token `OUTCOME-CURRENT` carried there.
  `scripts/test-status46.py` PRESENT (17426 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS46 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. RELEASE37 device gates
   remain blocked form as found there. Photo/PIT-device
   blockers unchanged by RELEASE37/HANGSYNTH41/PITGATE3/PUSH134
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
   PITGATE3 live log at snapshot agrees (size=389, entry_count=0,
   parser rc=2 `BOOT-SIZE-NOT-FOUND` there) and its audit was ABSENT
   at snapshot, so no new PIT verdict is folded here.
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
presence does not satisfy a real-dir link. STATUS46 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS47 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH41-AUDIT.md` PRESENT at snapshot and `acpi/HANGSYNTH40-AUDIT.md` PRESENT committed @HEAD and `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD: `READINESS-CHAIN: PASS-L5`; RELEASE35/RELEASE36/RELEASE37 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS46,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH41,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE37, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS46 live `9000046592`, margin `+1558126592`;
  STATUS46 inventory-end `8999718912`, margin `+1557798912` (derived);
  STATUS45 live `9012002816`, margin `+1570082816`;
  STATUS45 inventory-end `9011793920`, margin `+1569873920` (derived);
  STATUS44 live `9022808064`, margin `+1580888064`;
  STATUS43 live `9029619712`, margin `+1587699712`;
  STATUS42 live `9041825792`, margin `+1599905792`;
  STATUS41 live `9059377152`, margin `+1617457152`.
- Live at STATUS47 inventory start: `DF_FREE 8989274112`, margin
  `+1547354112` vs gate `7441920000` at 2026-12-12T03:25:02+02:00
  snapshot (inventory log). Trend vs STATUS46 start:
  `8989274112-9000046592=-10772480` free (delta token `-10772480`).
  Second snapshot at inventory end: `8989257728`, margin `+1547337728`,
  delta vs start `-16384` (volatile within-lane), delta vs STATUS46
  start `-10772480`, delta vs STATUS46 end `-10444800`, delta vs
  STATUS45 start `-22728704`, delta vs STATUS44 start `-33533952`.
  STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS47
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS46→47 delta `-10772480` folds no growth claim;
  re-measure live before any build.
- RELEASE37/HANGSYNTH41/PITGATE3/PUSH134 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  New commits landed in window (HEAD `ce99d7d2`), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH35 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS47 snapshot
  2026-12-12T03:25:02+02:00 remaining-hours note: LIVE remaining
  `17.03` h to the fd10 20:26 crossing (`17:01` remaining, 61294 s),
  `17.03` h to the pack10 20:26 crossing (`17:01` remaining, 61308 s),
  `18.53` h to the 21:56 crossing (`18:31` remaining, 66709 s)
  today 2026-12-12 (+02:00). No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE37 landed form at snapshot, RELEASE36 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE37-AUDIT.md` PRESENT
at snapshot (36117 B, 327 lines, uncommitted at HEAD `ce99d7d2`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane's
snapshot counts STATUS46 re-validations nowhere new,
no gate flip;
RELEASE36's `BLOCKER-REFINED: 0` and RELEASE35's `BLOCKER-REFINED: 1`
likewise carried,
not re-counted). `RELEASE36-AUDIT.md` PRESENT carried (still
uncommitted at HEAD), folds nothing new.
`RELEASE35-AUDIT.md` PRESENT committed in parent chain
carried, folds nothing new.
SHAFIX49/SHAFIX50/SHAFIX51 harness subforms likewise carried, verdict
unchanged. `RELEASE32-AUDIT.md` PRESENT committed in parent chain
carried same `PASS: 0 BLOCKED: 7`.
Neither the new HEAD (`ce99d7d2`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor DEVSESS/STOCKSESS spec-current nor
HANGSYNTH41 nor PHONEREADY4/STOCKREADY2 `RUNBOOK-CURRENT` nor SHAFIX52/SHAFIX53/SHAFIX54 harness fixes
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status47.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `ce99d7d2` + full SHA
  `ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` as found, parent token
  `67ce7cfc` + full SHA `67ce7cfc66987afd50232f12793205ddcb69a432`
  carried,
  grandparent token `79b8ffe5` + full SHA
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` carried (STATUS46 HEAD),
  PUSH134-ABSENT token + `ce99d7d2…` commit token,
  PITGATE3-ABSENT token + `BOOT-SIZE-NOT-FOUND` subform,
  PUSH133-AUDIT PRESENT committed token,
  RELEASE37-AUDIT PRESENT token + `BLOCKER-REFINED: 0` subform,
  RELEASE36-AUDIT PRESENT token + `BLOCKER-REFINED: 0` subform carried,
  RELEASE35-AUDIT PRESENT committed token + `BLOCKER-REFINED: 1` subform carried,
  HANGSYNTH41-AUDIT PRESENT token + `PASS-L5` subform,
  HANGSYNTH40-AUDIT PRESENT committed token,
  PHONEREADY4-AUDIT PRESENT token + `RUNBOOK-CURRENT` subform,
  STOCKREADY2-AUDIT PRESENT token + `RUNBOOK-CURRENT` subform,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  `16384` token carried in gate text,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote-equality token
  (`ls-remote origin HEAD = ce99d7d2c812f3ff5ee9bb6a31a156826d7b3618` == HEAD),
  disk tokens `8989274112` / `1547354112` / `-10772480` /
  `8989257728` / `1547337728` / `-16384` / `-10444800` / `-22728704` / `-33533952` /
  `9000046592` / `1558126592` / `8999718912` / `1557798912` /
  `9012002816` / `1570082816` / `9011793920` / `1569873920` /
  `9022808064` / `1580888064` /
  `9029619712` / `1587699712` / `9041825792` / `1599905792` /
  `9059377152` / `1617457152` / `7441920000`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `17.03` / `18.53` / `17:01` / `18:31` / `61294` /
  `61308` / `66709`,
  snapshot time `2026-12-12T03:25:02+02:00`), named-source tokens per
  source file (STATUS46, STATUS45, RELEASE37, RELEASE36, RELEASE35, RELEASE34, RELEASE33, PUSH133, PUSH132, PUSH131, PUSH130,
  OUTCOME3, GUIDE46, HANGSYNTH41, HANGSYNTH40, HANGSYNTH39, HANGSYNTH38, HANGSYNTH37, PHONEREADY4, STOCKREADY2, STOCK-READY,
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
  RELEASE37/HANGSYNTH41/PITGATE3/PUSH134; PITGATE3/PUSH134 audit
  presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status47/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status47/` removed at lane end, verified absent.
  Logs: `logs/phase-status47-*.log`.
  Deliverables only: `STATUS47-AUDIT.md`, `scripts/test-status47.py`,
  `logs/phase-status47-*.log`.
