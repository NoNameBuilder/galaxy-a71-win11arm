# STATUS172-AUDIT — status delta since STATUS171 (report only)

Lane STATUS172. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status172/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status172-*.log`. Harness: `scripts/test-status172.py`.

Inventory snapshot `logs/phase-status172-inventory.log`, snapshot
2026-12-12T09:03:39.142502+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T09:03:39.976824+02:00. STATUS171 snapshot carried was
2026-12-12T09:00:04.842393+02:00 (end 2026-12-12T09:00:05.673596+02:00).
Concurrent siblings at freeze:

- HEAD is commit `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (full
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, HEADshort-as-found token
  `f84f38cf`, short token `f84f38c` — token form as found `f84f38cf`, plus
  STATUS171 HEAD token `c2f0b33f` (token form as found `c2f0b33f`, plus
  brief-expected PUSH263-landing token `9e99e450` — brief-expected HEAD token `9e99e450` for PUSH263 landing, token form as found `9e99e450`, full as found governs));
  parent `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450`, short
  token `9e99e45` — token form as found `9e99e450`). Two commits landed
  since STATUS171 freeze: HEAD changed
  `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` → `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` → `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`
  (PUSH263 landed; HEAD subject
  `work: push263 record, status170, release164, health190, assets177, tmpimage165`,
  12 files changed, 2402 insertions(+)).
