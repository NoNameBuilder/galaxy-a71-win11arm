# STATUS46-AUDIT — status delta since STATUS45 (report only)

Lane STATUS46. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status46/`
(inventory + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `show --stat` / `ls-tree` / `tag` / `remote` /
`ls-remote` / `rev-list` / `show`) only. Logs: `logs/phase-status46-*.log`.
Harness: `scripts/test-status46.py`.

Inventory snapshot `logs/phase-status46-inventory.log`, snapshot
2026-12-12T03:21:11+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `79b8ffe5` (§Git; actual
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` as found, HEADshort-as-found
  token `79b8ffe5`; attribution by `git log` subject quoted in C1 and by
  the 8-file bundle list in `show --stat` §Git; `STATUS45-AUDIT.md`
  PRESENT committed @HEAD, `PUSH131-AUDIT.md` PRESENT committed @HEAD).
  Two commits landed since STATUS45 freeze (`db1a2cbd`): `6fddf1ff`
  (push130 bundle, parent of HEAD), `79b8ffe5` (push131 bundle).
  `PUSH132-AUDIT.md` PRESENT at snapshot (3724 B, 47 lines; script
  PRESENT 10103 B, logs count 4, `tmp/phase-push132` absent = lane
  cleaned), uncommitted at HEAD `79b8ffe5` — it is the lane file
  documenting the `79b8ffe5` commit itself (its Commit line names
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` exactly, subject quoted
  in C1 from `git log`, not from that audit; its STEP0 HEAD was
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`, token `6fddf1ff`).
  A later HEAD move (`PUSH132` landing) is a successor-lane recheck,
  not folded.
- `STATUS45-AUDIT.md` PRESENT at snapshot (39727 B, 516 lines —
  `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `9012002816`, HEAD
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`); script PRESENT 16823 B,
  logs count 5, `tmp/phase-status45` absent = lane cleaned. Committed
  @HEAD `79b8ffe5` in the push131 bundle; baseline for this delta.
