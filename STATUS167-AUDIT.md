# STATUS167-AUDIT — status delta since STATUS166 (report only)

Lane STATUS167. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status167/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status167-*.log`. Harness: `scripts/test-status167.py`.

Inventory snapshot `logs/phase-status167-inventory.log`, snapshot
2026-12-12T08:50:09.250793+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T08:50:09.983184+02:00. STATUS166 snapshot carried was
2026-12-12T08:47:43.093749+02:00 (end 2026-12-12T08:47:43.743766+02:00).
Concurrent siblings at freeze:

- HEAD is commit `45cb09838371c3630578f654411dc52fe5c5a62e` (full
  `45cb09838371c3630578f654411dc52fe5c5a62e`, HEADshort-as-found token
  `45cb0983`, short token `45cb098` — token form as found `45cb0983`, plus
  brief-expected full token `45cb09838371c3630578f654411dc52fe5c5a62e` for PUSH259 landed HEAD (token form as found `45cb0983`), plus STATUS166 HEAD
  token `15b63f70`);
  parent `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`, short
  token `15b63f7` — token form as found `15b63f70`). One commit landed
  since STATUS166 freeze: HEAD changed
  `15b63f7062dd51c688103bc94a31935d64574298` → `45cb09838371c3630578f654411dc52fe5c5a62e`
  (HEAD subject
  `work: push258 record, status165, release159, health185, assets172, tmpimage160`,
  12 files changed, 2437 insertions(+)).
- `STATUS166-AUDIT.md` PRESENT settled at snapshot (43548 B, 425 lines; script
  `scripts/test-status166.py` PRESENT 15299 B at snapshot, logs count 5,
  `tmp/phase-status166` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7535403008` start / `7535390720` end there.
