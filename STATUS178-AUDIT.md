# STATUS178-AUDIT — status delta since STATUS177 (report only)

Lane STATUS178. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status178/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status178-*.log`. Harness: `scripts/test-status178.py`.

Inventory snapshot `logs/phase-status178-inventory.log`, snapshot
2026-12-12T09:45:54.438646+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T09:45:55.328321+02:00. Endprobe
`logs/phase-status178-endprobe.log` at
2026-12-12T09:46:00.769498+02:00 (§Disk). STATUS177 snapshot carried was
2026-12-12T09:42:59.289940+02:00 (end 2026-12-12T09:43:00.214852+02:00,
endprobe 2026-12-12T09:43:13.495733+02:00),
live disk `7412232192` there. Concurrent siblings at freeze:

- HEAD is commit `665422da681519d4ce2d3dd39496efdf21e08213` (full
  `665422da681519d4ce2d3dd39496efdf21e08213`, HEADshort-as-found token
  `665422da`, short token `665422d` — token form as found `665422da`, plus
  STATUS177 HEAD token `046a34b9` (token form as found `046a34b9`, plus
  brief-expected start `046a34b9228f93cce79e75a876f78657bfd7aa2c` —
  HEAD actual full as found governs));
  parent `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token `046a34b9`, short
  token `046a34b` — token form as found `046a34b9`). One commit landed
  since STATUS177 freeze: HEAD changed
  `046a34b9228f93cce79e75a876f78657bfd7aa2c` → `665422da681519d4ce2d3dd39496efdf21e08213`
  (PUSH272 landed that commit; HEAD subject
  `work: push271 record, status176, release172, health198, assets185, tmpimage173`,
  12 files changed, 2428 insertions(+)).
