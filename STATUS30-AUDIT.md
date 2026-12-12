# STATUS30-AUDIT — status delta since STATUS29 (report only)

Lane STATUS30. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status30/` (seed
copy, removed at end, verified absent). Git read-only (`rev-parse` /
`log` / `show --stat` / `show HEAD:TEST-GUIDE.md` / `ls-tree` / `tag` /
`remote` / `ls-remote` / `status --porcelain -- <path>`) only.
Logs: `logs/phase-status30-*.log`. Harness: `scripts/test-status30.py`.

Inventory snapshot `logs/phase-status30-inventory.log`, snapshot
2026-12-12T02:29:18+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze:

- HEAD is commit `a44c0df1` (§Git, PUSH108 bundle landed+pushed since
  STATUS29 HEAD `049529e`; token `a44c0df1`).
- `STATUS29-AUDIT.md` PRESENT at snapshot (42577 B, mtime 02:27:47 —
  `CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `8842424320`,
  HEAD `049529e`).
- `STOCKZIP1-AUDIT.md` PRESENT at snapshot (12219 B, mtime 02:28:00;
  script PRESENT 6322 B, logs count 5, `tmp/phase-stockzip1` absent) —
  BL/AP present, CP/CSC absent 2/4 slots (§Device-gate item 3).
- `RELEASE23-AUDIT.md` PRESENT at snapshot (30406 B, mtime 02:29:14;
  script PRESENT 20261 B, logs count 4, `tmp/phase-release23` present
  in-flight at freeze) — `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`.
  Internal inconsistency as found: header carries `BLOCKER-REFINED: 1`,
  §3 carries `BLOCKER-REFINED: 0`; gate verdict unchanged either way (C11).
- `GUIDE42-AUDIT.md` ABSENT at snapshot (snapshot-or-absent stated;
  audit absent in-flight, `scripts/test-guide42.py` PRESENT 4946 B,
  `logs/phase-guide42-*` count 4, `tmp/phase-guide42` absent) —
  its STOCKZIP1 fold is the in-place `STOCK-READY.md` worktree edit at
  freeze: `M STOCK-READY.md`, worktree 42 lines, `SLOT-ORDER-PROVEN`
  count 1, while `STOCK-READY@HEAD` blob is still the STATUS29 blob
  (§Git). No GUIDE42 verdict folded here.
- `PUSH109-AUDIT.md` ABSENT at snapshot (snapshot-or-absent stated;
  audit absent, script absent, `logs/phase-push109-*` count 0,
  `tmp/phase-push109` absent; lane-start HEAD `a44c0df1`) — a PUSH109
  landing after 2026-12-12T02:29:18 is a successor-lane recheck.
- `PUSH108-AUDIT.md` PRESENT (6028 B) — its 12-file commit `a44c0df1`
  from parent `049529e` landed and pushed (§Git).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS29 claim → current evidence token → verdict)