- `RELEASE184-AUDIT.md` PRESENT at snapshot (30738 B, 165 lines; script `scripts/test-release184.py` PRESENT 15962 B at snapshot, logs count 5,
  `tmp/phase-release184` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; folds no gate flip.
- `acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot (115326 B, 508 lines; script `scripts/test-hangsynth151.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-hangsynth151` ABSENT-at-snapshot-no = PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT in-flight at snapshot re script/logs/tmp; `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `PHONEREADY37-AUDIT.md` PRESENT at snapshot (12446 B, 154 lines; script `scripts/test-phoneready37.py` ABSENT at snapshot, logs count 2,
  `tmp/phase-phoneready37` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT in-flight at snapshot re script; folds no gate flip.
- `PUSH259-AUDIT.md` PRESENT settled at snapshot (4124 B, 50 lines; script `scripts/test-push259.py` PRESENT 10470 B at snapshot, logs count 6,
  `tmp/phase-push259` ABSENT = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot, landed commit is HEAD at snapshot;
  brief-expected HEAD token `45cb0983` (token `45cb0983`, short token `45cb098` — token form as found `45cb0983`) —
  brief-expected for PUSH259 landed HEAD `45cb09838371c3630578f654411dc52fe5c5a62e` (expected token form as found `45cb0983`), HEAD at snapshot `45cb09838371c3630578f654411dc52fe5c5a62e` (token `45cb0983`); full as found governs; folds no gate flip.
- `PUSH260-AUDIT.md` ABSENT at snapshot (script `scripts/test-push260.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-push260` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot, not landed at snapshot; HEAD actual governs via rev-parse.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS166 claim → current evidence token → verdict)

| # | STATUS166 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `15b63f7`, full `15b63f7062dd51c688103bc94a31935d64574298` (HEADshort-as-found token `15b63f70`, short token `15b63f7` — token form as found `15b63f70`); parent `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`, short token `284f6d2` — token form as found `284f6d29`) (`STATUS166-AUDIT.md` C1) | HEAD short `45cb098`, full `45cb09838371c3630578f654411dc52fe5c5a62e` (HEADshort-as-found token `45cb0983`, short token `45cb098` — token form as found `45cb0983`, plus brief-expected full token `45cb09838371c3630578f654411dc52fe5c5a62e` for PUSH259 landed HEAD, token form as found `45cb0983`, plus STATUS166 HEAD token `15b63f70`); parent `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`, short token `15b63f7` — token form as found `15b63f70`), grandparent `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`, short token `284f6d2` — token form as found `284f6d29`), ancestor `602e99cc7348bc19f929ecffda51e51e50c3ee0b` (token `602e99cc`, short token `602e99c` — token form as found `602e99cc`), ancestor `627871049c702d252f444767e810e6df7c1eb1ca` (token `62787104`, short token `6278710` — token form as found `62787104`), ancestor `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` (token `f5e76ef2`, short token `f5e76ef` — token form as found `f5e76ef2`), ancestor `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` (token `8c4651fc`, short token `8c4651f` — token form as found `8c4651fc`), ancestor `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` (token `8cedc7c2`, short token `8cedc7c` — token form as found `8cedc7c2`), ancestor `21bbaf8a2caf9f324c745787262741a194301691` (token `21bbaf8a`, short token `21bbaf8` — token form as found `21bbaf8a`). One commit landed since STATUS166 freeze (HEAD now `45cb09838371c3630578f654411dc52fe5c5a62e`; PUSH259 commit landed/pushed `15b63f7..45cb098`). HEAD subject (quoted): `work: push258 record, status165, release159, health185, assets172, tmpimage160`, 12 files changed, 2437 insertions(+). Parent subject: `work: push257 record, status164, release158, health184, assets171, tmpimage159`, 12 files changed, 2427 insertions(+). `STATUS166-AUDIT.md` PRESENT settled at snapshot, absent from HEAD tree; `RELEASE184-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot in-flight re script/logs/tmp; `PHONEREADY37-AUDIT.md` PRESENT at snapshot in-flight re script; `PUSH259-AUDIT.md` PRESENT settled at snapshot (brief-expected HEAD token `45cb0983` — brief-expected for PUSH259 landed HEAD, token form as found `45cb0983`, full as found governs), absent from HEAD tree; `PUSH260-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS166-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS166 carried) | UNCHANGED |
| C3 | Remote equality at STATUS166 snapshot: `git ls-remote origin HEAD = 15b63f7062dd51c688103bc94a31935d64574298` == local HEAD `15b63f7062dd51c688103bc94a31935d64574298`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS166-AUDIT.md` C3) | Equality still holds at STATUS167 snapshot: `ls-remote origin HEAD = 45cb09838371c3630578f654411dc52fe5c5a62e` == local HEAD full SHA `45cb09838371c3630578f654411dc52fe5c5a62e` at snapshot 2026-12-12T08:50:09.250793+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value itself moved token `45cb0983`, C1). Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS166-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE184 PRESENT at snapshot folds no photo; HANGSYNTH151 PRESENT at snapshot folds no photo; PHONEREADY37 PRESENT at snapshot folds no photo; PUSH259 PRESENT settled at snapshot folds no photo; PHOTOREC34 PRESENT settled folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS166-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS166; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS166-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7535403008` margin `+93483008` vs gate `7441920000`, start `7535403008` end `7535390720`, within-lane `-12288`; delta vs STATUS165 start `-5468160` (`STATUS166-AUDIT.md` C7) | STATUS167 live `7529488384` margin `+87568384` at 2026-12-12T08:50:09.250793+02:00 snapshot (inventory log; §Disk). STATUS166 `7535403008` / `93483008` start and `7535390720` / `93470720` end carried; delta `-5914624` vs STATUS166 start and `-5902336` vs STATUS166 end (start-vs-end form). End `7529365504` margin `+87445504`, within-lane `-122880`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS166-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e` identical to STATUS166 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS166 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE184 PRESENT at snapshot folds no flash GO; HANGSYNTH151 PRESENT at snapshot folds no flash GO (`Flash STOP unchanged` there); PHONEREADY37 PRESENT at snapshot folds no flash GO; PUSH259 PRESENT settled at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS166-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e` (no new bundle, §Git); RELEASE184 PRESENT at snapshot supplies no U-gap reopening (`RUNBOOK-CURRENT`, `STALE: 0` there as found, 115326 B HANGSYNTH151 carried); HANGSYNTH151 PRESENT at snapshot supplies no U-gap reopening; PHONEREADY37 PRESENT at snapshot supplies no U-gap reopening; PITGATE34 PRESENT settled supplies no U-gap reopening; PUSH259 PRESENT settled at snapshot supplies no U-gap reopening; PHOTOREC34 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS166-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE184 PRESENT at snapshot supplies none; HANGSYNTH151 PRESENT at snapshot supplies none; PHONEREADY37 PRESENT at snapshot supplies none; PHOTOREC34 PRESENT settled supplies none; PUSH259 PRESENT settled at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE183-AUDIT.md` sibling snapshot-or-absent in STATUS166 was PRESENT in-flight at snapshot (`STATUS166-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE184-AUDIT.md` PRESENT at snapshot (30738 B, 165 lines, script `scripts/test-release184.py` PRESENT 15962 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. `RELEASE183-AUDIT.md` PRESENT settled carried. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS166-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS166 carried + live readlink this lane). No fetch verdict since STATUS166 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH150 lineage (`STATUS166-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH150-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE184 PRESENT at snapshot. PHONEREADY37 PRESENT at snapshot folds no chain flip; PUSH259 PRESENT settled at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS166 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS166) stands; RELEASE184 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH151 PRESENT at snapshot
the same `PASS-L5` fact. PHONEREADY37 PRESENT at snapshot and
PUSH259 PRESENT settled fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS166 snapshot (2026-12-12T08:47:43.093749+02:00, HEAD `15b63f7062dd51c688103bc94a31935d64574298`):
`STATUS166-AUDIT.md` PRESENT settled at snapshot (43548 B, 425 lines; script PRESENT 15299 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7535403008` start / `7535390720` end there);
`RELEASE184-AUDIT.md` PRESENT at snapshot (30738 B, 165 lines; script PRESENT 15962 B, logs count 5, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot (115326 B, 508 lines; script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD tree; folds no gate flip);
`PHONEREADY37-AUDIT.md` PRESENT at snapshot (12446 B, 154 lines; script ABSENT at snapshot, logs count 2, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`PUSH259-AUDIT.md` PRESENT settled at snapshot (4124 B, 50 lines; script PRESENT 10470 B, logs count 6, tmp ABSENT;
absent from HEAD tree; brief-expected HEAD token `45cb0983` — token form as found `45cb0983` for PUSH259 landed HEAD, full as found governs, HEAD moved; folds no gate flip);
`PUSH260-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0, tmp ABSENT; absent from HEAD tree; folds no gate flip).
HEAD moved since STATUS166 snapshot (`15b63f7062dd51c688103bc94a31935d64574298` → `45cb09838371c3630578f654411dc52fe5c5a62e`),
remote value moved with HEAD (remote `45cb09838371c3630578f654411dc52fe5c5a62e` == local `45cb09838371c3630578f654411dc52fe5c5a62e`, `0 0` at same HEAD, C3 verdict UNCHANGED),
and the disk value moved among STATUS166 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE184 folds none; HANGSYNTH151-at-snapshot folds none; PHONEREADY37-at-snapshot folds none;
PUSH259-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `45cb098`; HEADshort token `45cb0983`; HEAD full
  `45cb09838371c3630578f654411dc52fe5c5a62e` (inventory log), parent
  `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70` — token form as found `15b63f70`,
  short token `15b63f7`, subject
  `work: push257 record, status164, release158, health184, assets171, tmpimage159`),
  whose parent is
  `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`,
  short token `284f6d2`, subject `work: push256 record, status163, release157, health183, assets170, tmpimage158`),
  whose parent is
  `602e99cc7348bc19f929ecffda51e51e50c3ee0b` (token `602e99cc`,
  short token `602e99c`, subject `work: push255 record, status162, release156, health182, assets169, tmpimage157`).
  HEAD subject (quoted verbatim from `git log`):
  `work: push258 record, status165, release159, health185, assets172, tmpimage160`.
  Bundle = ASSETS172/HEALTH185/PUSH258/RELEASE159/STATUS165/TMPIMAGE160 audits + scripts (12 files changed, 2437 insertions(+))
  (inventory `show --stat`). `RELEASE184-AUDIT.md` /
  `acpi/HANGSYNTH151-AUDIT.md` /
  `PHONEREADY37-AUDIT.md` /
  `PUSH259-AUDIT.md` /
  `PUSH260-AUDIT.md` /
  `STATUS167-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree; STATUS165 + PUSH258 ARE in HEAD tree via this commit subject bundle files).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS166 headline HEAD was `15b63f7062dd51c688103bc94a31935d64574298`
  — HEAD moved since (C1 CHANGED). PUSH259 audit PRESENT settled at snapshot — brief-expected HEAD token `45cb0983` for PUSH259 landed HEAD, token form as found `45cb0983`, full as found governs; PUSH259 lane commit is HEAD at snapshot `45cb09838371c3630578f654411dc52fe5c5a62e` token `45cb0983`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 45cb09838371c3630578f654411dc52fe5c5a62e`
  == local HEAD full SHA `45cb09838371c3630578f654411dc52fe5c5a62e` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `45cb0983`;
  remote value moved with HEAD).