- `RELEASE36-AUDIT.md` PRESENT at snapshot (35236 B, 315 lines; script
  PRESENT 26297 B at snapshot, logs count 3, `tmp/phase-release36`
  PRESENT with `inventory.py` = lane in-flight at freeze) — new landed
  lane since STATUS45, where `RELEASE35-AUDIT.md` was latest; gate
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0` (that lane's count, OUTCOME3/PHOTOREC3/STATUS45
  re-validations counted nowhere new there); uncommitted at HEAD
  `79b8ffe5` (absent from HEAD tree, §Git). Folds no gate verdict flip.
  `RELEASE35-AUDIT.md` PRESENT committed in parent chain (36701 B;
  script PRESENT 26147 B, logs count 5, `tmp/phase-release35` absent)
  — carried lane, now in the `6fddf1ff` bundle; `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 1` (that lane's count).
- `acpi/HANGSYNTH40-AUDIT.md` PRESENT at snapshot (58365 B, 679 lines;
  script PRESENT 17309 B at snapshot, logs count 2,
  `tmp/phase-hangsynth40` PRESENT with `genharness.py`, `sec0.md`,
  `sec1.md`, `sec4.md`, `sec7.md`, `splice.py` = lane in-flight at
  freeze) — new since STATUS45 freeze, where `acpi/HANGSYNTH39-AUDIT.md`
  was latest; `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 2` as found
  there (D40-01 OUTCOME3 `OUTCOME-CURRENT`, D40-02 PHOTOREC3
  `PHOTO-CURRENT`; boot-cause effect NONE); uncommitted at HEAD
  `79b8ffe5`. Snapshot-or-absent, folds no gate flip.
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD (54427 B; script
  PRESENT 15569 B, logs count 4, `tmp/phase-hangsynth39` absent),
  `READINESS-CHAIN: PASS-L5`; `acpi/HANGSYNTH38-AUDIT.md` PRESENT
  committed @HEAD (55271 B; script PRESENT 25841 B, logs count 5, tmp
  absent), `READINESS-CHAIN: PASS-L5`.
- `PHONEREADY4-AUDIT.md` PRESENT at snapshot (7381 B, 93 lines; script
  PRESENT 8950 B, logs count 6, `tmp/phase-phoneready4` absent = lane
  cleaned) — sibling snapshot-or-absent, uncommitted at HEAD
  `79b8ffe5`, verdict `RUNBOOK-CURRENT` as found there (PHONE-READY
  `:48-52` S1/S2 GUIDE44 fold still live, cap 52 lines; its measured
  HEAD was `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`). Static
  revalidation only, no doc edit, no photo landed; folds no gate flip.
- `OUTCOME@HEAD` GUIDE46 form blob `74611f380e021ed249bc37bda2df85a14659f77d`
  UNCHANGED at HEAD `79b8ffe5` (§Git, same blob as STATUS45).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS45 claim → current evidence token → verdict)

| # | STATUS45 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `db1a2cbd`, full `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`; parent `ff56483d7290681bc24d6e169fa31a1ce10124b4`, grandparent `18c2c157e88fc3a32bead2d06fbc8dc8801627df`. Subject `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`, 13 files changed, 1724 insertions(+), 135 deletions(-) (`STATUS45-AUDIT.md` C1) | HEAD short `79b8ffe5`, full `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (HEADshort-as-found token `79b8ffe5`); parent `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (token `6fddf1ff`), grandparent `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (token `db1a2cbd`); STATUS45 HEAD `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` is now grandparent. HEAD subject (quoted): `work: push131 record, status45, health63, assets44, hangsynth38/39`, 8 files changed, 3059 insertions(+). Parent subject: `work: push130 record, status44, release35 guide46, health63 clean, assets43/44`, 12 files changed, 3390 insertions(+). Grandparent subject: `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`, 13 files changed, 1724 insertions(+), 135 deletions(-). Attribution verified: HEAD `79b8ffe5` bundle is the 8-file list in `show --stat` §Git (`PUSH131-AUDIT.md` + `STATUS45-AUDIT.md` + `acpi/HANGSYNTH38-AUDIT.md` + `acpi/HANGSYNTH39-AUDIT.md` + their scripts); `PUSH132-AUDIT.md` (present, uncommitted at HEAD) names commit `79b8ffe5996e591fda3bd304638d98c3d291a3cd` with parent `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` and that subject — the push131 commit STATUS45 did not fold, now folded here, plus the `6fddf1ff` push130 commit and the GUIDE46-fold `db1a2cbd` commit containing it. Two commits landed since STATUS45 freeze: `6fddf1ff`, `79b8ffe5`. `BISECT@HEAD` GUIDE45 form YES at HEAD `79b8ffe5` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git — same blob as STATUS45). `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`. `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c`. `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form. `OUTCOME@HEAD` GUIDE46 form YES at HEAD `79b8ffe5` (blob `74611f380e021ed249bc37bda2df85a14659f77d`, §Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS45-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS45 carried) | UNCHANGED |
| C3 | Remote equality at STATUS45 snapshot: `git ls-remote origin HEAD = db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` == local HEAD full SHA `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS45-AUDIT.md` C3) | Equality relation unchanged, SHA token moved with C1: `git ls-remote origin HEAD = 79b8ffe5996e591fda3bd304638d98c3d291a3cd` == local HEAD full SHA `79b8ffe5996e591fda3bd304638d98c3d291a3cd` at snapshot 2026-12-12T03:21:11+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0`. A later push landing (`PUSH132` commit push) is a successor-lane recheck, not folded here | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS45-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE36 G1/G4 device gates remain blocked form as found there; PHOTOREC3 `PHOTO-CURRENT` (folded in HANGSYNTH40 D40-02) re-validates the blank PHOTO form only; PHONEREADY4 `RUNBOOK-CURRENT` re-validates the runbook steps only; HANGSYNTH40 folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS45-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS45; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS45-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `9012002816` margin `+1570082816` vs gate `7441920000`, delta `-10805248` vs STATUS44 (`STATUS45-AUDIT.md` C7) | STATUS46 live `9000046592` margin `+1558126592` at 2026-12-12T03:21:11+02:00 snapshot (inventory log; §Disk). STATUS45 `9012002816` / `1570082816` carried; delta `-11956224` vs STATUS45 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS45-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all four living docs: blobs at HEAD `79b8ffe5` identical to STATUS45 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, §Git); TEST-GUIDE worktree 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 (inventory log); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS45-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `79b8ffe5` (no new bundle touches PHONE-READY, §Git); PHONEREADY4 `RUNBOOK-CURRENT` PRESENT at snapshot re-validates S1/S2 `:48-52` live (52 lines, sha `651c755c…fa90ebe` there) with no U-gap reopening; RELEASE36/HANGSYNTH40 snapshot tokens likewise fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS45-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE36 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH40 device-session synthesis is not a FLASHDRY G1–G3 closure; PHONEREADY4 runbook revalidation is not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE35-AUDIT.md` PRESENT latest landed, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` (`STATUS45-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE36-AUDIT.md` PRESENT at snapshot (35236 B, tmp PRESENT in-flight, logs count 3), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` (that lane's count — OUTCOME3/PHOTOREC3/STATUS45 re-validations counted nowhere new there). `RELEASE35-AUDIT.md` PRESENT committed in parent chain carried (36701 B), `BLOCKER-REFINED: 1` that lane's count, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS45-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS45 carried + live readlink this lane). No fetch verdict since STATUS45 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH37/HANGSYNTH38/HANGSYNTH39 (`STATUS45-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH40-AUDIT.md` PRESENT at snapshot (new since STATUS45, script PRESENT 17309 B at snapshot) and `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD and `acpi/HANGSYNTH38-AUDIT.md` PRESENT committed @HEAD, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE35/RELEASE36 PRESENT (`CHAIN-STATE-CHANGED: 0`). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS45. L5 PASS-BUILD
(STATUS45) stands; RELEASE36 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH40 carries the
same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS45 snapshot (03:16:04, HEAD `db1a2cbd`):
`RELEASE36-AUDIT.md` PRESENT at snapshot (35236 B, 315 lines;
script PRESENT 26297 B at snapshot, logs count 3, tmp PRESENT
`inventory.py` = in-flight; `PASS: 0 BLOCKED: 7`,
gate `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane's count; uncommitted
at HEAD);
`acpi/HANGSYNTH40-AUDIT.md` PRESENT at snapshot (58365 B, 679 lines;
script PRESENT 17309 B at snapshot, logs count 2, tmp PRESENT
sec/splice files = in-flight; `READINESS-CHAIN: PASS-L5`,
`DELTA-ROWS: 2`; uncommitted at HEAD) — new since STATUS45, where
HANGSYNTH39 was latest;
`PHONEREADY4-AUDIT.md` PRESENT at snapshot (7381 B; script PRESENT
8950 B, logs count 6, tmp absent = cleaned; `RUNBOOK-CURRENT`,
measured HEAD `6fddf1ff…`; uncommitted at HEAD) — snapshot-or-absent,
folds no gate flip;
`PUSH132-AUDIT.md` PRESENT at snapshot (3724 B; script PRESENT
10103 B, logs count 4, tmp absent = cleaned; names commit
`79b8ffe5…` itself, subject quoted C1, STEP0 HEAD `6fddf1ff…`;
uncommitted at HEAD);
`PUSH131-AUDIT.md` PRESENT committed @HEAD (3711 B; script PRESENT
9998 B, logs count 4, tmp absent; names commit `6fddf1ff…` itself);
`PUSH130-AUDIT.md` PRESENT committed in parent chain (3963 B);
`STATUS45-AUDIT.md` PRESENT committed @HEAD (39727 B — prior lane);
`RELEASE35-AUDIT.md` PRESENT committed in parent chain (36701 B —
landed in the `6fddf1ff` bundle since STATUS45 snapshot).
HEAD moved twice and the disk value moved among STATUS45 claims
(§Delta C1+C7 only, `CHANGED: 2`, `UNCHANGED: 11`).
No gate verdict folded by any sibling (RELEASE36 gate verdicts
unchanged; PUSH131/PUSH132 bundle words only, CP/CSC files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `79b8ffe5`; HEAD full
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (inventory log), parent
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` (token `6fddf1ff`,
  subject
  `work: push130 record, status44, release35 guide46, health63 clean, assets43/44`,
  12 files changed, 3390 insertions(+)), whose parent is
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` (token `db1a2cbd`,
  subject
  `work: guide46 outcome fold, outcome3 current, push129 record, health62 clean, assets42`,
  13 files changed, 1724 insertions(+), 135 deletions(-)), whose parent is
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` (token `ff56483d`).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push131 record, status45, health63, assets44, hangsynth38/39`.
  Bundle = PUSH131/STATUS45/HANGSYNTH38/HANGSYNTH39 audits + their
  test scripts, 8 files changed, 3059 insertions(+)
  (inventory `show --stat`).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS45 headline HEAD was `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`
  — HEAD moved twice since (C1 CHANGED). Attribution:
  subject quoted above; PUSH132-AUDIT (present, uncommitted at HEAD)
  names commit `79b8ffe5996e591fda3bd304638d98c3d291a3cd` with parent
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` and that subject —
  snapshot-or-absent, HEAD attribution rests on `git log` +
  `show --stat`, corroborated by that audit.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `git ls-remote origin HEAD` =
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` == local HEAD full SHA
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED,
  equality relation carried from STATUS45, SHA token moved with C1).
- PUSH132 sibling snapshot-or-absent: `PUSH132-AUDIT.md` PRESENT at
  snapshot (audit PRESENT 3724 B, `scripts/test-push132.py` PRESENT
  10103 B, `logs/phase-push132-*` count 4, `tmp/phase-push132`
  absent = lane cleaned), uncommitted at HEAD `79b8ffe5` (absent from
  HEAD tree); it names `79b8ffe5996e591fda3bd304638d98c3d291a3cd` as
  its commit, parent `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`,
  STEP0 HEAD `6fddf1ff…`.
  No PUSH132 verdict folded beyond C1 attribution via `git log`.
- RELEASE36 sibling: `RELEASE36-AUDIT.md` PRESENT at snapshot
  (35236 B, 315 lines; `scripts/test-release36.py` PRESENT 26297 B at
  snapshot; `logs/phase-release36-*` count 3; `tmp/phase-release36`
  PRESENT `inventory.py` = in-flight at freeze) —
  new since STATUS45 snapshot,
  `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
  folds no verdict flip (C11).
  Uncommitted at HEAD `79b8ffe5`.
- RELEASE35 sibling carried: `RELEASE35-AUDIT.md` PRESENT committed
  in parent chain (36701 B; `scripts/test-release35.py` PRESENT
  26147 B; logs count 5; `tmp/phase-release35` absent) — gate
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` carried,
  now committed in the `6fddf1ff` bundle.
- HANGSYNTH40 sibling snapshot-or-absent:
  `acpi/HANGSYNTH40-AUDIT.md` PRESENT at snapshot (58365 B, 679 lines;
  own script `scripts/test-hangsynth40.py` PRESENT 17309 B at
  snapshot; `logs/phase-hangsynth40-*` count 2;
  `tmp/phase-hangsynth40` PRESENT sec/splice files = in-flight),
  `READINESS-CHAIN: PASS-L5` as found there. Uncommitted at HEAD
  `79b8ffe5`. Folds no verdict flip. New since STATUS45 freeze.
  HANGSYNTH39 carried: PRESENT committed @HEAD (54427 B),
  `READINESS-CHAIN: PASS-L5`.
  HANGSYNTH38 carried: PRESENT committed @HEAD (55271 B),
  `READINESS-CHAIN: PASS-L5`.
- PHONEREADY4 sibling snapshot-or-absent: `PHONEREADY4-AUDIT.md`
  PRESENT at snapshot (7381 B; `scripts/test-phoneready4.py` PRESENT
  8950 B; `logs/phase-phoneready4-*` count 6; `tmp/phase-phoneready4`
  absent = lane cleaned), verdict `RUNBOOK-CURRENT` (S1/S2 live in
  PHONE-READY `:48-52`, cap 52, measured HEAD
  `6fddf1ff67c655cfd2b5851734c6d0db7f347e01` there); words only, no
  doc edit; folds no gate verdict flip; presence printed
  snapshot-only by the harness, not asserted live.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `79b8ffe5`, blob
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
  PRESENT at HEAD `79b8ffe5`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`),
  52 lines @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD, `CP-PRESENT: NO` count 1 @HEAD,
  `It is not present locally yet` count 0 @HEAD (inventory log) —
  YES @HEAD GUIDE44 form (same blob as at STATUS45 HEAD `db1a2cbd`).
  Worktree form at snapshot identical (52 lines, same counts).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `79b8ffe5` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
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
  committed, blob UNCHANGED at HEAD `79b8ffe5`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS45 HEAD `db1a2cbd`). Worktree 661 lines; tokens PRESENT —
  `BOOT_bytes=67108864` count 1, `APPLICABLE-4096` count 1,
  `8388608` count 3, `FACTOR-CONFLICT` count 0 carried,
  stale `stock AP is absent` count 1, `_meta_OS13` count 0,
  `5853721210` count 0 (inventory log). Gate verdict itself remains
  GATED/STOP. TEST-GUIDE@HEAD gate tokens PRESENT at HEAD — YES
  applicable at HEAD (STATUS45: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `79b8ffe5`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  `CP-PRESENT: NO` count 1 @HEAD, `CSC-PRESENT: NO` count 2 @HEAD,
  `HOME_CSC-PRESENT: NO` count 1 @HEAD, `slot readiness 2/4` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS45.
  Worktree form at snapshot identical (42 lines, same counts).
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T03:21:11+02:00):
  `STATUS45-AUDIT.md` PRESENT committed @HEAD (39727 B) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe`, disk `9012002816`;
  baseline for this delta.
  `RELEASE36-AUDIT.md` PRESENT at snapshot (35236 B; script PRESENT
  26297 B at snapshot, logs count 3, tmp PRESENT `inventory.py`) —
  gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`
  that lane's count, uncommitted at HEAD.
  `PHONEREADY4-AUDIT.md` PRESENT at snapshot (7381 B; script PRESENT
  8950 B, logs count 6, tmp absent) — `RUNBOOK-CURRENT`,
  uncommitted at HEAD, measured HEAD `6fddf1ff…` there.
  `PUSH132-AUDIT.md` PRESENT at snapshot (3724 B; script PRESENT
  10103 B, logs count 4, tmp absent) — commit `79b8ffe5…` itself,
  STEP0 HEAD `6fddf1ff…`, uncommitted at HEAD.
  `acpi/HANGSYNTH40-AUDIT.md` PRESENT at snapshot (58365 B; script
  PRESENT 17309 B at snapshot, logs count 2, tmp PRESENT sec/splice
  files) — `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 2`,
  uncommitted at HEAD.
  `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD (54427 B; script
  PRESENT 15569 B, logs count 4, tmp absent) —
  `READINESS-CHAIN: PASS-L5`.
  `acpi/HANGSYNTH38-AUDIT.md` PRESENT committed @HEAD (55271 B; script
  PRESENT 25841 B, logs count 5, tmp absent) —
  `READINESS-CHAIN: PASS-L5`.
  `PUSH131-AUDIT.md` PRESENT committed @HEAD (3711 B) — commit
  `6fddf1ff…` itself (parent of HEAD).
  `PUSH130-AUDIT.md` PRESENT committed in parent chain (3963 B).
  `RELEASE35-AUDIT.md` PRESENT committed in parent chain (36701 B) —
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1` that lane's count.
  `RELEASE34-AUDIT.md` PRESENT committed in parent chain (32838 B) —
  `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 0` that lane's count.
  `STATUS44-AUDIT.md` PRESENT committed in parent chain (35904 B;
  script PRESENT 15741 B, logs count 5, tmp absent) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `9022808064`, HEAD
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` that lane's snapshot.
  `scripts/test-status45.py` PRESENT (16823 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS45 § rule carried). Remaining
blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. RELEASE36 device gates
   remain blocked form as found there. Photo/PIT-device
   blockers unchanged by RELEASE36/HANGSYNTH40/PHONEREADY4/PUSH132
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
presence does not satisfy a real-dir link. STATUS45 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS46 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH40-AUDIT.md` PRESENT at snapshot and `acpi/HANGSYNTH39-AUDIT.md` PRESENT committed @HEAD and `acpi/HANGSYNTH38-AUDIT.md` PRESENT committed @HEAD: `READINESS-CHAIN: PASS-L5`; RELEASE35/RELEASE36 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS45,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH40,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE36, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS45 live `9012002816`, margin `+1570082816`;
  STATUS45 inventory-end `9011793920`, margin `+1569873920` (derived);
  STATUS44 live `9022808064`, margin `+1580888064`;
  STATUS43 live `9029619712`, margin `+1587699712`;
  STATUS42 live `9041825792`, margin `+1599905792`;
  STATUS41 live `9059377152`, margin `+1617457152`.
