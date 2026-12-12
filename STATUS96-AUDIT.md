# STATUS96-AUDIT — status delta since STATUS95 (report only)

Lane STATUS96. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status96/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status96-*.log`. Harness: `scripts/test-status96.py`.

Inventory snapshot `logs/phase-status96-inventory.log`, snapshot
2026-12-12T05:40:02.536898+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it). STATUS95 snapshot carried
was 2026-12-12T05:38:00.648734+02:00. Concurrent siblings at freeze:

- HEAD is commit `bab4323` (full
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, HEADshort-as-found token
  `bab4323c`, short token `bab4323`); parent
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (token `d89975f1`, short
  token `d89975f` — STATUS95 HEAD).
  One commit landed since STATUS95 freeze: HEAD moved from STATUS95
  (subject `work: push186 record, status93, release87, health113, assets100, tmpimage88`,
  12 files changed, 2692 insertions(+), 0 deletions(-)).
  PUSH188 sibling absent-at-audit at snapshot (start HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991`
  token `d89975f1` per lane brief, matches STATUS95 HEAD / parent of actual HEAD at snapshot; PUSH188 audit may land after snapshot, successor recheck).
- `STATUS95-AUDIT.md` PRESENT settled at snapshot (44567 B, 489 lines; script
  `scripts/test-status95.py` PRESENT 18895 B, logs count 5,
  `tmp/phase-status95` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 3` there, disk `8127168512` → `8158830592` there.
- `RELEASE93-AUDIT.md` PRESENT at snapshot (27452 B, 173 lines; script
  `scripts/test-release93.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-release93` ABSENT at snapshot; absent from HEAD tree)
  — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there as found.
- `RELEASE92-AUDIT.md` PRESENT settled at snapshot (27897 B, 175 lines; script
  `scripts/test-release92.py` PRESENT 16179 B, logs count 5,
  `tmp/phase-release92` ABSENT = lane cleaned; absent from HEAD tree)
  — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there as found.
- `acpi/HANGSYNTH86-AUDIT.md` PRESENT settled at snapshot (82166 B, 530 lines; script
  `scripts/test-hangsynth86.py` PRESENT 8138 B, logs count 6,
  `tmp/phase-hangsynth86` ABSENT = lane cleaned; absent from HEAD tree)
  — `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there as found. Was ABSENT at STATUS95 snapshot, now settled.
- `PITGATE16-AUDIT.md` PRESENT settled at snapshot (8785 B, 179 lines; script
  `scripts/test-pitgate16.py` PRESENT 7412 B, logs count 6,
  `tmp/phase-pitgate16` ABSENT = lane cleaned; absent from HEAD tree)
  — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs` there as found.
- `PUSH188-AUDIT.md` ABSENT at snapshot (script
  `scripts/test-push188.py` ABSENT at snapshot, logs count 2,
  `tmp/phase-push188` PRESENT in-flight at snapshot (`poll.py`, `probe.py`); absent from HEAD tree; start HEAD
  `d89975f1b3abdb7c7eabf63c33137f122be85991` token `d89975f1` per lane brief, matches parent of actual HEAD) — snapshot-or-absent absent (audit), in-flight.
- `STATUS94-AUDIT.md` PRESENT settled carried at snapshot (43510 B, 480 lines; script
  `scripts/test-status94.py` PRESENT 17853 B, logs count 5,
  `tmp/phase-status94` ABSENT; PRESENT in HEAD tree, blob `84b69695fefad500723dc5b5faa3b19385c83161`) —
  `CLAIMS: 13`, `CHANGED: 3` there, disk `8170479616` there.
- `RELEASE91-AUDIT.md` PRESENT settled carried at snapshot (27941 B; script
  `scripts/test-release91.py` PRESENT 16141 B, logs count 5,
  `tmp/phase-release91` ABSENT; absent from HEAD tree) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there.
- `DEVSESS17-AUDIT.md` PRESENT settled carried (16921 B; script
  `scripts/test-devsess17.py` PRESENT 3894 B, logs count 5,
  `tmp/phase-devsess17` ABSENT; absent from HEAD tree) —
  `SPEC-CURRENT` there.
- `PHOTOREC14-AUDIT.md` PRESENT settled carried (13944 B; script
  `scripts/test-photorec14.py` PRESENT 7417 B, logs count 5,
  `tmp/phase-photorec14` ABSENT; absent from HEAD tree; `PHOTO-CURRENT` there).
- `STOCKSESS16-AUDIT.md` PRESENT settled carried (12951 B; script
  `scripts/test-stocksess16.py` PRESENT 10676 B, logs count 5,
  `tmp/phase-stocksess16` ABSENT; absent from HEAD tree) — `SPEC-CURRENT` there.
- `STOCKREADY16-AUDIT.md` PRESENT settled carried (8768 B; script
  `scripts/test-stockready16.py` PRESENT 9051 B, logs count 5,
  `tmp/phase-stockready16` ABSENT; absent from HEAD tree) —
  `RUNBOOK-CURRENT` there.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS95 claim → current evidence token → verdict)

| # | STATUS95 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d89975f`, full `d89975f1b3abdb7c7eabf63c33137f122be85991` (HEADshort-as-found token `d89975f1`); parent `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token `6ba012e9`, short token `6ba012e` — STATUS94 HEAD); subject `work: push186 record, status93, release87, health113, assets100, tmpimage88`, 12 files changed, 2692 insertions(+) (`STATUS95-AUDIT.md` C1) | HEAD short `bab4323`, full `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (HEADshort-as-found token `bab4323c`); parent `d89975f1b3abdb7c7eabf63c33137f122be85991` (token `d89975f1`, short token `d89975f` — STATUS95 HEAD), grandparent `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token `6ba012e9`, short token `6ba012e`), great-grandparent `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (token `fd10e1ea`, short token `fd10e1e`), great-great-grandparent `f126b665e9719c4106ae0d35727b0cf772b92724` (token `f126b665`, short token `f126b66`). One commit landed since STATUS95 freeze (PUSH188 commit, push187 bundle). HEAD subject (quoted): `work: push187 record, status94, release88, health114, assets101, tmpimage89`, 12 files changed, 2687 insertions(+), 0 deletions(-). Parent subject: `work: push186 record, status93, release87, health113, assets100, tmpimage88`, 12 files changed, 2692 insertions(+), 0 deletions(-). `STATUS95-AUDIT.md` PRESENT settled at snapshot; `RELEASE93-AUDIT.md` PRESENT at snapshot; `RELEASE92-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH86-AUDIT.md` PRESENT settled at snapshot; `PITGATE16-AUDIT.md` PRESENT settled at snapshot; `PUSH188-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS95-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS95 carried) | UNCHANGED |
| C3 | Remote equality at STATUS95 snapshot: `git ls-remote origin HEAD = d89975f1b3abdb7c7eabf63c33137f122be85991` == local HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS95-AUDIT.md` C3) | Equality holds at new HEAD: `ls-remote origin HEAD = bab4323c622dc8e8413d3308c8aab2bbf9b2e344` == local HEAD full SHA `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` at snapshot 2026-12-12T05:40:02.536898+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (remote-equality-restored; PUSH188 commit push `d89975f..bab4323` landed there, token `bab4323c`, parent token `d89975f1`). A later push after the snapshot is a successor-lane recheck, not folded here | CHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS95-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. PHOTOREC14 `PHOTO-CURRENT` carried form there is not a received photo; device gates remain blocked form as found there; RELEASE93 present folds no photo; RELEASE92 settled folds no photo; HANGSYNTH86 settled folds no photo; PITGATE16 settled folds no photo (Flash STOP unchanged there); PUSH188 absent folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS95-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS95; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS95-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot (inventory log, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `8127168512` margin `+685248512` vs gate `7441920000`, delta `-43311104` vs STATUS94 start; end `8158830592` margin `+716910592` (`STATUS95-AUDIT.md` C7) | STATUS96 live `8157552640` margin `+715632640` at 2026-12-12T05:40:02.536898+02:00 snapshot (inventory log; §Disk). STATUS95 `8127168512` / `685248512` start and `8158830592` / `716910592` end carried; delta `+30384128` vs STATUS95 start, `-1277952` vs STATUS95 end. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS95-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` identical to STATUS95 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS95 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. BISECT@HEAD GUIDE45 form keeps the BOOT gate line `:63` byte-preserved. 67108864 size-GO ≠ flash GO STOP. RELEASE93 present `PASS: 0 BLOCKED: 7` re-validates the same STOP form, folds no flash GO; HANGSYNTH86 settled folds no flash GO; PITGATE16 settled `Flash STOP unchanged:` folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS95-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (no new bundle touches PHONE-READY, §Git); HANGSYNTH86 settled form folds no U-gap reopening; RELEASE93 present folds no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS95-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE93 present `PASS: 0 BLOCKED: 7` is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH86 settled folds none; PITGATE16 settled folds none; PHOTOREC14 settled carried folds none; PUSH188 absent folds none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE91-AUDIT.md` PRESENT settled (`STATUS95-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE93-AUDIT.md` PRESENT at snapshot (27452 B, 173 lines, script ABSENT at snapshot, logs count 0 at snapshot, tmp absent, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` (that lane, as found). `RELEASE92-AUDIT.md` PRESENT settled at snapshot same gate form there (27897 B), not re-counted. `RELEASE91-AUDIT.md` PRESENT settled carried same gate form there, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS95-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS95 carried + live readlink this lane). No fetch verdict since STATUS95 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH85 settled (`STATUS95-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH86-AUDIT.md` PRESENT settled at snapshot, and `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH85-AUDIT.md` carried settled, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE93 present / RELEASE92 settled carried (`CHAIN-STATE-CHANGED: 0` form there). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS95. L5 PASS-BUILD
(STATUS95) stands; RELEASE93 present release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH86 settled carries
the same `PASS-L5` fact, HANGSYNTH85 carried likewise.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS95 snapshot (2026-12-12T05:38:00.648734+02:00, HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991`):
`STATUS95-AUDIT.md` PRESENT settled at snapshot (44567 B, 489 lines; script PRESENT 18895 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 3` there, disk `8127168512` → `8158830592` there);
`RELEASE93-AUDIT.md` PRESENT at snapshot (27452 B, 173 lines; script ABSENT, logs count 0, tmp absent;
absent from HEAD tree; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` that lane as found);
`RELEASE92-AUDIT.md` PRESENT settled at snapshot (27897 B, 175 lines; script PRESENT 16179 B, logs count 5, tmp absent;
absent from HEAD tree — was ABSENT at STATUS95 snapshot per RELEASE92 lane, now settled; `PASS: 0 BLOCKED: 7`, `CHANGED: 0` that lane as found);
`acpi/HANGSYNTH86-AUDIT.md` PRESENT settled at snapshot (82166 B, 530 lines; script PRESENT 8138 B, logs count 6, tmp absent;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there — was ABSENT at STATUS95 snapshot, now settled);
`PITGATE16-AUDIT.md` PRESENT settled at snapshot (8785 B, 179 lines; script PRESENT 7412 B, logs count 6, tmp absent;
absent from HEAD tree; `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND` there);
`PUSH188-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 2, tmp PRESENT in-flight `poll.py`/`probe.py`;
absent from HEAD tree; start HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991` token `d89975f1` per lane brief, matches parent of actual HEAD);
`STATUS94-AUDIT.md` PRESENT settled carried (43510 B; script PRESENT 17853 B, logs count 5, tmp absent; PRESENT in HEAD tree blob `84b69695fefad500723dc5b5faa3b19385c83161`);
`RELEASE91-AUDIT.md` PRESENT settled carried (27941 B; script PRESENT 16141 B, logs count 5, tmp absent; absent from HEAD tree);
`DEVSESS17-AUDIT.md` PRESENT settled carried (16921 B; script PRESENT 3894 B, logs count 5, tmp absent; absent from HEAD tree);
`PHOTOREC14-AUDIT.md` PRESENT settled carried (13944 B; script PRESENT 7417 B, logs count 5, tmp absent; absent from HEAD tree).
HEAD moved since STATUS95 snapshot (`d89975f1b3abdb7c7eabf63c33137f122be85991` -> `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, PUSH188 commit),
remote equality still holds at snapshot (local == remote, `0 0`),
and the disk value moved among STATUS95 claims (§Delta C1/C3/C7 only, `CHANGED: 3`,
`UNCHANGED: 10`). No gate verdict folded by any sibling (RELEASE93-present
folds none new; RELEASE92-settled folds none new; HANGSYNTH86-settled folds none;
PITGATE16-settled folds none new; PUSH188-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `bab4323`; HEADshort token `bab4323c`; HEAD full
  `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (inventory log), parent
  `d89975f1b3abdb7c7eabf63c33137f122be85991` (token `d89975f1`,
  short token `d89975f`, subject
  `work: push186 record, status93, release87, health113, assets100, tmpimage88`,
  12 files changed, 2692 insertions(+)), whose parent is
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35` (token `6ba012e9`,
  short token `6ba012e`, subject `work: push185 record, status92, release86, health112, assets99, tmpimage87`,
  12 files changed, 2687 insertions(+)), whose parent is
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4` (token `fd10e1ea`,
  subject `work: push184 record, status91, release85, health111, assets98, tmpimage86`,
  12 files changed, 2657 insertions(+)), whose parent is
  `f126b665e9719c4106ae0d35727b0cf772b92724` (token `f126b665`,
  subject `work: push183 record, status90, release84, health110, assets97, tmpimage85`,
  12 files changed, 2566 insertions(+)).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push187 record, status94, release88, health114, assets101, tmpimage89`.
  Bundle = ASSETS101/HEALTH114/PUSH187/RELEASE88/STATUS94/TMPIMAGE89 audits + scripts incl.
  `scripts/test-status94.py`, 12 files changed, 2687 insertions(+), 0 deletions(-)
  (inventory `show --stat`). `RELEASE93-AUDIT.md` /
  `RELEASE92-AUDIT.md` /
  `acpi/HANGSYNTH86-AUDIT.md` / `PITGATE16-AUDIT.md` / `PUSH188-AUDIT.md` /
  `STATUS95-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS95 headline HEAD was `d89975f1b3abdb7c7eabf63c33137f122be85991`
  — HEAD moved since (C1 CHANGED, PUSH188 commit). Attribution:
  subject quoted above and the 12-file bundle; PUSH188 audit may land after snapshot (successor recheck).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = bab4323c622dc8e8413d3308c8aab2bbf9b2e344`
  == local HEAD full SHA `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 CHANGED,
  equality at the C1 HEAD token `bab4323c`, parent token `d89975f1`;
  remote-equality-restored token carried).
- STATUS95 sibling snapshot-or-absent PRESENT settled:
  `STATUS95-AUDIT.md` PRESENT at snapshot (44567 B, 489 lines; script `scripts/test-status95.py` PRESENT 18895 B at snapshot;
  `logs/phase-status95-*` count 5 at snapshot;
  `tmp/phase-status95` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — baseline, `CHANGED: 3` there, disk `8127168512` → `8158830592` there. Folds no gate flip.
- RELEASE93 sibling snapshot-or-absent PRESENT:
  `RELEASE93-AUDIT.md` PRESENT at snapshot (27452 B, 173 lines; script `scripts/test-release93.py` ABSENT at snapshot;
  `logs/phase-release93-*` count 0 at snapshot;
  `tmp/phase-release93` ABSENT at snapshot; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there as found. No gate flip folded here.
- RELEASE92 sibling snapshot-or-absent PRESENT settled:
  `RELEASE92-AUDIT.md` PRESENT at snapshot (27897 B, 175 lines; script `scripts/test-release92.py` PRESENT 16179 B at snapshot;
  `logs/phase-release92-*` count 5 at snapshot;
  `tmp/phase-release92` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there as found. Was ABSENT at STATUS95 snapshot per that lane. No gate flip folded here.
- HANGSYNTH86 sibling snapshot-or-absent PRESENT settled:
  `acpi/HANGSYNTH86-AUDIT.md` PRESENT at snapshot (82166 B, 530 lines; script `scripts/test-hangsynth86.py` PRESENT 8138 B at snapshot;
  `logs/phase-hangsynth86-*` count 6 at snapshot;
  `tmp/phase-hangsynth86` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there as found. Was ABSENT at STATUS95 snapshot. No gate flip folded here.
- PITGATE16 sibling snapshot-or-absent PRESENT settled:
  `PITGATE16-AUDIT.md` PRESENT at snapshot (8785 B, 179 lines; script `scripts/test-pitgate16.py` PRESENT 7412 B at snapshot;
  `logs/phase-pitgate16-*` count 6 at snapshot;
  `tmp/phase-pitgate16` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — `Flash STOP unchanged:`, `BOOT-SIZE-NOT-FOUND`, `measured-dump-governs` there as found. No gate flip folded here.
- PUSH188 sibling snapshot-or-absent ABSENT (audit, in-flight):
  `PUSH188-AUDIT.md` ABSENT at snapshot (script `scripts/test-push188.py` ABSENT at snapshot;
  `logs/phase-push188-*` count 2 at snapshot;
  `tmp/phase-push188` PRESENT at snapshot in-flight (`poll.py`, `probe.py`); absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — start HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991` (token `d89975f1`) per lane brief, matches parent of actual HEAD at snapshot.
- STATUS94 sibling snapshot-or-absent PRESENT settled carried:
  `STATUS94-AUDIT.md` PRESENT at snapshot (43510 B; script `scripts/test-status94.py` PRESENT 17853 B at snapshot;
  `logs/phase-status94-*` count 5 at snapshot;
  `tmp/phase-status94` ABSENT at snapshot = lane cleaned; PRESENT in HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, blob `84b69695fefad500723dc5b5faa3b19385c83161`) — gate `CLAIMS: 13`, `CHANGED: 3` there. Folds no gate flip.
- RELEASE91 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE91-AUDIT.md` PRESENT at snapshot (27941 B; script `scripts/test-release91.py` PRESENT 16141 B at snapshot;
  `logs/phase-release91-*` count 5 at snapshot;
  `tmp/phase-release91` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there. Folds no gate flip.
- DEVSESS17 sibling snapshot-or-absent PRESENT settled carried:
  `DEVSESS17-AUDIT.md` PRESENT at snapshot (16921 B; script `scripts/test-devsess17.py` PRESENT 3894 B at snapshot;
  `logs/phase-devsess17-*` count 5 at snapshot;
  `tmp/phase-devsess17` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — `SPEC-CURRENT` there.
- PHOTOREC14 sibling snapshot-or-absent PRESENT settled carried: `PHOTOREC14-AUDIT.md` PRESENT
  at snapshot (13944 B; script `scripts/test-photorec14.py` PRESENT 7417 B at snapshot;
  `logs/phase-photorec14-*` count 5 at snapshot;
  `tmp/phase-photorec14` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`) — `PHOTO-CURRENT` there.
- STATUS94 blob carried for reference at HEAD: `STATUS94-AUDIT.md` blob `84b69695fefad500723dc5b5faa3b19385c83161` at HEAD;
  `STATUS93-AUDIT.md` blob `899912b9d6c5a41cc6cdab7d22704c263b09fc1b` at HEAD;
  `STATUS92-AUDIT.md` blob `64fd04e2b4ddf20d72eb70f55484e10a443ea4a4` at HEAD;
  `STATUS91-AUDIT.md` blob `93e8bbc9a7f030341d4747cbe3b3f3b862b6236f` at HEAD;
  `STATUS90-AUDIT.md` blob `69ae8ac0b6736a6a7e1a239ea59a2337d81a06d2` at HEAD.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS95). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS95). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS95 HEAD `d89975f1b3abdb7c7eabf63c33137f122be85991`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS95 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS95. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS95 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready in
   DEVSESS/STOCKSESS lanes, no photo landed. PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE93 device gates remain blocked form as found there; HANGSYNTH86 settled folds no photo; PITGATE16 settled folds no photo; PUSH188 absent folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE93-present/
   RELEASE92-settled/HANGSYNTH86-settled/PITGATE16-settled/PUSH188-absent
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
   PITGATE forms via PITGATE16 restate the same 389 B rc2 STOP form
   (`Flash STOP unchanged:`, `measured-dump-governs` there) — no new PIT verdict is folded here beyond that restatement.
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
   Heimdall `.lz4` direct `NO-EVIDENCE` carried. Slot-order proven ≠ files
   present ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS95 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS96 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS95 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS95 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH86-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE93 present release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS95,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH86 settled,
HANGSYNTH85 carried settled, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE93 present / RELEASE92 settled carried, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS95 live `8127168512`, margin `+685248512`;
  STATUS95 end `8158830592`, margin `+716910592`;
  STATUS94 live `8170479616`, margin `+728559616`;
  STATUS94 inventory-end `8170401792`, margin `+728481792`;
  STATUS93 live `8174583808`, margin `+732663808`;
  STATUS93 inventory-end `8174407680`, margin `+732487680`;
  STATUS92 live `8192094208`, margin `+750174208`;
  STATUS92 inventory-end `8191582208`, margin `+749662208`;
  STATUS91 live `8200003584`, margin `+758083584`;
  STATUS91 inventory-end `8199917568`, margin `+757997568`.
  delta STATUS96-start vs STATUS95-start `30384128`, STATUS96-start vs STATUS95-end `-1277952`, STATUS96-end vs STATUS95-start `30384128`, STATUS96-end vs STATUS95-end `-1277952`, STATUS96 within-lane end-vs-start `0`, STATUS95-start vs STATUS94-start `-43311104`, STATUS95 within-lane end-vs-start `31662080`, STATUS95-start vs STATUS94-end `-43233280`, STATUS95-end vs STATUS94-start `-11649024`, STATUS95-end vs STATUS94-end `-11571200`, STATUS94-start vs STATUS93-start `-4104192`, STATUS94 within-lane end-vs-start `-77824`, STATUS94-start vs STATUS93-end `-3928064`, STATUS94-end vs STATUS93-start `-4182016`, STATUS94-end vs STATUS93-end `-4005888`, STATUS93-start vs STATUS92-start `-17510400`, STATUS93 within-lane end-vs-start `-176128`, STATUS93-start vs STATUS92-end `-16998400`, STATUS93-end vs STATUS92-start `-17686528`, STATUS93-end vs STATUS92-end `-17174528`, STATUS92-start vs STATUS91-start `-7909376`, STATUS92 within-lane end-vs-start `-512000`.
  (STATUS77 live `8331321344`, margin `+889401344` — older carried values via STATUS95 §Disk, not re-counted here.)
- Live at STATUS96 inventory start: `DF_FREE 8157552640`, margin
  `+715632640` vs gate `7441920000` at 2026-12-12T05:40:02.536898+02:00
  snapshot (inventory log). Trend vs STATUS95 start:
  `8157552640-8127168512=30384128` free (delta token `30384128`).
  Second snapshot at inventory end: `8157552640`, margin `+715632640`,
  delta vs start `0` (volatile within-lane, concurrent lanes),
  delta vs STATUS95 start `30384128`, delta vs STATUS95 end `-1277952`,
  start delta vs STATUS95 end `-1277952`. STATUS95 within-lane carried:
  end vs start `31662080`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS96
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS95→96 delta `30384128` folds no growth claim;
  re-measure live before any build.
- RELEASE93-present/RELEASE92-settled/HANGSYNTH86-settled/PITGATE16-settled/PUSH188-absent siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` push187 bundle),
  no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH86/HANGSYNTH85 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS96 snapshot
  2026-12-12T05:40:02.536898+02:00 remaining-hours note (measured at
  2026-12-12T05:40:02.536898+02:00 inventory trio line): LIVE remaining
  `14.78` h to the fd10 20:26 crossing (`14:46` remaining, 53193 s),
  `14.78` h to the pack10 20:26 crossing (`14:46` remaining, 53207 s),
  `16.28` h to the 21:56 crossing (`16:16` remaining, 58608 s)
  today 2026-12-12 (+02:00). STATUS95 carried remaining tokens:
  `14.81` / `16.31` / `14:48` / `16:18` / `53316` / `53330` / `58731`. STATUS94 carried remaining tokens:
  `14.85` / `16.35` / `14:50` / `16:20` / `53444` / `53458` / `58859`. STATUS93 carried remaining tokens:
  `14.88` / `16.38` / `14:52` / `16:22` / `53560` / `53574` / `58975`. STATUS92 carried remaining tokens:
  `14.92` / `14.93` / `16.43` / `14:55` / `16:25` / `53720` / `53734` / `59135`. STATUS91 carried remaining tokens:
  `14.96` / `14.97` / `16.47` / `14:57` / `14:58` / `16:28` / `53867` / `53881` / `59282`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE93 form at snapshot, RELEASE92 settled)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE93-AUDIT.md` PRESENT
at snapshot (27452 B, 173 lines, script ABSENT at snapshot, logs count 0 at snapshot, tmp absent, absent from HEAD tree;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane as found,
at snapshot, no gate flip).
`RELEASE92-AUDIT.md` PRESENT settled at snapshot folds none new.
`RELEASE91-AUDIT.md` PRESENT settled carried folds none new.
PHOTOREC14 `PHOTO-CURRENT` carried re-validation folds none new.
`OUTCOME-CURRENT` carried re-validation folds none new. DEVSESS17 `SPEC-CURRENT` settled carried re-validation folds none new. Carried `STATUS95-AUDIT.md` and `acpi/HANGSYNTH86-AUDIT.md` (82166 B, script 8138 B) fold none new.
Neither HEAD (`bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, subject quoted C1, moved since STATUS95) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor GUIDE42/GUIDE43/GUIDE44/
GUIDE45/GUIDE46 folds (STOCK-READY L40 + PHONE-READY step-7 + BISECT Safety
+ OUTCOME §0/§2 committed @HEAD chain, blobs `bdc8512f…` / `1953befa…` /
`a53d8384…` / `74611f38…`, TEST-GUIDE blob unchanged) nor PUSH188 absent nor
RELEASE93 present nor HANGSYNTH86 settled nor PITGATE16 settled nor PHOTOREC14 `PHOTO-CURRENT`
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status96.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `bab4323c` + short token `bab4323`
  + full SHA `bab4323c622dc8e8413d3308c8aab2bbf9b2e344` as found, parent
  token `d89975f1` + short token `d89975f` + full SHA
  `d89975f1b3abdb7c7eabf63c33137f122be85991`,
  grandparent token `6ba012e9` + full SHA
  `6ba012e9a1378bd96f3a83325801fcd8ab7e1f35`,
  great-grandparent token `fd10e1ea` + full SHA
  `fd10e1ea54a120cda0bdddc00d653707e3d911b4`,
  great-great-grandparent token `f126b665` + full SHA
  `f126b665e9719c4106ae0d35727b0cf772b92724`,
  RELEASE93-PRESENT token,
  RELEASE92-PRESENT-settled token,
  HANGSYNTH86-PRESENT-settled token,
  PITGATE16-PRESENT-settled token,
  PUSH188-ABSENT token (printed only),
  STATUS95-PRESENT-settled token,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, remote-equality-restored token
  (`ls-remote origin HEAD = bab4323c622dc8e8413d3308c8aab2bbf9b2e344` == HEAD `bab4323c622dc8e8413d3308c8aab2bbf9b2e344`, `0 0`),
  disk tokens `8157552640` / `715632640` / `30384128` / `-1277952` /
  `8127168512` / `685248512` / `8158830592` / `716910592` /
  `8170479616` / `728559616` / `-43311104` / `31662080` /
  `7441920000` / `8111595520` / `8804466688` / `8331321344` / `889401344`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `14.78` / `16.28` / `14:46` / `16:16` / `53193` /
  `53207` / `58608` / `14.81` / `16.31` / `14:48` / `16:18` / `53316` /
  `53330` / `58731`,
  snapshot time `2026-12-12T05:40:02.536898+02:00`), named-source tokens per
  source file (STATUS95, RELEASE93, RELEASE92, RELEASE91, HANGSYNTH86, HANGSYNTH85, DEVSESS17, PHOTOREC14, STOCKSESS16, STOCKREADY16, PITGATE16, STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped).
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
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes
  PUSH188/RELEASE93; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status96/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status96.py` rc0
  `RESULT PASS` (`logs/phase-status96-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status96.py --seed` rc1
  FAIL on flipped token (`logs/phase-status96-seed.log`).
- Cleanup: `tmp/phase-status96/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status96-pass-postclean.log`,
  `logs/phase-status96-cleanup.log`).
