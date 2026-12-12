# STATUS42-AUDIT — status delta since STATUS41 (report only)

Lane STATUS42. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status42/` (seed
copy, removed at end, verified absent). Git read-only (`rev-parse` /
`log` / `show --stat` / `show HEAD:TEST-GUIDE.md` /
`show HEAD:STOCK-READY.md` / `show HEAD:PHONE-READY.md` /
`show HEAD:BISECT-PROTOCOL.md` / `ls-tree` / `tag` / `remote` /
`ls-remote`) only. Logs: `logs/phase-status42-*.log`.
Harness: `scripts/test-status42.py`.

Inventory snapshot `logs/phase-status42-inventory.log`, snapshot
2026-12-12T03:01:58+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `3e1bd6fa` (§Git; actual `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`
  as found, attribution by `git log` subject quoted in C1 and by the
  `3e1bd6fa` bundle file list in `show --stat` §Git; `GUIDE45-AUDIT.md`
  PRESENT committed @HEAD, `PUSH123-AUDIT.md` PRESENT committed @HEAD
  parent; `PUSH124-AUDIT.md` ABSENT at freeze). Lane-start HEAD (first
  probe this lane) was `b8e4ece84c0993c56f4427569741788a10cbe5e0`
  (PUSH123 commit) with BISECT@HEAD still in stale form; HEAD then
  moved once during this lane before the freeze snapshot to
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (GUIDE45 bundle, BISECT@HEAD
  GUIDE45 form YES at freeze, §Git). Three commits landed since
  STATUS41 freeze (`7e0be3d9`): `57fc992a` (PUSH122 bundle), `b8e4ece8`
  (PUSH123 bundle), `3e1bd6fa` (GUIDE45 bundle). `PUSH122-AUDIT.md`
  PRESENT committed @HEAD grandparent chain; `PUSH124-AUDIT.md` ABSENT
  at snapshot (audit ABSENT, script ABSENT, logs count 0,
  `tmp/phase-push124` PRESENT = lane in-flight at freeze) —
  snapshot-or-absent stated; a later PUSH124 landing/push is a
  successor-lane recheck, not `3e1bd6fa` attribution (GUIDE45-bundle
  attribution verified, §Git).
- `STATUS41-AUDIT.md` PRESENT at snapshot (52561 B — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `9059377152`, HEAD
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`);
  script PRESENT 18573 B, logs count 5, `tmp/phase-status41` absent
  = lane cleaned. Committed @HEAD grandparent chain (via `3e1bd6fa`
  bundle name-only `status40` subject token carried; STATUS41 file
  itself present on disk at snapshot).