- `STATUS171-AUDIT.md` PRESENT settled at snapshot (49790 B, 467 lines; script
  `scripts/test-status171.py` PRESENT 18055 B at snapshot, logs count 5,
  `tmp/phase-status171` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7493537792` start / `7493541888` end there.
- `RELEASE191-AUDIT.md` ABSENT at snapshot (script `scripts/test-release191.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-release191` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot, not landed at snapshot; folds no gate flip.
- `acpi/HANGSYNTH155-AUDIT.md` PRESENT at snapshot in-flight re logs/tmp (55015 B, 209 lines; script `scripts/test-hangsynth155.py` PRESENT 11080 B at snapshot, logs count 1,
  `tmp/phase-hangsynth155` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot in-flight re logs/tmp; folds no gate flip.
- `STOCKREADY41-AUDIT.md` PRESENT settled at snapshot (10772 B, 144 lines; script `scripts/test-stockready41.py` PRESENT 10181 B at snapshot, logs count 6,
  `tmp/phase-stockready41` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; folds no gate flip, `SLOT-ORDER-PROVEN` there as found.
- `PUSH264-AUDIT.md` PRESENT settled at snapshot (4155 B, 50 lines; script `scripts/test-push264.py` PRESENT 10490 B at snapshot, logs count 6,
  `tmp/phase-push264` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; HEAD actual governs via rev-parse.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS171 claim → current evidence token → verdict)

| # | STATUS171 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `c2f0b33`, full `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (HEADshort-as-found token `c2f0b33f`, short token `c2f0b33` — token form as found `c2f0b33f`); parent `0a1a50d0490fe816f3232a587f84af70e4927d56` (token `0a1a50d0`, short token `0a1a50d` — token form as found `0a1a50d0`) (`STATUS171-AUDIT.md` C1) | HEAD short `f84f38c`, full `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (HEADshort-as-found token `f84f38cf`, short token `f84f38c` — token form as found `f84f38cf`, plus STATUS171 HEAD token `c2f0b33f`, token form as found `c2f0b33f`, plus brief-expected PUSH263-landing token `9e99e450` — brief-expected HEAD token `9e99e450`, token form as found `9e99e450`); parent `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450`, short token `9e99e45` — token form as found `9e99e450`), grandparent `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token `c2f0b33f`, short token `c2f0b33` — token form as found `c2f0b33f`), ancestor `0a1a50d0490fe816f3232a587f84af70e4927d56` (token `0a1a50d0`, short token `0a1a50d` — token form as found `0a1a50d0`), ancestor `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token `fc7953ca`, short token `fc7953c` — token form as found `fc7953ca`), ancestor `45cb09838371c3630578f654411dc52fe5c5a62e` (token `45cb0983`, short token `45cb098` — token form as found `45cb0983`), ancestor `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`, short token `15b63f7` — token form as found `15b63f70`), ancestor `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`, short token `284f6d2` — token form as found `284f6d29`), ancestor `602e99cc7348bc19f929ecffda51e51e50c3ee0b` (token `602e99cc`, short token `602e99c` — token form as found `602e99cc`), ancestor `627871049c702d252f444767e810e6df7c1eb1ca` (token `62787104`, short token `6278710` — token form as found `62787104`), ancestor `f5e76ef2ff62d4b93269f930b0fccdd2c9c91ba2` (token `f5e76ef2`, short token `f5e76ef` — token form as found `f5e76ef2`), ancestor `8c4651fc5e7d3dca37d0f4d139cf042f42ae9ea4` (token `8c4651fc`, short token `8c4651f` — token form as found `8c4651fc`), ancestor `8cedc7c2b622812724b135cfc5d0c3a45fc6dd5e` (token `8cedc7c2`, short token `8cedc7c` — token form as found `8cedc7c2`), ancestor `21bbaf8a2caf9f324c745787262741a194301691` (token `21bbaf8a`, short token `21bbaf8` — token form as found `21bbaf8a`). Two commits landed since STATUS171 freeze (HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` → `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` → `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`; PUSH263 landed as HEAD). HEAD subject (quoted): `work: push263 record, status170, release164, health190, assets177, tmpimage165`, 12 files changed, 2402 insertions(+). Parent subject: `work: push262 record, status169, release163, health189, assets176, tmpimage164`, 12 files changed, 2530 insertions(+). `STATUS171-AUDIT.md` PRESENT settled at snapshot, absent from HEAD tree; `RELEASE191-AUDIT.md` ABSENT at snapshot; `acpi/HANGSYNTH155-AUDIT.md` PRESENT at snapshot in-flight re logs/tmp; `STOCKREADY41-AUDIT.md` PRESENT settled at snapshot; `PUSH264-AUDIT.md` PRESENT settled at snapshot; `PUSH263-AUDIT.md` PRESENT settled at snapshot (PUSH263 landed HEAD token `f84f38cf` — token form as found `f84f38cf`, full as found governs), absent from HEAD tree (its commit is HEAD); `PUSH262-AUDIT.md` PRESENT settled at snapshot carried, PRESENT in HEAD tree. Living-doc blobs UNCHANGED at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS171-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS171 carried) | UNCHANGED |
| C3 | Remote equality at STATUS171 snapshot: `git ls-remote origin HEAD = c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` == local HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS171-AUDIT.md` C3) | Equality still holds at STATUS172 snapshot: `ls-remote origin HEAD = f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` == local HEAD full SHA `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` at snapshot 2026-12-12T09:03:39.142502+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value itself moved token `f84f38cf`, C1; remote value moved with HEAD, verdict UNCHANGED per STATUS171 precedent). Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS171-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE191 ABSENT at snapshot folds no photo; HANGSYNTH155 PRESENT at snapshot in-flight re logs/tmp folds no photo (`PHOTO-CURRENT` there, form revalidation only); STOCKREADY41 PRESENT settled at snapshot folds no photo; PUSH264 PRESENT settled at snapshot folds no photo; PUSH263 PRESENT settled folds no photo; PHOTOREC36 PRESENT settled folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS171-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS171; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS171-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7493537792` margin `+51617792` vs gate `7441920000`, start `7493537792` end `7493541888`, within-lane `+4096`; delta vs STATUS170 start `-17854464` (`STATUS171-AUDIT.md` C7) | STATUS172 live `7491981312` margin `+50061312` at 2026-12-12T09:03:39.142502+02:00 snapshot (inventory log; §Disk). STATUS171 `7493537792` / `51617792` start and `7493541888` / `51621888` end carried; delta `-1556480` vs STATUS171 start and `-1560576` vs STATUS171 end (start-vs-end form). End `7491981312` margin `+50061312`, within-lane `0`. Volatile dip/rebound band (see §Disk), no growth claim folded; margin shrank toward gate `7441920000` — watch gate. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS171-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` identical to STATUS171 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS171 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE191 ABSENT at snapshot folds no flash GO; HANGSYNTH155 PRESENT at snapshot in-flight folds no flash GO; STOCKREADY41 PRESENT settled folds no flash GO; PUSH264 PRESENT settled folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS171-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (no new bundle for PHONE-READY, §Git); RELEASE190 PRESENT settled at snapshot supplies no U-gap reopening (`RUNBOOK-CURRENT`, `STALE: 0` there as found via STOCKREADY40 carried); HANGSYNTH155 PRESENT at snapshot in-flight supplies no U-gap reopening; STOCKREADY41 PRESENT settled supplies no U-gap reopening; PUSH264 PRESENT settled supplies no U-gap reopening; PHOTOREC36 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS171-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE191 ABSENT at snapshot supplies none; HANGSYNTH155 PRESENT at snapshot in-flight supplies none; STOCKREADY41 PRESENT settled supplies none; PHOTOREC36 PRESENT settled supplies none; PUSH264 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE189-AUDIT.md` sibling snapshot-or-absent in STATUS171 was PRESENT at snapshot (`STATUS171-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE190-AUDIT.md` PRESENT settled at snapshot (30370 B, 163 lines, script `scripts/test-release190.py` PRESENT 16023 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. `RELEASE191-AUDIT.md` ABSENT at snapshot. `RELEASE189-AUDIT.md` PRESENT settled carried. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS171-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS171 carried + live readlink this lane). No fetch verdict since STATUS171 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS171-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH155-AUDIT.md` PRESENT at snapshot in-flight, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE190 PRESENT settled at snapshot. HANGSYNTH155-at-snapshot folds no chain flip; PUSH264 PRESENT settled folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS171 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS171) stands; RELEASE190 PRESENT settled at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH151 PRESENT settled
the same `PASS-L5` fact, HANGSYNTH155 PRESENT at snapshot in-flight the same `PASS-L5` fact. RELEASE191 ABSENT at snapshot and
PUSH264 PRESENT settled at snapshot fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS171 snapshot (2026-12-12T09:00:04.842393+02:00, HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`):
`STATUS171-AUDIT.md` PRESENT settled at snapshot (49790 B, 467 lines; script PRESENT 18055 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7493537792` start / `7493541888` end there);
`RELEASE191-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 0, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`RELEASE190-AUDIT.md` PRESENT settled at snapshot (30370 B, 163 lines; script PRESENT 16023 B, logs count 5, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH155-AUDIT.md` PRESENT at snapshot in-flight re logs/tmp (55015 B, 209 lines; script PRESENT 11080 B, logs count 1, tmp PRESENT;
absent from HEAD tree; folds no gate flip);
`STOCKREADY41-AUDIT.md` PRESENT settled at snapshot (10772 B, 144 lines; script PRESENT 10181 B, logs count 6, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`PUSH264-AUDIT.md` PRESENT settled at snapshot (4155 B, 50 lines; script PRESENT 10490 B, logs count 6, tmp ABSENT; absent from HEAD tree; folds no gate flip).
HEAD moved since STATUS171 snapshot (`c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` → `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, PUSH263 landed, C1 CHANGED),
remote value moved with HEAD (remote `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` == local `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, `0 0` at new HEAD, C3 verdict UNCHANGED),
and the disk value moved among STATUS171 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE191-at-snapshot folds none; HANGSYNTH155-at-snapshot folds none; STOCKREADY41 folds none;
PUSH264 folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `f84f38c`; HEADshort token `f84f38cf`; HEAD full
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (inventory log), parent
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450` — token form as found `9e99e450`,
  short token `9e99e45`, subject
  `work: push262 record, status169, release163, health189, assets176, tmpimage164`),
  whose parent is
  `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token `c2f0b33f`,
  short token `c2f0b33`, subject `work: push261 record, status168, release162, health188, assets175, tmpimage163`),
  whose parent is
  `0a1a50d0490fe816f3232a587f84af70e4927d56` (token `0a1a50d0`,
  short token `0a1a50d`, subject `work: push260 record, status167, release161, health187, assets174, tmpimage162`),
  whose parent is
  `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token `fc7953ca`,
  short token `fc7953c`, subject `work: push259 record, status166, release160, health186, assets173, tmpimage161`),
  whose parent is
  `45cb09838371c3630578f654411dc52fe5c5a62e` (token `45cb0983`,
  short token `45cb098`, subject `work: push258 record, status165, release159, health185, assets172, tmpimage160`),
  whose parent is
  `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`,
  short token `15b63f7`, subject `work: push257 record, status164, release158, health184, assets171, tmpimage159`),
  whose parent is
  `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`,
  short token `284f6d2`, subject `work: push256 record, status163, release157, health183, assets170, tmpimage158`).
  HEAD subject (quoted verbatim from `git log`):
  `work: push263 record, status170, release164, health190, assets177, tmpimage165`.
  Bundle = ASSETS177/HEALTH190/PUSH263/RELEASE164/STATUS170/TMPIMAGE165 audits + scripts (12 files changed, 2402 insertions(+))
  (inventory `show --stat`). `RELEASE191-AUDIT.md` /
  `acpi/HANGSYNTH155-AUDIT.md` /
  `STOCKREADY41-AUDIT.md` /
  `PUSH264-AUDIT.md` /
  `PUSH263-AUDIT.md` /
  `STATUS171-AUDIT.md` /
  `STATUS172-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree; STATUS170 + PUSH263 ARE in HEAD tree via this commit subject bundle files).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS171 headline HEAD was `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`
  — HEAD moved since (C1 CHANGED). PUSH263 audit PRESENT settled at snapshot, absent from HEAD tree (its own commit is HEAD) — PUSH263 landed HEAD token `f84f38cf` for HEAD, token form as found `f84f38cf`, full as found governs; HEAD at snapshot `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` token `f84f38cf`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`
  == local HEAD full SHA `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `f84f38cf`;
  remote value moved with HEAD).
- STATUS171 sibling snapshot-or-absent PRESENT settled:
  `STATUS171-AUDIT.md` PRESENT at snapshot (49790 B, 467 lines; script `scripts/test-status171.py` PRESENT 18055 B at snapshot;
  `logs/phase-status171-*` count 5 at snapshot;
  `tmp/phase-status171` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7493537792` start / `7493541888` end there. Folds no gate flip.
