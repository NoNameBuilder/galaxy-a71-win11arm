# STATUS41-AUDIT — status delta since STATUS40 (report only)

Lane STATUS41. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status41/` (seed
copy, removed at end, verified absent). Git read-only (`rev-parse` /
`log` / `show --stat` / `show HEAD:PHONE-READY.md` /
`show HEAD:TEST-GUIDE.md` / `show HEAD:STOCK-READY.md` / `ls-tree` /
`tag` / `remote` / `ls-remote`) only. Logs: `logs/phase-status41-*.log`.
Harness: `scripts/test-status41.py`.

Inventory snapshot `logs/phase-status41-inventory.log`, snapshot
2026-12-12T02:58:12+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `7e0be3d9` (§Git; actual `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  as found, attribution by `git log` subject quoted in C1 and by
  `PUSH121-AUDIT.md` STEP0/commit section; `PUSH121-AUDIT.md` PRESENT at
  freeze, its commit `7e0be3d9…` landed and pushed; `PUSH122-AUDIT.md`
  ABSENT at freeze). Lane-start HEAD (first probe this lane) was already
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (token `7e0be3d9`,
  PUSH121 commit); HEAD did not move during this lane before the freeze
  snapshot. `PUSH120-AUDIT.md` PRESENT committed @HEAD (in the
  `7e0be3d9` bundle). `PUSH122-AUDIT.md` ABSENT at snapshot (audit
  ABSENT, script/absent, logs count 0, `tmp/phase-push122` PRESENT =
  lane in-flight at freeze) — snapshot-or-absent stated; a later
  PUSH122 landing is a successor-lane recheck, not `7e0be3d9`
  attribution (PUSH121 attribution verified, §Git).
- `STATUS40-AUDIT.md` PRESENT at snapshot (49598 B — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, disk `9063702528`, HEAD
  `d588535fab70649c2aecb8de506a7b6cf8a80d44`);
  script PRESENT 17398 B, logs count 5, `tmp/phase-status40` absent
  = lane cleaned. Uncommitted at HEAD `7e0be3d9`.
- `RELEASE31-AUDIT.md` PRESENT at snapshot (31873 B; script PRESENT
  22313 B, logs count 7, `tmp/phase-release31` absent = lane cleaned) —
  new landed lane since STATUS40 (was ABSENT at STATUS40 freeze);
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1` (G5 GUIDE44+SHAFIX51 subform, counted once);
  uncommitted at HEAD `7e0be3d9` (excluded by PUSH121 bundle).
- `acpi/HANGSYNTH35-AUDIT.md` PRESENT at snapshot (46142 B; script
  PRESENT 25535 B, logs count 6, `tmp/phase-hangsynth35` absent = lane
  cleaned) — now the proper v35 file (was the in-flight v34 header/body
  copy at STATUS40 freeze); `DELTA-ROWS: 2` D35-01/D35-02,
  `READINESS-CHAIN: PASS-L5`, boot-cause NONE; uncommitted at HEAD
  `7e0be3d9`. Folds no gate flip.
- `DEVSESS3-AUDIT.md` PRESENT at snapshot (17802 B; script PRESENT
  4196 B, logs count 6, `tmp/phase-devsess3` absent = lane cleaned) —
  new lane since STATUS40; verdict `SPEC-CURRENT` at HEAD
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (0 stale DEVSESS1 core
  tokens); uncommitted at HEAD `7e0be3d9`. Folds no gate flip.
- `PUSH121-AUDIT.md` PRESENT at snapshot (3240 B; script PRESENT
  9534 B, logs count 3, `tmp/phase-push121` absent = lane cleaned) —
  new lane since STATUS40; lane-start HEAD token `d588535f`,
  commit `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` landed+pushed,
  subject quoted in C1; uncommitted at HEAD `7e0be3d9` (its own audit
  not in its bundle).
- `RELEASE30-AUDIT.md` PRESENT committed @HEAD (31567 B carried;
  script PRESENT 21418 B, logs count 7, `tmp/phase-release30` absent) —
  carried lane, now committed @HEAD via PUSH121 bundle `7e0be3d9`;
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0` (that lane's count).
- `GUIDE44-AUDIT.md` PRESENT committed @HEAD parent chain (6788 B
  carried; script PRESENT 4785 B, logs count 13, `tmp/phase-guide44`
  absent) — PHONE-READY@HEAD blob `bdc8512f…` GUIDE44 form unchanged
  at HEAD `7e0be3d9` (§Git). Folds no gate flip.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS40 claim → current evidence token → verdict)