- `RELEASE32-AUDIT.md` PRESENT at snapshot (33390 B; script PRESENT
  22438 B, logs count 6, `tmp/phase-release32` absent = lane cleaned) —
  new landed lane since STATUS41 (was in-flight/absent at STATUS41
  freeze form); `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0` (that lane's count, snapshot HEAD
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` carried); uncommitted at
  HEAD `3e1bd6fa` (not in the `3e1bd6fa` bundle).
- `GUIDE45-AUDIT.md` PRESENT committed @HEAD (8622 B; script PRESENT
  4180 B, logs count 12, `tmp/phase-guide45` absent = lane cleaned) —
  new lane since STATUS41; only edited doc `BISECT-PROTOCOL.md`
  (543 lines kept, 6 insertions / 6 deletions at `:62`, `:67`, `:68`,
  `:69`, `:74`, `:75`); committed in bundle `3e1bd6fa` (§Git).
  Folds no gate verdict flip (words only, BOOT gate untouched).
- `SHAFIX52-AUDIT.md` PRESENT at snapshot (5937 B; own script ABSENT,
  edited `scripts/test-bisectproto.py` only, post-fix sha256 prefix
  `3525dc0c`; logs count 8, `tmp/phase-shafix52` absent = lane
  cleaned) — new lane since STATUS41; classification
  `LIVE-GUARD → FIXED` post-GUIDE45 (bisectproto post-fix passes=53
  fails=0 per that audit); uncommitted at HEAD `3e1bd6fa` (its lane
  HEAD was `b8e4ece84c0993c56f4427569741788a10cbe5e0`). Folds no gate
  verdict flip.
- `PUSH123-AUDIT.md` PRESENT committed @HEAD parent (3493 B; script
  PRESENT 9766 B, logs count 3, `tmp/phase-push123` absent = lane
  cleaned) — new lane since STATUS41; lane-start HEAD token
  `57fc992a`, commit `b8e4ece84c0993c56f4427569741788a10cbe5e0`
  landed+pushed at its lane time, subject quoted in C1; now HEAD
  parent, included in the `3e1bd6fa` bundle.
- `PUSH122-AUDIT.md` PRESENT committed @HEAD grandparent chain
  (3504 B; script PRESENT 9828 B, logs count 3, `tmp/phase-push122`
  absent = lane cleaned) — was ABSENT at STATUS41 freeze; its commit
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` landed (subject quoted
  in C1), parent `7e0be3d9…` (STATUS41 HEAD).
- `acpi/HANGSYNTH36-AUDIT.md` PRESENT at snapshot (50734 B; script
  PRESENT 29073 B) — `READINESS-CHAIN: PASS-L5` as found there;
  uncommitted at HEAD `3e1bd6fa`. Folds no gate flip.
- `RELEASE31-AUDIT.md` PRESENT (31873 B carried; script PRESENT,
  logs count carried, `tmp/phase-release31` absent) — carried lane;
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1`
  (that lane's G5 count carried, not re-counted).

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS41 claim → current evidence token → verdict)

| # | STATUS41 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `7e0be3d9`, full `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`; parent `d588535fab70649c2aecb8de506a7b6cf8a80d44`, grandparent `7c05f151f2e9d278df7400ed230eb3ccae8faa78`. Subject `work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34`, 12 files changed, 3940 insertions(+). `PUSH121-AUDIT.md` PRESENT; `PUSH122-AUDIT.md` ABSENT at freeze (`STATUS41-AUDIT.md` C1) | HEAD short `3e1bd6fa`, full `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (HEADshort-as-found token `3e1bd6fa`); parent `b8e4ece84c0993c56f4427569741788a10cbe5e0` (token `b8e4ece8`, PUSH123 commit), grandparent `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (token `57fc992a`, PUSH122 commit; great-grandparent `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`, STATUS41 HEAD). HEAD subject (quoted): `work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`, 11 files changed, 1816 insertions(+), 6 deletions(-). Parent subject: `work: push122 record, phoneready3 runbook-current, devsess3 spec-current, tmpimage24/25, assets36`, 12 files changed, 2293 insertions(+). Grandparent subject: `work: push121 record, status40 phone-ready@HEAD, health57/58, assets35, hangsynth34`. Attribution verified: `3e1bd6fa` is the GUIDE45 bundle (`BISECT-PROTOCOL.md` + `GUIDE45-AUDIT.md` + `scripts/test-guide45.py` + `PUSH123-AUDIT.md` in its `show --stat`, §Git); parent `b8e4ece8…` is PUSH123's (PUSH123-AUDIT STEP0 HEAD `57fc992a…` match, commit section names `b8e4ece84c0993c56f4427569741788a10cbe5e0` exactly, subject as quoted, 12 files 130733 B that lane); not PUSH124 (`PUSH124-AUDIT.md` ABSENT at freeze, logs count 0, tmp PRESENT in-flight). Three commits landed since STATUS41 freeze: `57fc992a`, `b8e4ece8`, `3e1bd6fa`. `PUSH123-AUDIT.md` PRESENT committed @HEAD parent; `PUSH122-AUDIT.md` PRESENT committed @HEAD grandparent chain. `BISECT@HEAD` GUIDE45 form YES at HEAD `3e1bd6fa` (blob `1953befa2a331ecf11a21f11f513eff956205fe3`, §Git) — was stale form at lane-start HEAD `b8e4ece8…`. `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`, CP-absent tokens still PRESENT @HEAD (count 1 each, §Git). `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c` (§Git). `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form (same blob as STATUS41 HEAD) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS41-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS41 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD at STATUS41 snapshot (`7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` both, STATUS41 C3) | Equality broken at freeze: `git ls-remote origin HEAD = b8e4ece84c0993c56f4427569741788a10cbe5e0` (parent commit, lag 1) != local HEAD `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` at snapshot 2026-12-12T03:01:58+02:00 (inventory log). `tmp/phase-push124` PRESENT in-flight at freeze is consistent with a push not yet landed at snapshot; a later push landing is a successor-lane recheck, not folded here | CHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS41-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE32 G1/G4 device gates remain `BLOCKED-SNAPSHOT` form carried; DEVSESS3 `SPEC-CURRENT` re-validation is spec ready, execution gated user+device, not done; GUIDE45/SHAFIX52 fold BISECT AP words + bisectproto harness only, no photo; HANGSYNTH36 folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS41-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29/STATUS30/STATUS31/STATUS32/STATUS33/STATUS34/STATUS35/STATUS36/STATUS37/STATUS38/STATUS39/STATUS40/STATUS41; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS41-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `9059377152` margin `+1617457152` vs gate `7441920000`, delta `-4325376` vs STATUS40 (`STATUS41-AUDIT.md` C7) | STATUS42 live `9041825792` margin `+1599905792` at 2026-12-12T03:01:58+02:00 snapshot (inventory log; §Disk). STATUS41 `9059377152` / `1617457152` carried; delta `-17551360` vs STATUS41 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `7e0be3d9`: `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS41-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for TEST-GUIDE: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at HEAD `3e1bd6fa` (GUIDE45 bundle touches `BISECT-PROTOCOL.md` only among living docs, §Git), tokens at HEAD identical to STATUS41 snapshot (inventory log: 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `FACTOR-CONFLICT` count 0, `8388608` count 3 carried); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form (§Git) keeps the BOOT gate line `:63` byte-preserved (`Gate for any \`--BOOT\` flash: image size must be ≤ BOOT size else STOP — do not flash.`) — words fold only, flash STOP unchanged. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS41-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `3e1bd6fa` (GUIDE45 bundle does not touch PHONE-READY, §Git) — stock-restore step-7 words (supply-source in PHONE-READY, AP meta name on-disk form), not a U-gap row; DEVSESS3 token rows 1-36 MATCH with step-7 context CURRENT, no U-gap row reopened; GUIDE45 BISECT fold is a living-guide wording fix, not a PHONE-READY U-gap row; PITGATE1/GUIDE42/RELEASE32/STATUS41/WEBPIT3/DEVSESS3/HANGSYNTH36 snapshot tokens likewise fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS41-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE32 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; DEVSESS3/HANGSYNTH36 device-session spec re-validation is not a FLASHDRY G1–G3 closure; WEBSTOCK2/GUIDE43/GUIDE44/GUIDE45 stock supply/AP words are not a FLASHDRY closure; SHAFIX52 bisectproto harness fix is not a FLASHDRY closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE31-AUDIT.md` PRESENT latest landed, gate `CHANGED: 0`; `RELEASE30-AUDIT.md` PRESENT committed @HEAD (`STATUS41-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE32-AUDIT.md` PRESENT at snapshot (33390 B, tmp absent, logs count 6), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` (that lane's count; its snapshot predates the GUIDE45 fold landing in `3e1bd6fa`). Post-RELEASE32 GUIDE45 edits one living guide in place (`BISECT-PROTOCOL.md` 543 lines kept, AP-present form @HEAD §Git) and SHAFIX52 fixes the bisectproto live-guard (`LIVE-GUARD → FIXED`, passes=53 fails=0 that lane) — G5-subform words/harness only, counted by no release lane yet; both-guides form still unmet (TEST-GUIDE@HEAD still carries stale `stock AP is absent` count 1, `_meta_OS13` count 0, `5853721210` count 0, §Git), so the verdict is unchanged — a refinement pending a RELEASE33 recheck, not a claim flip. `RELEASE31-AUDIT.md` PRESENT carried (31873 B), `BLOCKER-REFINED: 1` G5 subform carried, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`). GUIDE45/SHAFIX52/HANGSYNTH36 folds fold no release-gate verdict. RELEASE32 counts `CHAIN-STATE-CHANGED: 0`. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS41-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS41 carried + live readlink this lane). No fetch verdict since STATUS41 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH35 proper v35 (`STATUS41-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH35 PRESENT and in `acpi/HANGSYNTH36-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE30/RELEASE31/RELEASE32 PRESENT (`CHAIN-STATE-CHANGED: 0`). GUIDE45/SHAFIX52/PUSH122/PUSH123 folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS41. L5 PASS-BUILD
(STATUS41) stands; RELEASE32 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH36 carries the
same `PASS-L5` fact, succeeding HANGSYNTH35 proper v35 at STATUS41
freeze. Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS41 snapshot (02:58:12, HEAD `7e0be3d9`):
`RELEASE32-AUDIT.md` PRESENT landed (33390 B; script PRESENT 22438 B,
logs count 6, tmp absent; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
`BLOCKER-REFINED: 0` that lane's count; uncommitted at HEAD);
`GUIDE45-AUDIT.md` PRESENT committed @HEAD (8622 B; script PRESENT
4180 B, logs count 12, tmp absent; `BISECT-PROTOCOL.md` 543 lines
kept, 6/6 diff at `:62,67-69,74-75`, bundle `3e1bd6fa`);
`SHAFIX52-AUDIT.md` PRESENT landed (5937 B; own script ABSENT, edited
`scripts/test-bisectproto.py` only post-fix sha prefix `3525dc0c`,
logs count 8, tmp absent; `LIVE-GUARD → FIXED` passes=53 fails=0;
uncommitted at HEAD);
`PUSH123-AUDIT.md` PRESENT committed @HEAD parent (3493 B; script
PRESENT 9766 B, logs count 3, tmp absent; commit
`b8e4ece84c0993c56f4427569741788a10cbe5e0` landed+pushed at its lane
time, subject quoted in C1; bundle files in `show --stat`);
`PUSH122-AUDIT.md` PRESENT committed @HEAD grandparent chain
(3504 B; script PRESENT 9828 B, logs count 3, tmp absent; commit
`57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`, subject quoted in C1);
`PUSH124-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT,
logs count 0, tmp PRESENT = lane in-flight) — snapshot-or-absent;
`acpi/HANGSYNTH36-AUDIT.md` PRESENT (50734 B; script PRESENT 29073 B;
`READINESS-CHAIN: PASS-L5`; uncommitted at HEAD);
`STATUS41-AUDIT.md` PRESENT (52561 B — prior lane);
`RELEASE31-AUDIT.md` PRESENT carried (31873 B).
HEAD moved three times and the remote-equality relation flipped among
STATUS41 claims (§Delta C1+C3+C7 only, `CHANGED: 3`, `UNCHANGED: 10`).
No gate verdict folded by any sibling (RELEASE32 gate verdicts
unchanged; GUIDE45 BISECT words only with BOOT gate preserved;
SHAFIX52 harness only; PUSH122/PUSH123 bundles words only, CP/CSC
files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `3e1bd6fa`; HEAD full
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (inventory log), parent
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (token `b8e4ece8`,
  PUSH123 commit, subject
  `work: push122 record, phoneready3 runbook-current, devsess3 spec-current, tmpimage24/25, assets36`,
  12 files changed, 2293 insertions(+)), whose parent is
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (token `57fc992a`,
  PUSH122 commit, subject
  `work: push121 record, status40 phone-ready@HEAD, health57/58, assets35, hangsynth34`),
  whose parent is `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  (token `7e0be3d9`, PUSH121 commit, STATUS41 HEAD).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`.
  Bundle = ASSETS37/GUIDE45/HEALTH59/PUSH123/TMPIMAGE26 audits +
  `BISECT-PROTOCOL.md` (12 lines touched in stat, 6 insertions /
  6 deletions) + their test scripts, 11 files changed, 1816 insertions(+),
  6 deletions(-) (inventory `show --stat`).
  TEST-GUIDE not in the new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in the new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in the new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  STATUS41 headline HEAD was `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  — HEAD moved three times since (C1 CHANGED). Attribution:
  subjects quoted above; PUSH123-AUDIT commit token
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` matches HEAD parent (its
  STEP0 HEAD was `57fc992a…` match). PUSH124 attribution rejected at
  freeze: `PUSH124-AUDIT.md` ABSENT, logs count 0, tmp PRESENT
  in-flight.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote divergence at snapshot: `git ls-remote origin HEAD` =
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (HEAD parent) != local
  HEAD full SHA `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`
  (inventory log; §Delta C3 CHANGED). Remote token at freeze is
  parent-only lag 1; `tmp/phase-push124` PRESENT in-flight.
- PUSH123 verified: commit `b8e4ece84c0993c56f4427569741788a10cbe5e0`
  exists, parent `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`, subject as
  above; remote matched it at its lane time (PUSH123-AUDIT PRESENT
  3493 B, script PRESENT 9766 B, logs count 3, tmp absent; `130733` B
  whitelist, 12 files, no-force push `57fc992..b8e4ece`). Now HEAD
  parent — folded at C1. Its audit is committed @HEAD via the
  `3e1bd6fa` bundle.
- PUSH122 sibling: `PUSH122-AUDIT.md` PRESENT committed @HEAD
  grandparent chain (3504 B; `scripts/test-push122.py` PRESENT
  9828 B; `logs/phase-push122-*` count 3; `tmp/phase-push122`
  absent) — was ABSENT at STATUS41 freeze; its commit
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (STEP0 HEAD
  `7e0be3d9…` match) is HEAD grandparent. Folds no claim flip beyond
  C1.
- PUSH124 sibling snapshot-or-absent: `PUSH124-AUDIT.md` ABSENT at
  snapshot (audit ABSENT, `scripts/test-push124.py` ABSENT,
  `logs/phase-push124-*` count 0, `tmp/phase-push124` PRESENT =
  in-flight). No PUSH124 verdict folded; HEAD attribution at freeze
  is the GUIDE45 bundle `3e1bd6fa…` (subject quoted C1); a later
  PUSH124 landing/push is a successor-lane recheck.
- GUIDE45 sibling: `GUIDE45-AUDIT.md` PRESENT committed @HEAD
  (8622 B; `scripts/test-guide45.py` PRESENT 4180 B;
  `logs/phase-guide45-*` count 12; `tmp/phase-guide45` absent) —
  only edited doc `BISECT-PROTOCOL.md` (543 lines kept, 6 insertions /
  6 deletions); changed lines `:62`, `:67`, `:68`, `:69`, `:74`, `:75`
  only. BOOT gate line `:63` untouched. Folds no gate flip (C8, C11).
- SHAFIX52 sibling: `SHAFIX52-AUDIT.md` PRESENT at snapshot (5937 B;
  own script ABSENT, edited `scripts/test-bisectproto.py` only;
  `logs/phase-shafix52-*` count 8; `tmp/phase-shafix52` absent) —
  new lane since STATUS41, uncommitted at HEAD `3e1bd6fa` (its lane
  HEAD was `b8e4ece84c0993c56f4427569741788a10cbe5e0`);
  classification `LIVE-GUARD → FIXED` for bisectproto AP asserts
  post-GUIDE45 (post-fix sha256 prefix `3525dc0c`, BISECT sha256
  `6048c64b5a6037a6f106b9908a716154c2ac9887a8d6f03e4c9fe662a7896585`
  unchanged by that lane, passes=53 fails=0). Folds no gate flip.
- RELEASE32 sibling: `RELEASE32-AUDIT.md` PRESENT at snapshot
  (33390 B; `scripts/test-release32.py` PRESENT 22438 B;
  `logs/phase-release32-*` count 6; `tmp/phase-release32` absent) —
  landed since STATUS41 snapshot,
  `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
  folds no verdict flip (C11).
  Its snapshot HEAD `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` carried.
  Uncommitted at HEAD `3e1bd6fa`.
- RELEASE31 sibling carried: `RELEASE31-AUDIT.md` PRESENT (31873 B
  carried; `scripts/test-release31.py` PRESENT; logs count carried;
  `tmp/phase-release31` absent) — gate `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 subform carried, not re-counted.
- HANGSYNTH36 sibling: `acpi/HANGSYNTH36-AUDIT.md` PRESENT at
  snapshot (50734 B; `scripts/test-hangsynth36.py` PRESENT 29073 B),
  `READINESS-CHAIN: PASS-L5` as found. Uncommitted at HEAD
  `3e1bd6fa`. Folds no verdict flip.
  HANGSYNTH35 carried: PRESENT proper v35 (46142 B carried),
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 2`, D35-01/D35-02.
- DEVSESS3 sibling carried: `DEVSESS3-AUDIT.md` PRESENT committed
  @HEAD parent chain (17802 B carried; `scripts/test-devsess3.py`
  PRESENT; logs count carried; `tmp/phase-devsess3` absent) —
  verdict `SPEC-CURRENT` (0 stale DEVSESS1 core tokens at HEAD
  `d588535fab70649c2aecb8de506a7b6cf8a80d44`). Folds no gate flip
  (C4; spec ≠ dump/photo).
- SHAFIX51 sibling carried: `SHAFIX51-AUDIT.md` PRESENT (6797 B carried;
  own script ABSENT, edited `scripts/test-phoneready2.py` only;
  `logs/phase-shafix51-*` count 7 carried; `tmp/phase-shafix51` absent) —
  classification `LIVE-GUARD → FIXED` for phoneready2 S1/S2 live asserts
  post-GUIDE44 (post-fix sha `7091c6ea5db781bb2a385e9c4d68c5bc40630cd1ccbb737617eb36e1cd67da23`), counted once at RELEASE31
  G5. Folds no gate flip.
- GUIDE44 sibling carried: `GUIDE44-AUDIT.md` PRESENT committed @HEAD
  parent chain (6788 B carried; `scripts/test-guide44.py` PRESENT 4785 B;
  `logs/phase-guide44-*` count 13 carried; `tmp/phase-guide44` absent) —
  only edited doc `PHONE-READY.md` (52 lines kept, 4724 B, sha256
  `651c755cec6e71caea4188c460d966e09af1c0d259d7e6a577defbe66fa90ebe`
  per GUIDE44; @HEAD blob `bdc8512f…` unchanged at HEAD `3e1bd6fa`);
  S1 supply-source-found + CP/CSC-still-absent tokens at `:51-52`,
  S2 AP form `AP-PRESENT: YES` + `_meta_OS13` meta name + `5853721210` at
  `:48-50`, stale `It is not present locally yet` removed; BOOT gate +
  STOP tokens untouched. Folds no gate flip (C9, §Device-gate item 3).
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `3e1bd6fa`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`),
  52 lines @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD, `CP-PRESENT: NO` count 1 @HEAD,
  `It is not present locally yet` count 0 @HEAD (inventory log) —
  YES @HEAD GUIDE44 form (same blob as at STATUS41 HEAD `7e0be3d9`).
  Worktree form at snapshot identical (52 lines, same counts),
  clean vs HEAD. PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `3e1bd6fa` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`), 543 lines @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `stock AP present` count 1 @HEAD,
  `stock AP is absent` count 0 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD,
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT_meta_OS13.tar.md5.zip`
  count 1 @HEAD, non-meta
  `AP_A715FXXSBDXB1_A715FXXSBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5.zip`
  count 0 @HEAD, `present locally yet` count 0 @HEAD,
  `Until it arrives` count 0 @HEAD (inventory log). Lines @HEAD:
  `:62` `- **BOOT overwrite risk — stock AP present (\`AP-PRESENT: YES\`).**`,
  `:67` meta AP name, `:68-69` `is **present` / `locally now (5853721210 B)**`,
  `:74-75` `until stock` / `BOOT is restored from the AP file.`
  BOOT gate `:63` preserved verbatim: Gate for any `--BOOT` flash: image size must be ≤ BOOT size else STOP — do not flash. At lane-start HEAD `b8e4ece8…`
  (first probe this lane) BISECT@HEAD was still stale form (blob
  `73dc6f7525e1d6e4c2691c11420fcb1272f50e84`, `stock AP is absent`
  count 1, `present locally yet` count 1, `Until it arrives` count 1,
  lines `:62`, `:67-69`, `:74-75` stale as in RELEASE32 §1) — YES
  @HEAD holds at the freeze snapshot `3e1bd6fa`, not at lane start.
  Worktree form at snapshot identical (543 lines, clean vs HEAD,
  diff numstat empty). BISECT@HEAD YES folds no flash/release
  verdict (both-guides form still unmet via TEST-GUIDE, C11).
- PHONEREADY2 sibling carried: `PHONEREADY2-AUDIT.md` PRESENT committed
  @HEAD parent chain (14801 B carried; script PRESENT (SHAFIX51-fixed form);
  logs count carried) — verdict `RUNBOOK-STALE(list)` at its freeze
  (S1/S2 step-7 only, quoted by HANGSYNTH35 D35-01); GUIDE44 post-dates
  that freeze — runbook words only, flash STOP unchanged.
- SHAFIX50 sibling carried: `SHAFIX50-AUDIT.md` PRESENT (5938 B carried) —
  hangsynth30 `LIVE-GUARD → FIXED` at GUIDE43 L40, gate effect none
  (C11/C13); counted once at RELEASE29 G5, not re-counted here.
- GUIDE43 sibling carried: `GUIDE43-AUDIT.md` PRESENT (5640 B carried) —
  committed @HEAD parent chain; only edited doc `STOCK-READY.md` L40
  in place (42 lines preserved), adding `SUPPLY-SOURCE-FOUND` /
  `WEBSTOCK2` words + exact CP/CSC/HOME_CSC filenames named at
  source; CP/CSC tokens still `NO` in the same line (files still
  missing on disk). Folds no gate flip.
- WEBSTOCK2 sibling carried: `WEBSTOCK2-AUDIT.md` PRESENT (11914 B carried) —
  committed @HEAD parent chain;
  verdict `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` (S1+S2 Samfrew fetched
  in full, S3 Samfw corroborates): same-package
  `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
  `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
  named at source for `A715FXXSBDXB1`; no file downloaded in that lane.
  Supply words only — files still missing on disk (live count 0).
- STOCKSESS2 sibling carried: `STOCKSESS2-AUDIT.md` PRESENT (10133 B carried) —
  committed at HEAD parent chain (PUSH117 bundle);
  `SPEC-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN`, CP/CSC NO user-supply STOP.
- STOCKSESS1 sibling carried: `STOCKSESS1-AUDIT.md` PRESENT (7226 B carried) —
  committed @HEAD parent chain; `SLOT-ORDER-PROVEN`,
  CP/CSC NO user-supply STOP.
- DEVSESS2 sibling carried: `DEVSESS2-AUDIT.md` PRESENT (14871 B carried;
  script PRESENT; logs count carried) — committed at HEAD parent chain;
  verdict `SPEC-CURRENT` unchanged. DEVSESS3 re-validates the same
  sequence at HEAD `d588535f…` (above), spec ready only.
- GUIDE42 sibling carried: `GUIDE42-AUDIT.md` PRESENT (4313 B carried) —
  committed @HEAD parent chain via PUSH110 bundle `d70cea05`.
  This lane folds the GUIDE42 census words only (§Device-gate item 3),
  asserts no flash/release verdict from it, edits no doc.
- STOCKZIP1 sibling carried: `STOCKZIP1-AUDIT.md` PRESENT (12219 B carried) —
  committed @HEAD parent chain via PUSH109 `cf0de379`. Verdict folded at
  §Device-gate item 3: `BL-PRESENT: YES`, `AP-PRESENT: YES`,
  `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
  `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots file-present. Live Downloads
  listdir this lane agrees: `CP_*`/`CSC_*`/`HOME_CSC_*` with
  `A715FXXSBDXB1` count 0 (inventory log).
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `3e1bd6fa`. `git show HEAD:TEST-GUIDE.md`
  (661 lines) tokens PRESENT — `BOOT_bytes = parsed_int × F` gate,
  `APPLICABLE-4096` `16384×4096=67108864` B vs rejected
  `16384×512=8388608` B, `BOOT_bytes=67108864`, STOP pending dump
  (inventory log); `FACTOR-CONFLICT` count 0 at HEAD;
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS41 HEAD `7e0be3d9`). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS41: YES, unchanged). Note TEST-GUIDE@HEAD still carries
  stale `stock AP is absent` count 1 (inventory log) — the
  both-guides AP form remains unmet (C11), unlike BISECT@HEAD above.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `3e1bd6fa`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  CP-absent token check @HEAD: `CP-PRESENT: NO` count 1 @HEAD,
  `CSC-PRESENT: NO` count 2 @HEAD, `HOME_CSC-PRESENT: NO` count 1
  @HEAD, `slot readiness 2/4` count 1 @HEAD, `WEBSTOCK1` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS41
  (`a53d838467c59777db39af1beebf2a6fb5510557` both). Worktree form at snapshot identical
  (42 lines, same counts), clean vs HEAD for this file.
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T03:01:58+02:00):
  `STATUS41-AUDIT.md` PRESENT (52561 B) — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`, disk `9059377152`;
  baseline for this delta.
  `RELEASE32-AUDIT.md` PRESENT (33390 B; script PRESENT 22438 B,
  logs count 6, tmp absent) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 0` that lane's count, uncommitted at HEAD.
  `GUIDE45-AUDIT.md` PRESENT committed @HEAD (8622 B; script PRESENT
  4180 B, logs count 12, tmp absent) — BISECT AP fold committed in
  `3e1bd6fa`, 543 lines kept, flash STOP unchanged.
  `SHAFIX52-AUDIT.md` PRESENT (5937 B; own script ABSENT, logs count 8,
  tmp absent) — bisectproto `LIVE-GUARD → FIXED` post-GUIDE45,
  uncommitted at HEAD.
  `PUSH123-AUDIT.md` PRESENT committed @HEAD parent (3493 B) — commit
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` @HEAD parent.
  `PUSH122-AUDIT.md` PRESENT committed @HEAD grandparent chain
  (3504 B) — commit `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`.
  `PUSH124-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0,
  tmp PRESENT in-flight) — snapshot-or-absent.
  `RELEASE31-AUDIT.md` PRESENT (31873 B carried) — `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 words only.
  `acpi/HANGSYNTH36-AUDIT.md` PRESENT (50734 B; script PRESENT
  29073 B) — `READINESS-CHAIN: PASS-L5`, uncommitted at HEAD.
  `acpi/HANGSYNTH35-AUDIT.md` PRESENT proper v35 (46142 B carried) — `DELTA-ROWS: 2` D35-01/D35-02,
  `READINESS-CHAIN: PASS-L5`.
  `DEVSESS3-AUDIT.md` PRESENT committed @HEAD parent chain (17802 B carried) — `SPEC-CURRENT` 0 stale.
  `SHAFIX51-AUDIT.md` PRESENT (6797 B carried; own script ABSENT, logs count 7 carried,
  tmp absent) — phoneready2 live-guard FIXED.
  `GUIDE44-AUDIT.md` PRESENT committed @HEAD parent chain (6788 B carried) — S1/S2 folded in
  `PHONE-READY.md`, 52 lines kept, flash STOP unchanged.
  `PHONEREADY2-AUDIT.md` PRESENT committed @HEAD parent chain (14801 B carried) — `RUNBOOK-STALE(list)` S1/S2 step-7 only at its freeze.
  `PUSH121-AUDIT.md` PRESENT committed @HEAD parent chain (3240 B carried).
  `PUSH120-AUDIT.md` PRESENT committed @HEAD parent chain (3808 B carried).
  `SHAFIX50-AUDIT.md` PRESENT (5938 B carried) — hangsynth30 FIXED at
  GUIDE43 L40, `tmp/phase-shafix50` absent = lane cleaned.
  `GUIDE43-AUDIT.md` PRESENT (5640 B carried) — STOCK-READY supply fold
  committed @HEAD parent chain, `tmp/phase-guide43` absent = lane cleaned.
  `WEBSTOCK2-AUDIT.md` PRESENT committed @HEAD parent chain (11914 B carried) —
  `SUPPLY-SOURCE-FOUND`, files still missing on disk.
  `DEVSESS2-AUDIT.md` PRESENT (14871 B carried) — `SPEC-CURRENT`, committed @HEAD parent chain.
  `STOCKSESS2-AUDIT.md` PRESENT committed @HEAD parent chain.
  `STOCKSESS1-AUDIT.md` PRESENT (7226 B carried) — committed @HEAD parent chain.
  `GUIDE42-AUDIT.md` PRESENT (4313 B carried) — committed @HEAD parent chain.
  `STOCKZIP1-AUDIT.md` PRESENT (12219 B carried) — CP/CSC absent 2/4 slots.
  `WEBSTOCK1-AUDIT.md` PRESENT — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
  `scripts/test-status41.py` PRESENT (18573 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS41 § rule carried). Remaining
device-gate blockers, all user/device-gated. DEVSESS3 re-validates
DEVSESS2/STOCKSESS1 sequence `SPEC-CURRENT` (0 stale) — spec ready,
**execution gated user+device**, not executed here:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; DEVSESS1 §5 / DEVSESS2 / DEVSESS3 specs that step
   (`no reboot command` after `BOOT upload successful`, whole-screen photo,
   `PHOTO-INTAKE.md` fields, `MemoryBaseAddress=` / `Exception at`
   SEC-vs-DXE discriminators) — spec ready, no photo landed.
   PHONEREADY2 rows 5 CURRENT (photo fields spec-current, no photo);
   RELEASE32 device gates G1/G4 remain `BLOCKED-SNAPSHOT` form carried;
   PIT-device absent: no same-session print-pit landed (item 2).
   Photo/PIT-device blockers unchanged by RELEASE32/GUIDE45/SHAFIX52/
   PUSH122/PUSH123 sibling landings (words/harness/bundle only).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!` form;
   head `Heimdall v2.2.2`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   HANGSYNTH36/HANGSYNTH35/DEVSESS3 restate this live (389 B junk, parser rc2
   `BOOT-SIZE-NOT-FOUND`, no `parsed_int`, flash STOP unchanged).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse. DEVSESS1 §1-§3 / DEVSESS2 / DEVSESS3 / STOCKSESS2 specs exactly that
   sequence (positive `heimdall detect` first, bisect 1517568 B first
   candidate) — spec ready, execution gated user+device, no dump landed.
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT3 carried
   (`WEBPIT3-AUDIT.md` PRESENT, `APPLICABLE-4096`, BOOT `67108864` B under the 4096 factor,
   thresholds GO under both candidates regardless) — and still:
   even a resolved factor applied to a web PIT is not a device dump,
   so flash stays STOP until a same-session on-device print-pit.
   Web BOOT `67108864` size-GO ≠ flash GO, STOP pending dump.
   At HEAD, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump.
   Carried token
   `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
   stays superseded as snapshot state by the
   landed WEBPIT1/WEBPIT2/WEBPIT3 audits, but the device-dump UNKNOWN
   itself stays open. No PIT/BOOT token invented this lane.
3. **Stock-restore slot-order proven, CP/CSC files missing on disk
   (user-supply gated, words only here; source found)** —
   `WEBSTOCK1-AUDIT.md` PRESENT with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence). `STOCKZIP1-AUDIT.md` PRESENT now
   verifies file presence on disk (listdir/zip-namelist names, this lane
   live listdir agrees): `BL-PRESENT: YES`, `AP-PRESENT: YES`,
   `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0` — 2 of 4 slots file-present. GUIDE42 folded
   that census into `STOCK-READY.md` L40 in place, committed
   @HEAD parent chain (blob `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`
   at STATUS36, superseded by GUIDE43 blob). GUIDE43 extends the same L40 line
   with the WEBSTOCK2 supply source (`SUPPLY-SOURCE-FOUND`, token
   `WEBSTOCK2`): exact same-package files named at source —
   `CP_A715FXXSBDXB1_CP26043001_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`,
   `HOME_CSC_OXM_A715FOXMBDXB1_MQB77793475_REV00_user_low_ship_MULTI_CERT.tar.md5`
   — `user download same-package needed`; files still missing on disk
   (live Downloads CP/CSC DXB1 count 0 this lane, inventory log).
   That GUIDE43 fold is committed @HEAD parent chain
   (blob `a53d838467c59777db39af1beebf2a6fb5510557`, CP-absent
   tokens count 1 @HEAD) — commit landing only, no new files on disk.
   PHONEREADY2 S1 folds this as `RUNBOOK-STALE` at its freeze: PHONE-READY step 7
   omitted the supply-source tokens (count 0 in PHONE-READY then) present at
   `STOCK-READY.md:40` — words gap in the phone page, files still absent;
   S2 AP-name tokens likewise stale there. GUIDE44 folds S1/S2 into
   `PHONE-READY.md` (52 lines kept): supply-source-found +
   exact CP/CSC/HOME_CSC names + `CP-PRESENT: NO` / `slot readiness 2/4` at
   `:51-52`, `AP-PRESENT: YES` + `_meta_OS13` meta AP + `5853721210` at
   `:48-50`, stale `It is not present locally yet` removed — phone-page
   words gap closed, committed @HEAD parent chain (PHONE-READY@HEAD
   blob `bdc8512f…` unchanged at HEAD `3e1bd6fa`, tokens count 1), files
   still absent. RELEASE31 counts that GUIDE44 fold once at G5 with
   SHAFIX51 (not re-counted at G7, already counted in RELEASE28) —
   words only either way.
   GUIDE45 applies the identical S2 fold to the BISECT Safety copy
   (`BISECT-PROTOCOL.md:62,67-69,74-75`): `AP-PRESENT: YES` + meta name +
   `5853721210` present-locally-now, stale `stock AP is absent` /
   `present locally yet` removed, 543 lines kept, BOOT gate `:63`
   preserved — committed @HEAD `3e1bd6fa` (BISECT@HEAD blob
   `1953befa…`, tokens count 1, §Git), files still absent.
   SHAFIX52 updates the bisectproto harness live-guard (`LIVE-GUARD →
   FIXED`, passes=53 fails=0 that lane) to this GUIDE45 form — harness
   words only, no file supplied; SHAFIX51 likewise fixes the
   phoneready2 harness pin to GUIDE44 `:48-52` — harness words only,
   no file supplied; SHAFIX50 likewise fixes the hangsynth30 harness
   pin to GUIDE43 L40 — harness words only, no file supplied.
   STOCKSESS2 re-validates the same census as `SPEC-CURRENT` with
   `STALE: 0` (§§0-5 spec, Odin Windows only; `CP/CSC user-supply-needed`;
   STOP until supplied; CSC-vs-HOME_CSC wipe/keep user choice) — spec
   words only, no file supplied, no execution. A 4-slot Odin load per the `SLOT-ORDER-PROVEN`
   map still lacks the CP and CSC/HOME_CSC files from the same
   `A715FXXSBDXB1` firmware package: **those files are missing on disk
   and must be supplied by the user** (same-package CP + CSC/HOME_CSC
   files for exact build `A715FXXSBDXB1`, supply source `WEBSTOCK2`
   `SUPPLY-SOURCE-FOUND` Samfrew fetched + Samfw corroborates; words
   only here — this lane supplies no file and claims no download).
   Heimdall `.lz4` direct
   `NO-EVIDENCE` per WEBSTOCK1 §3 / STOCKSESS2 §3 carried. Slot-order proven ≠ files
   present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS41 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS42 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS41): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH36-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE30/RELEASE31/RELEASE32 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS41,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH36,
unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE32, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS41 live `9059377152`, margin `+1617457152`;
  STATUS41 inventory-end `9059045376`, margin `+1617125376` (derived);
  STATUS40 live `9063702528`, margin `+1621782528`;
  STATUS40 inventory-end `9063690240`, margin `+1621770240` (derived);
  STATUS39 live `8768638976`, margin `+1326718976`;
  STATUS38 live `8775995392`, margin `+1334075392`;
  STATUS37 live `8777355264`, margin `+1335435264`;
  STATUS36 live `8786837504`, margin `+1344917504`;
  STATUS35 live `8794652672`, margin `+1352732672`;
  STATUS34 live `8488845312`, margin `+1046925312`;
  STATUS33 live `8796659712`, margin `+1354739712`;
  STATUS32 live `8818298880`, margin `+1376378880`;
  STATUS31 live `8832253952`, margin `+1390333952`;
  STATUS30 live `8838713344`, margin `+1396793344`;
  STATUS29 live `8842424320`, margin `+1400504320`.
- Live at STATUS42 inventory start: `DF_FREE 9041825792`, margin
  `+1599905792` vs gate `7441920000` at 2026-12-12T03:01:58+02:00
  snapshot (inventory log). Trend vs STATUS41 start:
  `9041825792-9059377152=-17551360` free (delta token `-17551360`).
  Second snapshot at inventory end: `9041821696`, margin `+1599901696`,
  delta vs start `-4096` (volatile within-lane). STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688`, STATUS35 end `8799911936`
  (df-end log) — volatile across concurrent lanes; snapshot value
  frozen above, not re-asserted live; no STATUS42 consumption
  claimed, no gate verdict rested on a single reading.
  The STATUS41→42 delta `-17551360` folds no growth claim;
  re-measure live before any build.