- STATUS166 sibling snapshot-or-absent PRESENT settled:
  `STATUS166-AUDIT.md` PRESENT at snapshot (43548 B, 425 lines; script `scripts/test-status166.py` PRESENT 15299 B at snapshot;
  `logs/phase-status166-*` count 5 at snapshot;
  `tmp/phase-status166` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7535403008` start / `7535390720` end there. Folds no gate flip.
- RELEASE184 sibling snapshot-or-absent PRESENT:
  `RELEASE184-AUDIT.md` PRESENT at snapshot (30738 B, 165 lines; script `scripts/test-release184.py` PRESENT 15962 B at snapshot;
  `logs/phase-release184-*` count 5 at snapshot;
  `tmp/phase-release184` ABSENT at snapshot; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- HANGSYNTH151 sibling snapshot-or-absent PRESENT in-flight re script/logs/tmp:
  `acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot (115326 B, 508 lines; script `scripts/test-hangsynth151.py` ABSENT at snapshot;
  `logs/phase-hangsynth151-*` count 1 at snapshot;
  `tmp/phase-hangsynth151` PRESENT at snapshot; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged` there as found. Folds no gate flip.
- PHONEREADY37 sibling snapshot-or-absent PRESENT in-flight re script:
  `PHONEREADY37-AUDIT.md` PRESENT at snapshot (12446 B, 154 lines; script `scripts/test-phoneready37.py` ABSENT at snapshot;
  `logs/phase-phoneready37-*` count 2 at snapshot;
  `tmp/phase-phoneready37` ABSENT at snapshot; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`) — folds no gate flip.
- PUSH259 sibling snapshot-or-absent PRESENT settled:
  `PUSH259-AUDIT.md` PRESENT at snapshot (4124 B, 50 lines; script `scripts/test-push259.py` PRESENT 10470 B at snapshot;
  `logs/phase-push259-*` count 6 at snapshot;
  `tmp/phase-push259` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`) — brief-expected HEAD token `45cb0983` expected for PUSH259 landed HEAD (brief, token form as found `45cb0983`, brief-expected full `45cb09838371c3630578f654411dc52fe5c5a62e`), HEAD at snapshot same token `45cb0983`; supplies no gate flip.
- PUSH260 sibling snapshot-or-absent ABSENT:
  `PUSH260-AUDIT.md` ABSENT at snapshot (script `scripts/test-push260.py` ABSENT at snapshot;
  `logs/phase-push260-*` count 0 at snapshot;
  `tmp/phase-push260` ABSENT at snapshot; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`). Folds no gate flip.
- PUSH258 sibling snapshot-or-absent PRESENT settled carried:
  `PUSH258-AUDIT.md` PRESENT at snapshot (4169 B, 50 lines; script `scripts/test-push258.py` PRESENT 10448 B at snapshot;
  `logs/phase-push258-*` count 6 at snapshot;
  `tmp/phase-push258` ABSENT at snapshot = lane cleaned; PRESENT in HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`). Folds no gate flip.
- PITGATE34 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE34-AUDIT.md` PRESENT at snapshot (8884 B, 179 lines; script `scripts/test-pitgate34.py` PRESENT 7735 B at snapshot;
  `logs/phase-pitgate34-*` count 6 at snapshot;
  `tmp/phase-pitgate34` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`) — `BOOT-SIZE-NOT-FOUND`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS166). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS166). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `45cb09838371c3630578f654411dc52fe5c5a62e` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS166 HEAD `15b63f7062dd51c688103bc94a31935d64574298`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS166 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS166. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS166 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS36/DEVSESS35 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `45cb0983` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE184 PRESENT at snapshot folds no photo; HANGSYNTH151 PRESENT at snapshot folds no photo; PHONEREADY37 PRESENT at snapshot folds no photo; PUSH259 PRESENT settled at snapshot folds no photo; PHOTOREC34 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE184/HANGSYNTH151-at-snapshot/PHONEREADY37-at-snapshot/PUSH259-settled
   sibling landings (words/harness/bundle only).
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks, `mtime_ns=1797012606081462440`), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!` form;
   head `Heimdall v2.2.2`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse — spec ready, execution gated user+device, no dump landed.
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed.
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
   (live Downloads CP/CSC DXB1 count 0 this lane, harness live).
   Slot-order proven at STOCK-READY (`SLOT-ORDER-PROVEN` count 1 live there) folds no supply change.
   RELEASE184 PRESENT at snapshot folds no supply change; HANGSYNTH151 PRESENT at snapshot supplies no supply change; PHONEREADY37 PRESENT at snapshot folds no supply change; PUSH259 PRESENT settled at snapshot folds no supply change.
   Those folds are committed @HEAD / in parent chain blobs unchanged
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
   `CP/CSC user-supply-needed`; blocker `CP/CSC missing (source found)`).
   Slot-order proven ≠ files present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS166 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS167 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS166 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS166 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE184 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS166,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE184 PRESENT at snapshot, carried). PHONEREADY37 PRESENT at snapshot and PUSH259 PRESENT settled fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS166 live `7535403008`, margin `+93483008`;
  STATUS166 end `7535390720`, margin `+93470720`;
  STATUS165 live `7540871168`, margin `+98951168`;
  STATUS164 live `7554179072`, margin `+112259072`;
  STATUS164 end `7554048000`, margin `+112128000`;
  STATUS163 live `7552606208`, margin `+110686208`;
  STATUS162 live `7567466496`, margin `+125546496`;
  STATUS161 live `7573659648`, margin `+131739648`;
  gate `7441920000`.
  delta STATUS167-start vs STATUS166-start `-5914624`, STATUS167-start vs STATUS166-end `-5902336`, STATUS167-end vs STATUS166-start `-6037504`, STATUS167-end vs STATUS166-end `-6025216`, STATUS167 within-lane end-vs-start `-122880`, STATUS166 within-lane end-vs-start `-12288`, STATUS165 within-lane end-vs-start `-86016`.
  (older carried values via STATUS166 §Disk, not re-counted here.)
- Live at STATUS167 inventory start: `DF_FREE 7529488384`, margin
  `+87568384` vs gate `7441920000` at 2026-12-12T08:50:09.250793+02:00
  snapshot (inventory log). Trend vs STATUS166 start:
  `7529488384-7535403008=-5914624` free (delta token `-5914624`).
  Second snapshot at inventory end: `7529365504`, margin `+87445504`
  at 2026-12-12T08:50:09.983184+02:00,
  delta vs start `-122880` (volatile within-lane, concurrent lanes),
  delta vs STATUS166 start `-6037504`, delta vs STATUS166 end `-6025216`,
  start delta vs STATUS166 end `-5902336`. STATUS166 within-lane carried:
  end vs start `-12288`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS167
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS166→167 delta `-5914624` folds no growth claim;
  re-measure live before any build. Margin shrank from STATUS166 `+93483008` to `+87568384` — watch gate `7441920000`.
- RELEASE184/HANGSYNTH151-at-snapshot/PHONEREADY37-at-snapshot/PUSH259-settled siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `15b63f7062dd51c688103bc94a31935d64574298` → `45cb09838371c3630578f654411dc52fe5c5a62e`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS167 snapshot
  2026-12-12T08:50:09.250793+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `11.61` h to the fd10 20:26 crossing (`11:36` remaining, 41787 s),
  `11.61` h to the pack10 20:26 crossing (`11:36` remaining, 41801 s),
  `13.11` h to the 21:56 crossing (`13:06` remaining, 47202 s)
  today 2026-12-12 (+02:00). STATUS166 carried remaining tokens:
  `11.65` / `13.15` / `11:38` / `11:39` / `13:09` / `41933` / `41947` / `47348`. STATUS165 carried remaining tokens:
  `11.69` / `13.19` / `11:41` / `13:11` / `42083` / `42097` / `47498`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE184 PRESENT at snapshot / HANGSYNTH151 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE184-AUDIT.md` PRESENT at snapshot (30738 B, 165 lines, script `scripts/test-release184.py` PRESENT 15962 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip).
`RELEASE183-AUDIT.md` PRESENT settled carried (audit PRESENT 30738 B, script `scripts/test-release183.py` PRESENT 16306 B at snapshot, logs count 4, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH151-AUDIT.md` PRESENT at snapshot (audit PRESENT 115326 B, script `scripts/test-hangsynth151.py` ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY37-AUDIT.md` PRESENT at snapshot (script ABSENT at snapshot, logs count 2, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH259-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 4124 B, script `scripts/test-push259.py` PRESENT 10470 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC34-AUDIT.md` PRESENT settled (audit PRESENT 12441 B, script `scripts/test-photorec34.py` PRESENT 7446 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH258-AUDIT.md` PRESENT settled (audit PRESENT 4169 B, script `scripts/test-push258.py` PRESENT 10448 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD tree) folds none.
`STATUS166-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 43548 B, script PRESENT 15299 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`45cb09838371c3630578f654411dc52fe5c5a62e`, subject quoted C1, moved since STATUS166) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE184 PRESENT at snapshot nor
RELEASE183 PRESENT settled carried nor
HANGSYNTH151 PRESENT at snapshot nor PHONEREADY37 PRESENT at snapshot nor
PHOTOREC34 PRESENT settled nor
PUSH258 PRESENT settled nor PUSH259 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status167.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `45cb0983` + short token `45cb098`
  + full SHA `45cb09838371c3630578f654411dc52fe5c5a62e` as found, token form as found `45cb0983` + parent token `15b63f70` — token form as found `15b63f70` — + short token `15b63f7` (token form as found `15b63f70`) + full SHA
  `15b63f7062dd51c688103bc94a31935d64574298`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 45cb09838371c3630578f654411dc52fe5c5a62e` == HEAD `45cb09838371c3630578f654411dc52fe5c5a62e`, `0 0`, equality verdict unchanged),
  disk tokens `7529488384` / `87568384` / `7529365504` / `87445504` / `-5914624` / `-5902336` / `-6037504` / `-6025216` / `-122880` / `-12288` / `-86016` / `7535403008` / `93483008` / `7535390720` / `93470720` / `7540871168` / `98951168` / `7554179072` / `112259072` / `7554048000` / `112128000` / `7552606208` / `110686208` / `7567466496` / `125546496` / `7573659648` / `131739648` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `11.61` / `13.11` / `11:36` / `13:06` / `41787` / `41801` / `47202` / `11.65` / `13.15` / `11:38` / `11:39` / `13:09` / `41933` / `41947` / `47348` / `11.69` / `13.19` / `11:41` / `13:11` / `42083` / `42097` / `47498`,
  snapshot time `2026-12-12T08:50:09.250793+02:00` / `2026-12-12T08:50:09.983184+02:00` / `2026-12-12T08:47:43.093749+02:00` / `2026-12-12T08:47:43.743766+02:00`), named-source tokens per
  source file (STATUS166, RELEASE184 settled, RELEASE183 settled, HANGSYNTH151 at-snapshot, PUSH259 settled, PUSH258 settled, PHOTOREC34 settled, PHONEREADY37 at-snapshot, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE184, HANGSYNTH151, PHONEREADY37, PUSH260), not asserted live beyond named-source stable tokens.
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only; PIT gate
  stat/`Entry #` count, TEST-GUIDE gate token, STOCK-READY slot-order
  + CP/CSC token, PHONE-READY GUIDE44 tokens asserted live
  (52 lines), BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  BOOT gate line `:63`, stale absent tokens absent), OUTCOME GUIDE46
  tokens asserted live (189 lines, `DECISION-ROWS: 27`, `67108864` 0),
  PHOTO gates asserted live (48 lines, 0 `67108864`),
  Downloads CP/CSC DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes;
  sibling audit presence snapshot-only for volatile items, stable named-source tokens asserted).
- Seed `--seed`: copies this audit to `tmp/phase-status167/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness; inventory.py in scratch is removed only at seed cleanup, harness seed run uses its own scratch removal after the inventory log is captured).
- Pass: `nice -n 10 python3 scripts/test-status167.py` rc0
  `RESULT PASS` (`logs/phase-status167-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status167.py --seed` rc1
  FAIL on flipped token (`logs/phase-status167-seed.log`).
- Cleanup: `tmp/phase-status167/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status167-pass-postclean.log`,
  `logs/phase-status167-cleanup.log`).
