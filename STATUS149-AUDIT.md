# STATUS149-AUDIT — status delta since STATUS148 (report only)

Lane STATUS149. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status149/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status149-*.log`. Harness: `scripts/test-status149.py`.

Inventory snapshot `logs/phase-status149-inventory.log`, snapshot
2026-12-12T08:03:22.493693+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T08:03:23.344681+02:00. STATUS148 snapshot carried was
2026-12-12T08:01:11.558462+02:00 (end 2026-12-12T08:01:12.667071+02:00).
Concurrent siblings at freeze:

- HEAD is commit `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (full
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, HEADshort-as-found token
  `1697f04e`, short token `1697f04` — token form as found `1697f04e`, plus brief-expected full token `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` for PUSH241 start HEAD (token form as found `d9d4d043`), plus STATUS148 HEAD token `d9d4d043`);
  parent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token `d9d4d043`, short
  token `d9d4d04` — token form as found `d9d4d043`). One commit landed since STATUS148 freeze: HEAD moved
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` -> `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (HEAD subject
  `work: push240 record, status147, release141, health167, assets154, tmpimage142`,
  12 files changed, 2900 insertions(+)).
- `STATUS148-AUDIT.md` PRESENT settled at snapshot (53665 B, 500 lines; script
  `scripts/test-status148.py` PRESENT 16366 B at snapshot, logs count 5,
  `tmp/phase-status148` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7687766016` start / `7687258112` end there.
- `RELEASE161-AUDIT.md` PRESENT at snapshot (30462 B, 161 lines; script `scripts/test-release161.py` PRESENT 15980 B at snapshot, logs count 4,
  `tmp/phase-release161` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip. Carried `RELEASE160-AUDIT.md` PRESENT settled at snapshot (28028 B, 154 lines; script `scripts/test-release160.py` PRESENT 15318 B at snapshot, logs count 5,
  `tmp/phase-release160` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found; folds no gate flip.
- `acpi/HANGSYNTH137-AUDIT.md` ABSENT at snapshot (script `scripts/test-hangsynth137.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-hangsynth137` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot; folds no gate flip. Carried `acpi/HANGSYNTH136-AUDIT.md` PRESENT settled at snapshot (45213 B, 327 lines; script `scripts/test-hangsynth136.py` PRESENT 12140 B at snapshot, logs count 5,
  `tmp/phase-hangsynth136` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `STOCKSESS33-AUDIT.md` PRESENT at snapshot (14499 B, 186 lines; script `scripts/test-stocksess33.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-stocksess33` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `SLOT-ORDER-PROVEN` there as found; folds no supply/gate flip. Carried `STOCKSESS32-AUDIT.md` PRESENT settled at snapshot (15777 B, 209 lines; script `scripts/test-stocksess32.py` PRESENT 11572 B at snapshot, logs count 5,
  `tmp/phase-stocksess32` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `SLOT-ORDER-PROVEN` there as found; folds no gate flip.
- `PUSH241-AUDIT.md` ABSENT at snapshot (script `scripts/test-push241.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-push241` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot;
  brief-expected HEAD token `d9d4d043` (token `d9d4d043`, short token `d9d4d04` — token form as found `d9d4d043`) —
  brief-expected for PUSH241 start HEAD `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (expected at its start, token form as found `d9d4d043`), actual HEAD at snapshot `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`) differs, full as found governs; folds no gate flip.
- `PUSH240-AUDIT.md` PRESENT settled at snapshot (4216 B, 50 lines; script `scripts/test-push240.py` PRESENT 10599 B at snapshot, logs count 4,
  `tmp/phase-push240` ABSENT = lane cleaned; IN HEAD tree blob `09fc3e5580cbc5dd54c961b70cf72ce8fbe00a8e`, its commit is parent of HEAD) —
  was PRESENT settled at snapshot (not in HEAD tree) at STATUS148 snapshot, now settled and in HEAD tree here; folds no gate flip.
- `PITGATE28-AUDIT.md` PRESENT settled at snapshot (8743 B, 176 lines; script `scripts/test-pitgate28.py` PRESENT 7549 B at snapshot, logs count 6,
  `tmp/phase-pitgate28` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  carried; `Flash STOP unchanged:` there as found (`BOOT-SIZE-NOT-FOUND`, dump `size=389`); folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS148 claim → current evidence token → verdict)