| # | STATUS40 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d588535f`, full `d588535fab70649c2aecb8de506a7b6cf8a80d44`; parent `7c05f151f2e9d278df7400ed230eb3ccae8faa78`, grandparent `6623a28dc3429570888c9027a68548c1d25acddb`. Subject `work: guide44 phone-ready S1/S2 fold, phoneready2 stale list, release29, hangsynth33, assets33, push119 record`, 13 files changed, 3056 insertions(+), 5 deletions(-). `PUSH120-AUDIT.md` PRESENT; `PUSH119-AUDIT.md` PRESENT committed @HEAD (STATUS40 C1) | HEAD short `7e0be3d9`, full `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (HEADshort-as-found token `7e0be3d9`); parent `d588535fab70649c2aecb8de506a7b6cf8a80d44` (token `d588535f`, STATUS40 HEAD, PUSH121 start), grandparent `7c05f151f2e9d278df7400ed230eb3ccae8faa78` (token `7c05f151`, PUSH120 commit). Subject (quoted): `work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34`, 12 files changed, 3940 insertions(+). Attribution verified: this commit is PUSH121's (PUSH121-AUDIT STEP0 HEAD `d588535f…` match, commit+push section names `7e0be3d9…` exactly, subject as quoted); not PUSH122 (`PUSH122-AUDIT.md` ABSENT at freeze, logs count 0, tmp PRESENT in-flight). One commit landed since STATUS40 freeze: `7e0be3d9` (PUSH121 bundle) before this freeze. `PUSH121-AUDIT.md` PRESENT (3240 B); `PUSH120-AUDIT.md` PRESENT committed @HEAD. `STOCK-READY@HEAD` blob UNCHANGED `a53d838467c59777db39af1beebf2a6fb5510557`, CP-absent tokens still PRESENT @HEAD (count 1 each, §Git). `TEST-GUIDE@HEAD` blob UNCHANGED `0c4f678d3deea7d79aa92280b68e416903f8e75c` (§Git). `PHONE-READY@HEAD` blob UNCHANGED `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form (same blob as STATUS40 HEAD) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (STATUS40 C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS40 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD at STATUS40 snapshot (`d588535fab70649c2aecb8de506a7b6cf8a80d44` both, STATUS40 C3) | `git ls-remote origin HEAD = 7e0be3d9ba2eb95cd1dd5998d82441c3dded0982 HEAD` == local HEAD at freeze (inventory log). Equality relation unchanged; SHA token moved with C1, no divergence | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS40-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE31 G1/G4 device gates remain `BLOCKED-SNAPSHOT` form carried; DEVSESS3 `SPEC-CURRENT` re-validation is spec ready, execution gated user+device, not done; HANGSYNTH35 folds no photo (boot-cause NONE); GUIDE44/PUSH121 fold PHONE-READY words/bundle only, no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS40-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29/STATUS30/STATUS31/STATUS32/STATUS33/STATUS34/STATUS35/STATUS36/STATUS37/STATUS38/STATUS39/STATUS40; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS40-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `9063702528` margin `+1621782528` vs gate `7441920000`, delta `+295063552` vs STATUS39 (`STATUS40-AUDIT.md` C7) | STATUS41 live `9059377152` margin `+1617457152` at 2026-12-12T02:58:12+02:00 snapshot (inventory log; §Disk). STATUS40 `9063702528` / `1621782528` carried; delta `-4325376` vs STATUS40 start. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `d588535f`: `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS40-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at HEAD `7e0be3d9` (PUSH121 bundle does not touch TEST-GUIDE: name-only list §Git), lines at HEAD identical to STATUS40 snapshot (inventory log: 661 lines, `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `FACTOR-CONFLICT` count 0, `8388608` count 3 carried); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS40-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `7e0be3d9` (PUSH121 bundle does not touch PHONE-READY, §Git) — stock-restore step-7 words (supply-source in PHONE-READY, AP meta name on-disk form), not a U-gap row; DEVSESS3 token rows 1-36 MATCH with step-7 context CURRENT (`RUNBOOK-CURRENT` per PHONEREADY3 as quoted there), no U-gap row reopened; SHAFIX51 harness fix only, no U-gap row; PITGATE1/GUIDE42/RELEASE31/STATUS40/WEBPIT3/DEVSESS3/HANGSYNTH35 snapshot tokens likewise fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS40-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE31 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; DEVSESS3/HANGSYNTH35 device-session spec re-validation is not a FLASHDRY G1–G3 closure; WEBSTOCK2/GUIDE43/GUIDE44 stock supply words are not a FLASHDRY closure; SHAFIX51 harness fix is not a FLASHDRY closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE30-AUDIT.md` PRESENT latest landed, gate `CHANGED: 0`; `RELEASE29-AUDIT.md` PRESENT committed @HEAD (`STATUS40-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE31-AUDIT.md` PRESENT at snapshot (31873 B, tmp absent, logs count 7), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (one new G5 subform: GUIDE44 phone-doc fold + SHAFIX51 phoneready2 harness fix, counted once at G5, verdict unchanged — a refinement under an unchanged verdict, not a claim flip); `RELEASE30-AUDIT.md` PRESENT committed @HEAD (31567 B), `BLOCKER-REFINED: 0` that lane's count carried, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`). HANGSYNTH35 proper v35, DEVSESS3, and PUSH121 bundle fold no release-gate verdict. RELEASE31 counts `CHAIN-STATE-CHANGED: 0`. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS40-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS40 carried + live readlink this lane). No fetch verdict since STATUS40 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24/HANGSYNTH27/HANGSYNTH28/HANGSYNTH29/HANGSYNTH30/HANGSYNTH31/HANGSYNTH32/HANGSYNTH33/HANGSYNTH34/HANGSYNTH35-in-flight-copy (`STATUS40-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH34 PRESENT and in proper HANGSYNTH35 PRESENT at snapshot (`DELTA-ROWS: 2`, D35-01/D35-02, boot-cause NONE), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE22/RELEASE23/RELEASE24/RELEASE25/RELEASE26/RELEASE27/RELEASE28/RELEASE29/RELEASE30/RELEASE31 PRESENT (`CHAIN-STATE-CHANGED: 0`). DEVSESS3/SHAFIX51/PITGATE2/PHONEREADY2/GUIDE44/PUSH121 folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS40. L5 PASS-BUILD
(STATUS40) stands; RELEASE31 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; proper HANGSYNTH35
carries the same `PASS-L5` fact (DELTA-ROWS: 2, D35-01 GUIDE44
PHONE-READY S1/S2 fold + D35-02 SHAFIX51 live-guard fix, boot-cause
NONE), succeeding HANGSYNTH34 D34-01 at STATUS40 freeze where only
the v34-copy header was present. Carried superseded label
`READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS40 snapshot (02:56:03, HEAD `d588535f`):
`RELEASE31-AUDIT.md` PRESENT landed (31873 B; script PRESENT 22313 B,
logs count 7, tmp absent; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
`BLOCKER-REFINED: 1` G5-only);
`acpi/HANGSYNTH35-AUDIT.md` PRESENT proper v35 landed (46142 B;
script PRESENT 25535 B, logs count 6, tmp absent; `DELTA-ROWS: 2`
D35-01/D35-02, `READINESS-CHAIN: PASS-L5`, boot-cause NONE;
uncommitted at HEAD);
`DEVSESS3-AUDIT.md` PRESENT landed (17802 B; script PRESENT 4196 B,
logs count 6, tmp absent; `SPEC-CURRENT` 0 stale at HEAD
`d588535f…`; uncommitted at HEAD);
`PUSH121-AUDIT.md` PRESENT (3240 B; script PRESENT 9534 B, logs count 3,
tmp absent; commit `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` landed+
pushed, subject quoted in C1; bundle files in `show --stat`);
`PUSH122-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT,
logs count 0, tmp PRESENT = lane in-flight) — snapshot-or-absent;
`PUSH120-AUDIT.md` PRESENT committed @HEAD (3808 B carried; bundle of
`7e0be3d9`);
`STATUS40-AUDIT.md` PRESENT (49598 B — prior lane, uncommitted at HEAD);
`RELEASE30-AUDIT.md` PRESENT committed @HEAD (31567 B — via PUSH121 bundle);
`STATUS39-AUDIT.md` PRESENT committed @HEAD (46260 B carried).
HEAD moved once and disk flipped among STATUS40 claims (§Delta C1+C7
only, `CHANGED: 2`, `UNCHANGED: 11`).
No gate verdict folded by any sibling (RELEASE31 gate verdicts
unchanged, `BLOCKER-REFINED: 1` G5 words only; HANGSYNTH35 boot-cause
NONE; DEVSESS3 spec-current only; PUSH121 bundle words only, CP/CSC
files still missing).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `7e0be3d9`; HEAD full
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (inventory log), parent
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (token `d588535f`,
  STATUS40 HEAD, PUSH121 lane-start token, subject
  `work: guide44 phone-ready S1/S2 fold, phoneready2 stale list, release29, hangsynth33, assets33, push119 record`,
  13 files changed, 3056 insertions(+), 5 deletions(-)), whose parent is
  `7c05f151f2e9d278df7400ed230eb3ccae8faa78` (token `7c05f151`,
  PUSH120 commit, STATUS40 parent).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34`.
  Bundle = ASSETS34/HEALTH55/PUSH120/RELEASE30/STATUS38/STATUS39 audits
  + their test scripts, 12 files changed, 3940 insertions(+)
  (inventory `show --stat`; PUSH121 derivation: 12 files, 241394 B).
  TEST-GUIDE not in the new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in the new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in the new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  STATUS39 headline HEAD was `d588535fab70649c2aecb8de506a7b6cf8a80d44`
  (STATUS40) — HEAD moved once since (C1 CHANGED). Attribution:
  subjects quoted above; PUSH121-AUDIT commit token
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` matches HEAD (its STEP0
  HEAD was `d588535f…` match). PUSH122 attribution rejected at freeze:
  `PUSH122-AUDIT.md` ABSENT, logs count 0, tmp PRESENT in-flight.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  (inventory log).
