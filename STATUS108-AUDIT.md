# STATUS108-AUDIT — status delta since STATUS107 (report only)

Lane STATUS108. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status108/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status108-*.log`. Harness: `scripts/test-status108.py`.

Inventory snapshot `logs/phase-status108-inventory.log`, snapshot
2026-12-12T06:14:15.865574+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it). STATUS107 snapshot carried
was 2026-12-12T06:11:18.819529+02:00. Concurrent siblings at freeze:

- HEAD is commit `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (full
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, HEADshort-as-found token
  `96d31c0a`, short token `96d31c0`); parent
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (token `3a13fea4`, short
  token `3a13fea` — token form as found `3a13fea4`, first 8 of the
  full SHA as found in `PHONEREADY21-AUDIT.md` / `PUSH198-AUDIT.md`
  at HEAD there). Two commits landed since STATUS107 freeze: HEAD
  moved from STATUS107 (`24df06a69a2937cf9f18dbc8788b46e7671af0f1`)
  to `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (subject
  `work: push197 record, status104, release98, health124, assets111, tmpimage99`,
  12 files changed, 2830 insertions(+)) via PUSH197-class landing,
  then to `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (subject
  `work: push198 record, status105, release99, health125, assets112, tmpimage100`,
  12 files changed, 2843 insertions(+)) via PUSH198-class landing.