| # | STATUS148 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d9d4d04`, full `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (HEADshort-as-found token `d9d4d043`, short token `d9d4d04` — token form as found `d9d4d043`); parent `922e45fc4ac9995de5bff6fe60388457b6404590` (token `922e45fc`, short token `922e45f` — token form as found `922e45fc`) (`STATUS148-AUDIT.md` C1) | HEAD short `1697f04`, full `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (HEADshort-as-found token `1697f04e`, short token `1697f04` — token form as found `1697f04e`, plus brief-expected full token `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` for PUSH241 start HEAD, token form as found `d9d4d043`, plus STATUS148 HEAD token `d9d4d043`); parent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token `d9d4d043`, short token `d9d4d04` — token form as found `d9d4d043`), grandparent `922e45fc4ac9995de5bff6fe60388457b6404590` (token `922e45fc`, short token `922e45f` — token form as found `922e45fc`), ancestor `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (token `7d53cd4c`, short token `7d53cd4` — token form as found `7d53cd4c`), ancestor `a3078cf82f89862211c657b8a780f5773d711774` (token `a3078cf8`, short token `a3078cf` — token form as found `a3078cf8`), ancestor `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (token `9f6aa7f4`, short token `9f6aa7f` — token form as found `9f6aa7f4`), ancestor `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (token `106f87e2`, short token `106f87e` — token form as found `106f87e2`), ancestor `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (token `2e7d736e`, short token `2e7d736`). One commit landed since STATUS148 freeze. HEAD subject (quoted): `work: push240 record, status147, release141, health167, assets154, tmpimage142`, 12 files changed, 2900 insertions(+). Parent subject: `work: push239 record, status146, release140, health166, assets153, tmpimage141`, 12 files changed, 2884 insertions(+). Grandparent subject: `work: push238 record, status145, release139, health165, assets152, tmpimage140`, 12 files changed, 2868 insertions(+). `STATUS148-AUDIT.md` PRESENT settled at snapshot; `RELEASE161-AUDIT.md` PRESENT at snapshot; `RELEASE160-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH137-AUDIT.md` ABSENT at snapshot; `acpi/HANGSYNTH136-AUDIT.md` PRESENT settled at snapshot; `STOCKSESS33-AUDIT.md` PRESENT at snapshot; `STOCKSESS32-AUDIT.md` PRESENT settled at snapshot; `PUSH241-AUDIT.md` ABSENT at snapshot (brief-expected start HEAD token `d9d4d043` — brief-expected for PUSH241 start HEAD, token form as found `d9d4d043`, actual HEAD at snapshot token `1697f04e` differs), absent from HEAD tree; `PUSH240-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `09fc3e5580cbc5dd54c961b70cf72ce8fbe00a8e`, its commit is parent of HEAD. Living-doc blobs UNCHANGED at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS148-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS148 carried) | UNCHANGED |
| C3 | Remote equality at STATUS148 snapshot: `git ls-remote origin HEAD = d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` == local HEAD `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS148-AUDIT.md` C3) | Equality still holds at STATUS149 snapshot: `ls-remote origin HEAD = 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` == local HEAD full SHA `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` at snapshot 2026-12-12T08:03:22.493693+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value moved, tracked in C1). Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS148-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE161 PRESENT at snapshot folds no photo; RELEASE160 PRESENT settled at snapshot folds no photo; HANGSYNTH137 ABSENT at snapshot supplies no photo; HANGSYNTH136 PRESENT settled at snapshot folds no photo; STOCKSESS33 PRESENT at snapshot folds no photo; STOCKSESS32 PRESENT settled at snapshot folds no photo; PITGATE28 PRESENT settled at snapshot folds no photo; PUSH241 ABSENT at snapshot supplies no photo; PUSH240 PRESENT settled at snapshot folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS148-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS148; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS148-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7687766016` margin `+245846016` vs gate `7441920000`, start `7687766016` end `7687258112`, within-lane `-507904`; delta vs STATUS147 start `-9011200` (`STATUS148-AUDIT.md` C7) | STATUS149 live `7680053248` margin `+238133248` at 2026-12-12T08:03:22.493693+02:00 snapshot (inventory log; §Disk). STATUS148 `7687766016` / `245846016` start and `7687258112` / `245338112` end carried; delta `-7712768` vs STATUS148 start and `-7204864` vs STATUS148 end (end-vs-end form). End `7680053248` margin `+238133248`, within-lane `0`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS148-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` identical to STATUS148 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS148 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE161 PRESENT at snapshot folds no flash GO; RELEASE160 PRESENT settled at snapshot folds no flash GO; HANGSYNTH137 ABSENT at snapshot supplies no flash GO; HANGSYNTH136 PRESENT settled at snapshot folds no flash GO; STOCKSESS33 PRESENT at snapshot folds no flash GO; STOCKSESS32 PRESENT settled at snapshot folds no flash GO; PITGATE28 PRESENT settled at snapshot folds no flash GO (`Flash STOP unchanged:` there); PUSH241 ABSENT at snapshot supplies no flash GO; PUSH240 PRESENT settled at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS148-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (no new bundle touches PHONE-READY, §Git); PHONEREADY31 PRESENT settled form supplies no U-gap reopening; RELEASE161 PRESENT at snapshot supplies no U-gap reopening; RELEASE160 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH137 ABSENT at snapshot supplies no U-gap reopening; HANGSYNTH136 PRESENT settled at snapshot supplies no U-gap reopening; STOCKSESS33 PRESENT at snapshot supplies no U-gap reopening; STOCKSESS32 PRESENT settled at snapshot supplies no U-gap reopening; PITGATE28 PRESENT settled at snapshot folds no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS148-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE161 PRESENT at snapshot supplies none; RELEASE160 PRESENT settled at snapshot folds none; HANGSYNTH137 ABSENT at snapshot supplies none; HANGSYNTH136 PRESENT settled at snapshot folds none; STOCKSESS33 PRESENT at snapshot supplies none; STOCKSESS32 PRESENT settled at snapshot folds none; PITGATE28 PRESENT settled at snapshot folds none; PUSH241 ABSENT at snapshot supplies none; PUSH240 PRESENT settled at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE160-AUDIT.md` sibling snapshot-or-absent in STATUS148 was PRESENT settled at snapshot (`STATUS148-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE161-AUDIT.md` PRESENT at snapshot (30462 B, 161 lines, script `scripts/test-release161.py` PRESENT 15980 B at snapshot, logs count 4, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. RELEASE160 PRESENT settled at snapshot supplies none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS148-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS148 carried + live readlink this lane). No fetch verdict since STATUS148 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH135 lineage (`STATUS148-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH136-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE161 PRESENT at snapshot. RELEASE161 PRESENT at snapshot folds no chain flip; RELEASE160 PRESENT settled at snapshot folds no chain flip; HANGSYNTH137 ABSENT at snapshot folds no chain flip; HANGSYNTH136 PRESENT settled at snapshot folds no chain flip; STOCKSESS33 PRESENT at snapshot folds no chain flip; PITGATE28 PRESENT settled at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS148 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS148) stands; RELEASE161 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH136 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE161 PRESENT at snapshot and
PITGATE28 PRESENT settled at snapshot fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS148 snapshot (2026-12-12T08:01:11.558462+02:00, HEAD `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`):
`STATUS148-AUDIT.md` PRESENT settled at snapshot (53665 B; script PRESENT 16366 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7687766016` start / `7687258112` end there);
`RELEASE161-AUDIT.md` PRESENT at snapshot (30462 B; script PRESENT 15980 B, logs count 4, tmp absent at snapshot;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`RELEASE160-AUDIT.md` PRESENT settled at snapshot (28028 B; script PRESENT 15318 B, logs count 5, tmp absent;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH137-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH136-AUDIT.md` PRESENT settled at snapshot (45213 B; script PRESENT 12140 B, logs count 5, tmp absent;
absent from HEAD tree; folds no gate flip);
`STOCKSESS33-AUDIT.md` PRESENT at snapshot (14499 B; script ABSENT at snapshot, logs count 0, tmp PRESENT at snapshot;
absent from HEAD tree; folds no gate flip);
`STOCKSESS32-AUDIT.md` PRESENT settled at snapshot (15777 B; script PRESENT 11572 B, logs count 5, tmp absent;
absent from HEAD tree; folds no gate flip);
`PITGATE28-AUDIT.md` PRESENT settled at snapshot (8743 B; script PRESENT 7549 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`PUSH241-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD tree; brief-expected start HEAD token `d9d4d043` — token form as found `d9d4d043` for PUSH241 start HEAD, actual HEAD at snapshot token `1697f04e` differs; folds no gate flip);
`PUSH240-AUDIT.md` PRESENT settled at snapshot (4216 B; script PRESENT 10599 B, logs count 4, tmp absent;
IN HEAD tree blob `09fc3e5580cbc5dd54c961b70cf72ce8fbe00a8e`, its commit is parent of HEAD; folds no gate flip).
HEAD moved since STATUS148 snapshot (`d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` -> `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`),
remote value moved with HEAD (remote `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` == local `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, `0 0` at new HEAD),
and the disk value moved among STATUS148 claims (§Delta C7, plus C1 HEAD, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE161-PRESENT-at-snapshot folds none; RELEASE160-settled folds none; HANGSYNTH137-ABSENT-at-snapshot supplies none; HANGSYNTH136-settled folds none;
STOCKSESS33-PRESENT-at-snapshot folds none;
STOCKSESS32-settled folds none;
PITGATE28-settled folds none;
PUSH241-ABSENT-at-snapshot supplies none;
PUSH240-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `1697f04`; HEADshort token `1697f04e`; HEAD full
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (inventory log), parent
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` (token `d9d4d043` — token form as found `d9d4d043`,
  short token `d9d4d04`, subject
  `work: push239 record, status146, release140, health166, assets153, tmpimage141`,
  12 files changed, 2884 insertions(+)), whose parent is
  `922e45fc4ac9995de5bff6fe60388457b6404590` (token `922e45fc`,
  short token `922e45f`, subject `work: push238 record, status145, release139, health165, assets152, tmpimage140`,
  12 files changed, 2868 insertions(+)), whose parent is
  `7d53cd4c9c24e4e6f2d6a5a319a96479d2ce992f` (token `7d53cd4c`,
  short token `7d53cd4`, subject `work: push237 record, status144, release138, health164, assets151, tmpimage139`,
  12 files changed, 2870 insertions(+)), whose parent is
  `a3078cf82f89862211c657b8a780f5773d711774` (token `a3078cf8`,
  short token `a3078cf`, subject `work: push236 record, status143, release137, health163, assets150, tmpimage138`,
  12 files changed, 2863 insertions(+)), whose parent is
  `9f6aa7f446d6d734eb48143b6feb99d0d99c5a52` (token `9f6aa7f4`,
  short token `9f6aa7f`, subject `work: push235 record, status142, release136, health162, assets149, tmpimage137`,
  12 files changed, 2830 insertions(+)), whose parent is
  `106f87e2628c54c5cf884cc8444c5c431adb8d8d` (token `106f87e2`,
  short token `106f87e`, subject `work: push234 record, status141, release135, health161, assets148, tmpimage136`,
  12 files changed, 2813 insertions(+)), whose parent is
  `2e7d736edfa59509ec5025d7c664f8d6a2c4f77f` (token `2e7d736e`,
  short token `2e7d736`, subject `work: push233 record, status140, release134, health160, assets147, tmpimage135`,
  12 files changed, 2685 insertions(+)), whose parent is
  `a2aa749d164da4df6faaab91f65fe6ef3becaf55` (token `a2aa749d`,
  short token `a2aa749`, subject `work: push232 record, status139, release133, health159, assets146, tmpimage134`,
  12 files changed, 2654 insertions(+)).
  HEAD subject (moved since STATUS148, quoted verbatim from `git log`):
  `work: push240 record, status147, release141, health167, assets154, tmpimage142`.
  Bundle = ASSETS154/HEALTH167/PUSH240/RELEASE141/STATUS147/TMPIMAGE142 audits + scripts (12 files changed, 2900 insertions(+))
  (inventory `show --stat`). `STATUS148-AUDIT.md` /
  `RELEASE161-AUDIT.md` /
  `RELEASE160-AUDIT.md` /
  `acpi/HANGSYNTH137-AUDIT.md` /
  `acpi/HANGSYNTH136-AUDIT.md` /
  `STOCKSESS33-AUDIT.md` /
  `STOCKSESS32-AUDIT.md` /
  `PUSH241-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree), except PUSH240-AUDIT.md in HEAD tree as below.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS148 headline HEAD was `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`
  — HEAD moved since (C1 CHANGED). Attribution:
  subjects quoted above and the 12-file bundles; PUSH241 audit absent at snapshot (successor recheck if its files land as a bundle — brief-expected start HEAD token `d9d4d043` for PUSH241, token form as found `d9d4d043`, HEAD at snapshot token `1697f04e` differs).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`
  == local HEAD full SHA `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `1697f04e`;
  remote value moved with HEAD).