- PUSH121 verified: commit `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`
  exists, parent `d588535fab70649c2aecb8de506a7b6cf8a80d44`, subject as above;
  remote matched it at its lane time (PUSH121-AUDIT PRESENT 3240 B, script
  PRESENT 9534 B, logs count 3, tmp absent; `241394` B whitelist,
  12 files, no-force push `d588535..7e0be3d`). Now HEAD — folded at C1.
  PUSH121 exclusions carried: HANGSYNTH34/35 pairs, STATUS40 pair,
  RELEASE31 pair, DEVSESS3 pair all excluded from that bundle
  (uncommitted at HEAD `7e0be3d9`).
- PUSH122 sibling snapshot-or-absent: `PUSH122-AUDIT.md` ABSENT at
  snapshot (audit ABSENT, `scripts/test-push122.py` ABSENT,
  `logs/phase-push122-*` count 0, `tmp/phase-push122` PRESENT =
  in-flight). No PUSH122 verdict folded; HEAD attribution at freeze is
  PUSH121's `7e0be3d9…` (subject quoted C1); a later PUSH122 landing
  is a successor-lane recheck.
- PUSH120 sibling carried: `PUSH120-AUDIT.md` PRESENT committed @HEAD
  (3808 B carried; `scripts/test-push120.py` PRESENT 9859 B;
  `logs/phase-push120-*` count 3 carried; `tmp/phase-push120` absent) —
  was uncommitted at STATUS40 freeze; its commit `d588535f…` is HEAD
  parent, included in the PUSH121 bundle `7e0be3d9`. Audit landing
  folds no claim flip beyond C1.
