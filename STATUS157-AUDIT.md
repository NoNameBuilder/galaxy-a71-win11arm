# STATUS157-AUDIT — status delta since STATUS156 (report only)

Lane STATUS157. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status157/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status157-*.log`. Harness: `scripts/test-status157.py`.

Inventory snapshot `logs/phase-status157-inventory.log`, snapshot
2026-12-12T08:22:52.244153+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T08:22:53.271901+02:00. STATUS156 snapshot carried was
2026-12-12T08:20:34.686295+02:00 (end 2026-12-12T08:20:36.336039+02:00).
Concurrent siblings at freeze:

- HEAD is commit `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (full
  `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, HEADshort-as-found token
  `159c2d4f`, short token `159c2d4` — token form as found `159c2d4f`, plus
  brief-expected full token `36925baae5644921d928475fb7de253ab37776fd` for
  PUSH249 start HEAD (token form as found `36925baa`), plus STATUS156 HEAD
  token `eb4e9d3e`, plus parent token `36925baa`);
  parent `36925baae5644921d928475fb7de253ab37776fd` (token `36925baa`, short
  token `36925ba` — token form as found `36925baa`). Two commits landed
  since STATUS156 freeze: HEAD moved
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` → `36925baae5644921d928475fb7de253ab37776fd` → `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`
  (HEAD subject
  `work: push248 record, status155, release149, health175, assets162, tmpimage150`,
  12 files changed, 2832 insertions(+)).
- `STATUS156-AUDIT.md` PRESENT settled at snapshot (60234 B, 544 lines; script
  `scripts/test-status156.py` PRESENT 17274 B at snapshot, logs count 5,
  `tmp/phase-status156` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `7624822784` start / `7624347648` end there.
- `RELEASE172-AUDIT.md` PRESENT at snapshot (30876 B, 164 lines; script `scripts/test-release172.py` PRESENT 16214 B at snapshot, logs count 2,
  `tmp/phase-release172` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip. Carried `RELEASE171-AUDIT.md` PRESENT settled at snapshot (30682 B, 163 lines; script `scripts/test-release171.py` PRESENT 16014 B at snapshot, logs count 6,
  `tmp/phase-release171` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found; folds no gate flip.
- `acpi/HANGSYNTH143-AUDIT.md` PRESENT settled at snapshot (59084 B, 384 lines; script `scripts/test-hangsynth143.py` PRESENT 14565 B at snapshot, logs count 5,
  `tmp/phase-hangsynth143` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip. Carried `acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot (50647 B, 365 lines; script `scripts/test-hangsynth142.py` PRESENT 12555 B at snapshot, logs count 5,
  `tmp/phase-hangsynth142` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip.
- `PITGATE32-AUDIT.md` PRESENT settled at snapshot (8760 B, 177 lines; script `scripts/test-pitgate32.py` PRESENT 7735 B at snapshot, logs count 6,
  `tmp/phase-pitgate32` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found; folds no gate flip. Carried `PITGATE31-AUDIT.md` PRESENT settled at snapshot (8761 B, 177 lines; script `scripts/test-pitgate31.py` PRESENT 7735 B at snapshot, logs count 6,
  `tmp/phase-pitgate31` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found; folds no gate flip.
- `PUSH249-AUDIT.md` ABSENT at snapshot (script `scripts/test-push249.py` ABSENT at snapshot, logs count 2,
  `tmp/phase-push249` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (in-flight);
  brief-expected HEAD token `36925baa` (token `36925baa`, short token `36925ba` — token form as found `36925baa`) —
  brief-expected for PUSH249 start HEAD `36925baae5644921d928475fb7de253ab37776fd` (expected at its start, token form as found `36925baa`), actual HEAD at snapshot `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (token `159c2d4f`) differs from brief-expected start; full as found governs; folds no gate flip; PUSH249 may land after snapshot (successor recheck).
- `PUSH248-AUDIT.md` PRESENT settled at snapshot (4507 B, 50 lines; script `scripts/test-push248.py` PRESENT 10575 B at snapshot, logs count 5,
  `tmp/phase-push248` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `b6e9237d8d21bcfe14882a02af49523fdff20c05`, its commit is HEAD) —
  was ABSENT at STATUS156 snapshot, now settled present in HEAD tree; folds no gate flip.
- `PUSH247-AUDIT.md` PRESENT settled at snapshot (4495 B, 50 lines; script `scripts/test-push247.py` PRESENT 10563 B at snapshot, logs count 5,
  `tmp/phase-push247` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `82ae7acf9d6f636f2c30c4ba99776649f52d796e`, its commit is HEAD parent) —
  carried settled form; folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS156 claim → current evidence token → verdict)

| # | STATUS156 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `eb4e9d3`, full `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (HEADshort-as-found token `eb4e9d3e`, short token `eb4e9d3` — token form as found `eb4e9d3e`); parent `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4`, short token `80fde4b` — token form as found `80fde4b4`) (`STATUS156-AUDIT.md` C1) | HEAD short `159c2d4`, full `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (HEADshort-as-found token `159c2d4f`, short token `159c2d4` — token form as found `159c2d4f`, plus brief-expected full token `36925baae5644921d928475fb7de253ab37776fd` for PUSH249 start HEAD, token form as found `36925baa`, plus STATUS156 HEAD token `eb4e9d3e`); parent `36925baae5644921d928475fb7de253ab37776fd` (token `36925baa`, short token `36925ba` — token form as found `36925baa`), grandparent `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token `eb4e9d3e`, short token `eb4e9d3` — token form as found `eb4e9d3e`), ancestor `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4`, short token `80fde4b` — token form as found `80fde4b4`), ancestor `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token `ceb62d36`, short token `ceb62d3` — token form as found `ceb62d36`). Two commits landed since STATUS156 freeze. HEAD subject (quoted): `work: push248 record, status155, release149, health175, assets162, tmpimage150`, 12 files changed, 2832 insertions(+). Parent subject: `work: push247 record, status154, release148, health174, assets161, tmpimage149`, 12 files changed, 2790 insertions(+). Grandparent subject: `work: push246 record, status153, release147, health173, assets160, tmpimage148`, 12 files changed, 2746 insertions(+). `STATUS156-AUDIT.md` PRESENT settled at snapshot; `RELEASE172-AUDIT.md` PRESENT at snapshot; `RELEASE171-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH143-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot; `PITGATE32-AUDIT.md` PRESENT settled at snapshot; `PITGATE31-AUDIT.md` PRESENT settled at snapshot; `PUSH249-AUDIT.md` ABSENT at snapshot (brief-expected start HEAD token `36925baa` — brief-expected for PUSH249 start HEAD, token form as found `36925baa`, HEAD at snapshot token `159c2d4f` differs, full as found governs), absent from HEAD tree; `PUSH248-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `b6e9237d8d21bcfe14882a02af49523fdff20c05`, its commit is HEAD; `PUSH247-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `82ae7acf9d6f636f2c30c4ba99776649f52d796e`, its commit is HEAD parent. Living-doc blobs UNCHANGED at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS156-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS156 carried) | UNCHANGED |
| C3 | Remote equality at STATUS156 snapshot: `git ls-remote origin HEAD = eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` == local HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS156-AUDIT.md` C3) | Equality still holds at STATUS157 snapshot: `ls-remote origin HEAD = 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` == local HEAD full SHA `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` at snapshot 2026-12-12T08:22:52.244153+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value itself moved, C1). Any later push (PUSH249 may land) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS156-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE172 PRESENT at snapshot folds no photo; RELEASE171 PRESENT settled at snapshot folds no photo; HANGSYNTH143 PRESENT settled at snapshot folds no photo; HANGSYNTH142 PRESENT settled at snapshot folds no photo; PITGATE32 PRESENT settled at snapshot folds no photo; PITGATE31 PRESENT settled at snapshot folds no photo; PUSH249 ABSENT at snapshot supplies no photo; PUSH248 PRESENT settled at snapshot folds no photo; PUSH247 PRESENT settled at snapshot folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS156-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS156; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS156-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7624822784` margin `+182902784` vs gate `7441920000`, start `7624822784` end `7624347648`, within-lane `-475136`; delta vs STATUS155 start `-2215936` (`STATUS156-AUDIT.md` C7) | STATUS157 live `7611789312` margin `+169869312` at 2026-12-12T08:22:52.244153+02:00 snapshot (inventory log; §Disk). STATUS156 `7624822784` / `182902784` start and `7624347648` / `182427648` end carried; delta `-13033472` vs STATUS156 start and `-12558336` vs STATUS156 end (start-vs-end form). End `7611723776` margin `+169803776`, within-lane `-65536`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS156-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` identical to STATUS156 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS156 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE172 PRESENT at snapshot folds no flash GO; RELEASE171 PRESENT settled at snapshot folds no flash GO; HANGSYNTH143 PRESENT settled at snapshot folds no flash GO; HANGSYNTH142 PRESENT settled at snapshot folds no flash GO; PITGATE32 PRESENT settled at snapshot folds no flash GO (`Flash STOP unchanged:` there); PITGATE31 PRESENT settled at snapshot folds no flash GO; PUSH249 ABSENT at snapshot supplies no flash GO; PUSH248 PRESENT settled at snapshot folds no flash GO; PUSH247 PRESENT settled at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS156-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (new bundles touch no living doc, §Git); PHONEREADY34 PRESENT settled at snapshot (10640 B, script 9586 B) supplies no U-gap reopening (`RUNBOOK-CURRENT`, `PHOTO-CURRENT` there as found); STOCKREADY37 PRESENT settled at snapshot (11402 B, script 9759 B) supplies no U-gap reopening (`RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN`, `STALE: 0` there as found); RELEASE172 PRESENT at snapshot supplies no U-gap reopening; RELEASE171 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH143 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH142 PRESENT settled at snapshot supplies no U-gap reopening; PITGATE32 PRESENT settled at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS156-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE172 PRESENT at snapshot supplies none; RELEASE171 PRESENT settled at snapshot supplies none; HANGSYNTH143 PRESENT settled at snapshot supplies none; HANGSYNTH142 PRESENT settled at snapshot folds none; PITGATE32 PRESENT settled at snapshot supplies none; PITGATE31 PRESENT settled at snapshot folds none; PUSH249 ABSENT at snapshot supplies none; PUSH248 PRESENT settled at snapshot supplies none; PUSH247 PRESENT settled at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE171-AUDIT.md` sibling snapshot-or-absent in STATUS156 was PRESENT at snapshot (`STATUS156-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE172-AUDIT.md` PRESENT at snapshot (30876 B, 164 lines, script `scripts/test-release172.py` PRESENT 16214 B at snapshot, logs count 2, tmp PRESENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. RELEASE171 PRESENT settled at snapshot supplies none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS156-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS156 carried + live readlink this lane). No fetch verdict since STATUS156 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH142 lineage (`STATUS156-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH143-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE172 PRESENT at snapshot. RELEASE172 PRESENT at snapshot folds no chain flip; RELEASE171 PRESENT settled at snapshot folds no chain flip; HANGSYNTH143 PRESENT settled at snapshot folds no chain flip; HANGSYNTH142 PRESENT settled at snapshot folds no chain flip; PITGATE32 PRESENT settled at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS156 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS156) stands; RELEASE172 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH143 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE172 PRESENT at snapshot and
PITGATE32 PRESENT settled at snapshot fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS156 snapshot (2026-12-12T08:20:34.686295+02:00, HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`):
`STATUS156-AUDIT.md` PRESENT settled at snapshot (60234 B, 544 lines; script PRESENT 17274 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 1` there, disk `7624822784` start / `7624347648` end there);
`RELEASE172-AUDIT.md` PRESENT at snapshot (30876 B, 164 lines; script PRESENT 16214 B at snapshot, logs count 2, tmp PRESENT at snapshot;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`RELEASE171-AUDIT.md` PRESENT settled at snapshot (30682 B, 163 lines; script PRESENT 16014 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH143-AUDIT.md` PRESENT settled at snapshot (59084 B, 384 lines; script PRESENT 14565 B at snapshot, logs count 5, tmp absent;
absent from HEAD tree; was PRESENT at snapshot in STATUS156 predecessor RELEASE172 probe, settled here; folds no gate flip);
`acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot (50647 B, 365 lines; script PRESENT 12555 B, logs count 5, tmp absent;
absent from HEAD tree; folds no gate flip);
`PITGATE32-AUDIT.md` PRESENT settled at snapshot (8760 B, 177 lines; script PRESENT 7735 B at snapshot, logs count 6, tmp absent;
absent from HEAD tree; was ABSENT at STATUS156 snapshot for this lane number, now settled; folds no gate flip);
`PITGATE31-AUDIT.md` PRESENT settled at snapshot (8761 B, 177 lines; script PRESENT 7735 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`PUSH249-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 2, tmp PRESENT at snapshot;
absent from HEAD tree; brief-expected start HEAD token `36925baa` — token form as found `36925baa` for PUSH249 start HEAD, HEAD at snapshot token `159c2d4f` differs, full as found governs; folds no gate flip);
`PUSH248-AUDIT.md` PRESENT settled at snapshot (4507 B, 50 lines; script PRESENT 10575 B, logs count 5, tmp absent;
IN HEAD tree blob `b6e9237d8d21bcfe14882a02af49523fdff20c05`, its commit is HEAD; was ABSENT at STATUS156 snapshot; folds no gate flip);
`PUSH247-AUDIT.md` PRESENT settled at snapshot (4495 B, 50 lines; script PRESENT 10563 B, logs count 5, tmp absent;
IN HEAD tree blob `82ae7acf9d6f636f2c30c4ba99776649f52d796e`, its commit is HEAD parent; folds no gate flip).
HEAD moved since STATUS156 snapshot (`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` → `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, C1 CHANGED),
remote value moved with HEAD (remote `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` == local `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, `0 0` at new HEAD, C3 verdict UNCHANGED),
and the disk value moved among STATUS156 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE172-PRESENT-at-snapshot folds none; RELEASE171-settled folds none; HANGSYNTH143-settled folds none; HANGSYNTH142-settled folds none;
PITGATE32-settled folds none;
PITGATE31-settled folds none;
PUSH249-ABSENT-at-snapshot supplies none;
PUSH248-settled folds none;
PUSH247-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `159c2d4`; HEADshort token `159c2d4f`; HEAD full
  `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (inventory log), parent
  `36925baae5644921d928475fb7de253ab37776fd` (token `36925baa` — token form as found `36925baa`,
  short token `36925ba`, subject
  `work: push247 record, status154, release148, health174, assets161, tmpimage149`),
  whose parent is
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token `eb4e9d3e`,
  short token `eb4e9d3`, subject `work: push246 record, status153, release147, health173, assets160, tmpimage148`),
  whose parent is
  `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4`,
  short token `80fde4b`, subject `work: push245 record, status152, release146, health172, assets159, tmpimage147`),
  whose parent is
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token `ceb62d36`,
  short token `ceb62d3`, subject `work: push244 record, status151, release145, health171, assets158, tmpimage146`,
  12 files changed, 2746 insertions(+)).
  HEAD subject (quoted verbatim from `git log`):
  `work: push248 record, status155, release149, health175, assets162, tmpimage150`.
  Bundle = ASSETS162/HEALTH175/PUSH248/RELEASE149/STATUS155/TMPIMAGE150 audits + scripts (12 files changed, 2832 insertions(+))
  (inventory `show --stat`). `STATUS156-AUDIT.md` /
  `RELEASE172-AUDIT.md` /
  `RELEASE171-AUDIT.md` /
  `acpi/HANGSYNTH143-AUDIT.md` /
  `acpi/HANGSYNTH142-AUDIT.md` /
  `PITGATE32-AUDIT.md` /
  `PITGATE31-AUDIT.md` /
  `PUSH249-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree), except PUSH248-AUDIT.md and PUSH247-AUDIT.md in HEAD tree as below.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS156 headline HEAD was `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
  — HEAD moved since (C1 CHANGED, two commits: `36925baa`, `159c2d4f`). PUSH249 audit absent at snapshot (successor recheck if its files land as a bundle — brief-expected start HEAD token `36925baa` for PUSH249, token form as found `36925baa`, HEAD at snapshot token `159c2d4f` differs, full as found governs).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`
  == local HEAD full SHA `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `159c2d4f`;
  remote value moved with HEAD).
- STATUS156 sibling snapshot-or-absent PRESENT settled:
  `STATUS156-AUDIT.md` PRESENT at snapshot (60234 B, 544 lines; script `scripts/test-status156.py` PRESENT 17274 B at snapshot;
  `logs/phase-status156-*` count 5 at snapshot;
  `tmp/phase-status156` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `7624822784` start / `7624347648` end there. Folds no gate flip.
- RELEASE172 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE172-AUDIT.md` PRESENT at snapshot (30876 B, 164 lines; script `scripts/test-release172.py` PRESENT 16214 B at snapshot;
  `logs/phase-release172-*` count 2 at snapshot;
  `tmp/phase-release172` PRESENT at snapshot; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE171 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE171-AUDIT.md` PRESENT at snapshot (30682 B, 163 lines; script `scripts/test-release171.py` PRESENT 16014 B at snapshot;
  `logs/phase-release171-*` count 6 at snapshot;
  `tmp/phase-release171` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- HANGSYNTH143 sibling snapshot-or-absent PRESENT settled:
  `acpi/HANGSYNTH143-AUDIT.md` PRESENT at snapshot (59084 B, 384 lines; script `scripts/test-hangsynth143.py` PRESENT 14565 B at snapshot;
  `logs/phase-hangsynth143-*` count 5 at snapshot;
  `tmp/phase-hangsynth143` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- HANGSYNTH142 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH142-AUDIT.md` PRESENT at snapshot (50647 B, 365 lines; script `scripts/test-hangsynth142.py` PRESENT 12555 B at snapshot;
  `logs/phase-hangsynth142-*` count 5 at snapshot;
  `tmp/phase-hangsynth142` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- PITGATE32 sibling snapshot-or-absent PRESENT settled:
  `PITGATE32-AUDIT.md` PRESENT at snapshot (8760 B, 177 lines; script `scripts/test-pitgate32.py` PRESENT 7735 B at snapshot;
  `logs/phase-pitgate32-*` count 6 at snapshot;
  `tmp/phase-pitgate32` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- PITGATE31 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE31-AUDIT.md` PRESENT at snapshot (8761 B, 177 lines; script `scripts/test-pitgate31.py` PRESENT 7735 B at snapshot;
  `logs/phase-pitgate31-*` count 6 at snapshot;
  `tmp/phase-pitgate31` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- PUSH249 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH249-AUDIT.md` ABSENT at snapshot (script `scripts/test-push249.py` ABSENT at snapshot;
  `logs/phase-push249-*` count 2 at snapshot;
  `tmp/phase-push249` PRESENT at snapshot; absent from HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`) — brief-expected start HEAD token `36925baa` expected for PUSH249 (brief, token form as found `36925baa`, brief-expected full `36925baae5644921d928475fb7de253ab37776fd`), HEAD at snapshot `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` (token `159c2d4f`) differs; successor recheck, not folded beyond snapshot. Supplies no gate flip.
- PUSH248 sibling snapshot-or-absent PRESENT settled:
  `PUSH248-AUDIT.md` PRESENT at snapshot (4507 B, 50 lines; script `scripts/test-push248.py` PRESENT 10575 B at snapshot;
  `logs/phase-push248-*` count 5 at snapshot;
  `tmp/phase-push248` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` blob `b6e9237d8d21bcfe14882a02af49523fdff20c05`, its commit is HEAD) — was ABSENT at STATUS156 snapshot, now settled present. Folds no gate flip.
- PUSH247 sibling snapshot-or-absent PRESENT settled:
  `PUSH247-AUDIT.md` PRESENT at snapshot (4495 B, 50 lines; script `scripts/test-push247.py` PRESENT 10563 B at snapshot;
  `logs/phase-push247-*` count 5 at snapshot;
  `tmp/phase-push247` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` blob `82ae7acf9d6f636f2c30c4ba99776649f52d796e`, its commit is HEAD parent `36925baae5644921d928475fb7de253ab37776fd`) — carried settled form. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS156). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS156). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS156 HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS156 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS156. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS156 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS34/DEVSESS33 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `159c2d4` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE172 PRESENT at snapshot folds no photo; RELEASE171 PRESENT settled at snapshot folds no photo; HANGSYNTH143 PRESENT settled at snapshot folds no photo; HANGSYNTH142 PRESENT settled at snapshot folds no photo; PITGATE32 PRESENT settled at snapshot folds no photo; PITGATE31 PRESENT settled at snapshot folds no photo; PUSH249 ABSENT at snapshot supplies no photo; PUSH248 PRESENT settled at snapshot folds no photo; PUSH247 PRESENT settled at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE172-PRESENT-at-snapshot/
   RELEASE171-settled/HANGSYNTH143-settled/HANGSYNTH142-settled/PITGATE32-settled/PITGATE31-settled/PUSH249-ABSENT-at-snapshot/PUSH248-settled/PUSH247-settled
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
   PITGATE32 PRESENT settled at snapshot folds no supply change; RELEASE172 PRESENT at snapshot folds no supply change; RELEASE171 PRESENT settled at snapshot folds no supply change; HANGSYNTH143 PRESENT settled at snapshot supplies no supply change; HANGSYNTH142 PRESENT settled at snapshot folds no supply change; PITGATE31 PRESENT settled at snapshot folds no supply change.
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
presence does not satisfy a real-dir link. STATUS156 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS157 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS156 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS156 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH143-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE172 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS156,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH143 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE172 PRESENT at snapshot, carried). RELEASE172 PRESENT at snapshot and PITGATE32 PRESENT settled at snapshot fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS156 live `7624822784`, margin `+182902784`;
  STATUS156 end `7624347648`, margin `+182427648`;
  STATUS155 live `7627038720`, margin `+185118720`;
  STATUS155 end `7632003072`, margin `+190083072`;
  STATUS154 live `7643705344`, margin `+201785344`;
  STATUS154 end `7643324416`, margin `+201404416`;
  STATUS153 live `7645155328`, margin `+203235328`;
  STATUS153 end `7645011968`, margin `+203091968`;
  STATUS152 live `7655522304`, margin `+213602304`;
  STATUS152 end `7655530496`, margin `+213610496`;
  STATUS151 live `7661469696`, margin `+219549696`;
  STATUS151 end `7661412352`, margin `+219492352`;
  gate `7441920000`.
  delta STATUS157-start vs STATUS156-start `-13033472`, STATUS157-start vs STATUS156-end `-12558336`, STATUS157-end vs STATUS156-start `-13099008`, STATUS157-end vs STATUS156-end `-12623872`, STATUS157 within-lane end-vs-start `-65536`, STATUS156 within-lane end-vs-start `-475136`, STATUS155 within-lane end-vs-start `+4964352`, STATUS154 within-lane end-vs-start `-380928`, STATUS153 within-lane end-vs-start `-143360`, STATUS152 within-lane end-vs-start `+8192`, STATUS151 within-lane end-vs-start `-57344`.
  (older carried values via STATUS156 §Disk, not re-counted here.)
- Live at STATUS157 inventory start: `DF_FREE 7611789312`, margin
  `+169869312` vs gate `7441920000` at 2026-12-12T08:22:52.244153+02:00
  snapshot (inventory log). Trend vs STATUS156 start:
  `7611789312-7624822784=-13033472` free (delta token `-13033472`).
  Second snapshot at inventory end: `7611723776`, margin `+169803776`
  at 2026-12-12T08:22:53.271901+02:00,
  delta vs start `-65536` (volatile within-lane, concurrent lanes),
  delta vs STATUS156 start `-13099008`, delta vs STATUS156 end `-12623872`,
  start delta vs STATUS156 end `-12558336`. STATUS156 within-lane carried:
  end vs start `-475136`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS157
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS156→157 delta `-13033472` folds no growth claim;
  re-measure live before any build.
- RELEASE172-PRESENT-at-snapshot/RELEASE171-settled/HANGSYNTH143-settled/HANGSYNTH142-settled/PITGATE32-settled/PITGATE31-settled/PUSH248-settled siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  Two commits landed in window (HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` since STATUS156),
  bundle changed (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS157 snapshot
  2026-12-12T08:22:52.244153+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `12.06` h to the fd10 20:26 crossing (`12:03` remaining, 43424 s),
  `12.07` h to the pack10 20:26 crossing (`12:03` remaining, 43438 s),
  `13.57` h to the 21:56 crossing (`13:33` remaining, 48839 s)
  today 2026-12-12 (+02:00). STATUS156 carried remaining tokens:
  `12.10` / `13.60` / `12:06` / `13:36` / `43560` / `43574` / `48975`. STATUS155 carried remaining tokens:
  `12.13` / `13.63` / `12:07` / `12:08` / `13:38` / `43666` / `43680` / `49081`. STATUS154 carried remaining tokens:
  `12.17` / `12.18` / `13.68` / `12:10` / `13:40` / `43824` / `43838` / `49239`. STATUS153 carried remaining tokens:
  `12.21` / `13.71` / `12:12` / `13:42` / `43944` / `43958` / `49359`. STATUS152 carried remaining tokens:
  `12.24` / `12.25` / `13.75` / `12:14` / `13:44` / `44080` / `44094` / `49495`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE172 PRESENT at snapshot / RELEASE171 PRESENT settled at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE172-AUDIT.md` PRESENT at snapshot (30876 B, 164 lines, script `scripts/test-release172.py` PRESENT 16214 B at snapshot, logs count 2, tmp PRESENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip; RELEASE171 PRESENT settled at snapshot supplies none new).
`RELEASE171-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 30682 B, script `scripts/test-release171.py` PRESENT 16014 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH143-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-hangsynth143.py` PRESENT 14565 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 50647 B, script `scripts/test-hangsynth142.py` PRESENT 12555 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE32-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8760 B, script `scripts/test-pitgate32.py` PRESENT 7735 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE31-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8761 B, script `scripts/test-pitgate31.py` PRESENT 7735 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH249-AUDIT.md` ABSENT at snapshot (script `scripts/test-push249.py` ABSENT at snapshot, logs count 2, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`PUSH248-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push248.py` PRESENT 10575 B at snapshot, logs count 5, tmp ABSENT at snapshot, IN HEAD tree) folds none.
`PUSH247-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push247.py` PRESENT 10563 B at snapshot, logs count 5, tmp ABSENT at snapshot, IN HEAD tree) folds none.
`STATUS156-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 60234 B, script PRESENT 17274 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, subject quoted C1, moved since STATUS156) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE172 PRESENT at snapshot nor RELEASE171 PRESENT settled at snapshot nor
HANGSYNTH143 PRESENT settled at snapshot nor HANGSYNTH142 PRESENT settled at snapshot nor
PITGATE32 PRESENT settled at snapshot nor
PITGATE31 PRESENT settled at snapshot nor
PUSH249 ABSENT at snapshot nor PUSH248 PRESENT settled at snapshot nor PUSH247 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status157.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `159c2d4f` + short token `159c2d4`
  + full SHA `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` as found, brief-expected HEAD token `36925baa` + parent token `36925baa` — token form as found `36925baa` — + short token `36925ba` (token form as found `36925baa`) + full SHA
  `36925baae5644921d928475fb7de253ab37776fd`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 159c2d4fe1cc7454448015c3d9ad5a972ec7b77b` == HEAD `159c2d4fe1cc7454448015c3d9ad5a972ec7b77b`, `0 0`, equality verdict unchanged),
  disk tokens `7611789312` / `169869312` / `7611723776` / `169803776` / `-13033472` / `-12558336` / `-13099008` / `-12623872` / `-65536` / `-475136` / `+4964352` / `-380928` / `-143360` / `+8192` / `7624822784` / `182902784` / `7624347648` / `182427648` / `7627038720` / `185118720` / `7632003072` / `190083072` / `7643705344` / `201785344` / `7643324416` / `201404416` / `7645155328` / `203235328` / `7645011968` / `203091968` / `7655522304` / `213602304` / `7655530496` / `213610496` / `7661469696` / `219549696` / `7661412352` / `219492352` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `12.06` / `12.07` / `13.57` / `12:03` / `13:33` / `43424` / `43438` / `48839` / `12.10` / `13.60` / `12:06` / `13:36` / `43560` / `43574` / `48975` / `12.13` / `13.63` / `12:07` / `12:08` / `13:38` / `43666` / `43680` / `49081` / `12.17` / `12.18` / `13.68` / `12:10` / `13:40` / `43824` / `43838` / `49239` / `12.21` / `13.71` / `12:12` / `13:42` / `43944` / `43958` / `49359`,
  snapshot time `2026-12-12T08:22:52.244153+02:00` / `2026-12-12T08:22:53.271901+02:00` / `2026-12-12T08:20:34.686295+02:00` / `2026-12-12T08:20:36.336039+02:00`), named-source tokens per
  source file (STATUS156, RELEASE172, RELEASE171 settled, HANGSYNTH143 settled, HANGSYNTH142 settled, PITGATE32 settled, PITGATE31 settled, PUSH248 settled, PUSH247 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote, not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status157/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status157.py` rc0
  `RESULT PASS` (`logs/phase-status157-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status157.py --seed` rc1
  FAIL on flipped token (`logs/phase-status157-seed.log`).
- Cleanup: `tmp/phase-status157/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status157-pass-postclean.log`,
  `logs/phase-status157-cleanup.log`).