- STATUS148 sibling snapshot-or-absent PRESENT settled:
  `STATUS148-AUDIT.md` PRESENT at snapshot (53665 B, 500 lines; script `scripts/test-status148.py` PRESENT 16366 B at snapshot;
  `logs/phase-status148-*` count 5 at snapshot;
  `tmp/phase-status148` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7687766016` start / `7687258112` end there. Folds no gate flip.
- RELEASE161 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE161-AUDIT.md` PRESENT at snapshot (30462 B, 161 lines; script `scripts/test-release161.py` PRESENT 15980 B at snapshot;
  `logs/phase-release161-*` count 4 at snapshot;
  `tmp/phase-release161` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE160 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE160-AUDIT.md` PRESENT at snapshot (28028 B, 154 lines; script `scripts/test-release160.py` PRESENT 15318 B at snapshot;
  `logs/phase-release160-*` count 5 at snapshot;
  `tmp/phase-release160` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- HANGSYNTH137 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH137-AUDIT.md` ABSENT at snapshot (script `scripts/test-hangsynth137.py` ABSENT at snapshot;
  `logs/phase-hangsynth137-*` count 0 at snapshot;
  `tmp/phase-hangsynth137` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — supplies no gate flip.
- HANGSYNTH136 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH136-AUDIT.md` PRESENT at snapshot (45213 B, 327 lines; script `scripts/test-hangsynth136.py` PRESENT 12140 B at snapshot;
  `logs/phase-hangsynth136-*` count 5 at snapshot;
  `tmp/phase-hangsynth136` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged` there as found. Folds no gate flip.
- STOCKSESS33 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKSESS33-AUDIT.md` PRESENT at snapshot (14499 B, 186 lines; script `scripts/test-stocksess33.py` ABSENT at snapshot;
  `logs/phase-stocksess33-*` count 0 at snapshot;
  `tmp/phase-stocksess33` PRESENT at snapshot; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- STOCKSESS32 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKSESS32-AUDIT.md` PRESENT at snapshot (15777 B, 209 lines; script `scripts/test-stocksess32.py` PRESENT 11572 B at snapshot;
  `logs/phase-stocksess32-*` count 5 at snapshot;
  `tmp/phase-stocksess32` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PITGATE28 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE28-AUDIT.md` PRESENT at snapshot (8743 B, 176 lines; script `scripts/test-pitgate28.py` PRESENT 7549 B at snapshot;
  `logs/phase-pitgate28-*` count 6 at snapshot;
  `tmp/phase-pitgate28` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- PUSH241 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH241-AUDIT.md` ABSENT at snapshot (script `scripts/test-push241.py` ABSENT at snapshot;
  `logs/phase-push241-*` count 1 at snapshot;
  `tmp/phase-push241` PRESENT at snapshot; absent from HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`) — brief-expected start HEAD token `d9d4d043` expected for PUSH241 (brief, token form as found `d9d4d043`, brief-expected full `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`), actual HEAD at snapshot `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`) differs, full as found governs; successor recheck, not folded beyond snapshot. Supplies no gate flip.
- PUSH240 sibling snapshot-or-absent PRESENT settled:
  `PUSH240-AUDIT.md` PRESENT at snapshot (4216 B, 50 lines; script `scripts/test-push240.py` PRESENT 10599 B at snapshot;
  `logs/phase-push240-*` count 4 at snapshot;
  `tmp/phase-push240` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` blob `09fc3e5580cbc5dd54c961b70cf72ce8fbe00a8e`, its commit is parent of HEAD) — was present settled not in HEAD tree at STATUS148 snapshot, now in HEAD tree; HEAD parent `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca` there (token `d9d4d043`). Folds no gate flip.
- PUSH239 sibling snapshot-or-absent PRESENT settled carried:
  `PUSH239-AUDIT.md` PRESENT at snapshot (4140 B, 50 lines; script `scripts/test-push239.py` PRESENT 10579 B at snapshot;
  `logs/phase-push239-*` count 4 at snapshot;
  `tmp/phase-push239` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` blob `bc7755ffffcf28ec6fe1f2c55a57a4386168cc26`) — carried settled form. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS148). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS148). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS148 HEAD `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS148 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS148. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS148 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS29/DEVSESS28 lanes, no photo landed. PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE161 PRESENT at snapshot folds no photo; RELEASE160 PRESENT settled at snapshot folds no photo; HANGSYNTH137 ABSENT at snapshot supplies no photo; HANGSYNTH136 PRESENT settled at snapshot folds no photo; STOCKSESS33 PRESENT at snapshot folds no photo; STOCKSESS32 PRESENT settled at snapshot folds no photo; PITGATE28 PRESENT settled at snapshot folds no photo; PUSH241 ABSENT at snapshot supplies no photo; PUSH240 PRESENT settled at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE161-PRESENT-at-snapshot/
   RELEASE160-settled/HANGSYNTH137-ABSENT-at-snapshot/HANGSYNTH136-settled/STOCKSESS33-PRESENT-at-snapshot/STOCKSESS32-settled/PITGATE28-settled/PUSH241-ABSENT-at-snapshot/PUSH240-settled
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
   PITGATE28 PRESENT settled at snapshot folds no supply change; RELEASE161 PRESENT at snapshot folds no supply change; RELEASE160 PRESENT settled at snapshot folds no supply change; HANGSYNTH137 ABSENT at snapshot supplies no supply change; HANGSYNTH136 PRESENT settled at snapshot folds no supply change; STOCKSESS33 PRESENT at snapshot folds no supply change (`SLOT-ORDER-PROVEN` there); STOCKSESS32 PRESENT settled at snapshot folds no supply change.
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
presence does not satisfy a real-dir link. STATUS148 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS149 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS148 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS148 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH136-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE161 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS148,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH136 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE161 PRESENT at snapshot, carried). RELEASE161 PRESENT at snapshot and PITGATE28 PRESENT settled at snapshot fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS148 live `7687766016`, margin `+245846016`;
  STATUS148 end `7687258112`, margin `+245338112`;
  STATUS147 live `7696777216`, margin `+254857216`;
  STATUS147 end `7696732160`, margin `+254812160`;
  STATUS146 live `7710105600`, margin `+268185600`;
  STATUS146 end `7681576960`, margin `+239656960`;
  STATUS145 live `7723339776`, margin `+281419776`;
  STATUS145 end `7723073536`, margin `+281153536`;
  STATUS144 live `7727730688`, margin `+285810688`;
  STATUS144 end `7730622464`, margin `+288702464`;
  STATUS143 live `7733112832`, margin `+291192832`;
  STATUS143 end `7732854784`, margin `+290934784`;
  STATUS142 live `7743963136`, margin `+302043136`;
  STATUS142 end `7745736704`, margin `+303816704`;
  STATUS141 live `7754543104`, margin `+312623104`;
  STATUS141 end `7754534912`, margin `+312614912`;
  STATUS140 live `7764090880`, margin `+322170880`;
  STATUS140 end `7764070400`, margin `+322150400`;
  STATUS139 live `7772102656`, margin `+330182656`;
  STATUS139 end `7771926528`, margin `+330006528`;
  STATUS138 live `7780634624`, margin `+338714624`;
  STATUS138 end `7780397056`, margin `+338477056`;
  STATUS137 live `7786147840`, margin `+344227840`;
  STATUS136 live `7801589760`, margin `+359669760`;
  STATUS135 live `7773982720`, margin `+332062720`;
  STATUS134 live `7822286848`, margin `+380366848`;
  gate `7441920000`.
  delta STATUS149-start vs STATUS148-start `-7712768`, STATUS149-start vs STATUS148-end `-7204864`, STATUS149-end vs STATUS148-start `-7712768`, STATUS149-end vs STATUS148-end `-7204864`, STATUS149 within-lane end-vs-start `0`, STATUS148 within-lane end-vs-start `-507904`, STATUS147 within-lane end-vs-start `-45056`, STATUS146 within-lane end-vs-start `-28528640`, STATUS145 within-lane end-vs-start `-266240`, STATUS144 within-lane end-vs-start `+2891776`, STATUS143 within-lane end-vs-start `-258048`, STATUS142 within-lane end-vs-start `+1773568`, STATUS141 within-lane end-vs-start `-8192`, STATUS140 within-lane end-vs-start `-20480`, STATUS139 within-lane end-vs-start `-176128`, STATUS138 within-lane end-vs-start `-237568`.
  (older carried values via STATUS148 §Disk, not re-counted here.)
- Live at STATUS149 inventory start: `DF_FREE 7680053248`, margin
  `+238133248` vs gate `7441920000` at 2026-12-12T08:03:22.493693+02:00
  snapshot (inventory log). Trend vs STATUS148 start:
  `7680053248-7687766016=-7712768` free (delta token `-7712768`).
  Second snapshot at inventory end: `7680053248`, margin `+238133248`
  at 2026-12-12T08:03:23.344681+02:00,
  delta vs start `0` (volatile within-lane, concurrent lanes),
  delta vs STATUS148 start `-7712768`, delta vs STATUS148 end `-7204864`,
  start delta vs STATUS148 end `-7204864`. STATUS148 within-lane carried:
  end vs start `-507904`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS149
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS148→149 delta `-7712768` folds no growth claim;
  re-measure live before any build.
- RELEASE161-PRESENT-at-snapshot/RELEASE160-settled/HANGSYNTH137-ABSENT-at-snapshot/HANGSYNTH136-settled/STOCKSESS33-PRESENT-at-snapshot/STOCKSESS32-settled/PITGATE28-settled at snapshot, PUSH241-ABSENT-at-snapshot/PUSH240-settled siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` since STATUS148),
  bundle is the 12-file push240 record bundle, no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS149 snapshot
  2026-12-12T08:03:22.493693+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `12.39` h to the fd10 20:26 crossing (`12:23` remaining, 44594 s),
  `12.39` h to the pack10 20:26 crossing (`12:23` remaining, 44608 s),
  `13.89` h to the 21:56 crossing (`13:53` remaining, 50009 s)
  today 2026-12-12 (+02:00). STATUS148 carried remaining tokens:
  `12.42` / `12.43` / `13.93` / `12:25` / `13:55` / `44724` / `44738` / `50139`. STATUS147 carried remaining tokens:
  `12.48` / `13.98` / `12:28` / `12:29` / `13:59` / `44927` / `44941` / `50342`. STATUS146 carried remaining tokens:
  `12.54` / `14.04` / `12:32` / `14:02` / `45138` / `45152` / `50553`. STATUS145 carried remaining tokens:
  `12.57` / `12.58` / `14.08` / `12:34` / `14:04` / `45267` / `45281` / `50682`. STATUS144 carried remaining tokens:
  `12.62` / `12.63` / `14.13` / `12:37` / `14:07` / `45445` / `45459` / `50860`. STATUS143 carried remaining tokens:
  `12.67` / `12.68` / `14.18` / `12:40` / `14:10` / `45627` / `45641` / `51042`. STATUS142 carried remaining tokens:
  `12.71` / `14.21` / `12:42` / `14:12` / `45746` / `51161`. STATUS141 carried remaining tokens:
  `12.76` / `14.27` / `12:45` / `14:15` / `45939` / `51354`. STATUS140 carried remaining tokens:
  `12.83` / `14.33` / `12:49` / `14:19` / `46179` / `46193` / `51594`. STATUS139 carried remaining tokens:
  `12.88` / `14.38` / `12:52` / `14:22` / `46351` / `46365` / `51766`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE161 PRESENT at snapshot / RELEASE160 PRESENT settled at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE161-AUDIT.md` PRESENT at snapshot (30462 B, 161 lines, script `scripts/test-release161.py` PRESENT 15980 B at snapshot, logs count 4, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip; RELEASE160 PRESENT settled at snapshot supplies none new).
`RELEASE160-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 28028 B, script `scripts/test-release160.py` PRESENT 15318 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none. Carried `RELEASE159-AUDIT.md` PRESENT settled form folds none.
`acpi/HANGSYNTH137-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot, absent from HEAD tree) supplies none.
`acpi/HANGSYNTH136-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 45213 B, script `scripts/test-hangsynth136.py` PRESENT 12140 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKSESS33-AUDIT.md` PRESENT at snapshot (audit PRESENT 14499 B, script `scripts/test-stocksess33.py` ABSENT at snapshot, logs count 0, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`STOCKSESS32-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 15777 B, script `scripts/test-stocksess32.py` PRESENT 11572 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE28-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8743 B, script PRESENT 7549 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH241-AUDIT.md` ABSENT at snapshot (script `scripts/test-push241.py` ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`PUSH240-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push240.py` PRESENT 10599 B at snapshot, logs count 4, tmp ABSENT at snapshot, IN HEAD tree blob `09fc3e5580cbc5dd54c961b70cf72ce8fbe00a8e`, its commit is parent of HEAD) folds none.
`STATUS148-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 53665 B, script PRESENT 16366 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, subject quoted C1, moved since STATUS148) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE161 PRESENT at snapshot nor RELEASE160 PRESENT settled at snapshot nor
HANGSYNTH137 ABSENT at snapshot nor HANGSYNTH136 PRESENT settled at snapshot nor
STOCKSESS33 PRESENT at snapshot nor
STOCKSESS32 PRESENT settled at snapshot nor PITGATE28 PRESENT settled at snapshot nor
PUSH241 ABSENT at snapshot nor PUSH240 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status149.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `1697f04e` + short token `1697f04`
  + full SHA `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` as found, brief-expected HEAD token `d9d4d043` + HEAD token `d9d4d043` — token form as found `d9d4d043` — + short token `d9d4d04` (token form as found `d9d4d04`) + full SHA
  `d9d4d043dd335c2238209c6cd0811a5a7e02c3ca`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` == HEAD `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1`, `0 0`, equality verdict unchanged),
  disk tokens `7680053248` / `238133248` / `7687766016` / `245846016` / `7687258112` / `245338112` / `-7712768` / `-7204864` / `7696777216` / `254857216` / `7696732160` / `254812160` / `7710105600` / `268185600` / `7681576960` / `239656960` / `7723339776` / `281419776` / `7723073536` / `281153536` / `7727730688` / `285810688` / `7730622464` / `288702464` / `7733112832` / `291192832` / `7732854784` / `290934784` / `7743963136` / `302043136` / `7745736704` / `303816704` / `7754543104` / `312623104` / `7754534912` / `312614912` / `7764090880` / `322170880` / `7764070400` / `322150400` / `7772102656` / `330182656` / `7771926528` / `330006528` / `-8192` / `-20480` / `-176128` / `7780634624` / `338714624` / `7780397056` / `338477056` / `-237568` / `7786147840` / `344227840` / `7801589760` / `359669760` / `7773982720` / `332062720` / `7822286848` / `380366848` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `12.39` /
  `13.89` / `12:23` /
  `13:53` / `44594` /
  `44608` / `50009` / `12.42` / `12.43` / `13.93` / `12:25` /
  `13:55` / `44724` /
  `44738` / `50139` / `12.48` / `13.98` / `12:28` /
  `12:29` / `13:59` / `44927` / `44941` / `50342` / `12.54` / `14.04` / `12:32` /
  `14:02` / `45138` / `45152` / `50553` / `12.57` / `12.58` / `14.08` / `12:34` /
  `14:04` / `45267` / `45281` / `50682` / `12.62` / `12.63` / `14.13` / `12:37` /
  `14:07` / `45445` / `45459` / `50860` / `12.67` / `12.68` / `14.18` / `12:40` /
  `14:10` / `45627` / `45641` / `51042` / `12.71` / `14.21` / `12:42` /
  `14:12` / `45746` / `51161` / `12.76` / `14.27` / `12:45` /
  `14:15` / `45939` / `51354` / `12.83` / `14.33` / `12:49` /
  `14:19` / `46179` / `46193` / `51594` / `12.88` / `14.38` / `12:52` /
  `14:22` / `46351` / `46365` / `51766`,
  snapshot time `2026-12-12T08:03:22.493693+02:00` / `2026-12-12T08:03:23.344681+02:00` / `2026-12-12T08:01:11.558462+02:00` / `2026-12-12T08:01:12.667071+02:00`), named-source tokens per
  source file (STATUS148, RELEASE161, RELEASE160 settled, HANGSYNTH137 absent-snapshot predecessor HANGSYNTH136 settled, STOCKSESS33, STOCKSESS32 settled, PITGATE28 settled, PUSH241 absent-snapshot predecessor PUSH240 settled, PUSH239 settled carried, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote, not asserted live beyond named-source stable tokens. HANGSYNTH137 ABSENT at snapshot only is snapshot-only for audit/script/tmp state, stable named-source tokens asserted for present predecessors.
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
- Seed `--seed`: copies this audit to `tmp/phase-status149/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status149.py` rc0
  `RESULT PASS` (`logs/phase-status149-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status149.py --seed` rc1
  FAIL on flipped token (`logs/phase-status149-seed.log`).
- Cleanup: `tmp/phase-status149/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status149-pass-postclean.log`,
  `logs/phase-status149-cleanup.log`).
