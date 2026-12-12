# STATUS156-AUDIT — status delta since STATUS155 (report only)

Lane STATUS156. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status156/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status156-*.log`. Harness: `scripts/test-status156.py`.

Inventory snapshot `logs/phase-status156-inventory.log`, snapshot
2026-12-12T08:20:34.686295+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T08:20:36.336039+02:00. STATUS155 snapshot carried was
2026-12-12T08:18:49.091463+02:00 (end 2026-12-12T08:18:50.060096+02:00).
Concurrent siblings at freeze:

- HEAD is commit `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (full
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, HEADshort-as-found token
  `eb4e9d3e`, short token `eb4e9d3` — token form as found `eb4e9d3e`, plus
  brief-expected full token `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` for
  PUSH248 start HEAD (token form as found `eb4e9d3e`), plus STATUS155 HEAD
  token `eb4e9d3e`, plus parent token `80fde4b4`);
  parent `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4`, short
  token `80fde4b` — token form as found `80fde4b4`). No commit landed
  since STATUS155 freeze: HEAD unchanged
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
  (HEAD subject
  `work: push246 record, status153, release147, health173, assets160, tmpimage148`,
  12 files changed, 2746 insertions(+)).
- `STATUS155-AUDIT.md` PRESENT settled at snapshot (53863 B, 498 lines; script
  `scripts/test-status155.py` PRESENT 16232 B at snapshot, logs count 5,
  `tmp/phase-status155` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7627038720` start / `7632003072` end there.
- `RELEASE171-AUDIT.md` PRESENT at snapshot (30682 B, 163 lines; script `scripts/test-release171.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-release171` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found; folds no gate flip. Carried `RELEASE170-AUDIT.md` PRESENT settled at snapshot (30328 B, 162 lines; script `scripts/test-release170.py` PRESENT 15912 B at snapshot, logs count 6,
  `tmp/phase-release170` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found; folds no gate flip. Carried `RELEASE169-AUDIT.md` PRESENT settled at snapshot (29989 B, 162 lines; script `scripts/test-release169.py` PRESENT 15834 B at snapshot, logs count 5,
  `tmp/phase-release169` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `PASS: 0 BLOCKED: 7` there as found; folds no gate flip.
- `acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot (50647 B, 365 lines; script `scripts/test-hangsynth142.py` PRESENT 12555 B at snapshot, logs count 5,
  `tmp/phase-hangsynth142` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip. Carried `acpi/HANGSYNTH141-AUDIT.md` PRESENT settled at snapshot (54444 B, 372 lines; script `scripts/test-hangsynth141.py` PRESENT 13192 B at snapshot, logs count 6,
  `tmp/phase-hangsynth141` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `READINESS-CHAIN: PASS-L5` there as found; folds no gate flip. Was ABSENT at STATUS155 snapshot, now settled here.
- `STOCKREADY37-AUDIT.md` PRESENT at snapshot (11402 B, 158 lines; script `scripts/test-stockready37.py` PRESENT 9759 B at snapshot, logs count 4,
  `tmp/phase-stockready37` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent PRESENT at snapshot; `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN`, `STALE: 0` there as found; folds no gate flip. Carried `STOCKREADY36-AUDIT.md` PRESENT settled at snapshot (11127 B, 153 lines; script `scripts/test-stockready36.py` PRESENT 9582 B at snapshot, logs count 6,
  `tmp/phase-stockready36` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN` there as found; folds no gate flip.
- `PHONEREADY34-AUDIT.md` PRESENT settled at snapshot (10640 B, 129 lines; script `scripts/test-phoneready34.py` PRESENT 9586 B at snapshot, logs count 7,
  `tmp/phase-phoneready34` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot; `RUNBOOK-CURRENT`, `PHOTO-CURRENT` there as found; folds no gate flip. Carried `PHONEREADY33-AUDIT.md` PRESENT settled at snapshot (10698 B, 130 lines; script `scripts/test-phoneready33.py` PRESENT 9536 B at snapshot, logs count 7,
  `tmp/phase-phoneready33` ABSENT at snapshot = lane cleaned; absent from HEAD tree) — `RUNBOOK-CURRENT` there as found; folds no gate flip.
- `PUSH248-AUDIT.md` ABSENT at snapshot (script `scripts/test-push248.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-push248` PRESENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (in-flight);
  brief-expected HEAD token `eb4e9d3e` (token `eb4e9d3e`, short token `eb4e9d3` — token form as found `eb4e9d3e`) —
  brief-expected for PUSH248 start HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (expected at its start, token form as found `eb4e9d3e`), actual HEAD at snapshot `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token `eb4e9d3e`) matches brief-expected start; full as found governs; folds no gate flip; PUSH248 may land after snapshot (successor recheck).
- `PUSH247-AUDIT.md` PRESENT settled at snapshot (4495 B, 50 lines; script `scripts/test-push247.py` PRESENT 10563 B at snapshot, logs count 5,
  `tmp/phase-push247` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  was ABSENT at STATUS155 snapshot, now settled present but not in HEAD tree; folds no gate flip.
- `PUSH246-AUDIT.md` PRESENT settled at snapshot (4323 B, 50 lines; script `scripts/test-push246.py` PRESENT 10557 B at snapshot, logs count 5,
  `tmp/phase-push246` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `de03ba1819fd2dca065176a4c6698a19414e70df`, its commit is HEAD) —
  carried settled form; folds no gate flip.
- `PUSH245-AUDIT.md` PRESENT settled at snapshot (4506 B, 50 lines; script `scripts/test-push245.py` PRESENT 10628 B at snapshot, logs count 5,
  `tmp/phase-push245` ABSENT at snapshot = lane cleaned; IN HEAD tree blob `7e80d0a50d4d81fd7b10b1c984cd8d60b9785e36`, its commit is HEAD parent) —
  carried settled form; folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 1
UNCHANGED: 12

## Delta table (STATUS155 claim → current evidence token → verdict)

| # | STATUS155 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `eb4e9d3`, full `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (HEADshort-as-found token `eb4e9d3e`, short token `eb4e9d3` — token form as found `eb4e9d3e`); parent `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4`, short token `80fde4b` — token form as found `80fde4b4`) (`STATUS155-AUDIT.md` C1) | HEAD short `eb4e9d3`, full `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (HEADshort-as-found token `eb4e9d3e`, short token `eb4e9d3` — token form as found `eb4e9d3e`, plus brief-expected full token `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` for PUSH248 start HEAD, token form as found `eb4e9d3e`, plus STATUS155 HEAD token `eb4e9d3e`); parent `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4`, short token `80fde4b` — token form as found `80fde4b4`), grandparent `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token `ceb62d36`, short token `ceb62d3` — token form as found `ceb62d36`), ancestor `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`, short token `49b2ba0` — token form as found `49b2ba07`), ancestor `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`, short token `43511cb` — token form as found `43511cb6`), ancestor `d7cae828732e1e0595b637fa171eeadd80a7375a` (token `d7cae828`, short token `d7cae82` — token form as found `d7cae828`), ancestor `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`, short token `1697f04` — token form as found `1697f04e`). No commit landed since STATUS155 freeze. HEAD subject (quoted): `work: push246 record, status153, release147, health173, assets160, tmpimage148`, 12 files changed, 2746 insertions(+). Parent subject: `work: push245 record, status152, release146, health172, assets159, tmpimage147`, 12 files changed, 2761 insertions(+). Grandparent subject: `work: push244 record, status151, release145, health171, assets158, tmpimage146`, 12 files changed, 2917 insertions(+). `STATUS155-AUDIT.md` PRESENT settled at snapshot; `RELEASE171-AUDIT.md` PRESENT at snapshot; `RELEASE170-AUDIT.md` PRESENT settled at snapshot; `RELEASE169-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH141-AUDIT.md` PRESENT settled at snapshot; `STOCKREADY37-AUDIT.md` PRESENT at snapshot; `STOCKREADY36-AUDIT.md` PRESENT settled at snapshot; `PHONEREADY34-AUDIT.md` PRESENT settled at snapshot; `PHONEREADY33-AUDIT.md` PRESENT settled at snapshot; `PUSH248-AUDIT.md` ABSENT at snapshot (brief-expected start HEAD token `eb4e9d3e` — brief-expected for PUSH248 start HEAD, token form as found `eb4e9d3e`, HEAD at snapshot token `eb4e9d3e` matches), absent from HEAD tree; `PUSH247-AUDIT.md` PRESENT settled at snapshot, absent from HEAD tree; `PUSH246-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `de03ba1819fd2dca065176a4c6698a19414e70df`, its commit is HEAD; `PUSH245-AUDIT.md` PRESENT settled at snapshot, IN HEAD tree blob `7e80d0a50d4d81fd7b10b1c984cd8d60b9785e36`, its commit is HEAD parent. Living-doc blobs UNCHANGED at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | UNCHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS155-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS155 carried) | UNCHANGED |
| C3 | Remote equality at STATUS155 snapshot: `git ls-remote origin HEAD = eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` == local HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS155-AUDIT.md` C3) | Equality still holds at STATUS156 snapshot: `ls-remote origin HEAD = eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` == local HEAD full SHA `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` at snapshot 2026-12-12T08:20:34.686295+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot; HEAD value unchanged, C1). Any later push (PUSH248 may land) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS155-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE171 PRESENT at snapshot folds no photo; RELEASE170 PRESENT settled at snapshot folds no photo; RELEASE169 PRESENT settled at snapshot folds no photo; HANGSYNTH142 PRESENT settled at snapshot folds no photo; HANGSYNTH141 PRESENT settled at snapshot folds no photo; STOCKREADY37 PRESENT at snapshot folds no photo; STOCKREADY36 PRESENT settled at snapshot folds no photo; PHONEREADY34 PRESENT settled at snapshot folds no photo; PHONEREADY33 PRESENT settled at snapshot folds no photo; PUSH248 ABSENT at snapshot supplies no photo; PUSH247 PRESENT settled at snapshot folds no photo; PUSH246 PRESENT settled at snapshot folds no photo; PUSH245 PRESENT settled at snapshot folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS155-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS155; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS155-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7627038720` margin `+185118720` vs gate `7441920000`, start `7627038720` end `7632003072`, within-lane `+4964352`; delta vs STATUS154 start `-16666624` (`STATUS155-AUDIT.md` C7) | STATUS156 live `7624822784` margin `+182902784` at 2026-12-12T08:20:34.686295+02:00 snapshot (inventory log; §Disk). STATUS155 `7627038720` / `185118720` start and `7632003072` / `190083072` end carried; delta `-2215936` vs STATUS155 start and `-7180288` vs STATUS155 end (start-vs-end form). End `7624347648` margin `+182427648`, within-lane `-475136`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS155-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` identical to STATUS155 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS155 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE171 PRESENT at snapshot folds no flash GO; RELEASE170 PRESENT settled at snapshot folds no flash GO; RELEASE169 PRESENT settled at snapshot folds no flash GO; HANGSYNTH142 PRESENT settled at snapshot folds no flash GO; HANGSYNTH141 PRESENT settled at snapshot folds no flash GO; STOCKREADY37 PRESENT at snapshot folds no flash GO; PHONEREADY34 PRESENT settled at snapshot folds no flash GO; PHONEREADY33 PRESENT settled at snapshot folds no flash GO; PITGATE31 PRESENT settled at snapshot folds no flash GO (`Flash STOP unchanged:` there); PITGATE30 PRESENT settled at snapshot folds no flash GO; PUSH248 ABSENT at snapshot supplies no flash GO; PUSH247 PRESENT settled at snapshot folds no flash GO; PUSH246 PRESENT settled at snapshot folds no flash GO; PUSH245 PRESENT settled at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS155-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (no new bundle touches PHONE-READY, §Git); PHONEREADY34 PRESENT settled at snapshot supplies no U-gap reopening; PHONEREADY33 PRESENT settled form supplies no U-gap reopening; RELEASE171 PRESENT at snapshot supplies no U-gap reopening; RELEASE170 PRESENT settled at snapshot supplies no U-gap reopening; RELEASE169 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH142 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH141 PRESENT settled at snapshot supplies no U-gap reopening; STOCKREADY37 PRESENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS155-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE171 PRESENT at snapshot supplies none; RELEASE170 PRESENT settled at snapshot supplies none; RELEASE169 PRESENT settled at snapshot folds none; HANGSYNTH142 PRESENT settled at snapshot supplies none; HANGSYNTH141 PRESENT settled at snapshot folds none; STOCKREADY37 PRESENT at snapshot supplies none; PHONEREADY34 PRESENT settled at snapshot supplies none; PHONEREADY33 PRESENT settled at snapshot folds none; PUSH248 ABSENT at snapshot supplies none; PUSH247 PRESENT settled at snapshot supplies none; PUSH246 PRESENT settled at snapshot supplies none; PUSH245 PRESENT settled at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE170-AUDIT.md` sibling snapshot-or-absent in STATUS155 was PRESENT at snapshot (`STATUS155-AUDIT.md` C11 form carried) | Gate verdict numbers same: `RELEASE171-AUDIT.md` PRESENT at snapshot (30682 B, 163 lines, script `scripts/test-release171.py` ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there as found. RELEASE170 PRESENT settled at snapshot supplies none new. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS155-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS155 carried + live readlink this lane). No fetch verdict since STATUS155 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH141 lineage (`STATUS155-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE171 PRESENT at snapshot. RELEASE171 PRESENT at snapshot folds no chain flip; RELEASE170 PRESENT settled at snapshot folds no chain flip; RELEASE169 PRESENT settled at snapshot folds no chain flip; HANGSYNTH142 PRESENT settled at snapshot folds no chain flip; HANGSYNTH141 PRESENT settled at snapshot folds no chain flip; STOCKREADY37 PRESENT at snapshot folds no chain flip; PHONEREADY34 PRESENT settled at snapshot folds no chain flip; PITGATE31 PRESENT settled at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS155 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS155) stands; RELEASE171 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH142 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE171 PRESENT at snapshot and
PITGATE31 PRESENT settled at snapshot fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS155 snapshot (2026-12-12T08:18:49.091463+02:00, HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`):
`STATUS155-AUDIT.md` PRESENT settled at snapshot (53863 B, 498 lines; script PRESENT 16232 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7627038720` start / `7632003072` end there);
`RELEASE171-AUDIT.md` PRESENT at snapshot (30682 B, 163 lines; script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`RELEASE170-AUDIT.md` PRESENT settled at snapshot (30328 B, 162 lines; script PRESENT 15912 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`RELEASE169-AUDIT.md` PRESENT settled at snapshot (29989 B, 162 lines; script PRESENT 15834 B, logs count 5, tmp absent;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot (50647 B, 365 lines; script PRESENT 12555 B, logs count 5, tmp absent;
absent from HEAD tree; was ABSENT at STATUS155 snapshot; folds no gate flip);
`acpi/HANGSYNTH141-AUDIT.md` PRESENT settled at snapshot (54444 B, 372 lines; script PRESENT 13192 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`STOCKREADY37-AUDIT.md` PRESENT at snapshot (11402 B, 158 lines; script PRESENT 9759 B at snapshot, logs count 4, tmp ABSENT at snapshot;
absent from HEAD tree; `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN`, `STALE: 0` there; folds no gate flip);
`STOCKREADY36-AUDIT.md` PRESENT settled at snapshot (11127 B, 153 lines; script PRESENT 9582 B, logs count 6, tmp absent;
absent from HEAD tree; folds no gate flip);
`PHONEREADY34-AUDIT.md` PRESENT settled at snapshot (10640 B, 129 lines; script PRESENT 9586 B, logs count 7, tmp absent;
absent from HEAD tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PHONEREADY33-AUDIT.md` PRESENT settled at snapshot (10698 B, 130 lines; script PRESENT 9536 B, logs count 7, tmp absent;
absent from HEAD tree; folds no gate flip);
`PUSH248-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD tree; brief-expected start HEAD token `eb4e9d3e` — token form as found `eb4e9d3e` for PUSH248 start HEAD, HEAD at snapshot token `eb4e9d3e` matches; folds no gate flip);
`PUSH247-AUDIT.md` PRESENT settled at snapshot (4495 B, 50 lines; script PRESENT 10563 B, logs count 5, tmp absent;
absent from HEAD tree; was ABSENT at STATUS155 snapshot; folds no gate flip);
`PUSH246-AUDIT.md` PRESENT settled at snapshot (4323 B, 50 lines; script PRESENT 10557 B, logs count 5, tmp absent;
IN HEAD tree blob `de03ba1819fd2dca065176a4c6698a19414e70df`, its commit is HEAD; folds no gate flip);
`PUSH245-AUDIT.md` PRESENT settled at snapshot (4506 B, 50 lines; script PRESENT 10628 B, logs count 5, tmp absent;
IN HEAD tree blob `7e80d0a50d4d81fd7b10b1c984cd8d60b9785e36`, its commit is HEAD parent; folds no gate flip).
HEAD unchanged since STATUS155 snapshot (`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`),
remote value unchanged with HEAD (remote `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` == local `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, `0 0` at same HEAD),
and the disk value moved among STATUS155 claims (§Delta C7, `CHANGED: 1`,
`UNCHANGED: 12`). No gate verdict folded by any sibling (RELEASE171-PRESENT-at-snapshot folds none; RELEASE170-settled folds none; RELEASE169-settled folds none; HANGSYNTH142-settled folds none; HANGSYNTH141-settled folds none;
STOCKREADY37-PRESENT-at-snapshot folds none;
STOCKREADY36-settled folds none;
PHONEREADY34-settled folds none;
PHONEREADY33-settled folds none;
PUSH248-ABSENT-at-snapshot supplies none;
PUSH247-settled folds none;
PUSH246-settled folds none;
PUSH245-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `eb4e9d3`; HEADshort token `eb4e9d3e`; HEAD full
  `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (inventory log), parent
  `80fde4b4462bc844b062c417a60634980ff70c55` (token `80fde4b4` — token form as found `80fde4b4`,
  short token `80fde4b`, subject
  `work: push245 record, status152, release146, health172, assets159, tmpimage147`),
  whose parent is
  `ceb62d36a35f3e13f57d17ab534cae2bcde97ac4` (token `ceb62d36`,
  short token `ceb62d3`, subject `work: push244 record, status151, release145, health171, assets158, tmpimage146`),
  whose parent is
  `49b2ba07352a89f295970abaac9808fe93c69c1d` (token `49b2ba07`,
  short token `49b2ba0`, subject `work: push243 record, status150, release144, health170, assets157, tmpimage145`),
  whose parent is
  `43511cb63f493157bea60e95539d6c957073e8ad` (token `43511cb6`,
  short token `43511cb`, subject `work: push242 record, status149, release143, health169, assets156, tmpimage144`),
  whose parent is
  `d7cae828732e1e0595b637fa171eeadd80a7375a` (token `d7cae828`,
  short token `d7cae82`, subject `work: push241 record, status148, release142, health168, assets155, tmpimage143`,
  12 files changed, 2917 insertions(+)), whose parent is
  `1697f04ed7f02a5a87d6e59b9d61bb4053fa67a1` (token `1697f04e`,
  short token `1697f04`, subject `work: push240 record, status147, release141, health167, assets154, tmpimage142`).
  HEAD subject (unchanged since STATUS155, quoted verbatim from `git log`):
  `work: push246 record, status153, release147, health173, assets160, tmpimage148`.
  Bundle = ASSETS160/HEALTH173/PUSH246/RELEASE147/STATUS153/TMPIMAGE148 audits + scripts (12 files changed, 2746 insertions(+))
  (inventory `show --stat`). `STATUS155-AUDIT.md` /
  `RELEASE171-AUDIT.md` /
  `RELEASE170-AUDIT.md` /
  `RELEASE169-AUDIT.md` /
  `acpi/HANGSYNTH142-AUDIT.md` /
  `acpi/HANGSYNTH141-AUDIT.md` /
  `STOCKREADY37-AUDIT.md` /
  `STOCKREADY36-AUDIT.md` /
  `PHONEREADY34-AUDIT.md` /
  `PHONEREADY33-AUDIT.md` /
  `PUSH248-AUDIT.md` /
  `PUSH247-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree), except PUSH246-AUDIT.md and PUSH245-AUDIT.md in HEAD tree as below.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS155 headline HEAD was `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
  — HEAD unchanged since (C1 UNCHANGED, zero commits: `eb4e9d3e`). PUSH248 audit absent at snapshot (successor recheck if its files land as a bundle — brief-expected start HEAD token `eb4e9d3e` for PUSH248, token form as found `eb4e9d3e`, HEAD at snapshot token `eb4e9d3e` matches).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`
  == local HEAD full SHA `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `eb4e9d3e`;
  remote value unchanged with HEAD).
- STATUS155 sibling snapshot-or-absent PRESENT settled:
  `STATUS155-AUDIT.md` PRESENT at snapshot (53863 B, 498 lines; script `scripts/test-status155.py` PRESENT 16232 B at snapshot;
  `logs/phase-status155-*` count 5 at snapshot;
  `tmp/phase-status155` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7627038720` start / `7632003072` end there. Folds no gate flip.
- RELEASE171 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE171-AUDIT.md` PRESENT at snapshot (30682 B, 163 lines; script `scripts/test-release171.py` ABSENT at snapshot;
  `logs/phase-release171-*` count 1 at snapshot;
  `tmp/phase-release171` PRESENT at snapshot; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found. Folds no gate flip.
- RELEASE170 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE170-AUDIT.md` PRESENT at snapshot (30328 B, 162 lines; script `scripts/test-release170.py` PRESENT 15912 B at snapshot;
  `logs/phase-release170-*` count 6 at snapshot;
  `tmp/phase-release170` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- RELEASE169 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE169-AUDIT.md` PRESENT at snapshot (29989 B, 162 lines; script `scripts/test-release169.py` PRESENT 15834 B at snapshot;
  `logs/phase-release169-*` count 5 at snapshot;
  `tmp/phase-release169` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `PASS: 0 BLOCKED: 7` there as found. Folds no gate flip.
- HANGSYNTH142 sibling snapshot-or-absent PRESENT settled:
  `acpi/HANGSYNTH142-AUDIT.md` PRESENT at snapshot (50647 B, 365 lines; script `scripts/test-hangsynth142.py` PRESENT 12555 B at snapshot;
  `logs/phase-hangsynth142-*` count 5 at snapshot;
  `tmp/phase-hangsynth142` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — was ABSENT at STATUS155 snapshot, now settled here. `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- HANGSYNTH141 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH141-AUDIT.md` PRESENT at snapshot (54444 B, 372 lines; script `scripts/test-hangsynth141.py` PRESENT 13192 B at snapshot;
  `logs/phase-hangsynth141-*` count 6 at snapshot;
  `tmp/phase-hangsynth141` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `READINESS-CHAIN: PASS-L5`, `Flash STOP unchanged:` there as found. Folds no gate flip.
- STOCKREADY37 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKREADY37-AUDIT.md` PRESENT at snapshot (11402 B, 158 lines; script `scripts/test-stockready37.py` PRESENT 9759 B at snapshot;
  `logs/phase-stockready37-*` count 4 at snapshot;
  `tmp/phase-stockready37` ABSENT at snapshot; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN`, `STALE: 0` there as found. Folds no gate flip.
- STOCKREADY36 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKREADY36-AUDIT.md` PRESENT settled at snapshot (11127 B, 153 lines; script `scripts/test-stockready36.py` PRESENT 9582 B at snapshot;
  `logs/phase-stockready36-*` count 6 at snapshot;
  `tmp/phase-stockready36` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `RUNBOOK-CURRENT`, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PHONEREADY34 sibling snapshot-or-absent PRESENT settled:
  `PHONEREADY34-AUDIT.md` PRESENT at snapshot (10640 B, 129 lines; script `scripts/test-phoneready34.py` PRESENT 9586 B at snapshot;
  `logs/phase-phoneready34-*` count 7 at snapshot;
  `tmp/phase-phoneready34` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `RUNBOOK-CURRENT`, `PHOTO-CURRENT` there as found. Folds no gate flip.
- PHONEREADY33 sibling snapshot-or-absent PRESENT settled carried:
  `PHONEREADY33-AUDIT.md` PRESENT at snapshot (10698 B, 130 lines; script `scripts/test-phoneready33.py` PRESENT 9536 B at snapshot;
  `logs/phase-phoneready33-*` count 7 at snapshot;
  `tmp/phase-phoneready33` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- DEVSESS34 sibling snapshot-or-absent PRESENT settled carried:
  `DEVSESS34-AUDIT.md` PRESENT at snapshot (19588 B, 160 lines; script `scripts/test-devsess34.py` PRESENT 6959 B at snapshot;
  `logs/phase-devsess34-*` count 7 at snapshot;
  `tmp/phase-devsess34` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `SPEC-CURRENT` there as found. Folds no gate flip.
- STOCKSESS34 sibling snapshot-or-absent PRESENT settled carried:
  `STOCKSESS34-AUDIT.md` PRESENT at snapshot (14860 B, 192 lines; script `scripts/test-stocksess34.py` PRESENT 12171 B at snapshot;
  `logs/phase-stocksess34-*` count 6 at snapshot;
  `tmp/phase-stocksess34` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `SPEC-CURRENT`, `STALE: 0`, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PUSH248 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH248-AUDIT.md` ABSENT at snapshot (script `scripts/test-push248.py` ABSENT at snapshot;
  `logs/phase-push248-*` count 1 at snapshot;
  `tmp/phase-push248` PRESENT at snapshot; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — brief-expected start HEAD token `eb4e9d3e` expected for PUSH248 (brief, token form as found `eb4e9d3e`, brief-expected full `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`), HEAD at snapshot `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` (token `eb4e9d3e`) matches; successor recheck, not folded beyond snapshot. Supplies no gate flip.
- PUSH247 sibling snapshot-or-absent PRESENT settled:
  `PUSH247-AUDIT.md` PRESENT at snapshot (4495 B, 50 lines; script `scripts/test-push247.py` PRESENT 10563 B at snapshot;
  `logs/phase-push247-*` count 5 at snapshot;
  `tmp/phase-push247` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — was ABSENT at STATUS155 snapshot, now settled present. Folds no gate flip.
- PUSH246 sibling snapshot-or-absent PRESENT settled:
  `PUSH246-AUDIT.md` PRESENT at snapshot (4323 B, 50 lines; script `scripts/test-push246.py` PRESENT 10557 B at snapshot;
  `logs/phase-push246-*` count 5 at snapshot;
  `tmp/phase-push246` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` blob `de03ba1819fd2dca065176a4c6698a19414e70df`, its commit is HEAD) — carried settled form. Folds no gate flip.
- PUSH245 sibling snapshot-or-absent PRESENT settled:
  `PUSH245-AUDIT.md` PRESENT at snapshot (4506 B, 50 lines; script `scripts/test-push245.py` PRESENT 10628 B at snapshot;
  `logs/phase-push245-*` count 5 at snapshot;
  `tmp/phase-push245` ABSENT at snapshot = lane cleaned; IN HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` blob `7e80d0a50d4d81fd7b10b1c984cd8d60b9785e36`, its commit is HEAD parent `80fde4b4462bc844b062c417a60634980ff70c55`) — carried settled form. Folds no gate flip.
- PITGATE31 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE31-AUDIT.md` PRESENT at snapshot (8761 B, 177 lines; script `scripts/test-pitgate31.py` PRESENT 7735 B at snapshot;
  `logs/phase-pitgate31-*` count 6 at snapshot;
  `tmp/phase-pitgate31` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- PITGATE30 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE30-AUDIT.md` PRESENT at snapshot (8782 B, 177 lines; script `scripts/test-pitgate30.py` PRESENT 7672 B at snapshot;
  `logs/phase-pitgate30-*` count 6 at snapshot;
  `tmp/phase-pitgate30` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, dump `size=389` there as found. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS155). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS155). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS155 HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS155 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS155. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS155 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS34/DEVSESS33 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `eb4e9d3` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE171 PRESENT at snapshot folds no photo; RELEASE170 PRESENT settled at snapshot folds no photo; RELEASE169 PRESENT settled at snapshot folds no photo; HANGSYNTH142 PRESENT settled at snapshot folds no photo; HANGSYNTH141 PRESENT settled at snapshot folds no photo; STOCKREADY37 PRESENT at snapshot folds no photo; STOCKREADY36 PRESENT settled at snapshot folds no photo; PHONEREADY34 PRESENT settled at snapshot folds no photo; PHONEREADY33 PRESENT settled at snapshot folds no photo; DEVSESS34 PRESENT settled at snapshot folds no photo; DEVSESS33 PRESENT settled at snapshot folds no photo; PITGATE31 PRESENT settled at snapshot folds no photo; PUSH248 ABSENT at snapshot supplies no photo; PUSH247 PRESENT settled at snapshot folds no photo; PUSH246 PRESENT settled at snapshot folds no photo; PUSH245 PRESENT settled at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE171-PRESENT-at-snapshot/
   RELEASE170-settled/RELEASE169-settled/HANGSYNTH142-settled/HANGSYNTH141-settled/STOCKREADY37-PRESENT-at-snapshot/STOCKREADY36-settled/PHONEREADY34-settled/PHONEREADY33-settled/PUSH248-ABSENT-at-snapshot/PUSH247-settled/PUSH246-settled/PUSH245-settled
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
   PITGATE31 PRESENT settled at snapshot folds no supply change; RELEASE171 PRESENT at snapshot folds no supply change; RELEASE170 PRESENT settled at snapshot folds no supply change; RELEASE169 PRESENT settled at snapshot folds no supply change; HANGSYNTH142 PRESENT settled at snapshot supplies no supply change; HANGSYNTH141 PRESENT settled at snapshot folds no supply change; STOCKREADY37 PRESENT at snapshot folds no supply change; STOCKREADY36 PRESENT settled at snapshot folds no supply change; PHONEREADY34 PRESENT settled at snapshot folds no supply change; PHONEREADY33 PRESENT settled at snapshot folds no supply change; DEVSESS34 PRESENT settled at snapshot folds no supply change.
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
presence does not satisfy a real-dir link. STATUS155 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS156 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS155 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS155 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE171 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS155,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH142 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE171 PRESENT at snapshot, carried). RELEASE171 PRESENT at snapshot and PITGATE31 PRESENT settled at snapshot fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS155 live `7627038720`, margin `+185118720`;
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
  delta STATUS156-start vs STATUS155-start `-2215936`, STATUS156-start vs STATUS155-end `-7180288`, STATUS156-end vs STATUS155-start `-2691072`, STATUS156-end vs STATUS155-end `-7655424`, STATUS156 within-lane end-vs-start `-475136`, STATUS155 within-lane end-vs-start `+4964352`, STATUS154 within-lane end-vs-start `-380928`, STATUS153 within-lane end-vs-start `-143360`, STATUS152 within-lane end-vs-start `+8192`, STATUS151 within-lane end-vs-start `-57344`.
  (older carried values via STATUS155 §Disk, not re-counted here.)
- Live at STATUS156 inventory start: `DF_FREE 7624822784`, margin
  `+182902784` vs gate `7441920000` at 2026-12-12T08:20:34.686295+02:00
  snapshot (inventory log). Trend vs STATUS155 start:
  `7624822784-7627038720=-2215936` free (delta token `-2215936`).
  Second snapshot at inventory end: `7624347648`, margin `+182427648`
  at 2026-12-12T08:20:36.336039+02:00,
  delta vs start `-475136` (volatile within-lane, concurrent lanes),
  delta vs STATUS155 start `-2691072`, delta vs STATUS155 end `-7655424`,
  start delta vs STATUS155 end `-7180288`. STATUS155 within-lane carried:
  end vs start `+4964352`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS156
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS155→156 delta `-2215936` folds no growth claim;
  re-measure live before any build.
- RELEASE171-PRESENT-at-snapshot/RELEASE170-settled/RELEASE169-settled/HANGSYNTH142-settled/HANGSYNTH141-settled/STOCKREADY37-PRESENT-at-snapshot/STOCKREADY36-settled/PHONEREADY34-settled/PHONEREADY33-settled at snapshot, PUSH248-ABSENT-at-snapshot/PUSH247-settled siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed in window (HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` since STATUS155),
  bundle unchanged, no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS156 snapshot
  2026-12-12T08:20:34.686295+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `12.10` h to the fd10 20:26 crossing (`12:06` remaining, 43560 s),
  `12.10` h to the pack10 20:26 crossing (`12:06` remaining, 43574 s),
  `13.60` h to the 21:56 crossing (`13:36` remaining, 48975 s)
  today 2026-12-12 (+02:00). STATUS155 carried remaining tokens:
  `12.13` / `13.63` / `12:07` / `12:08` / `13:38` / `43666` / `43680` / `49081`. STATUS154 carried remaining tokens:
  `12.17` / `12.18` / `13.68` / `12:10` / `13:40` / `43824` / `43838` / `49239`. STATUS153 carried remaining tokens:
  `12.21` / `13.71` / `12:12` / `13:42` / `43944` / `43958` / `49359`. STATUS152 carried remaining tokens:
  `12.24` / `12.25` / `13.75` / `12:14` / `13:44` / `44080` / `44094` / `49495`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE171 PRESENT at snapshot / RELEASE170 PRESENT settled at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE171-AUDIT.md` PRESENT at snapshot (30682 B, 163 lines, script `scripts/test-release171.py` ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree;
gate as found there, no gate flip; RELEASE170 PRESENT settled at snapshot supplies none new).
`RELEASE170-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 30328 B, script `scripts/test-release170.py` PRESENT 15912 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none. Carried `RELEASE169-AUDIT.md` PRESENT settled form folds none.
`acpi/HANGSYNTH142-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-hangsynth142.py` PRESENT 12555 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH141-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 54444 B, script `scripts/test-hangsynth141.py` PRESENT 13192 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY37-AUDIT.md` PRESENT at snapshot (audit PRESENT 11402 B, script `scripts/test-stockready37.py` PRESENT 9759 B at snapshot, logs count 4, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY36-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 11127 B, script `scripts/test-stockready36.py` PRESENT 9582 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY34-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 10640 B, script `scripts/test-phoneready34.py` PRESENT 9586 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY33-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 10698 B, script `scripts/test-phoneready33.py` PRESENT 9536 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE31-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8761 B, script `scripts/test-pitgate31.py` PRESENT 7735 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE30-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 8782 B, script `scripts/test-pitgate30.py` PRESENT 7672 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH248-AUDIT.md` ABSENT at snapshot (script `scripts/test-push248.py` ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`PUSH247-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push247.py` PRESENT 10563 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH246-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push246.py` PRESENT 10557 B at snapshot, logs count 5, tmp ABSENT at snapshot, IN HEAD tree blob `de03ba1819fd2dca065176a4c6698a19414e70df`, its commit is HEAD) folds none.
`PUSH245-AUDIT.md` PRESENT settled at snapshot (script `scripts/test-push245.py` PRESENT 10628 B at snapshot, logs count 5, tmp ABSENT at snapshot, IN HEAD tree blob `7e80d0a50d4d81fd7b10b1c984cd8d60b9785e36`, its commit is HEAD parent) folds none.
`STATUS155-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 53863 B, script PRESENT 16232 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, subject quoted C1, unchanged since STATUS155) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE171 PRESENT at snapshot nor RELEASE170 PRESENT settled at snapshot nor
RELEASE169 PRESENT settled at snapshot nor
HANGSYNTH142 PRESENT settled at snapshot nor HANGSYNTH141 PRESENT settled at snapshot nor
STOCKREADY37 PRESENT at snapshot nor
STOCKREADY36 PRESENT settled at snapshot nor
PHONEREADY34 PRESENT settled at snapshot nor
PHONEREADY33 PRESENT settled at snapshot nor
PITGATE31 PRESENT settled at snapshot nor
PITGATE30 PRESENT settled at snapshot nor
PUSH248 ABSENT at snapshot nor PUSH247 PRESENT settled at snapshot nor PUSH246 PRESENT settled at snapshot nor PUSH245 PRESENT settled at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status156.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `eb4e9d3e` + short token `eb4e9d3`
  + full SHA `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` as found, brief-expected HEAD token `eb4e9d3e` + parent token `80fde4b4` — token form as found `80fde4b4` — + short token `80fde4b` (token form as found `80fde4b4`) + full SHA
  `80fde4b4462bc844b062c417a60634980ff70c55`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 1` / `UNCHANGED: 12`, remote snapshot token
  (`ls-remote origin HEAD = eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef` == HEAD `eb4e9d3e6b9b49121ef0b82a6ea8e5f4aa9bccef`, `0 0`, equality verdict unchanged),
  disk tokens `7624822784` / `182902784` / `7624347648` / `182427648` / `-2215936` / `-7180288` / `-2691072` / `-7655424` / `-475136` / `+4964352` / `-380928` / `-143360` / `+8192` / `7627038720` / `185118720` / `7632003072` / `190083072` / `7643705344` / `201785344` / `7643324416` / `201404416` / `7645155328` / `203235328` / `7645011968` / `203091968` / `7655522304` / `213602304` / `7655530496` / `213610496` / `7661469696` / `219549696` / `7661412352` / `219492352` / `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `12.10` / `13.60` / `12:06` / `13:36` / `43560` / `43574` / `48975` / `12.13` / `13.63` / `12:07` / `12:08` / `13:38` / `43666` / `43680` / `49081` / `12.17` / `12.18` / `13.68` / `12:10` / `13:40` / `43824` / `43838` / `49239` / `12.21` / `13.71` / `12:12` / `13:42` / `43944` / `43958` / `49359`,
  snapshot time `2026-12-12T08:20:34.686295+02:00` / `2026-12-12T08:20:36.336039+02:00` / `2026-12-12T08:18:49.091463+02:00` / `2026-12-12T08:18:50.060096+02:00`), named-source tokens per
  source file (STATUS155, RELEASE171, RELEASE170 settled, RELEASE169 settled, HANGSYNTH142 settled, HANGSYNTH141 settled, STOCKREADY37, STOCKREADY36 settled, PHONEREADY34 settled, PHONEREADY33 settled, DEVSESS34 settled, STOCKSESS34 settled, PUSH247 settled, PUSH246 settled, PUSH245 settled, PITGATE31 settled, PITGATE30 settled, STOCK-READY,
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
- Seed `--seed`: copies this audit to `tmp/phase-status156/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status156.py` rc0
  `RESULT PASS` (`logs/phase-status156-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status156.py --seed` rc1
  FAIL on flipped token (`logs/phase-status156-seed.log`).
- Cleanup: `tmp/phase-status156/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status156-pass-postclean.log`,
  `logs/phase-status156-cleanup.log`).