- RELEASE31 sibling: `RELEASE31-AUDIT.md` PRESENT at snapshot
  (31873 B; `scripts/test-release31.py` PRESENT 22313 B;
  `logs/phase-release31-*` count 7; `tmp/phase-release31` absent) —
  landed since STATUS40 snapshot (ABSENT then),
  `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G5 GUIDE44+
  SHAFIX51 phone-doc/harness subform counted once, not at G7),
  folds no verdict flip (C11).
  Its snapshot HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44` carried.
  Uncommitted at HEAD `7e0be3d9` (excluded by PUSH121).
- RELEASE30 sibling carried: `RELEASE30-AUDIT.md` PRESENT committed
  @HEAD (31567 B carried; `scripts/test-release30.py` PRESENT; logs
  count 7 carried; `tmp/phase-release30` absent) — gate `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 0`, folds no verdict flip (C11).
- RELEASE29 sibling carried: `RELEASE29-AUDIT.md` PRESENT committed
  @HEAD parent chain (33944 B carried; `scripts/test-release29.py` PRESENT; logs
  count carried; `tmp/phase-release29` absent) — gate `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 subform carried, not re-counted.
- HANGSYNTH35 sibling: `acpi/HANGSYNTH35-AUDIT.md` PRESENT proper v35
  at snapshot (46142 B; `scripts/test-hangsynth35.py` PRESENT
  25535 B; `logs/phase-hangsynth35-*` count 6;
  `tmp/phase-hangsynth35` absent = lane cleaned) — was the in-flight
  v34-copy at STATUS40 freeze (42597 B, tmp PRESENT then), now landed
  v35 (`# HANGSYNTH35-AUDIT`, DELTA-ROWS: 2, D35-01/D35-02),
  uncommitted at HEAD `7e0be3d9`;
  `READINESS-CHAIN: PASS-L5`, boot-cause NONE. Folds no verdict flip.
  HANGSYNTH34 carried: PRESENT committed-chain worktree (42597 B),
  `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1`, D34-01; excluded by
  PUSH121, uncommitted at HEAD.
  `acpi/HANGSYNTH33-AUDIT.md` PRESENT committed @HEAD parent chain
  (39475 B carried, PUSH120 bundle) — `DELTA-ROWS: 2`, D33-01/D33-02, no flip.