- Live at STATUS46 inventory start: `DF_FREE 9000046592`, margin
  `+1558126592` vs gate `7441920000` at 2026-12-12T03:21:11+02:00
  snapshot (inventory log). Trend vs STATUS45 start:
  `9000046592-9012002816=-11956224` free (delta token `-11956224`).
  Second snapshot at inventory end: `8999718912`, margin `+1557798912`,
  delta vs start `-327680` (volatile within-lane), delta vs STATUS45
  start `-12283904`, delta vs STATUS44 start `-23089152`. STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS46
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS45→46 delta `-11956224` folds no growth claim;
  re-measure live before any build.
- RELEASE36/HANGSYNTH40/PHONEREADY4/PUSH132 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  New commits landed in window (HEAD `79b8ffe5`), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH35 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS46 snapshot
  2026-12-12T03:21:11+02:00 remaining-hours note: LIVE remaining
  `17.09` h to the fd10 20:26 crossing (`17:05` remaining, 61525 s),
  `17.09` h to the pack10 20:26 crossing (`17:05` remaining, 61539 s),
  `18.59` h to the 21:56 crossing (`18:35` remaining, 66940 s)
  today 2026-12-12 (+02:00). No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE36 landed form at snapshot, RELEASE35 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE36-AUDIT.md` PRESENT
at snapshot (35236 B, 315 lines, uncommitted at HEAD `79b8ffe5`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane's
snapshot counts OUTCOME3/PHOTOREC3/STATUS45 re-validations nowhere new,
no gate flip;
RELEASE35's `BLOCKER-REFINED: 1` likewise carried,
not re-counted). `RELEASE35-AUDIT.md` PRESENT committed in parent chain
carried, folds nothing new.
SHAFIX49/SHAFIX50/SHAFIX51 harness subforms likewise carried, verdict
unchanged. `RELEASE32-AUDIT.md` PRESENT committed in parent chain
carried same `PASS: 0 BLOCKED: 7`.
Neither the new HEAD (`79b8ffe5`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor DEVSESS/STOCKSESS spec-current nor
HANGSYNTH40 nor PHONEREADY4 `RUNBOOK-CURRENT` nor SHAFIX52/SHAFIX53 harness fixes
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status46.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `79b8ffe5` + full SHA
  `79b8ffe5996e591fda3bd304638d98c3d291a3cd` as found, parent token
  `6fddf1ff` + full SHA `6fddf1ff67c655cfd2b5851734c6d0db7f347e01`
  carried,
  grandparent token `db1a2cbd` + full SHA
  `db1a2cbdfe1d7bb3082b9ddee93f464afbf501fe` carried (STATUS45 HEAD),
  PUSH132-AUDIT PRESENT token + `79b8ffe5…` commit token,
  PUSH131-AUDIT PRESENT committed token,
  RELEASE36-AUDIT PRESENT token + `BLOCKER-REFINED: 0` subform,
  RELEASE35-AUDIT PRESENT committed token + `BLOCKER-REFINED: 1` subform carried,
  HANGSYNTH40-AUDIT PRESENT token + `PASS-L5` subform,
  PHONEREADY4-AUDIT PRESENT token + `RUNBOOK-CURRENT` subform,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  `16384` token carried in gate text,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote-equality token
  (`ls-remote origin HEAD = 79b8ffe5996e591fda3bd304638d98c3d291a3cd` == HEAD),
  disk tokens `9000046592` / `1558126592` / `-11956224` /
  `8999718912` / `1557798912` / `-327680` / `-12283904` / `-23089152` /
  `9012002816` / `1570082816` / `9011793920` / `1569873920` /
  `9022808064` / `1580888064` /
  `9029619712` / `1587699712` / `9041825792` / `1599905792` /
  `9059377152` / `1617457152` / `7441920000`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `17.09` / `18.59` / `17:05` / `18:35` / `61525` /
  `61539` / `66940`,
  snapshot time `2026-12-12T03:21:11+02:00`), named-source tokens per
  source file (STATUS45, RELEASE36, RELEASE35, RELEASE34, RELEASE33, PUSH132, PUSH131, PUSH130,
  OUTCOME3, GUIDE46, HANGSYNTH40, HANGSYNTH39, HANGSYNTH38, HANGSYNTH37, PHONEREADY4, STOCK-READY,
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
  RELEASE36/HANGSYNTH40/PHONEREADY4/PUSH132).
- Seed `--seed`: copies this audit to `tmp/phase-status46/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status46/` removed at lane end, verified absent.
  Logs: `logs/phase-status46-*.log`.
  Deliverables only: `STATUS46-AUDIT.md`, `scripts/test-status46.py`,
  `logs/phase-status46-*.log`.