- `STATUS177-AUDIT.md` PRESENT settled at snapshot (50440 B, 474 lines; script
  `scripts/test-status177.py` PRESENT 16732 B at snapshot, logs count 6,
  `tmp/phase-status177` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7412232192` start / `7412031488` end there.
- `RELEASE198-AUDIT.md` ABSENT at snapshot (script `scripts/test-release198.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-release198` lexists=True at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot; folds no gate flip.
- `acpi/HANGSYNTH160-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-hangsynth160.py` PRESENT 12335 B at snapshot, logs count 5,
  `tmp/phase-hangsynth160` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; folds no gate flip.
- `PHONEREADY40-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-phoneready40.py` PRESENT 10804 B at snapshot, logs count 7,
  `tmp/phase-phoneready40` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; folds no gate flip.
- `PUSH272-AUDIT.md` PRESENT at snapshot (script `scripts/test-push272.py` PRESENT 10636 B at snapshot, logs count 7,
  `tmp/phase-push272` ABSENT at snapshot; absent from HEAD tree; commit described is HEAD) —
  snapshot-or-absent PRESENT at snapshot (HEAD 046a34b9 start expected, HEAD actual `665422da681519d4ce2d3dd39496efdf21e08213` governs via rev-parse; PUSH272 may land a successor commit after snapshot, not folded).
- `PUSH271-AUDIT.md` PRESENT in HEAD tree, its commit is parent (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS177 claim → current evidence token → verdict)

| # | STATUS177 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `046a34b`, full `046a34b9228f93cce79e75a876f78657bfd7aa2c` (HEADshort-as-found token `046a34b9`, short token `046a34b` — token form as found `046a34b9`); parent `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token `cc7d3b72`, short token `cc7d3b7` — token form as found `cc7d3b72`) (`STATUS177-AUDIT.md` C1) | HEAD short `665422d`, full `665422da681519d4ce2d3dd39496efdf21e08213` (HEADshort-as-found token `665422da`, short token `665422d` — token form as found `665422da`, plus STATUS177 HEAD token `046a34b9`, token form as found `046a34b9`); parent `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token `046a34b9`, short token `046a34b` — token form as found `046a34b9`), grandparent `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token `cc7d3b72`, short token `cc7d3b7` — token form as found `cc7d3b72`), ancestor `45a46e7e0153881456d57857bda42b5ddef50dfe` (token `45a46e7e`, short token `45a46e7` — token form as found `45a46e7e`), ancestor `264f7b626ea32d810e3d61b95503499060a5b7e9` (token `264f7b62`, short token `264f7b6` — token form as found `264f7b62`), ancestor `5f90a4accbfacb0f80ce26c36d89a0763f912228` (token `5f90a4ac`, short token `5f90a4a` — token form as found `5f90a4ac`), ancestor `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (token `8aa079a3`, short token `8aa079a` — token form as found `8aa079a3`), ancestor `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (token `feb60d10`, short token `feb60d1` — token form as found `feb60d10`), ancestor `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (token `f84f38cf`, short token `f84f38c` — token form as found `f84f38cf`), ancestor `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450`, short token `9e99e45` — token form as found `9e99e450`), ancestor `c2f0b33ff3276807a9fe69e0d1c612009b6a37a1` (token `c2f0b33f`, short token `c2f0b33` — token form as found `c2f0b33f`), ancestor `0a1a50d0490fe816f3232a587f84af70e4927d56` (token `0a1a50d0`, short token `0a1a50d` — token form as found `0a1a50d0`), ancestor `fc7953ca69fb8db4e7d1e2268cc8a4fb642c3466` (token `fc7953ca`, short token `fc7953c` — token form as found `fc7953ca`), ancestor `45cb09838371c3630578f654411dc52fe5c5a62e` (token `45cb0983`, short token `45cb098` — token form as found `45cb0983`), ancestor `15b63f7062dd51c688103bc94a31935d64574298` (token `15b63f70`, short token `15b63f7` — token form as found `15b63f70`), ancestor `284f6d29fdc953532a21600ef5806147f109bac4` (token `284f6d29`, short token `284f6d2` — token form as found `284f6d29`). One commit landed since STATUS177 freeze (HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c` → `665422da681519d4ce2d3dd39496efdf21e08213`; PUSH272 landed that commit). HEAD subject (quoted): `work: push271 record, status176, release172, health198, assets185, tmpimage173`, 12 files changed, 2428 insertions(+). Parent subject: `work: push270 record, status175, release171, health197, assets184, tmpimage172`, 12 files changed, 2416 insertions(+). Grandparent subject: `work: push269 record, status174, release170, health196, assets183, tmpimage171`, 11 files changed, 1824 insertions(+), 2 deletions(-). `STATUS177-AUDIT.md` PRESENT settled at snapshot, absent from HEAD tree; `RELEASE198-AUDIT.md` ABSENT at snapshot; `acpi/HANGSYNTH160-AUDIT.md` PRESENT settled at snapshot; `PHONEREADY40-AUDIT.md` PRESENT settled at snapshot; `PUSH272-AUDIT.md` PRESENT at snapshot, absent from HEAD tree (commit described is HEAD); `PUSH271-AUDIT.md` PRESENT in HEAD tree (PUSH271 landed HEAD token `665422da` — token form as found `665422da`, full as found governs, via PUSH272 commit). Living-doc blobs UNCHANGED at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS177-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS177 carried) | UNCHANGED |
| C3 | Remote equality at STATUS177 snapshot: `git ls-remote origin HEAD = 046a34b9228f93cce79e75a876f78657bfd7aa2c` == local HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS177-AUDIT.md` C3) | Equality still holds at STATUS178 snapshot: `ls-remote origin HEAD = 665422da681519d4ce2d3dd39496efdf21e08213` == local HEAD full SHA `665422da681519d4ce2d3dd39496efdf21e08213` at snapshot 2026-12-12T09:45:54.438646+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value itself moved token `665422da`, C1; remote value moved with HEAD, verdict UNCHANGED per STATUS177 precedent). Any later push (PUSH272 successor commit may land) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS177-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE198 ABSENT at snapshot folds no photo; HANGSYNTH160 PRESENT settled at snapshot folds no photo; PHONEREADY40 PRESENT settled at snapshot folds no photo (`PHOTO-CURRENT` there form only); PUSH272 PRESENT at snapshot folds no photo; PUSH271 PRESENT in HEAD tree folds no photo; PHOTOREC36 PRESENT settled folds no photo (`PHOTO-CURRENT` there); PHOTOREC37 PRESENT settled folds no photo (`PHOTO-CURRENT` there as found via HANGSYNTH159); PHOTOREC38 PRESENT settled folds no photo (`PHOTO-CURRENT` there as found via PHONEREADY40); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS177-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS177; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS177-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7412232192` margin `-29687808` vs gate `7441920000`, start `7412232192` end `7412031488`, within-lane `-200704`; **DISK-GATE FAIL** there (`STATUS177-AUDIT.md` C7) | STATUS178 live `7399264256` margin `-42655744` at 2026-12-12T09:45:54.438646+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `7399264256` BELOW gate `7441920000` by `42655744`** — gate watch remains gate-FAIL, not margin-shrink. STATUS177 `7412232192` / `-29687808` start and `7412031488` / `-29888512` end carried; delta `-12967936` vs STATUS177 start and `-12767232` vs STATUS177 end (start-vs-end form). End `7399264256` margin `-42655744`, within-lane `0`. Endprobe `7398735872` margin `-43184128` at 2026-12-12T09:46:00.769498+02:00 (endprobe log; §Disk), delta vs start `-528384`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS178 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS177-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `665422da681519d4ce2d3dd39496efdf21e08213` identical to STATUS177 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS177 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE198 ABSENT at snapshot folds no flash GO; HANGSYNTH160 PRESENT settled at snapshot folds no flash GO; PHONEREADY40 PRESENT settled at snapshot folds no flash GO (`SPEC-CURRENT` there, execution gated); PUSH272 PRESENT at snapshot folds no flash GO; PUSH271 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS177-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `665422da681519d4ce2d3dd39496efdf21e08213` (no new bundle for PHONE-READY, §Git); PHONEREADY40 PRESENT settled at snapshot supplies no U-gap reopening (`RUNBOOK-CURRENT` there as found); RELEASE198 ABSENT at snapshot supplies no U-gap reopening; HANGSYNTH160 PRESENT settled at snapshot supplies no U-gap reopening; PUSH272 PRESENT at snapshot supplies no U-gap reopening; PHOTOREC36 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS177-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE198 ABSENT at snapshot supplies none; HANGSYNTH160 PRESENT settled at snapshot supplies none; PHONEREADY40 PRESENT settled at snapshot supplies none; PUSH272 PRESENT at snapshot supplies none; PUSH271 PRESENT in HEAD tree supplies none; PHOTOREC36 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE196-AUDIT.md` sibling snapshot-or-absent in STATUS177 was PRESENT settled at snapshot in-flight re logs/tmp (`STATUS177-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE197-AUDIT.md` PRESENT settled at snapshot (29105 B, 157 lines, script `scripts/test-release197.py` PRESENT 15662 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found in RELEASE196 lineage, `READINESS-CHAIN: PRESENT-L1-L5` there as found. `RELEASE196-AUDIT.md` PRESENT settled carried. `RELEASE198-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS177-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS177 carried + live readlink this lane). No fetch verdict since STATUS177 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS177-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH159-AUDIT.md` PRESENT settled carried, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE197 PRESENT settled at snapshot. HANGSYNTH160 PRESENT settled at snapshot folds no chain flip (`READINESS-CHAIN: PASS-L5` there as found); PHONEREADY40 PRESENT settled at snapshot folds no chain flip (`RUNBOOK-CURRENT` there); PUSH272 PRESENT at snapshot folds no chain flip; PUSH271 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS177 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS177) stands; RELEASE197 PRESENT settled at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH151 PRESENT settled
the same `PASS-L5` fact, HANGSYNTH159 PRESENT settled carried the same `PASS-L5` fact, HANGSYNTH160 PRESENT settled at snapshot the same `PASS-L5` fact. RELEASE198 ABSENT at snapshot,
HANGSYNTH160 PRESENT settled at snapshot, PHONEREADY40 PRESENT settled at snapshot, PUSH272 PRESENT at snapshot and
PUSH271 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS177 snapshot (2026-12-12T09:42:59.289940+02:00, HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c`):
`STATUS177-AUDIT.md` PRESENT settled at snapshot (50440 B, 474 lines; script PRESENT 16732 B, logs count 6, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7412232192` start / `7412031488` end there);
`RELEASE198-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 1, tmp lexists=True;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH160-AUDIT.md` PRESENT settled at snapshot (script PRESENT 12335 B, logs count 5, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`PHONEREADY40-AUDIT.md` PRESENT settled at snapshot (script PRESENT 10804 B, logs count 7, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`PUSH272-AUDIT.md` PRESENT at snapshot (script PRESENT 10636 B, logs count 7, tmp ABSENT; absent from HEAD tree; folds no gate flip).
HEAD moved since STATUS177 snapshot (`046a34b9228f93cce79e75a876f78657bfd7aa2c` → `665422da681519d4ce2d3dd39496efdf21e08213`, PUSH272 landed that commit, C1 CHANGED),
remote value moved with HEAD (remote `665422da681519d4ce2d3dd39496efdf21e08213` == local `665422da681519d4ce2d3dd39496efdf21e08213`, `0 0` at new HEAD, C3 verdict UNCHANGED),
and the disk value moved among STATUS177 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE198-at-snapshot folds none; HANGSYNTH160-at-snapshot folds none; PHONEREADY40-at-snapshot folds none;
PUSH272-at-snapshot folds none; PUSH271-in-HEAD folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `665422d`; HEADshort token `665422da`; HEAD full
  `665422da681519d4ce2d3dd39496efdf21e08213` (inventory log), parent
  `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token `046a34b9` — token form as found `046a34b9`,
  short token `046a34b`, subject
  `work: push270 record, status175, release171, health197, assets184, tmpimage172`),
  whose parent is
  `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` (token `cc7d3b72`,
  short token `cc7d3b7`, subject `work: push269 record, status174, release170, health196, assets183, tmpimage171`),
  whose parent is
  `45a46e7e0153881456d57857bda42b5ddef50dfe` (token `45a46e7e`,
  short token `45a46e7`, subject `work: push268 record, status174, release169, health195, assets182, tmpimage170`),
  whose parent is
  `264f7b626ea32d810e3d61b95503499060a5b7e9` (token `264f7b62`,
  short token `264f7b6`, subject `work: push267 record, status173, release168, health194, assets181, tmpimage169`),
  whose parent is
  `5f90a4accbfacb0f80ce26c36d89a0763f912228` (token `5f90a4ac`,
  short token `5f90a4a`, subject `work: push266 record, status173, release167, health193, assets180, tmpimage168`),
  whose parent is
  `8aa079a3f3e44afeeba4351f2322b1c39e68e6ea` (token `8aa079a3`,
  short token `8aa079a`, subject `work: push265 record, status172, release166, health192, assets179, tmpimage167`),
  whose parent is
  `feb60d108e2e7c20cf703b6fd4b6ed97dd92158b` (token `feb60d10`,
  short token `feb60d1`, subject `work: push264 record, status171, release165, health191, assets178, tmpimage166`),
  whose parent is
  `f84f38cf356fcb10d8dc0ec121b129b1e02f12b5` (token `f84f38cf`,
  short token `f84f38c`, subject `work: push263 record, status170, release164, health190, assets177, tmpimage165`),
  whose parent is
  `9e99e450a89a692f4df4c74cdd0f9071b978b7bf` (token `9e99e450`,
  short token `9e99e45`, subject `work: push262 record, status169, release163, health189, assets176, tmpimage164`),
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
  `work: push271 record, status176, release172, health198, assets185, tmpimage173`.
  Bundle = ASSETS185/HEALTH198/PUSH271/RELEASE172/STATUS176/TMPIMAGE173 audits + scripts (12 files changed, 2428 insertions(+))
  (inventory `show --stat`). `RELEASE198-AUDIT.md` /
  `acpi/HANGSYNTH160-AUDIT.md` /
  `PHONEREADY40-AUDIT.md` /
  `PUSH272-AUDIT.md` /
  `PUSH271-AUDIT.md` /
  `STATUS177-AUDIT.md` /
  `STATUS178-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree except PUSH271 which IS in HEAD tree via this commit subject bundle files).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS177 headline HEAD was `046a34b9228f93cce79e75a876f78657bfd7aa2c`
  — HEAD moved since (C1 CHANGED). PUSH272 audit PRESENT at snapshot, its commit described is HEAD — PUSH272 landed HEAD token `665422da` for HEAD, token form as found `665422da`, brief-expected full `046a34b9228f93cce79e75a876f78657bfd7aa2c` superseded by actual full `665422da681519d4ce2d3dd39496efdf21e08213`; HEAD at snapshot `665422da681519d4ce2d3dd39496efdf21e08213` token `665422da`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 665422da681519d4ce2d3dd39496efdf21e08213`
  == local HEAD full SHA `665422da681519d4ce2d3dd39496efdf21e08213` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `665422da`;
  remote value moved with HEAD).