- RELEASE191 sibling snapshot-or-absent ABSENT at snapshot:
  `RELEASE191-AUDIT.md` ABSENT at snapshot (script `scripts/test-release191.py` ABSENT at snapshot;
  `logs/phase-release191-*` count 0 at snapshot;
  `tmp/phase-release191` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — folds no gate flip.
- RELEASE190 sibling snapshot-or-absent PRESENT settled:
  `RELEASE190-AUDIT.md` PRESENT at snapshot (30370 B, 163 lines; script `scripts/test-release190.py` PRESENT 16023 B at snapshot;
  `logs/phase-release190-*` count 5 at snapshot;
  `tmp/phase-release190` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE189 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE189-AUDIT.md` PRESENT at snapshot (30344 B, 163 lines; script `scripts/test-release189.py` PRESENT 16023 B at snapshot;
  `logs/phase-release189-*` count 5 at snapshot;
  `tmp/phase-release189` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- HANGSYNTH155 sibling snapshot-or-absent PRESENT at snapshot in-flight re logs/tmp:
  `acpi/HANGSYNTH155-AUDIT.md` PRESENT at snapshot (55015 B, 209 lines; script `scripts/test-hangsynth155.py` PRESENT 11080 B at snapshot;
  `logs/phase-hangsynth155-*` count 1 at snapshot;
  `tmp/phase-hangsynth155` PRESENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged` there as found. Folds no gate flip.
- HANGSYNTH154 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH154-AUDIT.md` PRESENT at snapshot (52336 B, 203 lines; script `scripts/test-hangsynth154.py` PRESENT 11111 B at snapshot;
  `logs/phase-hangsynth154-*` count 6 at snapshot;
  `tmp/phase-hangsynth154` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged` there as found. Folds no gate flip.
- STOCKREADY41 sibling snapshot-or-absent PRESENT settled:
  `STOCKREADY41-AUDIT.md` PRESENT at snapshot (10772 B, 144 lines; script `scripts/test-stockready41.py` PRESENT 10181 B at snapshot;
  `logs/phase-stockready41-*` count 6 at snapshot;
  `tmp/phase-stockready41` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — `SLOT-ORDER-PROVEN`, `SUPPLY-SOURCE-FOUND` there as found. Folds no gate flip.
- STOCKREADY40 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY40-AUDIT.md` PRESENT at snapshot (10266 B, 137 lines; script `scripts/test-stockready40.py` PRESENT 9827 B at snapshot;
  `logs/phase-stockready40-*` count 6 at snapshot;
  `tmp/phase-stockready40` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — `SLOT-ORDER-PROVEN`, `SUPPLY-SOURCE-FOUND` there as found. Folds no gate flip.
- PUSH264 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PUSH264-AUDIT.md` PRESENT at snapshot (4155 B, 50 lines; script `scripts/test-push264.py` PRESENT 10490 B at snapshot;
  `logs/phase-push264-*` count 6 at snapshot;
  `tmp/phase-push264` ABSENT at snapshot; absent from HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — brief-expected PUSH264-start HEAD token `9e99e450`, token form as found `9e99e450`. Folds no gate flip.
- PUSH263 sibling snapshot-or-absent PRESENT settled, its commit is HEAD:
  `PUSH263-AUDIT.md` PRESENT at snapshot (4163 B, 50 lines; script `scripts/test-push263.py` PRESENT 10514 B at snapshot;
  `logs/phase-push263-*` count 6 at snapshot;
  `tmp/phase-push263` ABSENT at snapshot = lane cleaned; PRESENT in HEAD
  tree at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`) — PUSH263 landed HEAD token `f84f38cf` (token form as found `f84f38cf`, brief-expected full `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` superseded by actual full `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`), parent at snapshot token `9e99e450`, HEAD at snapshot token `f84f38cf`; supplies no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS171). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS171). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS171 HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS171 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS171. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS171 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS36/DEVSESS35 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `f84f38cf` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE191 ABSENT at snapshot folds no photo; HANGSYNTH155 PRESENT at snapshot in-flight folds no photo; STOCKREADY41 PRESENT settled folds no photo; PUSH264 PRESENT settled folds no photo; PHOTOREC36 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE191-at-snapshot/HANGSYNTH155-at-snapshot/STOCKREADY41/PUSH264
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
   RELEASE191 ABSENT at snapshot folds no supply change; HANGSYNTH155 PRESENT at snapshot in-flight supplies no supply change; STOCKREADY41 PRESENT settled folds no supply change; PUSH264 PRESENT settled folds no supply change.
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
presence does not satisfy a real-dir link. STATUS171 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS172 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS171 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS171 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE190 PRESENT settled at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS171,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH155 PRESENT at snapshot in-flight, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE190 PRESENT settled at snapshot, carried). RELEASE191 ABSENT at snapshot and PUSH264 PRESENT settled fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS171 live `7493537792`, margin `+51617792`;
  STATUS171 end `7493541888`, margin `+51621888`;
  STATUS170 live `7511392256`, margin `+69472256`;
  STATUS170 end `7510851584`, margin `+68931584`;
  STATUS169 live `7514079232`, margin `+72159232`;
  STATUS168 live `7527329792`, margin `+85409792`;
  STATUS167 live `7529488384`, margin `+87568384`;
  STATUS166 live `7535403008`, margin `+93483008`;
  gate `7441920000`.
  delta STATUS172-start vs STATUS171-start `-1556480`, STATUS172-start vs STATUS171-end `-1560576`, STATUS172-start vs STATUS170-start `-19410944`, STATUS172-start vs STATUS170-end `-18870272`, STATUS172 within-lane end-vs-start `0`, STATUS171 within-lane end-vs-start `+4096`, STATUS170 within-lane end-vs-start `-540672`, STATUS169 within-lane end-vs-start `-266240`, STATUS168 within-lane end-vs-start `-630784`.
  (older carried values via STATUS171 §Disk, not re-counted here.)
- Live at STATUS172 inventory start: `DF_FREE 7491981312`, margin
  `+50061312` vs gate `7441920000` at 2026-12-12T09:03:39.142502+02:00
  snapshot (inventory log). Trend vs STATUS171 start:
  `7491981312-7493537792=-1556480` free (delta token `-1556480`).
  Second snapshot at inventory end: `7491981312`, margin `+50061312`
  at 2026-12-12T09:03:39.976824+02:00,
  delta vs start `0` (volatile within-lane, concurrent lanes),
  delta vs STATUS171 start `-1556480`, delta vs STATUS171 end `-1560576`,
  delta vs STATUS170 start `-19410944`, delta vs STATUS170 end `-18870272`, start delta vs STATUS171 end `-1560576`. STATUS171 within-lane carried:
  end vs start `+4096`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS172
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS171→172 delta `-1556480` folds no growth claim;
  re-measure live before any build. Margin shrank from STATUS171 `+51617792` to `+50061312` — watch gate `7441920000` (margin ~52MB volatile at STATUS171, now ~50MB at STATUS172 snapshot).
- RELEASE191-at-snapshot/HANGSYNTH155-at-snapshot/STOCKREADY41/PUSH264 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  Two commits landed in window (HEAD `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` → `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS172 snapshot
  2026-12-12T09:03:39.142502+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `11.38` h to the fd10 20:26 crossing (`11:22` remaining, 40977 s),
  `11.39` h to the pack10 20:26 crossing (`11:23` remaining, 40991 s),
  `12.89` h to the 21:56 crossing (`12:53` remaining, 46392 s)
  today 2026-12-12 (+02:00). STATUS171 carried remaining tokens:
  `11.44` / `11.45` / `12.95` / `11:26` / `12:56` / `41191` / `41205` / `46606`. STATUS170 carried remaining tokens:
  `11.49` / `12.99` / `11:29` / `12:59` / `41365` / `41379` / `46780`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE190 PRESENT settled at snapshot / RELEASE191 ABSENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE190-AUDIT.md` PRESENT settled at snapshot (30370 B, 163 lines, script `scripts/test-release190.py` PRESENT 16023 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip).
`RELEASE189-AUDIT.md` PRESENT settled carried (audit PRESENT 30344 B there, script `scripts/test-release189.py` PRESENT 16023 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`RELEASE191-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-release191.py` ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH155-AUDIT.md` PRESENT at snapshot in-flight re logs/tmp (audit PRESENT 55015 B, script `scripts/test-hangsynth155.py` PRESENT 11080 B at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH154-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 52336 B, script `scripts/test-hangsynth154.py` PRESENT 11111 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried (audit PRESENT 115591 B, script `scripts/test-hangsynth151.py` PRESENT 37231 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE35-AUDIT.md` PRESENT settled carried (audit PRESENT 9111 B, script `scripts/test-pitgate35.py` PRESENT 7798 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`Flash STOP unchanged:` there as found).
`STOCKREADY41-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 10772 B, script `scripts/test-stockready41.py` PRESENT 10181 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY40-AUDIT.md` PRESENT settled carried (audit PRESENT 10266 B, script `scripts/test-stockready40.py` PRESENT 9827 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY37-AUDIT.md` PRESENT settled carried (audit PRESENT 12446 B, script `scripts/test-phoneready37.py` PRESENT 11133 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH263-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 4163 B, script `scripts/test-push263.py` PRESENT 10514 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD tree) folds none.
`PUSH264-AUDIT.md` PRESENT settled at snapshot (audit ABSENT-in-HEAD form: audit PRESENT 4155 B, script `scripts/test-push264.py` PRESENT 10490 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC36-AUDIT.md` PRESENT settled carried (audit PRESENT 12692 B, script `scripts/test-photorec36.py` PRESENT 7600 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC35-AUDIT.md` PRESENT settled carried (audit PRESENT 12411 B, script `scripts/test-photorec35.py` PRESENT 7446 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STATUS171-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 49790 B, script PRESENT 18055 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, subject quoted C1, moved once since STATUS171) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE190 PRESENT settled at snapshot nor
RELEASE191 ABSENT at snapshot nor
HANGSYNTH155 PRESENT at snapshot in-flight nor HANGSYNTH154 PRESENT settled at snapshot nor PITGATE35 PRESENT settled carried nor
STOCKREADY41 PRESENT settled at snapshot nor STOCKREADY40 PRESENT settled carried nor
PHONEREADY37 PRESENT settled carried nor
PHOTOREC36 PRESENT settled carried nor PHOTOREC35 PRESENT settled carried nor
PUSH263 PRESENT settled at snapshot nor PUSH264 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status172.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `f84f38cf` + short token `f84f38c`
  + full SHA `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` as found, token form as found `f84f38cf` + parent token `9e99e450` — token form as found `9e99e450` — + short token `9e99e45` (token form as found `9e99e450`) + full SHA
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` == HEAD `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5`, `0 0`, equality verdict unchanged),
  disk tokens `7491981312` / `50061312` / `-1556480` / `-1560576` / `-19410944` / `-18870272` / `7493537792` / `51617792` / `7493541888` / `51621888` / `+4096` / `-540672` / `-266240` / `-630784` / `7511392256` / `69472256` / `7510851584` / `68931584` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `11.38` / `11.39` / `12.89` / `11:22` / `11:23` / `12:53` / `40977` / `40991` / `46392` / `11.44` / `11.45` / `12.95` / `11:26` / `12:56` / `41191` / `41205` / `46606` / `11.49` / `12.99` / `11:29` / `12:59` / `41365` / `41379` / `46780`,
  snapshot time `2026-12-12T09:03:39.142502+02:00` / `2026-12-12T09:03:39.976824+02:00` / `2026-12-12T09:00:04.842393+02:00` / `2026-12-12T09:00:05.673596+02:00`), named-source tokens per
  source file (STATUS171, RELEASE190 settled, RELEASE189 settled, HANGSYNTH155 in-flight, HANGSYNTH154 settled, HANGSYNTH151 settled, PITGATE35 settled, PUSH264 settled, PUSH263 settled/in-HEAD, PHOTOREC36 settled, PHOTOREC35 settled, PHONEREADY37 settled, STOCKREADY41 settled, STOCKREADY40 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE191, HANGSYNTH155, STOCKREADY41, PUSH264), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status172/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness; inventory.py in scratch is removed only at seed cleanup, harness seed run uses its own scratch removal after the inventory log is captured).
- Pass: `nice -n 10 python3 scripts/test-status172.py` rc0
  `RESULT PASS` (`logs/phase-status172-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status172.py --seed` rc1
  FAIL on flipped token (`logs/phase-status172-seed.log`).
- Cleanup: `tmp/phase-status172/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status172-pass-postclean.log`,
  `logs/phase-status172-cleanup.log`).