- DEVSESS3 sibling: `DEVSESS3-AUDIT.md` PRESENT at snapshot (17802 B;
  `scripts/test-devsess3.py` PRESENT 4196 B;
  `logs/phase-devsess3-*` count 6; `tmp/phase-devsess3` absent = lane
  cleaned) — new lane since STATUS40, uncommitted at HEAD `7e0be3d9`
  (excluded by PUSH121); verdict `SPEC-CURRENT` (0 stale DEVSESS1 core
  tokens at HEAD `d588535fab70649c2aecb8de506a7b6cf8a80d44`; only
  `PHONE-READY.md` changed since DEVSESS2 `b604238…`, step 7 only,
  stales no DEVSESS1 token). Folds no gate flip (C4; spec ≠ dump/photo).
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
  per GUIDE44; @HEAD blob `bdc8512f…` unchanged at HEAD `7e0be3d9`);
  S1 supply-source-found + CP/CSC-still-absent tokens at `:51-52`,
  S2 AP form `AP-PRESENT: YES` + `_meta_OS13` meta name + `5853721210` at
  `:48-50`, stale `It is not present locally yet` removed; BOOT gate +
  STOP tokens untouched. Folds no gate flip (C9, §Device-gate item 3).
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `7e0be3d9`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`),
  52 lines @HEAD, `SUPPLY-SOURCE-FOUND` count 1 @HEAD,
  `AP-PRESENT: YES` count 1 @HEAD, `_meta_OS13` count 1 @HEAD,
  `5853721210` count 1 @HEAD, `CP-PRESENT: NO` count 1 @HEAD,
  `It is not present locally yet` count 0 @HEAD (inventory log) —
  YES @HEAD GUIDE44 form (same blob as at STATUS40 HEAD `d588535f`).
  Worktree form at snapshot identical (52 lines, 4724 B, same counts),
  clean vs HEAD. PHONE-READY@HEAD YES folds no flash/release verdict.
- PHONEREADY2 sibling carried: `PHONEREADY2-AUDIT.md` PRESENT committed
  @HEAD parent chain (14801 B carried; script PRESENT (SHAFIX51-fixed form);
  logs count carried) — verdict `RUNBOOK-STALE(list)` at its freeze
  (S1/S2 step-7 only, quoted by HANGSYNTH35 D35-01); GUIDE44 post-dates
  that freeze and its fold is @HEAD parent chain (above) — runbook
  words only, flash STOP unchanged.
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
  committed, blob UNCHANGED at HEAD `7e0be3d9`. `git show HEAD:TEST-GUIDE.md`
  (661 lines) tokens PRESENT — `BOOT_bytes = parsed_int × F` gate,
  `APPLICABLE-4096` `16384×4096=67108864` B vs rejected
  `16384×512=8388608` B, `BOOT_bytes=67108864`, STOP pending dump
  (inventory log); `FACTOR-CONFLICT` count 0 at HEAD;
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS40 HEAD `d588535f`; old blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`
  carried). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS40: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `7e0be3d9`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines @HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD,
  CP-absent token check @HEAD: `CP-PRESENT: NO` count 1 @HEAD,
  `CSC-PRESENT: NO` count 2 @HEAD, `HOME_CSC-PRESENT: NO` count 1
  @HEAD, `slot readiness 2/4` count 1 @HEAD, `WEBSTOCK1` count 1
  @HEAD, `WEBSTOCK2` count 1 @HEAD, `SUPPLY-SOURCE-FOUND` count 1
  @HEAD (inventory log) — YES @HEAD, blob unchanged since STATUS40
  (`a53d838467c59777db39af1beebf2a6fb5510557` both). Worktree form at snapshot identical
  (42 lines, same counts), clean vs HEAD for this file.
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T02:58:12+02:00):
  `STATUS40-AUDIT.md` PRESENT (49598 B) — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `d588535fab70649c2aecb8de506a7b6cf8a80d44`, disk `9063702528`;
  baseline for this delta.
  `RELEASE31-AUDIT.md` PRESENT (31873 B; script PRESENT 22313 B,
  logs count 7, tmp absent) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 1` G5-only new refinement.
  `RELEASE30-AUDIT.md` PRESENT committed @HEAD (31567 B) — `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `BLOCKER-REFINED: 0` that lane's count.
  `RELEASE29-AUDIT.md` PRESENT committed @HEAD parent chain (33944 B carried) — `PASS: 0 BLOCKED: 7`, gate
  `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 words only.
  `acpi/HANGSYNTH35-AUDIT.md` PRESENT proper v35 (46142 B; script PRESENT
  25535 B, logs count 6, tmp absent) — `DELTA-ROWS: 2` D35-01/D35-02,
  `READINESS-CHAIN: PASS-L5`, uncommitted at HEAD.
  `acpi/HANGSYNTH34-AUDIT.md` PRESENT (42597 B carried) — `DELTA-ROWS: 1`,
  `READINESS-CHAIN: PASS-L5`, D34-01, uncommitted at HEAD.
  `DEVSESS3-AUDIT.md` PRESENT (17802 B; script PRESENT 4196 B,
  logs count 6, tmp absent) — `SPEC-CURRENT` 0 stale, uncommitted at HEAD.
  `SHAFIX51-AUDIT.md` PRESENT (6797 B carried; own script ABSENT, logs count 7 carried,
  tmp absent) — phoneready2 live-guard FIXED.
  `GUIDE44-AUDIT.md` PRESENT committed @HEAD parent chain (6788 B carried) — S1/S2 folded in
  `PHONE-READY.md`, 52 lines kept, flash STOP unchanged.
  `PHONEREADY2-AUDIT.md` PRESENT committed @HEAD parent chain (14801 B carried) — `RUNBOOK-STALE(list)` S1/S2 step-7 only at its freeze.
  `PUSH121-AUDIT.md` PRESENT (3240 B) — commit `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` landed @HEAD.
  `PUSH122-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0,
  tmp PRESENT in-flight) — snapshot-or-absent.
  `PUSH120-AUDIT.md` PRESENT committed @HEAD (3808 B carried) — commit `d588535f…` @HEAD parent.
  `PUSH119-AUDIT.md` PRESENT committed @HEAD parent chain (3239 B carried).
  `PUSH118-AUDIT.md` PRESENT committed @HEAD parent chain (5826 B carried).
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
  `scripts/test-status40.py` PRESENT (17398 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS40 § rule carried). Remaining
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
   RELEASE31 device gates G1/G4 remain `BLOCKED-SNAPSHOT` form carried;
   PIT-device absent: no same-session print-pit landed (item 2).
   Photo/PIT-device blockers unchanged by RELEASE31/HANGSYNTH35-v35/
   DEVSESS3/PUSH121 sibling landings (words/harness/bundle only).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!` form;
   head `Heimdall v2.2.2`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   HANGSYNTH35/HANGSYNTH34/DEVSESS3 restate this live (389 B junk, parser rc2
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
   blob `bdc8512f…` unchanged at HEAD `7e0be3d9`, tokens count 1), files
   still absent. RELEASE31 counts that GUIDE44 fold once at G5 with
   SHAFIX51 (not re-counted at G7, already counted in RELEASE28) —
   words only either way.
   SHAFIX51 updates the phoneready2 harness live-guard (`LIVE-GUARD →
   FIXED`) to this GUIDE44 form — harness words only, no file supplied;
   SHAFIX50 likewise fixes the hangsynth30 harness pin to GUIDE43 L40
   — harness words only, no file supplied.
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
presence does not satisfy a real-dir link. STATUS40 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS41 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS40): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH35-AUDIT.md` PRESENT proper v35: `READINESS-CHAIN: PASS-L5`; RELEASE22/RELEASE23/RELEASE24/RELEASE25/RELEASE26/RELEASE27/RELEASE28/RELEASE29/RELEASE30/RELEASE31 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS40,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH35 proper
v35, unchanged fact, D35-01 GUIDE44 fold + D35-02 SHAFIX51 fix,
boot-cause NONE) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE31, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS40 live `9063702528`, margin `+1621782528`;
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
- Live at STATUS41 inventory start: `DF_FREE 9059377152`, margin
  `+1617457152` vs gate `7441920000` at 2026-12-12T02:58:12+02:00
  snapshot (inventory log). Trend vs STATUS40 start:
  `9059377152-9063702528=-4325376` free (delta token `-4325376`).
  Second snapshot at inventory end: `9059045376`, margin `+1617125376`,
  delta vs start `-331776` (volatile within-lane). STATUS35 dip/rebound
  band carried:
  dip `8111595520`, rebound `8804466688`, STATUS35 end `8799911936`
  (df-end log) — volatile across concurrent lanes; snapshot value
  frozen above, not re-asserted live; no STATUS41 consumption
  claimed, no gate verdict rested on a single reading.
  The STATUS40→41 delta `-4325376` folds no growth claim;
  re-measure live before any build.