| # | STATUS29 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `049529e`, full `049529e9523938a8b7847abbaa2f2c5e4d8ab500`, parent `9fec3005`; two commits (PUSH106+PUSH107) since STATUS28; `STOCK-READY@HEAD` YES blob `60e55931…`, worktree clean (STATUS29 C1) | HEAD short `a44c0df1`, full `a44c0df1e006649f9793c61c4b75dedd2299fe07`; parent `049529e9523938a8b7847abbaa2f2c5e4d8ab500` (token `049529e`, STATUS29 HEAD); subject `work: status28, health41/42 clean, devsess1 sequence spec, assets17, push107 record` (inventory log). One commit landed since STATUS29 snapshot: `a44c0df1` PUSH108 bundle, 12 files changed, 2499 insertions(+) (§Git). `STOCK-READY@HEAD` blob still `60e559315bb38c9684d2e0e8a717f781e1b59ab4` at new HEAD, but worktree now `M STOCK-READY.md` (GUIDE42 in-place fold in flight, §Git) — worktree-clean sub-state flipped, @HEAD blob unchanged | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (STATUS29 C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS29 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS29-AUDIT.md` C3) | `git ls-remote origin HEAD = a44c0df1e006649f9793c61c4b75dedd2299fe07 HEAD` == local HEAD at snapshot (inventory log; both moved via PUSH108 `049529e..a44c0df1` push) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS29-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE23 G1/G4 remain `BLOCKED-SNAPSHOT`; DEVSESS1 §5 specs the photo step — spec ready, execution gated user+device, not done. No photo in STOCKZIP1/PUSH108/GUIDE42-script folds | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS29-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS29-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log) | UNCHANGED |
| C7 | Live disk `8842424320` margin `+1400504320` vs gate `7441920000`, delta `+11067392` vs STATUS28 (`STATUS29-AUDIT.md` C7) | STATUS30 live `8838713344` margin `+1396793344` at 2026-12-12T02:29:18 snapshot (inventory log; §Disk). STATUS29 `8842424320` / `1400504320` carried; delta `-3710976` vs STATUS29. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `049529e`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit; TEST-GUIDE worktree clean (STATUS29 C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at new HEAD `a44c0df1` (PUSH108 bundle does not touch TEST-GUIDE), lines 522-530 at HEAD identical to STATUS29 snapshot (inventory log TG_HEAD: 522 `BOOT_bytes = parsed_int × F`, 527 WEBPIT3, 528 `APPLICABLE-4096`, 529 `BOOT_bytes=67108864`, 530 STOP pending dump); `FACTOR-CONFLICT` count 0 at HEAD, `8388608` / `67108864` tokens at HEAD. Worktree sub-state UNCHANGED for TEST-GUIDE: `git status --porcelain -- TEST-GUIDE.md` empty at snapshot, worktree lines 522-530 = HEAD (line count 661). TEST-GUIDE@HEAD applicable YES — unchanged blob + tokens. PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS29-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE41/RELEASE23/STATUS29/WEBPIT3/HANGSYNTH24/DEVSESS1 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS29-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE23 `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; DEVSESS1 device-session spec is not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE22-AUDIT.md` PRESENT @HEAD, RELEASE23 ABSENT at STATUS29 snapshot, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` RELEASE22 form (`STATUS29-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE23-AUDIT.md` PRESENT at snapshot (30406 B — new landed release verdict since STATUS29, tmp still in-flight at freeze), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7` (RELEASE23 summary; header `BLOCKER-REFINED: 1` G7 STOCKZIP1 census vs §3 `BLOCKER-REFINED: 0` — internal inconsistency as found, verdict unchanged either way), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`). RELEASE23 itself counts no gate verdict flip. PUSH108 bundle folds no gate verdict. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS29-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS29 carried + live readlink this lane). No fetch verdict since STATUS29 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24 (`STATUS29-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24 PRESENT, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE22/RELEASE23 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS29. L5 PASS-BUILD
(STATUS29) stands; RELEASE23 release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS29 snapshot (02:26:50, HEAD `049529e`):
`PUSH107-AUDIT.md` PRESENT committed at HEAD `a44c0df1` via PUSH108;
`STATUS28-AUDIT.md` PRESENT committed at HEAD `a44c0df1` via PUSH108;
`DEVSESS1-AUDIT.md` PRESENT committed at HEAD `a44c0df1` via PUSH108;
`STOCKZIP1-AUDIT.md` PRESENT (12219 B — new landed lane since STATUS29;
BL/AP present, CP/CSC absent, §Device-gate item 3; script PRESENT,
logs count 5, tmp absent);
`RELEASE23-AUDIT.md` PRESENT (30406 B — new landed lane since STATUS29;
`PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`; header/§3 `BLOCKER-REFINED`
inconsistency noted at C11; script PRESENT, logs count 4, tmp present
in-flight at freeze);
`GUIDE42-AUDIT.md` ABSENT at snapshot (audit absent in-flight;
script PRESENT 4946 B asserting STOCKZIP1 fold into STOCK-READY L40
in place, logs count 4; `M STOCK-READY.md` worktree in-place edit at
freeze — no GUIDE42 verdict folded);
`PUSH108-AUDIT.md` PRESENT (6028 B — its commit `a44c0df1` landed;
audit itself present-uncommitted at freeze, not in its own bundle);
`PUSH109-AUDIT.md` ABSENT at snapshot (audit absent, script absent,
logs count 0, tmp absent; HEAD `a44c0df1` is its lane-start HEAD).
HEAD and disk flipped among STATUS29 claims (§Delta C1+C7, `CHANGED: 2`).
No gate verdict folded by any sibling (RELEASE23 gate `CHANGED: 0`).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `a44c0df1`; HEAD full
  `a44c0df1e006649f9793c61c4b75dedd2299fe07` (inventory log), parent
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500` (token `049529e`,
  STATUS29 HEAD / PUSH107 bundle commit), whose parent is
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` (token `9fec3005`,
  PUSH106 commit).
  HEAD subject at freeze:
  `work: status28, health41/42 clean, devsess1 sequence spec, assets17, push107 record`.
  STATUS29 headline HEAD was `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  — HEAD moved once since (PUSH108 `a44c0df1`, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `a44c0df1e006649f9793c61c4b75dedd2299fe07`
  (inventory log).
- PUSH108 sibling: `PUSH108-AUDIT.md` PRESENT at snapshot (6028 B —
  its 12-file commit `a44c0df1e006649f9793c61c4b75dedd2299fe07` landed
  and pushed, parent `049529e9523938a8b7847abbaa2f2c5e4d8ab500`,
  subject `work: status28, health41/42 clean, devsess1 sequence spec, assets17, push107 record`,
  12 files changed, 2499 insertions(+); bundle = ASSETS17/DEVSESS1/
  HEALTH41/HEALTH42/PUSH107/STATUS28 audits + their test scripts;
  `scripts/test-push108.py` PRESENT 9069 B, logs count 8,
  `tmp/phase-push108` absent). Audit file itself is not in its own
  bundle (present-uncommitted at freeze). TEST-GUIDE/STOCK-READY not
  in this bundle (blobs unchanged @HEAD, C8/§STOCK-READY@HEAD).
  The move is folded here as C1 CHANGED only — no gate verdict
  folded by this bundle. A landing after 2026-12-12T02:29:18 is a
  successor-lane recheck, not folded here.
- PUSH109 sibling: `PUSH109-AUDIT.md` ABSENT at snapshot
  (snapshot-or-absent stated; `scripts/test-push109.py` ABSENT;
  `logs/phase-push109-*` count 0; `tmp/phase-push109` absent) —
  lane-start HEAD `a44c0df1` per tasking; no PUSH109 bundle at freeze.
- STOCKZIP1 sibling: `STOCKZIP1-AUDIT.md` PRESENT at snapshot
  (12219 B, mtime 02:28:00; `scripts/test-stockzip1.py` PRESENT 6322 B;
  `logs/phase-stockzip1-*` count 5; `tmp/phase-stockzip1` absent) —
  verdict folded at §Device-gate item 3: `BL-PRESENT: YES`,
  `AP-PRESENT: YES`, `CP-PRESENT: NO`, `CSC-PRESENT: NO`,
  `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`, 2 of 4 slots
  file-present. Live Downloads listdir this lane agrees:
  `CP_*`/`CSC_*`/`HOME_CSC_*` with `A715FXXSBDXB1` count 0 (inventory log).
- RELEASE23 sibling: `RELEASE23-AUDIT.md` PRESENT at snapshot
  (30406 B, mtime 02:29:14; `scripts/test-release23.py` PRESENT 20261 B;
  `logs/phase-release23-*` count 4; `tmp/phase-release23` present
  in-flight at freeze) — gate verdicts `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`; header `BLOCKER-REFINED: 1` vs §3
  `BLOCKER-REFINED: 0` inconsistency as found (C11). Its snapshot
  HEAD was `049529e`, so it folds not the PUSH108 move to `a44c0df1`.
- GUIDE42 sibling: `GUIDE42-AUDIT.md` ABSENT at snapshot
  (snapshot-or-absent stated; `scripts/test-guide42.py` PRESENT 4946 B
  — asserts STOCKZIP1 verdict folded into `STOCK-READY.md` L40 in
  place: slot map retained, CP/CSC absent-on-disk tokens, 2/4 readiness,
  ≤42 lines; `logs/phase-guide42-*` count 4; `tmp/phase-guide42` absent)
  — in-place edit state at freeze: `git status --porcelain --
  STOCK-READY.md` = `M STOCK-READY.md` (worktree 4344 B, 42 lines,
  `SLOT-ORDER-PROVEN` count 1, `WEBSTOCK1` count 1 in worktree,
  inventory log). Fold state only, in-flight: this lane edits no doc,
  folds no GUIDE42 verdict, and asserts the worktree-`M` state
  snapshot-only (not live-asserted by the harness).
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `a44c0df1`. `git show HEAD:TEST-GUIDE.md`
  (661 lines) tokens PRESENT — line 522 `BOOT_bytes = parsed_int × F`,
  line 528 `APPLICABLE-4096` `16384×4096=67108864` B vs rejected
  `16384×512=8388608` B, line 529 `BOOT_bytes=67108864`, line 530 STOP
  pending dump (inventory log); `FACTOR-CONFLICT` count 0 at HEAD;
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS29 HEAD `049529e`; old blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`
  carried via STATUS29). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS29: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `a44c0df1`, blob `60e559315bb38c9684d2e0e8a717f781e1b59ab4`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines in worktree at snapshot,
  `SLOT-ORDER-PROVEN` count 1 at HEAD / count 1 worktree,
  `git status --porcelain -- STOCK-READY.md` = `M STOCK-READY.md` at
  snapshot (GUIDE42 in-place fold in flight) — YES @HEAD, blob unchanged
  since STATUS29; worktree-clean sub-state flipped (STATUS29: clean).
  STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T02:29:18):
  `STATUS29-AUDIT.md` PRESENT (42577 B, mtime 02:27:47) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500`, disk `8842424320`;
  baseline for this delta.
  `STOCKZIP1-AUDIT.md` PRESENT (12219 B) — CP/CSC absent 2/4 slots.
  `GUIDE42-AUDIT.md` ABSENT (script PRESENT 4946 B, logs count 4) —
  STOCKZIP1 fold in-flight as `M STOCK-READY.md` worktree edit.
  `RELEASE23-AUDIT.md` PRESENT (30406 B) — `PASS: 0 BLOCKED: 7`,
  gate `CHANGED: 0`, `UNCHANGED: 7`.
  `PUSH108-AUDIT.md` PRESENT (6028 B) — commit `a44c0df1` landed.
  `PUSH109-AUDIT.md` ABSENT (audit absent, script absent, logs count 0).
  `PUSH107-AUDIT.md` PRESENT (6085 B) — committed at HEAD via PUSH108.
  `RELEASE22-AUDIT.md` PRESENT — committed at HEAD, carried.
  `DEVSESS1-AUDIT.md` PRESENT — committed at HEAD via PUSH108.
  `WEBSTOCK1-AUDIT.md` PRESENT — `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`.
  `scripts/test-status29.py` PRESENT (14909 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS29 § rule carried). Remaining
device-gate blockers, all user/device-gated. DEVSESS1 §§0-6 is the
spec for the session that would clear items 1-2 — spec ready,
**execution gated user+device**, not executed here:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; DEVSESS1 §5 specs that step (`no reboot command`
   after `BOOT upload successful`, whole-screen photo,
   `PHOTO-INTAKE.md` fields, `MemoryBaseAddress=` / `Exception at`
   SEC-vs-DXE discriminators) — spec ready, no photo landed.
   RELEASE23 device gates G1/G4 remain `BLOCKED-SNAPSHOT`;
   HANGSYNTH24 DEVICE-GATE STOP pending print-pit+photo.
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `size=389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse. DEVSESS1 §1-§3 specs exactly that sequence (positive
   `heimdall detect` first, bisect 1517568 B first candidate) — spec ready,
   execution gated user+device, no dump landed.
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
   (user-supply gated, words only here)** —
   `WEBSTOCK1-AUDIT.md` PRESENT with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence). `STOCKZIP1-AUDIT.md` PRESENT now
   verifies file presence on disk (listdir/zip-namelist names, this lane
   live listdir agrees): `BL-PRESENT: YES`, `AP-PRESENT: YES`,
   `CP-PRESENT: NO`, `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`,
   `DL_CP_CSC_DXB1_COUNT=0` — 2 of 4 slots file-present. A 4-slot Odin
   load per the `SLOT-ORDER-PROVEN` map still lacks the CP and
   CSC/HOME_CSC files from the same `A715FXXSBDXB1` firmware package:
   **those files are missing on disk and must be supplied by the user**
   (same-package CP + CSC/HOME_CSC files for exact build
   `A715FXXSBDXB1`; words only here — this lane supplies no file and
   claims no download). GUIDE42 in flight folds the STOCKZIP1 census
   into `STOCK-READY.md` L40 in place (`M STOCK-READY.md` worktree at
   freeze, 42 lines, slot token retained; @HEAD blob still
   `60e559315bb38c9684d2e0e8a717f781e1b59ab4`) — fold in flight, no
   GUIDE42 verdict folded. Heimdall `.lz4` direct `NO-EVIDENCE` per
   WEBSTOCK1 §3 carried. Slot-order proven ≠ files present ≠ PIT dump
   ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS29 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS30 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS29): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH24-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE22/RELEASE23 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS29,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH24, unchanged)