- RELEASE32/GUIDE45/SHAFIX52 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  New commits landed in window (HEAD `3e1bd6fa`), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH35 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS42 snapshot
  2026-12-12T03:01:58+02:00 remaining-hours note: LIVE remaining
  `17.41` h to the fd10 20:26 crossing (`17:24` remaining), `17.41` h
  to the pack10 20:26 crossing (`17:24` remaining), `18.91` h to
  the 21:56 crossing (`18:54` remaining) today 2026-12-12 (+02:00).
  No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE32 landed form, RELEASE31 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE32-AUDIT.md` PRESENT
at snapshot (33390 B, uncommitted at HEAD `3e1bd6fa`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane's
snapshot HEAD `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` predates the
GUIDE45 fold landing; RELEASE31's `BLOCKER-REFINED: 1` G5 subform
likewise carried, not re-counted). `RELEASE31-AUDIT.md` PRESENT
carried, folds nothing new.
Post-RELEASE32 GUIDE45 edits `BISECT-PROTOCOL.md:62,67-69,74-75` in
place (543 lines kept, `AP-PRESENT: YES` + meta name + `5853721210`,
stale absent wording removed, BOOT gate `:63` preserved) and
SHAFIX52 clears the bisectproto harness sub-blocker
(`LIVE-GUARD → FIXED`, post-fix passes=53 fails=0) — G5-subform
evidence words/harness only, both-guides form still unmet
(TEST-GUIDE@HEAD stale `stock AP is absent` count 1, `_meta_OS13`
count 0, `5853721210` count 0, §Git), verdict unchanged; a
RELEASE33 recheck would count any such refinement, this lane does
not re-count it.
SHAFIX49 is
committed at HEAD via parent chain `2bc972ca`: harness subform
repaired and landed, G5 form (edited docs in both guides) still
unmet, verdict unchanged. SHAFIX50 (carried) repairs the
hangsynth30 harness L40 pin to GUIDE43 verbatim — harness subform
only, G5 form still unmet, verdict unchanged (counted once at
RELEASE29 G5). SHAFIX51 repairs the phoneready2 live-guard pins to
GUIDE44 `:48-52` verbatim — harness subform only, verdict unchanged
(counted once at RELEASE31 G5).
`RELEASE30-AUDIT.md` PRESENT committed @HEAD parent chain (31567 B carried) — folds no
gate verdict change; latest landed release form is RELEASE32 above.
`RELEASE29-AUDIT.md` PRESENT carried same `PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 1`;
RELEASE28 carried same with `BLOCKER-REFINED: 1`;
RELEASE27 carried same with `BLOCKER-REFINED: 0`;
RELEASE26 carried same with `BLOCKER-REFINED: 0`;
RELEASE25 same with `BLOCKER-REFINED: 1`;
RELEASE24 same; RELEASE23 same; RELEASE22 same.
Neither new HEADs (`57fc992a`, `b8e4ece8`, `3e1bd6fa`, subjects quoted C1) nor `APPLICABLE-4096`
at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/GUIDE45 STOCKZIP1/WEBSTOCK2 fold
(STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety committed @HEAD parent chain blob `bdc8512f…` for PHONE-READY,
BISECT blob `1953befa…`, STOCK-READY blob `a53d8384…`, TEST-GUIDE blob unchanged) nor DEVSESS2/DEVSESS3/STOCKSESS2 spec-current nor
HANGSYNTH36 nor SHAFIX52/SHAFIX51/SHAFIX50 harness fixes
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). PHONEREADY2 `RUNBOOK-STALE` step-7 words (pre-GUIDE44) fold no verdict;
GUIDE44 S1/S2 fold @HEAD parent chain folds no verdict; GUIDE45 BISECT fold @HEAD folds no verdict; STOCKSESS2 `SPEC-CURRENT` folds no gate verdict; WEBSTOCK2/GUIDE43
supply words fold no verdict (G7 refinement words only, counted
once in RELEASE28, not re-counted in HANGSYNTH33/HANGSYNTH34/HANGSYNTH35/HANGSYNTH36/RELEASE30/RELEASE31/RELEASE32). No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status42.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `3e1bd6fa` + full SHA
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` as found, lane-start
  token `b8e4ece8` + full SHA
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (PUSH123 commit, parent;
  lane-start HEAD before the GUIDE45 bundle landed mid-lane),
  parent/grandparent tokens `57fc992a` + full SHA
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (PUSH122 commit) carried,
  STATUS41 HEAD token `7e0be3d9` + full SHA
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` carried,
  PUSH123-AUDIT PRESENT committed token + PUSH122-AUDIT PRESENT
  committed token + PUSH124 ABSENT snapshot token,
  GUIDE45-AUDIT PRESENT committed token + BISECT fold subforms
  (`1953befa…` blob, `:62,67-69,74-75`),
  SHAFIX52-AUDIT PRESENT token + `LIVE-GUARD` / `3525dc0c` subforms,
  RELEASE32-AUDIT PRESENT token + `BLOCKER-REFINED: 0` subform,
  RELEASE31-AUDIT PRESENT token + `BLOCKER-REFINED: 1`
  G5-only refinement subform carried,
  HANGSYNTH36-AUDIT PRESENT token + `PASS-L5` subform,
  HANGSYNTH35 PRESENT proper-v35 token + `DELTA-ROWS: 2` / D35-01 / D35-02 subforms,
  DEVSESS3 PRESENT token + `SPEC-CURRENT` / `0 stale` subforms,
  SHAFIX51 PRESENT token + `LIVE-GUARD` / `7091c6ea…` subforms,
  GUIDE44 PRESENT token + S1/S2 fold subforms (`651c755c…`),
  PHONEREADY2 PRESENT token + `RUNBOOK-STALE` subform,
  SHAFIX50 PRESENT carried token + `FIXED` / GUIDE43-L40 subform,
  GUIDE43 PRESENT token + STOCK-READY supply-fold subform,
  WEBSTOCK2 PRESENT token + `SUPPLY-SOURCE-FOUND` subform,
  STOCKSESS2 PRESENT token + `SPEC-CURRENT` / `STALE: 0` subforms,
  STOCKSESS1 PRESENT token + user-supply subform,
  DEVSESS2 PRESENT token + `SPEC-CURRENT` subform,
  `APPLICABLE-4096`, `FACTOR-CONFLICT` + `8388608` + `67108864` tokens,
  `16384` token,
  TEST-GUIDE@HEAD blob `0c4f678d…`,
  STOCK-READY@HEAD blob `a53d8384…` + old blob `8cf0ab86…`,
  PHONE-READY@HEAD blob `bdc8512f…` (unchanged GUIDE44 form) carried,
  BISECT@HEAD blob `1953befa…` + stale blob `73dc6f75…` (lane-start) carried,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, remote-lag token
  (`ls-remote origin HEAD = b8e4ece84c0993c56f4427569741788a10cbe5e0` parent, lag 1),
  disk tokens
  `9041825792` / `1599905792` / `-17551360` / `9041821696` / `1599901696` / `-4096` /
  `9059377152` / `1617457152` / `-4325376` /
  `9059045376` / `1617125376` /
  `9063702528` / `1621782528` /
  `9063690240` / `1621770240` /
  `8768638976` / `1326718976` /
  `8775995392` / `1334075392` /
  `8777355264` / `1335435264` /
  `8786837504` / `1344917504` /
  `8794652672` / `1352732672` /
  `8488845312` / `1046925312` /
  `8796659712` / `1354739712` / `8818298880` / `1376378880` /
  `8832253952` / `1390333952` / `8838713344` / `1396793344` /
  `8842424320` / `1400504320` / `7441920000`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` /
  `1366644356` / `17.41` / `18.91` / `17:24` / `18:54`,
  feed tokens `mu_basecore-8f10084c` / `mu_basecore-89034cbb`,
  `readlink=mu_basecore-89034cbb`, feeds count 2, `lexists=True`,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, FEEDRESTORE7 verdict +
  `SYMLINK_CREATED=1` + board sha `e2485a67…`, GENFW3 verdict +
  `GENFW_SIZE=335784` + `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` + `GENFDS-IN-FOUND=PRESENT`,
  `CHAIN-L4=PRESENT-BUILD`, `CHAIN-L5=PASS-BUILD` + `READINESS-CHAIN: PASS-L5`
  as found + `READINESS-CHAIN: PRESENT-L1-L5` release form +
  carried `READINESS-CHAIN: BLOCKED-L5`,
  `BUILD PASS`, `VERIFY_PASS=True`, FD12 FD `853c87ce…` + full sha,
  img `5b82dc20…` + full sha, descriptor count 89,
  `byte_equal_to_built=True`, R09 tokens FD `36a8fc07…` + full sha,
  img `10cd638f…` + full sha, `1564672`, `1533952`, `+30720`,
  `Mu-a71-boot-r09rev.img`, `Mu-a71-boot12-fd12.img` PRESENT token,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` +
  `3e1bd6fa` token,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` + `SUPPLY-SOURCE-FOUND` +
  exact CP/CSC/HOME_CSC filenames,
  `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`,
  `slot readiness 2/4`,
  `BLOCKER-REFINED: 1`, `BLOCKER-REFINED: 0`,
  `CHANGED: 0`, `UNCHANGED: 7`,
  `DELTA-ROWS: 2`, `D35-01`, `D35-02`, `D34-01`, `D33-01`, `D33-02`,
  `RUNBOOK-STALE(list)`, `RUNBOOK-CURRENT`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `a53d838467c59777db39af1beebf2a6fb5510557`,
  `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`,
  `bdc8512f8e3482f7e1c735caa514d038946376c6`,
  `1953befa2a331ecf11a21f11f513eff956205fe3`,
  `73dc6f7525e1d6e4c2691c11420fcb1272f50e84`,
  `60e559315bb38c9684d2e0e8a717f781e1b59ab4`,
  `TEST-GUIDE@HEAD`, `STOCK-READY@HEAD`, `PHONE-READY@HEAD`, `BISECT@HEAD`,
  `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T03:01:58+02:00`), named-source tokens per
  source file (STATUS41, RELEASE32, RELEASE31, GUIDE45, SHAFIX52,
  PUSH123, PUSH122, HANGSYNTH36, HANGSYNTH35-proper-v35, DEVSESS3,
  SHAFIX51, GUIDE44, PHONEREADY2, PUSH121, PUSH120, SHAFIX50, GUIDE43, WEBSTOCK2, STOCKSESS2, STOCKSESS1,
  DEVSESS2, STOCKZIP1, WEBSTOCK1, PITGATE1, TEST-GUIDE gate,
  FD12BUILD, PIT-AUDIT, STOCK-READY worktree, PHONE-READY GUIDE44 form,
  BISECT-PROTOCOL GUIDE45 form) and the ≤200KB size guard
  per named source (oversize ⇒ size recorded + skip-with-token, token
  check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order + CP/CSC token,
  PHONE-READY GUIDE44 S1/S2 tokens asserted live (52 lines,
  `SUPPLY-SOURCE-FOUND`, `AP-PRESENT: YES`, `_meta_OS13`, stale absent),
  BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  `AP-PRESENT: YES`, meta AP name, `5853721210`, BOOT gate line,
  stale `stock AP is absent` / `present locally yet` absent),
  Downloads CP/CSC DXB1 count 0 asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight/uncommitted lanes RELEASE32/HANGSYNTH36/SHAFIX52/PUSH124;
  HEAD/remote/TEST-GUIDE@HEAD/STOCK-READY@HEAD/PHONE-READY@HEAD/BISECT@HEAD
  printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status42/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status42/` removed at lane end, verified absent.
  Logs: `logs/phase-status42-*.log`.
  Deliverables only: `STATUS42-AUDIT.md`, `scripts/test-status42.py`,
  `logs/phase-status42-*.log`.