- RELEASE31/HANGSYNTH35 siblings (disk note there): volatile band at
  their snapshots (`DF_FREE_NOW 8911900672` in HANGSYNTH34/35), same band;
  build-capacity note only, no gate effect.
  New commit landed in window (HEAD `7e0be3d9`), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH35 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS41 snapshot
  2026-12-12T02:58:12+02:00 remaining-hours note: LIVE remaining
  `17.47` h to the fd10 20:26 crossing (`17:28` remaining), `17.48` h
  to the pack10 20:26 crossing (`17:28` remaining), `18.98` h to
  the 21:56 crossing (`18:58` remaining) today 2026-12-12 (+02:00).
  No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE31 landed form, RELEASE30 committed @HEAD)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE31-AUDIT.md` PRESENT
at snapshot (31873 B, uncommitted at HEAD `7e0be3d9`;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` — one new
refinement: GUIDE44 folds PHONEREADY2 S1/S2 into `PHONE-READY.md:48-52`
and SHAFIX51 clears the phoneready2 harness sub-blocker
(`LIVE-GUARD → FIXED`, post-fix PASS 100/0), counted once at G5,
evidence-form words only, both-guides form still unmet;
RELEASE30's `BLOCKER-REFINED: 0` and RELEASE29's `BLOCKER-REFINED: 1`
G5 subform likewise carried, not re-counted). `RELEASE30-AUDIT.md`
PRESENT committed @HEAD, folds nothing new.
SHAFIX49 is
committed at HEAD via parent chain `2bc972ca`: harness subform
repaired and landed, G5 form (edited docs in both guides) still
unmet, verdict unchanged. SHAFIX50 (carried) repairs the
hangsynth30 harness L40 pin to GUIDE43 verbatim — harness subform
only, G5 form still unmet, verdict unchanged (counted once at
RELEASE29 G5). SHAFIX51 repairs the phoneready2 live-guard pins to
GUIDE44 `:48-52` verbatim — harness subform only, verdict unchanged
(counted once at RELEASE31 G5).
`RELEASE29-AUDIT.md` PRESENT committed @HEAD parent chain (33944 B carried) — folds no
gate verdict change; latest landed release form is RELEASE31 above.
`RELEASE28-AUDIT.md` PRESENT carried same `PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 1`;
RELEASE27 carried same with `BLOCKER-REFINED: 0`;
RELEASE26 carried same with `BLOCKER-REFINED: 0`;
RELEASE25 same with `BLOCKER-REFINED: 1`;
RELEASE24 same; RELEASE23 same; RELEASE22 same.
Neither new HEAD (`7e0be3d9`, subject quoted C1) nor `APPLICABLE-4096`
at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44 STOCKZIP1/WEBSTOCK2 fold
(STOCK-READY L40 + PHONE-READY step-7 committed @HEAD parent chain blob `bdc8512f…` for PHONE-READY,
STOCK-READY blob `a53d8384…`, TEST-GUIDE blob unchanged) nor DEVSESS2/DEVSESS3/STOCKSESS2 spec-current nor
proper HANGSYNTH35 nor SHAFIX51/SHAFIX50 harness fixes
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk, PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). HANGSYNTH35 D35-01/D35-02 are boot-cause NONE, gate
effect none; PHONEREADY2 `RUNBOOK-STALE` step-7 words (pre-GUIDE44) fold no verdict;
GUIDE44 S1/S2 fold @HEAD parent chain folds no verdict; STOCKSESS2 `SPEC-CURRENT` folds no gate verdict; WEBSTOCK2/GUIDE43
supply words fold no verdict (G7 refinement words only, counted
once in RELEASE28, not re-counted in HANGSYNTH33/HANGSYNTH34/HANGSYNTH35/RELEASE30/RELEASE31). No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status41.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `7e0be3d9` + full SHA
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` as found, lane-start same
  token (HEAD already `7e0be3d9` at first probe, PUSH122 absent at
  freeze), parent token `d588535f` + full SHA
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (STATUS40 HEAD/PUSH121 start),
  grandparent token `7c05f151` + full SHA
  `7c05f151f2e9d278df7400ed230eb3ccae8faa78` carried,
  PUSH121-AUDIT PRESENT token + PUSH122 ABSENT snapshot token + PUSH120 PRESENT committed token,
  RELEASE31 PRESENT token + `BLOCKER-REFINED: 1`
  G5-only refinement subform, RELEASE30 PRESENT committed token + `BLOCKER-REFINED: 0`
  subform carried, RELEASE29 PRESENT token + `BLOCKER-REFINED: 1`
  G5 subform carried, RELEASE28 PRESENT token,
  HANGSYNTH35 PRESENT proper-v35 token + `DELTA-ROWS: 2` / D35-01 / D35-02 subforms,
  HANGSYNTH34 PRESENT token + `DELTA-ROWS: 1` / D34-01 subform,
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
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `9059377152` / `1617457152` / `-4325376` / `9059045376` / `1617125376` / `-331776` /
  `9063702528` / `1621782528` /
  `8768638976` / `1326718976` /
  `8775995392` / `1334075392` / `9063690240` / `1621770240` /
  `8777355264` / `1335435264` /
  `8786837504` / `1344917504` /
  `8794652672` / `1352732672` /
  `8488845312` / `1046925312` /
  `8796659712` / `1354739712` / `8818298880` / `1376378880` /
  `8832253952` / `1390333952` / `8838713344` / `1396793344` /
  `8842424320` / `1400504320` / `7441920000`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `17.47` / `17.48` / `18.98` / `17:28` / `18:58`,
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
  `7e0be3d9` token,
  `WEBSTOCK2_VERDICT=SUPPLY-SOURCE-FOUND` + `SUPPLY-SOURCE-FOUND` +
  exact CP/CSC/HOME_CSC filenames,
  `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`,
  `slot readiness 2/4`,
  `BLOCKER-REFINED: 1`, `BLOCKER-REFINED: 0`,
  `CHANGED: 0`, `UNCHANGED: 7`,
  `DELTA-ROWS: 2`, `DELTA-ROWS: 1`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`, `D35-01`, `D35-02`, `D34-01`, `D33-01`, `D33-02`,
  `RUNBOOK-STALE(list)`, `RUNBOOK-CURRENT`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `a53d838467c59777db39af1beebf2a6fb5510557`,
  `8cf0ab8693b3a89357ec175f427c8f63dba4ce9a`,
  `bdc8512f8e3482f7e1c735caa514d038946376c6`,
  `60e559315bb38c9684d2e0e8a717f781e1b59ab4`,
  `TEST-GUIDE@HEAD`, `STOCK-READY@HEAD`, `PHONE-READY@HEAD`,
  `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T02:58:12+02:00`), named-source tokens per
  source file (STATUS40, RELEASE31, RELEASE30, RELEASE29, HANGSYNTH35-proper-v35, HANGSYNTH34, DEVSESS3,
  SHAFIX51, GUIDE44, PHONEREADY2, PUSH121, PUSH120, PUSH119, SHAFIX50, GUIDE43, WEBSTOCK2, STOCKSESS2, STOCKSESS1,
  PUSH118, DEVSESS2, STOCKZIP1, WEBSTOCK1, PITGATE1, TEST-GUIDE gate,
  FD12BUILD, PIT-AUDIT, STOCK-READY worktree, PHONE-READY GUIDE44 form) and the ≤200KB size guard
  per named source (oversize ⇒ size recorded + skip-with-token, token
  check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order + CP/CSC token,
  PHONE-READY GUIDE44 S1/S2 tokens asserted live (52 lines,
  `SUPPLY-SOURCE-FOUND`, `AP-PRESENT: YES`, `_meta_OS13`, stale absent),
  Downloads CP/CSC DXB1 count 0 asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight/uncommitted lanes RELEASE31/HANGSYNTH35/DEVSESS3/PUSH121/PUSH122;
  HEAD/remote/TEST-GUIDE@HEAD/STOCK-READY@HEAD/PHONE-READY@HEAD
  printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status41/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status41/` removed at lane end, verified absent.
  Logs: `logs/phase-status41-*.log`.
  Deliverables only: `STATUS41-AUDIT.md`, `scripts/test-status41.py`,
  `logs/phase-status41-*.log`.