+ `READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE23,
carried). Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS29 live `8842424320`, margin `+1400504320`;
  STATUS28 live `8831356928`, margin `+1389436928`;
  STATUS27 live `8863768576`, margin `+1421848576`;
  STATUS26 live `8769126400`, margin `+1327206400`.
- Live at STATUS30 inventory: `DF_FREE 8838713344`, margin
  `+1396793344` vs gate `7441920000` at 2026-12-12T02:29:18 snapshot
  (inventory log). Trend vs STATUS29: `8838713344-8842424320=-3710976`
  free (delta token `-3710976`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS30 consumption claimed, no gate verdict
  rested on a single reading. The STATUS29→30 delta `-3710976` folds
  no growth claim; re-measure live before any build.
- RELEASE23 sibling (disk note there): volatile band at its snapshot
  `8845570048`, same band; build-capacity note only, no gate effect.
  PUSH108 bundle is record files only (12 files), no img.

## Release gates (RELEASE23 present, RELEASE22 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE23-AUDIT.md` PRESENT
at snapshot (30406 B; gate `CHANGED: 0`, `UNCHANGED: 7`; header
`BLOCKER-REFINED: 1` — G7 STOCKZIP1 census refinement — vs §3
`BLOCKER-REFINED: 0` — internal inconsistency as found in the sibling
file, recorded here, not resolved by this lane; the gate verdict is
unchanged under either count). RELEASE22 carried same
`PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 1` (G7 slot-order form,
counted there, not re-counted in RELEASE23); RELEASE21 same;
RELEASE20 same with `BLOCKER-REFINED: 0`.
RELEASE23's own snapshot already had HEAD `049529e`, so it folds not
the PUSH108 HEAD move to `a44c0df1` — and neither a HEAD move nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42 STOCKZIP1 fold in
flight (STOCK-READY worktree only, TEST-GUIDE blob unchanged) nor
DEVSESS1 spec-ready would refine anything toward PASS in any case
(PASS still needs a landed device PIT dump + photo gates; spec ≠ dump,
size-GO ≠ flash-GO, slot-order words ≠ dump, CP/CSC files still
missing on disk). FD12BUILD `BUILD PASS` closes build-chain L5 only;
it is not a release-gate PASS (C11).
PUSH108 `a44c0df1` commit landed since STATUS29
(HEAD moved, C1; TEST-GUIDE blob unchanged, C8; STOCK-READY@HEAD YES,
worktree `M` in flight) — no gate verdict folded by that bundle beyond
HEAD/STOCK tokens. No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status30.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `a44c0df1` + full SHA as found, parent token
  `049529e` + full SHA `049529e9523938a8b7847abbaa2f2c5e4d8ab500`,
  grandparent token `9fec3005`,
  PUSH108 PRESENT token, PUSH109 ABSENT-snapshot token,
  STOCKZIP1 PRESENT token + CP/CSC tokens,
  RELEASE23 PRESENT token,
  GUIDE42 ABSENT-snapshot token + `M STOCK-READY.md` in-place token,
  RELEASE22 PRESENT token,
  HANGSYNTH24 PRESENT token,
  `APPLICABLE-4096`, `FACTOR-CONFLICT` + `8388608` + `67108864` tokens,
  `16384` token,
  TEST-GUIDE@HEAD blob `0c4f678d…`,
  STOCK-READY@HEAD blob `60e55931…`,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8838713344` / `1396793344` / `-3710976` / `8842424320` / `1400504320` /
  `8831356928` / `1389436928` / `7441920000`,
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
  `SLOT-ORDER-PROVEN` token + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `BL-PRESENT: YES`, `AP-PRESENT: YES`, `CP-PRESENT: NO`,
  `CSC-PRESENT: NO`, `HOME_CSC-PRESENT: NO`, `DL_CP_CSC_DXB1_COUNT=0`,
  `BLOCKER-REFINED: 1`, `BLOCKER-REFINED: 0`,
  `CHANGED: 0`, `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `60e559315bb38c9684d2e0e8a717f781e1b59ab4`,
  `TEST-GUIDE@HEAD`, `STOCK-READY@HEAD`,
  `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T02:29:18`), named-source tokens per source file
  (STATUS29, STOCKZIP1, RELEASE23, PUSH108, WEBSTOCK1, RELEASE22, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order token, Downloads
  CP/CSC DXB1 count 0 asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes GUIDE42/RELEASE23/PUSH109;
  HEAD/remote/TEST-GUIDE@HEAD/STOCK-READY@HEAD/worktree-M printed via
  inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status30/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status30/` removed at lane end, verified absent.
  Logs: `logs/phase-status30-*.log`.
  Deliverables only: `STATUS30-AUDIT.md`, `scripts/test-status30.py`,
  `logs/phase-status30-*.log`.