- `STATUS107-AUDIT.md` PRESENT settled at snapshot (47117 B, 509 lines; script
  `scripts/test-status107.py` PRESENT 16595 B, logs count 5,
  `tmp/phase-status107` ABSENT = lane cleaned; absent from HEAD tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `8074240000` start / `8074141696` end there.
- `RELEASE106-AUDIT.md` PRESENT settled at snapshot (27701 B, 167 lines; script
  `scripts/test-release106.py` PRESENT 15118 B, logs count 5,
  `tmp/phase-release106` ABSENT = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent present (audit), settled; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there as found.
- `acpi/HANGSYNTH100-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script
  `scripts/test-hangsynth100.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-hangsynth100` PRESENT at snapshot = lane in-flight; absent from HEAD tree) —
  snapshot-or-absent absent (audit), in-flight; folds no gate flip at snapshot.
- `PHONEREADY21-AUDIT.md` PRESENT settled at snapshot (9563 B, 113 lines; script
  `scripts/test-phoneready21.py` PRESENT 10433 B, logs count 6,
  `tmp/phase-phoneready21` ABSENT = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent present (audit), settled; `RUNBOOK-CURRENT` there as found @`3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (token `3a13fea4`, short token `3a13fea`).
- `PUSH199-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script
  `scripts/test-push199.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-push199` PRESENT at snapshot = lane in-flight; absent from HEAD tree) —
  snapshot-or-absent absent (audit), in-flight; brief-expected start token `3a13fea4` —
  actual HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (token `96d31c0a`), moved since brief start, actual stated, not folded.
- `acpi/HANGSYNTH99-AUDIT.md` PRESENT settled carried at snapshot (49469 B, 402 lines; script
  `scripts/test-hangsynth99.py` PRESENT 11868 B, logs count 5,
  `tmp/phase-hangsynth99` ABSENT = lane cleaned; absent from HEAD tree) —
  was absent predecessor lane at STATUS107, now settled carried; `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there as found.
- `RELEASE105-AUDIT.md` PRESENT settled carried at snapshot (27107 B, 164 lines; script
  `scripts/test-release105.py` PRESENT 14904 B, logs count 5,
  `tmp/phase-release105` ABSENT = lane cleaned; absent from HEAD tree) —
  was PRESENT in-flight at STATUS107 snapshot, now settled carried same gate fact.
- `PHOTOREC19-AUDIT.md` PRESENT settled carried at snapshot (11859 B, 124 lines; script
  `scripts/test-photorec19.py` PRESENT 7025 B, logs count 5,
  `tmp/phase-photorec19` ABSENT = lane cleaned; absent from HEAD tree) —
  was PRESENT in-flight at STATUS107 snapshot, now settled carried; `PHOTO-CURRENT` there as found.
- `PITGATE19-AUDIT.md` PRESENT settled carried at snapshot (8670 B, 177 lines; script
  `scripts/test-pitgate19.py` PRESENT 7511 B, logs count 6,
  `tmp/phase-pitgate19` ABSENT = lane cleaned; absent from HEAD tree).
- `PUSH198-AUDIT.md` PRESENT landed carried at snapshot (4367 B, 50 lines; script
  `scripts/test-push198.py` PRESENT 10202 B, logs count 4,
  `tmp/phase-push198` ABSENT at snapshot; in HEAD tree as landed bundle file) —
  was ABSENT in-flight at STATUS107 snapshot, now PRESENT and its commit landed as HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (parent token `3a13fea4`).
- `PUSH197-AUDIT.md` PRESENT landed carried at snapshot (4107 B, 50 lines; script
  `scripts/test-push197.py` PRESENT 10039 B, logs count 4,
  `tmp/phase-push197` ABSENT at snapshot; in HEAD tree as landed bundle file) —
  commit landed as parent `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`.
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS107 claim → current evidence token → verdict)

| # | STATUS107 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `24df06a`, full `24df06a69a2937cf9f18dbc8788b46e7671af0f1` (HEADshort-as-found token `24df06a6`); parent `329b31ec857478b29510eb0e336f76d547dc5f0b` (token `329b31ec`, short token `329b31e`); subject `work: push196 record, status103, release97, health123, assets110, tmpimage98`, 12 files changed, 2717 insertions(+) (`STATUS107-AUDIT.md` C1) | HEAD short `96d31c0`, full `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (HEADshort-as-found token `96d31c0a`, short token `96d31c0`); parent `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (token `3a13fea4`, short token `3a13fea`, token form as found `3a13fea4`), grandparent `24df06a69a2937cf9f18dbc8788b46e7671af0f1` (token `24df06a6`, short token `24df06a`), great-grandparent `329b31ec857478b29510eb0e336f76d547dc5f0b` (token `329b31ec`, short token `329b31e`). Two commits landed since STATUS107 freeze. HEAD subject (quoted): `work: push198 record, status105, release99, health125, assets112, tmpimage100`, 12 files changed, 2843 insertions(+). Parent subject: `work: push197 record, status104, release98, health124, assets111, tmpimage99`, 12 files changed, 2830 insertions(+). `STATUS107-AUDIT.md` PRESENT settled at snapshot; `RELEASE106-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH100-AUDIT.md` ABSENT in-flight at snapshot; `PHONEREADY21-AUDIT.md` PRESENT settled at snapshot; `PUSH199-AUDIT.md` ABSENT in-flight at snapshot (actual HEAD token `96d31c0a`, brief-expected start token `3a13fea4` — actual stated, moved). Living-doc blobs UNCHANGED at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS107-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS107 carried) | UNCHANGED |
| C3 | Remote equality at STATUS107 snapshot: `git ls-remote origin HEAD = 24df06a69a2937cf9f18dbc8788b46e7671af0f1` == local HEAD `24df06a69a2937cf9f18dbc8788b46e7671af0f1`; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS107-AUDIT.md` C3) | Equality still holds at STATUS108 snapshot: `ls-remote origin HEAD = 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` == local HEAD full SHA `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` at snapshot 2026-12-12T06:14:15.865574+02:00 (inventory log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot, PUSH197/PUSH198 commits landed and pushed; value moved with HEAD C1, equality verdict unchanged). Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS107-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. PHOTOREC19 `PHOTO-CURRENT` settled form there is not a received photo; PHONEREADY21 `RUNBOOK-CURRENT` settled form there is not a received photo; RELEASE106 settled folds no photo; HANGSYNTH100 absent folds no photo; PUSH199 absent folds no photo; device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS107-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS107; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS107-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `8074240000` margin `+632320000` vs gate `7441920000`, start `8074240000` end `8074141696`, within-lane `-98304`; delta vs STATUS106 start `-6070272` (`STATUS107-AUDIT.md` C7) | STATUS108 live `8066723840` margin `+624803840` at 2026-12-12T06:14:15.865574+02:00 snapshot (inventory log; §Disk). STATUS107 `8074240000` / `632320000` start and `8074141696` / `632221696` end carried; delta `-7516160` vs STATUS107 start and `-7417856` vs STATUS107 end (start-vs-end form). End `8066420736` margin `+624500736`, within-lane `-303104`. Volatile dip/rebound band (see §Disk), no growth claim folded. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS107-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` identical to STATUS107 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS107 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE106 settled `PASS: 0 BLOCKED: 7` re-validates the same STOP form, folds no flash GO; HANGSYNTH100 absent folds no flash GO; PITGATE19 settled `Flash STOP unchanged:` folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS107-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (no new bundle touches PHONE-READY, §Git); PHONEREADY21 settled `RUNBOOK-CURRENT` re-validation folds no U-gap reopening; HANGSYNTH99 settled carried folds no U-gap reopening; HANGSYNTH100 absent folds no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS107-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE106 settled folds none; HANGSYNTH99 settled carried folds none; PHONEREADY21 settled folds none; HANGSYNTH100 absent folds none; PUSH199 absent folds none; PITGATE19 settled carried folds none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE105-AUDIT.md` sibling snapshot-or-absent in STATUS107 in-flight (`STATUS107-AUDIT.md` C11, RELEASE105 in-flight there) | Gate verdict numbers same: `RELEASE106-AUDIT.md` PRESENT settled at snapshot (27701 B, 167 lines, script `scripts/test-release106.py` PRESENT 15118 B at snapshot, logs count 5, tmp absent, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` (that lane, as found). `RELEASE105-AUDIT.md` PRESENT settled carried same gate form there, not re-counted. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS107-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS107 carried + live readlink this lane). No fetch verdict since STATUS107 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH98 lineage (STATUS107 form there via HANGSYNTH98 settled) (`STATUS107-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH99-AUDIT.md` PRESENT settled carried at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE106 settled at snapshot / RELEASE105 settled carried (`CHAIN-STATE-CHANGED: 0` form there). HANGSYNTH100 absent folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS107. L5 PASS-BUILD
(STATUS107) stands; RELEASE106 settled release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH99 settled carried carries
the same `PASS-L5` fact.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS107 snapshot (2026-12-12T06:11:18.819529+02:00, HEAD `24df06a69a2937cf9f18dbc8788b46e7671af0f1`):
`STATUS107-AUDIT.md` PRESENT settled at snapshot (47117 B; script PRESENT 16595 B, logs count 5, tmp absent;
absent from HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `8074240000` start / `8074141696` end there);
`RELEASE106-AUDIT.md` PRESENT settled at snapshot (27701 B; script PRESENT 15118 B, logs count 5, tmp absent;
absent from HEAD tree; `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there);
`acpi/HANGSYNTH100-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT; script ABSENT, logs count 1, tmp present;
absent from HEAD tree; folds no gate flip);
`PHONEREADY21-AUDIT.md` PRESENT settled at snapshot (9563 B; script PRESENT 10433 B, logs count 6, tmp absent;
absent from HEAD tree; `RUNBOOK-CURRENT` there @`3a13fea440d8c50295ae8aafbf9112c0821d7a5f`);
`PUSH199-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT; script ABSENT, logs count 1, tmp present;
absent from HEAD tree; brief-expected start HEAD token `3a13fea4` — actual HEAD token `96d31c0a` at snapshot, actual stated);
`acpi/HANGSYNTH99-AUDIT.md` PRESENT settled carried (49469 B; script PRESENT 11868 B, logs count 5, tmp absent; absent from HEAD tree);
`RELEASE105-AUDIT.md` PRESENT settled carried (27107 B; script PRESENT 14904 B, logs count 5, tmp absent; absent from HEAD tree — was in-flight at STATUS107 snapshot);
`PHOTOREC19-AUDIT.md` PRESENT settled carried (11859 B; script PRESENT 7025 B, logs count 5, tmp absent; absent from HEAD tree — was in-flight at STATUS107 snapshot);
`PITGATE19-AUDIT.md` PRESENT settled carried (8670 B; script PRESENT 7511 B, logs count 6, tmp absent; absent from HEAD tree);
`PUSH198-AUDIT.md` PRESENT landed carried (4367 B; script PRESENT 10202 B, logs count 4, tmp absent; in HEAD
tree — was absent at STATUS107 snapshot);
`PUSH197-AUDIT.md` PRESENT landed carried (4107 B; script PRESENT 10039 B, logs count 4, tmp absent; in HEAD tree).
HEAD moved since STATUS107 snapshot (`24df06a69a2937cf9f18dbc8788b46e7671af0f1` → `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, two commits landed via PUSH197/PUSH198 bundles),
remote value moved with HEAD (remote `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` == local `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, `0 0` at new HEAD, equality verdict unchanged),
and the disk value moved among STATUS107 claims (§Delta C1/C7 only, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE106-settled
folds none; HANGSYNTH100-absent folds none;
PHONEREADY21-settled folds none;
PUSH199-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `96d31c0`; HEADshort token `96d31c0a`; HEAD full
  `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (inventory log), parent
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (token `3a13fea4`,
  short token `3a13fea`, subject
  `work: push197 record, status104, release98, health124, assets111, tmpimage99`,
  12 files changed, 2830 insertions(+)), whose parent is
  `24df06a69a2937cf9f18dbc8788b46e7671af0f1` (token `24df06a6`,
  short token `24df06a`, subject `work: push196 record, status103, release97, health123, assets110, tmpimage98`,
  12 files changed, 2717 insertions(+)), whose parent is
  `329b31ec857478b29510eb0e336f76d547dc5f0b` (token `329b31ec`,
  short token `329b31e`, subject `work: push195 record, status102, release96, health122, assets109, tmpimage97`,
  12 files changed, 2671 insertions(+)).
  HEAD subject at freeze (quoted verbatim from `git log`):
  `work: push198 record, status105, release99, health125, assets112, tmpimage100`.
  Bundle = ASSETS112/HEALTH125/PUSH198/RELEASE99/STATUS105/TMPIMAGE100 audits + scripts incl.
  `scripts/test-status105.py` in stat (12 files changed, 2843 insertions(+))
  (inventory `show --stat`). `RELEASE106-AUDIT.md` /
  `acpi/HANGSYNTH100-AUDIT.md` / `PHONEREADY21-AUDIT.md` / `PUSH199-AUDIT.md` /
  `STATUS107-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the bundle (absent from HEAD tree).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS107 headline HEAD was `24df06a69a2937cf9f18dbc8788b46e7671af0f1`
  — HEAD moved since (C1 CHANGED, two commits). Attribution:
  subjects quoted above and the 12-file bundles; PUSH199 audit absent at snapshot (successor recheck if its push lands).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at snapshot: `ls-remote origin HEAD = 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`
  == local HEAD full SHA `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (inventory log;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `96d31c0a`;
  remote value moved with HEAD).
- STATUS107 sibling snapshot-or-absent PRESENT settled:
  `STATUS107-AUDIT.md` PRESENT at snapshot (47117 B, 509 lines; script `scripts/test-status107.py` PRESENT 16595 B at snapshot;
  `logs/phase-status107-*` count 5 at snapshot;
  `tmp/phase-status107` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `8074240000` start / `8074141696` end there. Folds no gate flip.
- RELEASE106 sibling snapshot-or-absent PRESENT settled:
  `RELEASE106-AUDIT.md` PRESENT at snapshot (27701 B, 167 lines; script `scripts/test-release106.py` PRESENT 15118 B at snapshot;
  `logs/phase-release106-*` count 5 at snapshot;
  `tmp/phase-release106` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — gate `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0` there as found. Folds no gate flip here.
- HANGSYNTH100 sibling snapshot-or-absent ABSENT in-flight:
  `acpi/HANGSYNTH100-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-hangsynth100.py` ABSENT at snapshot;
  `logs/phase-hangsynth100-*` count 1 at snapshot;
  `tmp/phase-hangsynth100` PRESENT at snapshot = lane in-flight; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — folds no gate flip at snapshot.
- PHONEREADY21 sibling snapshot-or-absent PRESENT settled:
  `PHONEREADY21-AUDIT.md` PRESENT at snapshot (9563 B, 113 lines; script `scripts/test-phoneready21.py` PRESENT 10433 B at snapshot;
  `logs/phase-phoneready21-*` count 6 at snapshot;
  `tmp/phase-phoneready21` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — `RUNBOOK-CURRENT` there @`3a13fea440d8c50295ae8aafbf9112c0821d7a5f` (token `3a13fea4`). Folds no gate flip.
- PUSH199 sibling snapshot-or-absent ABSENT in-flight:
  `PUSH199-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-push199.py` ABSENT at snapshot;
  `logs/phase-push199-*` count 1 at snapshot;
  `tmp/phase-push199` PRESENT at snapshot = lane in-flight; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — brief-expected start HEAD token `3a13fea4` expected, actual HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` (token `96d31c0a`), moved — actual stated.
- HANGSYNTH99 sibling snapshot-or-absent PRESENT settled carried:
  `acpi/HANGSYNTH99-AUDIT.md` PRESENT at snapshot (49469 B, 402 lines; script `scripts/test-hangsynth99.py` PRESENT 11868 B at snapshot;
  `logs/phase-hangsynth99-*` count 5 at snapshot;
  `tmp/phase-hangsynth99` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — `READINESS-CHAIN: PASS-L5`, `DELTA-ROWS: 1` there as found. Folds no gate flip.
- RELEASE105 sibling snapshot-or-absent PRESENT settled carried:
  `RELEASE105-AUDIT.md` PRESENT at snapshot (27107 B, 164 lines; script `scripts/test-release105.py` PRESENT 14904 B at snapshot;
  `logs/phase-release105-*` count 5 at snapshot;
  `tmp/phase-release105` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there. Was in-flight at STATUS107 snapshot. Folds no gate flip.
- PHOTOREC19 sibling snapshot-or-absent PRESENT settled carried:
  `PHOTOREC19-AUDIT.md` PRESENT at snapshot (11859 B, 124 lines; script `scripts/test-photorec19.py` PRESENT 7025 B at snapshot;
  `logs/phase-photorec19-*` count 5 at snapshot;
  `tmp/phase-photorec19` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — `PHOTO-CURRENT` there. Was in-flight at STATUS107 snapshot. Folds no gate flip.
- PITGATE19 sibling snapshot-or-absent PRESENT settled carried:
  `PITGATE19-AUDIT.md` PRESENT at snapshot (8670 B, 177 lines; script `scripts/test-pitgate19.py` PRESENT 7511 B at snapshot;
  `logs/phase-pitgate19-*` count 6 at snapshot;
  `tmp/phase-pitgate19` ABSENT at snapshot = lane cleaned; absent from HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — `Flash STOP unchanged:` there. Folds no gate flip.
- PUSH198 sibling snapshot-or-absent PRESENT landed carried:
  `PUSH198-AUDIT.md` PRESENT at snapshot (4367 B, 50 lines; script `scripts/test-push198.py` PRESENT 10202 B at snapshot;
  `logs/phase-push198-*` count 4 at snapshot;
  `tmp/phase-push198` ABSENT at snapshot; in HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — commit landed (HEAD subject above), start HEAD token `3a13fea4` inside that audit actual there. Was absent at STATUS107 snapshot. Folds no gate flip.
- PUSH197 sibling snapshot-or-absent PRESENT landed carried:
  `PUSH197-AUDIT.md` PRESENT at snapshot (4107 B, 50 lines; script `scripts/test-push197.py` PRESENT 10039 B at snapshot;
  `logs/phase-push197-*` count 4 at snapshot;
  `tmp/phase-push197` ABSENT at snapshot; in HEAD
  tree at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`) — commit landed in parent chain as `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (same blob as STATUS107). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS107). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS107 HEAD `24df06a69a2937cf9f18dbc8788b46e7671af0f1`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS107 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS107. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS107 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found)):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS/STOCKSESS lanes, no photo landed. PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE106 settled folds no photo; HANGSYNTH100 absent folds no photo; PHONEREADY21 settled folds no photo; PUSH199 absent folds no photo; PHOTOREC19 settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE106-settled/
   HANGSYNTH100-absent/PHONEREADY21-settled/PUSH199-absent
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
   PITGATE forms via PITGATE19 settled restate the same 389 B rc2 STOP form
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
   PHONEREADY21 settled re-validates the same supply words live (`SUPPLY-SOURCE-FOUND`, `CP-PRESENT: NO`).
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
presence does not satisfy a real-dir link. STATUS107 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS108 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS107 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS107 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH99-AUDIT.md` PRESENT settled carried at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE106 settled release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there; RELEASE105 settled carried same fact; PITGATE19 settled folds none; PHONEREADY21 settled folds none; HANGSYNTH100 absent folds none; PUSH199 absent folds none. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS107,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH99 settled carried at snapshot (49469 B, script `scripts/test-hangsynth99.py` PRESENT 11868 B), unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE106 settled at snapshot / RELEASE105 settled carried, carried). Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS107 live `8074240000`, margin `+632320000`;
  STATUS107 end `8074141696`, margin `+632221696`;
  STATUS106 live `8080310272`, margin `+638390272`;
  STATUS106 end `8080072704`, margin `+638152704`;
  gate `7441920000`.
  delta STATUS108-start vs STATUS107-start `-7516160`, STATUS108-start vs STATUS107-end `-7417856`, STATUS108-end vs STATUS107-start `-7819264`, STATUS108-end vs STATUS107-end `-7720960`, STATUS108 within-lane end-vs-start `-303104`, STATUS107 within-lane end-vs-start `-98304`, STATUS106 within-lane end-vs-start `-237568`.
  (older carried values via STATUS107 §Disk, not re-counted here.)
- Live at STATUS108 inventory start: `DF_FREE 8066723840`, margin
  `+624803840` vs gate `7441920000` at 2026-12-12T06:14:15.865574+02:00
  snapshot (inventory log). Trend vs STATUS107 start:
  `8066723840-8074240000=-7516160` free (delta token `-7516160`).
  Second snapshot at inventory end: `8066420736`, margin `+624500736`
  at 2026-12-12T06:14:16.770929+02:00,
  delta vs start `-303104` (volatile within-lane, concurrent lanes),
  delta vs STATUS107 start `-7819264`, delta vs STATUS107 end `-7720960`,
  start delta vs STATUS107 end `-7417856`. STATUS107 within-lane carried:
  end vs start `-98304`. Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS108
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS107→108 delta `-7516160` folds no growth claim;
  re-measure live before any build.
- RELEASE106-settled/HANGSYNTH100-absent/PHONEREADY21-settled/PUSH199-absent siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  Two commits landed in window (HEAD `24df06a69a2937cf9f18dbc8788b46e7671af0f1` → `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`),
  no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS108 snapshot
  2026-12-12T06:14:15.865574+02:00 remaining-hours note (measured at
  2026-12-12T06:14:16.770929+02:00 inventory trio line): LIVE remaining
  `14.21` h to the fd10 20:26 crossing (`14:12` remaining, 51140 s),
  `14.21` h to the pack10 20:26 crossing (`14:12` remaining, 51154 s),
  `15.71` h to the 21:56 crossing (`15:42` remaining, 56555 s)
  today 2026-12-12 (+02:00). STATUS107 carried remaining tokens:
  `14.25` / `14.26` / `15.76` / `14:15` / `15:45` / `51317` / `51331` / `56732`. No file deleted by this lane; recheck after crossing is a successor-lane task.

## Release gates (RELEASE106 settled form at snapshot)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE106-AUDIT.md` PRESENT
settled at snapshot (27701 B, 167 lines, script `scripts/test-release106.py` PRESENT 15118 B at snapshot, logs count 5, tmp absent, absent from HEAD tree;
gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — that lane as found,
at snapshot, no gate flip).
`acpi/HANGSYNTH100-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT, logs count 1, tmp present, absent from HEAD tree) folds none new.
`PHONEREADY21-AUDIT.md` PRESENT settled at snapshot (9563 B, 113 lines, script PRESENT 10433 B, logs count 6, tmp absent, absent from HEAD tree) folds none new.
`PUSH199-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT, logs count 1, tmp present, absent from HEAD tree) folds none new.
`RELEASE105-AUDIT.md` PRESENT settled carried folds none new.
`acpi/HANGSYNTH99-AUDIT.md` PRESENT settled carried folds none new.
`OUTCOME-CURRENT` carried re-validation folds none new.
Neither HEAD (`96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, subject quoted C1, moved twice since STATUS107) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE106 settled nor
HANGSYNTH100 absent nor
PHONEREADY21 settled nor
PUSH199 absent nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status108.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `96d31c0a` + short token `96d31c0`
  + full SHA `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` as found, parent
  token `3a13fea4` + short token `3a13fea` + full SHA
  `3a13fea440d8c50295ae8aafbf9112c0821d7a5f`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 96d31c0a3fe152080698bc9cd83d2ee00f9a65d2` == HEAD `96d31c0a3fe152080698bc9cd83d2ee00f9a65d2`, `0 0`, equality verdict unchanged),
  disk tokens `8066723840` / `624803840` / `8066420736` / `624500736` / `-7516160` / `-7417856` / `-7819264` / `-7720960` / `-303104` /
  `8074240000` / `632320000` / `8074141696` / `632221696` / `-6070272` / `-98304` /
  `8080310272` / `638390272` / `8080072704` / `638152704` /
  `7441920000` / `8111595520` / `8804466688`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `14.21` / `15.71` / `14:12` / `15:42` / `51140` /
  `51154` / `56555` / `14.25` / `14.26` / `15.76` / `14:15` / `15:45` / `51317` /
  `51331` / `56732`,
  snapshot time `2026-12-12T06:14:15.865574+02:00` / `2026-12-12T06:14:16.770929+02:00` / `2026-12-12T06:11:18.819529+02:00`), named-source tokens per
  source file (STATUS107, RELEASE106, RELEASE105, HANGSYNTH99, PHONEREADY21, PHOTOREC19, PITGATE19, STOCKSESS20, STOCKREADY19 (`scripts/test-stockready19.py`),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, PUSH198, PUSH197) and the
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
  RELEASE106/HANGSYNTH100/PHONEREADY21/PUSH199; sibling audit presence snapshot-only, not asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status108/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status108.py` rc0
  `RESULT PASS` (`logs/phase-status108-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status108.py --seed` rc1
  FAIL on flipped token (`logs/phase-status108-seed.log`).
- Cleanup: `tmp/phase-status108/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status108-pass-postclean.log`,
  `logs/phase-status108-cleanup.log`).