- STATUS177 sibling snapshot-or-absent PRESENT settled:
  `STATUS177-AUDIT.md` PRESENT at snapshot (50440 B, 474 lines; script `scripts/test-status177.py` PRESENT 16732 B at snapshot;
  `logs/phase-status177-*` count 6 at snapshot;
  `tmp/phase-status177` ABSENT at snapshot = lane cleaned; absent from HEAD tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7412232192` start / `7412031488` end there. Folds no gate flip.
- RELEASE198 sibling snapshot-or-absent ABSENT at snapshot:
  `RELEASE198-AUDIT.md` ABSENT at snapshot (script `scripts/test-release198.py` ABSENT at snapshot;
  `logs/phase-release198-*` count 1 at snapshot;
  `tmp/phase-release198` lexists=True at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — folds no gate flip (nothing landed at snapshot; any later landing is a successor-lane recheck, not folded).
- RELEASE197 sibling snapshot-or-absent PRESENT settled at snapshot:
  `RELEASE197-AUDIT.md` PRESENT at snapshot (29105 B, 157 lines; script `scripts/test-release197.py` PRESENT 15662 B at snapshot;
  `logs/phase-release197-*` count 5 at snapshot;
  `tmp/phase-release197` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `PASS: 0 BLOCKED: 7`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE196 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE196-AUDIT.md` PRESENT at snapshot (29762 B, 157 lines; script `scripts/test-release196.py` PRESENT 15730 B at snapshot;
  `logs/phase-release196-*` count 5 at snapshot;
  `tmp/phase-release196` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- HANGSYNTH160 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH160-AUDIT.md` PRESENT at snapshot (73346 B, 217 lines; script `scripts/test-hangsynth160.py` PRESENT 12335 B at snapshot;
  `logs/phase-hangsynth160-*` count 5 at snapshot;
  `tmp/phase-hangsynth160` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged` there as found. Folds no gate flip.
- HANGSYNTH159 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH159-AUDIT.md` PRESENT at snapshot (57932 B, 201 lines; script `scripts/test-hangsynth159.py` PRESENT 11479 B at snapshot;
  `logs/phase-hangsynth159-*` count 5 at snapshot;
  `tmp/phase-hangsynth159` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged` there as found. Folds no gate flip.
- PHONEREADY40 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PHONEREADY40-AUDIT.md` PRESENT at snapshot (11562 B, 140 lines; script `scripts/test-phoneready40.py` PRESENT 10804 B at snapshot;
  `logs/phase-phoneready40-*` count 7 at snapshot;
  `tmp/phase-phoneready40` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `RUNBOOK-CURRENT`, `PHOTO-CURRENT`, `SPEC-CURRENT` there as found. Folds no gate flip.
- DEVSESS40 sibling snapshot-or-absent PRESENT settled carried:
  `DEVSESS40-AUDIT.md` PRESENT at snapshot (19975 B, 159 lines; script `scripts/test-devsess40.py` PRESENT 6940 B at snapshot;
  `logs/phase-devsess40-*` count 6 at snapshot;
  `tmp/phase-devsess40` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `SPEC-CURRENT`, `PHOTO-CURRENT` there as found. Folds no gate flip.
- PITGATE37 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE37-AUDIT.md` PRESENT at snapshot (9165 B, 183 lines; script `scripts/test-pitgate37.py` PRESENT 7798 B at snapshot;
  `logs/phase-pitgate37-*` count 6 at snapshot;
  `tmp/phase-pitgate37` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip.
- PUSH272 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH272-AUDIT.md` PRESENT at snapshot (4492 B, 50 lines; script `scripts/test-push272.py` PRESENT 10636 B at snapshot;
  `logs/phase-push272-*` count 7 at snapshot;
  `tmp/phase-push272` ABSENT at snapshot; absent from HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) — HEAD actual governs via rev-parse, PUSH272 commit described is HEAD (subject push271 record); PUSH272 audit describes start HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c` (token `046a34b9`). Folds no gate flip.
- PUSH271 sibling snapshot-or-absent PRESENT in HEAD tree, its commit is parent of PUSH272-described commit:
  `PUSH271-AUDIT.md` PRESENT at snapshot (4310 B, 50 lines; script `scripts/test-push271.py` PRESENT 10439 B at snapshot;
  `logs/phase-push271-*` count 6 at snapshot;
  `tmp/phase-push271` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`, blob `7f0ee6ab8a03b0b8bc779f2ac8ef46d0e884cc1f`, script blob `c17b8df42339fc4ff40c4b4dd79ce4ff21d8bb31`; bundle-mate `STATUS176-AUDIT.md` blob `6dd447b40ff49bbbbcc59afb1ec465b08e33b251`, script blob `fd726d0c9226681a2f3fe33cbda0e78658d7d45c`) — PUSH271 landed HEAD token `046a34b9` (token form as found `046a34b9`, brief-expected full `cc7d3b72e13d81dbe7806c77c9e9bf4a2c2d4502` superseded by actual full `046a34b9228f93cce79e75a876f78657bfd7aa2c` at that landing; now parent of HEAD token `665422da`), parent at snapshot token `cc7d3b72`, HEAD at snapshot token `046a34b9` then; supplies no gate flip.
- PUSH270 sibling snapshot-or-absent PRESENT in HEAD tree carried:
  `PUSH270-AUDIT.md` PRESENT at snapshot (4349 B, 50 lines; script `scripts/test-push270.py` PRESENT 10769 B at snapshot;
  `logs/phase-push270-*` count 6 at snapshot;
  `tmp/phase-push270` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`, blob `d7870f63ef139786e2c2ab50c663030aa7c2bee7`, script blob `935a43879554eb2988b47d6b409dbf8ec59f6711`) — supplies no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS177). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS177). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `665422da681519d4ce2d3dd39496efdf21e08213` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `665422da681519d4ce2d3dd39496efdf21e08213`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS177 HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `665422da681519d4ce2d3dd39496efdf21e08213`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS177 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS177. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS177 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS40/DEVSESS39 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `665422da` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE198 ABSENT at snapshot folds no photo; HANGSYNTH160 PRESENT settled at snapshot folds no photo; PHONEREADY40 PRESENT settled at snapshot folds no photo; PUSH272 PRESENT at snapshot folds no photo; PUSH271 PRESENT in HEAD tree folds no photo; PHOTOREC36 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE198-at-snapshot/HANGSYNTH160-at-snapshot/PHONEREADY40-at-snapshot/PUSH272-at-snapshot/PUSH271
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
   invented this lane. PITGATE37 PRESENT settled carried (`Flash STOP unchanged:` there) folds no dump.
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
   RELEASE198 ABSENT at snapshot folds no supply change; HANGSYNTH160 PRESENT settled at snapshot supplies no supply change; PHONEREADY40 PRESENT settled at snapshot folds no supply change; PUSH272 PRESENT at snapshot folds no supply change; PUSH271 PRESENT in HEAD tree folds no supply change.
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
4. **Disk gate watch FAIL (host-capacity gated)** — live free below gate
   `7441920000` at snapshot start, end and endprobe (C7/§Disk, `DISK-GATE FAIL`):
   start `7399264256` margin `-42655744`, end `7399264256` margin
   `-42655744`, endprobe `7398735872` margin `-43184128`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS177 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS178 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS177 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS177 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE197 PRESENT settled at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS177,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH159 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH160 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE197 PRESENT settled at snapshot, carried). RELEASE198 ABSENT at snapshot, HANGSYNTH160 PRESENT settled at snapshot, PHONEREADY40 PRESENT settled at snapshot, PUSH272 PRESENT at snapshot and PUSH271 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS177 live `7412232192`, margin `-29687808`;
  STATUS177 end `7412031488`, margin `-29888512`;
  STATUS177 endprobe `7413968896`, margin `-27951104`;
  STATUS176 live `7422681088`, margin `-19238912`;
  STATUS176 end `7422644224`, margin `-19275776`;
  STATUS176 endprobe `7422521344`, margin `-19398656`;
  STATUS175 live `7430135808`, margin `-11784192`;
  STATUS175 end `7430107136`, margin `-11812864`;
  STATUS175 endprobe `7432732672`, margin `-9187328`;
  gate `7441920000`.
  delta STATUS178-start vs STATUS177-start `-12967936`, STATUS178-start vs STATUS177-end `-12767232`, STATUS178-start vs STATUS177-endprobe `-14704640`, STATUS178 within-lane end-vs-start `0`, STATUS177 within-lane end-vs-start `-200704`.
  (older carried values via STATUS177 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS178 inventory start:
  `DF_FREE 7399264256`, margin `-42655744` vs gate `7441920000` at 2026-12-12T09:45:54.438646+02:00
  snapshot (inventory log). `7399264256 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS177 start:
  `7399264256-7412232192=-12967936` free (delta token `-12967936`).
  Second snapshot at inventory end: `7399264256`, margin `-42655744`
  at 2026-12-12T09:45:55.328321+02:00,
  delta vs start `0` (volatile within-lane, concurrent lanes),
  delta vs STATUS177 start `-12967936`, delta vs STATUS177 end `-12767232`, delta vs STATUS177 endprobe `-14704640`. STATUS177 within-lane carried:
  end vs start `-200704`. Third reading endprobe: `7398735872`, margin `-43184128`
  at 2026-12-12T09:46:00.769498+02:00 (endprobe log),
  delta vs start `-528384`, delta vs end `-528384`, delta vs STATUS177 start `-13496320` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS178
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS177→178 delta `-12967936` folds no growth claim;
  re-measure live before any build. Margin went from STATUS177 `-29687808` to `-42655744` — **watch gate `7441920000` prominently: FAIL at STATUS178 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (7398735872+1366644356=8765382228 > 7441920000; start-form 7399264256+1366644356=8765908612 > 7441920000).
- RELEASE198-at-snapshot/HANGSYNTH160-at-snapshot/PHONEREADY40-at-snapshot/PUSH272-at-snapshot/PUSH271-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `046a34b9228f93cce79e75a876f78657bfd7aa2c` → `665422da681519d4ce2d3dd39496efdf21e08213`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS178 snapshot
  2026-12-12T09:45:54.438646+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `10.68` h to the fd10 20:26 crossing (`10:40` remaining, 38441 s),
  `10.68` h to the pack10 20:26 crossing (`10:40` remaining, 38455 s),
  `12.18` h to the 21:56 crossing (`12:10` remaining, 43856 s)
  today 2026-12-12 (+02:00). STATUS177 carried remaining tokens:
  `10.73` / `12.23` / `10:43` / `12:13` / `38617` / `38631` / `44032`. STATUS176 carried remaining tokens:
  `10.78` / `12.28` / `10:46` / `10:47` / `12:17` / `38810` / `38824` / `44225`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE197 PRESENT settled at snapshot / RELEASE196 PRESENT settled carried)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE197-AUDIT.md` PRESENT settled at snapshot (29105 B, 157 lines, script `scripts/test-release197.py` PRESENT 15662 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip).
`RELEASE196-AUDIT.md` PRESENT settled carried (audit PRESENT 29762 B there, script `scripts/test-release196.py` PRESENT 15730 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`RELEASE198-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1, tmp lexists=True at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH160-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 73346 B, script PRESENT 12335 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH159-AUDIT.md` PRESENT settled carried (audit PRESENT 57932 B, script `scripts/test-hangsynth159.py` PRESENT 11479 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY40-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 11562 B, script `scripts/test-phoneready40.py` PRESENT 10804 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`RUNBOOK-CURRENT` there as found).
`DEVSESS40-AUDIT.md` PRESENT settled carried (audit PRESENT 19975 B, script `scripts/test-devsess40.py` PRESENT 6940 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`SPEC-CURRENT` there as found).
`PITGATE37-AUDIT.md` PRESENT settled carried (audit PRESENT 9165 B, script `scripts/test-pitgate37.py` PRESENT 7798 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none (`Flash STOP unchanged:` there as found).
`PUSH271-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4310 B, script `scripts/test-push271.py` PRESENT 10439 B at snapshot, PRESENT in HEAD tree, blob `7f0ee6ab8a03b0b8bc779f2ac8ef46d0e884cc1f`) folds none.
`PUSH270-AUDIT.md` PRESENT in HEAD tree carried (audit PRESENT 4349 B, script `scripts/test-push270.py` PRESENT 10769 B at snapshot, PRESENT in HEAD tree, blob `d7870f63ef139786e2c2ab50c663030aa7c2bee7`) folds none.
`PUSH272-AUDIT.md` PRESENT at snapshot (audit PRESENT 4492 B, script `scripts/test-push272.py` PRESENT 10636 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree, commit described is HEAD `665422da681519d4ce2d3dd39496efdf21e08213`) folds none.
`PHOTOREC36-AUDIT.md` PRESENT settled carried (audit PRESENT 12692 B, script `scripts/test-photorec36.py` PRESENT 7600 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC37-AUDIT.md` PRESENT settled carried (audit PRESENT 13012 B, script `scripts/test-photorec37.py` PRESENT 7726 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STATUS177-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 50440 B, script PRESENT 16732 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`665422da681519d4ce2d3dd39496efdf21e08213`, subject quoted C1, moved once since STATUS177) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE197 PRESENT settled at snapshot nor
RELEASE198 ABSENT at snapshot nor HANGSYNTH160 PRESENT settled at snapshot nor PHONEREADY40 PRESENT settled at snapshot nor
PUSH272 PRESENT at snapshot nor PUSH271 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status178.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `665422da` + short token `665422d`
  + full SHA `665422da681519d4ce2d3dd39496efdf21e08213` as found, token form as found `665422da` + parent token `046a34b9` — token form as found `046a34b9` — + short token `046a34b` (token form as found `046a34b9`) + full SHA
  `046a34b9228f93cce79e75a876f78657bfd7aa2c`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 665422da681519d4ce2d3dd39496efdf21e08213` == HEAD `665422da681519d4ce2d3dd39496efdf21e08213`, `0 0`, equality verdict unchanged),
  disk tokens `7399264256` / `-42655744` / `7398735872` / `-43184128` / `-12967936` / `-12767232` / `-14704640` / `-13496320` / `-528384` / `-200704` / `7412232192` / `-29687808` / `7412031488` / `-29888512` / `7413968896` / `-27951104` / `7422681088` / `-19238912` / `7422644224` / `-19275776` / `7422521344` / `-19398656` / `7430135808` / `-11784192` / `7430107136` / `-11812864` / `7432732672` / `-9187328` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7399264256` / `8765382228` / `8765908612`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `10.68` / `12.18` / `10:40` / `12:10` / `38441` / `38455` / `43856` / `10.73` / `12.23` / `10:43` / `12:13` / `38617` / `38631` / `44032` / `10.78` / `12.28` / `10:46` / `10:47` / `12:17` / `38810` / `38824` / `44225`,
  snapshot time `2026-12-12T09:45:54.438646+02:00` / `2026-12-12T09:45:55.328321+02:00` / `2026-12-12T09:46:00.769498+02:00` / `2026-12-12T09:42:59.289940+02:00`), named-source tokens per
  source file (STATUS177, RELEASE197 settled, RELEASE196 settled, HANGSYNTH160 settled, HANGSYNTH159 settled, PHONEREADY40 settled, DEVSESS40 settled, PITGATE37 settled, PUSH272 at-snapshot, PUSH271 in-HEAD, PUSH270 in-HEAD, PHOTOREC36 settled, PHOTOREC37 settled, PHOTOREC38 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE198, PUSH272), not asserted live beyond named-source stable tokens.
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only + gate FAIL/PASS
  printed live (not asserted, volatile); PIT gate
  stat/`Entry #` count, TEST-GUIDE gate token, STOCK-READY slot-order
  + CP/CSC token, PHONE-READY GUIDE44 tokens asserted live
  (52 lines), BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  BOOT gate line `:63`, stale absent tokens absent), OUTCOME GUIDE46
  tokens asserted live (189 lines, `DECISION-ROWS: 27`, `67108864` 0),
  PHOTO gates asserted live (48 lines, 0 `67108864`),
  Downloads CP/CSC DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes;
  sibling audit presence snapshot-only for volatile items, stable named-source tokens asserted).
- Seed `--seed`: copies this audit to `tmp/phase-status178/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status178.py` rc0
  `RESULT PASS` (`logs/phase-status178-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status178.py --seed` rc1
  FAIL on flipped token (`logs/phase-status178-seed.log`).
- Cleanup: `tmp/phase-status178/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status178-pass-postclean.log`,
  `logs/phase-status178-cleanup.log`).
