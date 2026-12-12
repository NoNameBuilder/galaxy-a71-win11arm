# STATUS221-AUDIT — status delta since STATUS220 (report only)

Lane STATUS221. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status221/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status221-*.log`. Harness:
`scripts/test-status221.py`.

**DISK-GATE FAIL (prominent)**: live free `6419030016` BELOW gate
`7441920000` by `1022889984` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS220 start was `6455316480`
(margin `-986603520` there); STATUS221 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status221-inventory.log`, snapshot
2026-12-12T13:38:08.039646+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T13:38:11.413118+02:00. Endprobe
`logs/phase-status221-endprobe.log` at
2026-12-12T13:38:56.991846+02:00 (endprobe log; §Disk; values there govern C1/C3
endprobe forms), end 2026-12-12T13:38:57.663515+02:00. STATUS220 snapshot carried was
2026-12-12T13:33:54.506021+02:00, live disk `6455316480` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`
  (full `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, HEADshort-as-found token `f48f69ed`,
  short token `f48f69e`, token form as found `f48f69ed`, plus
  STATUS220 HEAD-at-endprobe token `f48f69ed` (token form as found `f48f69ed`, plus
  brief-expected PUSH321 start `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`) for PUSH321 —
  HEAD actual full as found governs; PUSH321 may land);
  parent-at-endprobe `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short
  token `f48f69e` — token form as found `f48f69ed`). HEAD at endprobe was commit `2093a462536e7c0b38b2ed21b71738c9fe4962f7`
  (token form as found `2093a462`, short token `2093a46`). One commit landed
  between STATUS221 inventory snapshot and STATUS221 endprobe (HEAD changed `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` -> `2093a462536e7c0b38b2ed21b71738c9fe4962f7`;
  no commit landed between STATUS220 endprobe and STATUS221 snapshot, HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` at both; remote `2093a462536e7c0b38b2ed21b71738c9fe4962f7` == local HEAD at endprobe see C1/C3).
  HEAD subject at snapshot
  `work: push319 record, status219, release220, health246, assets233, tmpimage221`,
  12 files changed, 1823 insertions(+), 216 deletions(-); HEAD subject at endprobe
  `work: push320 record, status220, release221, health247, assets234, tmpimage222`, 12 files changed, 2306 insertions(+);
  parent-at-endprobe subject
  `work: push319 record, status219, release220, health246, assets233, tmpimage221`,
  12 files changed, 1823 insertions(+), 216 deletions(-).
- `STATUS220-AUDIT.md` PRESENT at snapshot worktree (62847 B, 499 lines; script
  `scripts/test-status220.py` PRESENT 19236 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status220` ABSENT = lane cleaned; PRESENT in HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6455316480` start / `6442135552` end / `6452518912` endprobe there.
- `RELEASE275-AUDIT.md` PRESENT at snapshot worktree (30724 B, 152 lines; script `scripts/test-release275.py` PRESENT 14587 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release275` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `acpi/HANGSYNTH209-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-hangsynth209.py` ABSENT at snapshot worktree, logs count 1 at snapshot,
  `tmp/phase-hangsynth209` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (in-flight at freeze, logs count 3 at endprobe, audit ABSENT at endprobe; folds no gate flip).
- `PITGATE54-AUDIT.md` PRESENT at snapshot worktree (10025 B, 194 lines; script `scripts/test-pitgate54.py` PRESENT 8182 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-pitgate54` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `PUSH321-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push321.py` ABSENT at snapshot worktree, logs count 3 at snapshot,
  `tmp/phase-push321` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` is HEAD-at-snapshot token `f48f69ed` and parent-at-endprobe; HEAD actual `2093a462536e7c0b38b2ed21b71738c9fe4962f7` governs via rev-parse at endprobe (HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` governs at snapshot); PUSH321 record commit successor recheck, may land; logs count 4 at endprobe, audit ABSENT at endprobe, tmp PRESENT at endprobe; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS220 claim → current evidence token → verdict)

| # | STATUS220 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `f48f69e`, full `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (HEADshort-as-found token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`); HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`); parent-at-endprobe `48c32e66559a0783056b7e75e84bec406b473792` (`STATUS220-AUDIT.md` C1) | HEAD at inventory snapshot short `f48f69e`, full `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token form as found `f48f69ed`, plus brief-expected PUSH321 start token `f48f69ed` — token form as found `f48f69ed`); HEAD at endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`), parent-at-endprobe `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`), parent-at-snapshot `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6` — token form as found `48c32e66`), ancestor `897e79cd00d160359fec77611728cadb8a8714a5` (token `897e79cd`, short token `897e79c` — token form as found `897e79cd`), ancestor `24345ae1435fedf1264af37af4244d9eeec4c22a` (token `24345ae1`, short token `24345ae` — token form as found `24345ae1`), ancestor `7dade916729b866e0e002ee50d21e131d666a44c` (token `7dade916`, short token `7dade91` — token form as found `7dade916`), ancestor `7564aa7ec437ca04f751583c3fcf84a77c224c98` (token `7564aa7e`, short token `7564aa7` — token form as found `7564aa7e`), ancestor `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (token `451ba728`, short token `451ba72` — token form as found `451ba728`). No commit landed between STATUS220 endprobe and STATUS221 snapshot (HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` at both); one commit landed between STATUS221 snapshot and STATUS221 endprobe (HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` -> `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, PUSH320 record bundle; §Git endprobe paragraph). HEAD-at-snapshot subject (quoted): `work: push319 record, status219, release220, health246, assets233, tmpimage221`, 12 files changed, 1823 insertions(+), 216 deletions(-). HEAD-at-endprobe subject: `work: push320 record, status220, release221, health247, assets234, tmpimage222`, 12 files changed, 2306 insertions(+). Parent-at-snapshot subject: `work: push318 record, status220, release219, health245, assets232, tmpimage220`, 10 files changed, 1598 insertions(+). Grandparent subject: `work: push317 record, status219, release218, health244, assets231, tmpimage219`, 12 files changed, 2285 insertions(+). `STATUS220-AUDIT.md` PRESENT at snapshot; `RELEASE275-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH209-AUDIT.md` ABSENT at snapshot; `PITGATE54-AUDIT.md` PRESENT at snapshot; `PUSH321-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS220-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-323-gf48f69e`, at endprobe `v0.1.0-alpha-324-g2093a46`; STATUS220 describe at endprobe `v0.1.0-alpha-323-gf48f69e` carried; STATUS219 describe at endprobe `v0.1.0-alpha-322-g48c32e6` carried; `v0.2.0-alpha-absent` (STATUS220 carried) | UNCHANGED |
| C3 | Remote equality at STATUS220 endprobe: `git ls-remote origin HEAD = f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` == local HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` at STATUS220 endprobe (`STATUS220-AUDIT.md` C3) | Equality holds at endprobe form: at snapshot `ls-remote origin HEAD = f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` == local HEAD full SHA `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` at snapshot 2026-12-12T13:38:08.039646+02:00 (inventory log; local `origin/main` ref stale `1 0` there, `ls-remote` governs), `1 0`; at endprobe local HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` and remote `2093a462536e7c0b38b2ed21b71738c9fe4962f7` == local HEAD, `ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7`, revlist `0 0` — equality verdict UNCHANGED per STATUS220 precedent (remote/host equality fact unchanged at endprobe; PUSH321 record not yet landed at endprobe, see §Git). Brief-expected start `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` is HEAD-at-snapshot token `f48f69ed` and parent-at-endprobe; PUSH321 audit ABSENT at snapshot and ABSENT at endprobe — record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS220-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE275 PRESENT at snapshot folds no photo; HANGSYNTH209 ABSENT at snapshot folds no photo; PITGATE54 PRESENT at snapshot folds no photo; PUSH321 ABSENT at snapshot folds no photo; PHOTOREC53 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS220-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS220; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS220-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6455316480` margin `-986603520` vs gate `7441920000`, start `6455316480` end `6442135552`, within-lane `-13180928`; **DISK-GATE FAIL** there (`STATUS220-AUDIT.md` C7) | STATUS221 live `6419030016` margin `-1022889984` at 2026-12-12T13:38:08.039646+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6419030016` BELOW gate `7441920000` by `1022889984`** — gate watch remains gate-FAIL, not margin-shrink. STATUS220 `6455316480` / `-986603520` start and `6442135552` / `-999784448` end carried; delta `-36286464` vs STATUS220 start (start-vs-start form). End `6417702912` margin `-1024217088`, within-lane `-1327104`. Endprobe `6414155776` margin `-1027764224` at 2026-12-12T13:38:56.991846+02:00 (endprobe log; §Disk), delta vs snapshot start `-4874240`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS221 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS220-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` identical to STATUS220 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS220 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE275 PRESENT at snapshot folds no flash GO; HANGSYNTH209 ABSENT at snapshot folds no flash GO; PITGATE54 PRESENT at snapshot folds no flash GO; PUSH321 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS220-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (no new bundle for PHONE-READY, §Git); RELEASE275 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH209 ABSENT at snapshot supplies no U-gap reopening; PITGATE54 PRESENT at snapshot supplies no U-gap reopening; PUSH321 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY53 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS220-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE275 PRESENT at snapshot supplies none; HANGSYNTH209 ABSENT at snapshot supplies none; PITGATE54 PRESENT at snapshot supplies none; PUSH321 ABSENT at snapshot supplies none; PHONEREADY53 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE274-AUDIT.md` sibling snapshot-or-absent in STATUS220 was `RELEASE274-AUDIT.md` PRESENT at STATUS220 snapshot (§Git form carried) (`STATUS220-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE275-AUDIT.md` PRESENT at snapshot (30724 B, 152 lines, script `scripts/test-release275.py` PRESENT 14587 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE274-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH209-AUDIT.md` ABSENT at snapshot folds none. `acpi/HANGSYNTH208-AUDIT.md` PRESENT settled at snapshot folds none. `PITGATE54-AUDIT.md` PRESENT at snapshot folds none. `PUSH321-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS220-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS220 carried + live readlink this lane). No fetch verdict since STATUS220 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS220-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH208-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE275 PRESENT at snapshot. RELEASE274 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH209 ABSENT at snapshot folds no chain flip; PITGATE54 PRESENT at snapshot folds no chain flip; PUSH321 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS220 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS220) stands; RELEASE275 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH208 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE275 PRESENT at snapshot,
HANGSYNTH209 ABSENT at snapshot, PITGATE54 PRESENT at snapshot, PUSH321 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS220 snapshot (2026-12-12T13:33:54.506021+02:00, HEAD endprobe `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`):
`STATUS220-AUDIT.md` PRESENT at snapshot (62847 B, 499 lines; script PRESENT 19236 B worktree, logs count 6, tmp ABSENT;
PRESENT in HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6455316480` start / `6442135552` end there);
`RELEASE275-AUDIT.md` PRESENT at snapshot (30724 B, 152 lines; script PRESENT 14587 B at snapshot, logs count 5 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE274-AUDIT.md` PRESENT settled carried at snapshot (31032 B, 152 lines; script PRESENT 14601 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH209-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1 at snapshot, tmp PRESENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH208-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 73817 B, 229 lines, script PRESENT 15378 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PITGATE54-AUDIT.md` PRESENT at snapshot (audit PRESENT 10025 B, 194 lines at snapshot, script PRESENT 8182 B at snapshot, logs count 6 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there; folds no gate flip);
`PITGATE53-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10016 B, 198 lines at snapshot, script PRESENT 8267 B at snapshot, logs count 6 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE52-AUDIT.md` PRESENT settled carried at snapshot (9508 B, 190 lines; script `scripts/test-pitgate52.py` PRESENT 8097 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PHOTOREC53-AUDIT.md` PRESENT settled carried at snapshot (12095 B, 133 lines; script `scripts/test-photorec53.py` PRESENT 6400 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PHONEREADY54-AUDIT.md` PRESENT settled carried at snapshot (11070 B, 133 lines; script PRESENT 11709 B at snapshot, logs count 7, `tmp/phase-phoneready54` ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH321-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 3, tmp PRESENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH321 audit successor recheck — HEAD at snapshot is push319 record `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, HEAD at endprobe is push320 record `2093a462536e7c0b38b2ed21b71738c9fe4962f7` described in PUSH321 start terms carried; folds no gate flip);
`PUSH320-AUDIT.md` PRESENT at snapshot (4569 B, 50 lines; script `scripts/test-push320.py` PRESENT 10589 B, logs count 8, tmp ABSENT at snapshot; PRESENT in HEAD-at-endprobe tree, blob `d9da0fff3ac66013311fd62ebff0d36cdaa857fc` at HEAD-at-snapshot tree per `ls-tree`; folds no gate flip);
`PUSH319-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4566 B, 48 lines; script `scripts/test-push319.py` PRESENT 10631 B, logs count 8, tmp ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree; folds no gate flip);
`PUSH318-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4390 B, 50 lines; script `scripts/test-push318.py` PRESENT 10363 B, logs count 8, tmp ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree; folds no gate flip);
`STOCKREADY58-AUDIT.md` PRESENT settled carried at snapshot (8845 B, 112 lines; script `scripts/test-stockready58.py` PRESENT 6560 B, logs count 6, `tmp/phase-stockready58` ABSENT at snapshot; absent from HEAD-at-snapshot tree; folds no gate flip; STATUS217 `CHANGED: 2` there carried).
No commit landed between STATUS220 endprobe and STATUS221 snapshot (HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` at snapshot), one commit landed between snapshot and endprobe (HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at endprobe, remote == HEAD there, `0 0`),
remote == HEAD at snapshot (remote at snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` == local snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` via `ls-remote`; C3 verdict UNCHANGED at endprobe form),
and disk values moved among STATUS220 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE275-present folds none; RELEASE274-settled folds none; HANGSYNTH209-absent-at-snapshot folds none; HANGSYNTH208-settled folds none; PITGATE54-present folds none; PITGATE53-settled folds none; PUSH321-absent-at-snapshot folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46`, subject `work: push320 record, status220, release221, health247, assets234, tmpimage222`); `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e`, subject `work: push319 record, status219, release220, health246, assets233, tmpimage221`); `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6`, subject `work: push318 record, status220, release219, health245, assets232, tmpimage220`); `897e79cd00d160359fec77611728cadb8a8714a5` (token `897e79cd`, short token `897e79c`, subject `work: push317 record, status219, release218, health244, assets231, tmpimage219`); `24345ae1435fedf1264af37af4244d9eeec4c22a` (token `24345ae1`, short token `24345ae`, subject `work: push316 record, status218, release217, health243, assets230, tmpimage218`); `7dade916729b866e0e002ee50d21e131d666a44c` (token `7dade916`, short token `7dade91`, subject `work: push315 record, status217, release216, health242, assets229, tmpimage217`); `7564aa7ec437ca04f751583c3fcf84a77c224c98` (token `7564aa7e`, short token `7564aa7`, subject `work: push314 record, status216, release215, health241, assets228, tmpimage216`); `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (token `451ba728`, short token `451ba72` — token form as found `451ba728`, subject `work: push313 record, status215, release214, health240, assets227, tmpimage215`); `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e` — token form as found `2dd786ee`, subject `work: push312 record, status214, release213, health239, assets226, tmpimage214`) — token form as found `2093a462` for HEAD-at-endprobe, `f48f69ed` for HEAD-at-snapshot, `48c32e66` for parent-at-snapshot (STATUS220), `897e79cd` for grandparent.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push319 record, status219, release220, health246, assets233, tmpimage221`.
  Bundle = ASSETS233/HEALTH246/PUSH319/RELEASE220/STATUS219/TMPIMAGE221 audits + scripts (12 files changed, 1823 insertions(+), 216 deletions(-))
  (snapshot `show --stat` at snapshot HEAD; `STATUS220-AUDIT.md` PRESENT HEAD-at-snapshot tree, this lane is STATUS221 successor; `STATUS221-AUDIT.md` absent from HEAD-at-snapshot tree at freeze).
  HEAD-at-endprobe bundle = ASSETS234/HEALTH247/PUSH320/RELEASE221/STATUS220/TMPIMAGE222 audits + scripts (12 files changed, 2306 insertions(+)) (endprobe `show --stat` at endprobe HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`; parent-at-endprobe bundle push319 = 12 files changed, 1823 insertions(+), 216 deletions(-) (STATUS220 delivery parent `48c32e66559a0783056b7e75e84bec406b473792` push318 bundle ancestor carried: 10 files changed, 1598 insertions(+); ancestor bundles carried: 12 files changed, 2285 insertions(+) push317 bundle, 12 files changed, 2281 insertions(+) push316 bundle, 12 files changed, 2246 insertions(+) push315 bundle, 12 files changed, 2268 insertions(+) push314 bundle, 12 files changed, 2295 insertions(+) push313 bundle, 12 files changed, 2302 insertions(+) push312 bundle).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`), subject `work: push320 record, status220, release221, health247, assets234, tmpimage222`, 12 files changed, 2306 insertions(+); one commit landed between STATUS221 snapshot and STATUS221 endprobe (HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` at snapshot -> `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at endprobe, PUSH321 record not yet landed); describe at endprobe `v0.1.0-alpha-324-g2093a46`; `PUSH321-AUDIT.md` ABSENT at endprobe worktree (script ABSENT, logs count 4, tmp PRESENT at endprobe, absent from HEAD-at-endprobe tree — brief start `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` HEAD-at-snapshot/parent-at-endprobe); `RELEASE275-AUDIT.md` script PRESENT 14587 B logs count 5 at endprobe; `acpi/HANGSYNTH209-AUDIT.md` ABSENT at endprobe worktree (script ABSENT, logs count 3, tmp PRESENT at endprobe); `PITGATE54-AUDIT.md` script PRESENT 8182 B logs count 6 tmp ABSENT at endprobe; `PUSH320-AUDIT.md` PRESENT in HEAD-at-endprobe tree (4569 B, 50 lines, script PRESENT 10589 B, logs count 8, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE275-AUDIT.md` /
  `acpi/HANGSYNTH209-AUDIT.md` /
  `PITGATE54-AUDIT.md` /
  `PUSH321-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS220-AUDIT.md` / `PUSH320-AUDIT.md` / `PUSH319-AUDIT.md` PRESENT in HEAD-at-snapshot tree per `ls-tree`, not bundle-folded claims here. `PUSH321-AUDIT.md` ABSENT at snapshot and at endprobe, not in HEAD-at-endprobe tree.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot and @HEAD-at-endprobe, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…` and @HEAD-at-endprobe, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…` and @HEAD-at-endprobe, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…` and @HEAD-at-endprobe, C1).
  STATUS220 headline HEAD-at-endprobe was `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`
  — HEAD changed since snapshot (C1 CHANGED; one commit landed between STATUS221 snapshot and STATUS221 endprobe, none between STATUS220 endprobe and STATUS221 snapshot). Brief-expected full `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` is HEAD-at-snapshot and parent-at-endprobe (PUSH321 start expected); HEAD at inventory snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` token `f48f69ed`, HEAD at endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` token `2093a462`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`
  == local HEAD full SHA `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (inventory log,
  `ls-remote` governs; local `origin/main` ref stale `1 0` at inventory); at endprobe local HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` and remote `2093a462536e7c0b38b2ed21b71738c9fe4962f7` == local HEAD, `ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7`, revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `f48f69ed` at snapshot / `2093a462` at endprobe; PUSH321 record not yet landed at endprobe).
- STATUS220 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS220-AUDIT.md` PRESENT at snapshot (62847 B, 499 lines; script `scripts/test-status220.py` PRESENT 19236 B at snapshot worktree;
  `logs/phase-status220-*` count 6 at snapshot;
  `tmp/phase-status220` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, blob `80e00a34c4b9ea65436373a165ba4d80f75a8b8b`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6455316480` start there. Folds no gate flip.
- RELEASE275 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE275-AUDIT.md` PRESENT at snapshot (30724 B, 152 lines; script `scripts/test-release275.py` PRESENT 14587 B at snapshot;
  `logs/phase-release275-*` count 5 at snapshot;
  `tmp/phase-release275` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE274 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE274-AUDIT.md` PRESENT settled carried at snapshot (31032 B, 152 lines; script `scripts/test-release274.py` PRESENT 14601 B at snapshot;
  `logs/phase-release274-*` count 5 at snapshot;
  `tmp/phase-release274` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH209 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH209-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-hangsynth209.py` ABSENT at snapshot;
  `logs/phase-hangsynth209-*` count 1 at snapshot, count 3 at endprobe;
  `tmp/phase-hangsynth209` PRESENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, absent from HEAD-at-endprobe tree) — in-flight at freeze. Folds no gate flip.
- HANGSYNTH208 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH208-AUDIT.md` PRESENT settled at snapshot (73817 B, 229 lines; script `scripts/test-hangsynth208.py` PRESENT 15378 B at snapshot;
  `logs/phase-hangsynth208-*` count 6 at snapshot;
  `tmp/phase-hangsynth208` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PITGATE54 sibling snapshot-or-absent PRESENT at snapshot:
  `PITGATE54-AUDIT.md` PRESENT at inventory snapshot (10025 B, 194 lines; script `scripts/test-pitgate54.py` PRESENT 8182 B at snapshot;
  `logs/phase-pitgate54-*` count 6 at snapshot;
  `tmp/phase-pitgate54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `BOOT-SIZE-NOT-FOUND` there as found, `Flash STOP unchanged` there. Folds no gate flip, no dump.
- PITGATE53 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE53-AUDIT.md` PRESENT settled at snapshot (10016 B, 198 lines; script `scripts/test-pitgate53.py` PRESENT 8267 B at snapshot;
  `logs/phase-pitgate53-*` count 6 at snapshot;
  `tmp/phase-pitgate53` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PITGATE52 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE52-AUDIT.md` PRESENT settled at snapshot (9508 B, 190 lines; script `scripts/test-pitgate52.py` PRESENT 8097 B at snapshot;
  `logs/phase-pitgate52-*` count 6 at snapshot;
  `tmp/phase-pitgate52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PUSH321 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH321-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push321.py` ABSENT at snapshot;
  `logs/phase-push321-*` count 3 at snapshot, count 4 at endprobe;
  `tmp/phase-push321` PRESENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, absent from HEAD-at-endprobe tree) — HEAD actual governs via rev-parse (`f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` token `f48f69ed` at snapshot, `2093a462536e7c0b38b2ed21b71738c9fe4962f7` token `2093a462` at endprobe; PUSH321 start expected `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` is HEAD-at-snapshot and parent-at-endprobe, PUSH321 record commit successor recheck, may land). Folds no gate flip.
- PUSH320 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH320-AUDIT.md` PRESENT at snapshot (4569 B, 50 lines; script `scripts/test-push320.py` PRESENT 10589 B at snapshot;
  `logs/phase-push320-*` count 8 at snapshot;
  `tmp/phase-push320` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` per `ls-tree` blob `d9da0fff3ac66013311fd62ebff0d36cdaa857fc`, PRESENT in HEAD-at-endprobe tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — settled record; its push320 bundle is the commit landed between snapshot and endprobe. Folds no gate flip.
- PUSH319 sibling snapshot-or-absent PRESENT in HEAD-at-snapshot tree:
  `PUSH319-AUDIT.md` PRESENT at snapshot (4566 B, 48 lines; script `scripts/test-push319.py` PRESENT 10631 B at snapshot;
  `logs/phase-push319-*` count 8 at snapshot;
  `tmp/phase-push319` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — settled record. Folds no gate flip.
- PUSH318 sibling snapshot-or-absent PRESENT in HEAD-at-snapshot tree:
  `PUSH318-AUDIT.md` PRESENT at snapshot (4390 B, 50 lines; script `scripts/test-push318.py` PRESENT 10363 B at snapshot;
  `logs/phase-push318-*` count 8 at snapshot;
  `tmp/phase-push318` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — settled record. Folds no gate flip.
- PHOTOREC53 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PHOTOREC53-AUDIT.md` PRESENT at inventory snapshot (12095 B, 133 lines; script `scripts/test-photorec53.py` PRESENT 6400 B at snapshot;
  `logs/phase-photorec53-*` count 6 at snapshot;
  `tmp/phase-photorec53` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PHONEREADY54 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PHONEREADY54-AUDIT.md` PRESENT at inventory snapshot (11070 B, 133 lines; script `scripts/test-phoneready54.py` PRESENT 11709 B at snapshot;
  `logs/phase-phoneready54-*` count 7 at snapshot;
  `tmp/phase-phoneready54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- STOCKREADY58 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `STOCKREADY58-AUDIT.md` PRESENT at inventory snapshot (8845 B, 112 lines; script `scripts/test-stockready58.py` PRESENT 6560 B at snapshot;
  `logs/phase-stockready58-*` count 6 at snapshot;
  `tmp/phase-stockready58` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`) — `RUNBOOK-CURRENT` there as found, `SLOT-ORDER-PROVEN` there. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot and endprobe)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS220). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot and endprobe)
  — YES @HEAD GUIDE44 form (same blob as STATUS220). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot and endprobe). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot and endprobe
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS220 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` and at HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot and endprobe), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS220 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS220. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS220 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `f48f69ed` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE275 PRESENT at snapshot folds no photo; HANGSYNTH209 ABSENT at snapshot folds no photo; PITGATE54 PRESENT at snapshot folds no photo; PUSH321 ABSENT at snapshot folds no photo; PHOTOREC53 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE275/HANGSYNTH209/PITGATE54/PUSH321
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
   At HEAD-at-snapshot and HEAD-at-endprobe, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane. RELEASE275 PIT 389B rc2 there folds no dump; PITGATE54 PIT token absent there folds no dump; HANGSYNTH209 ABSENT at snapshot folds no dump; PUSH321 ABSENT at snapshot folds no dump; RELEASE274 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE275 PRESENT at snapshot folds no supply change; HANGSYNTH209 ABSENT at snapshot folds no supply change; PITGATE54 PRESENT at snapshot folds no supply change; PUSH321 ABSENT at snapshot folds no supply change.
   Those folds are committed @HEAD-at-snapshot / @HEAD-at-endprobe in parent chain blobs unchanged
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
   `7441920000` at snapshot start, end, endprobe (C7/§Disk, `DISK-GATE FAIL`):
   start `6419030016` margin `-1022889984`, end `6417702912` margin
   `-1024217088`, endprobe `6414155776` margin `-1027764224`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS220 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS221 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS220 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS220 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH208-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE275 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS220,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH208 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE275 PRESENT at snapshot, carried). RELEASE275 PRESENT at snapshot, HANGSYNTH209 ABSENT at snapshot, PITGATE54 PRESENT at snapshot, PUSH321 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS220 live `6455316480`, margin `-986603520`;
  STATUS220 end `6442135552`, margin `-999784448`;
  STATUS220 endprobe `6452518912`, margin `-989401088`; STATUS220 endprobe-end `6451802112`, margin `-990117888` carried;
  STATUS219 live `6555799552`, margin `-886120448` carried;
  STATUS219 end `6529658880`, margin `-912261120` carried;
  STATUS219 endprobe `6560739328`, margin `-881180672` carried;
  gate `7441920000`.
  delta STATUS221-start vs STATUS220-start `-36286464`, STATUS221-start vs STATUS220-end `-23105536`, STATUS221-start vs STATUS220-endprobe `-33488896`, STATUS221-start vs STATUS220-endprobe-end `-32772096`, STATUS221-start vs STATUS219-start `-136769536`, STATUS221 within-lane end-vs-start `-1327104`, STATUS220 within-lane end-vs-start `-13180928`, STATUS219 within-lane end-vs-start `-26140672`.
  STATUS220 snapshot carried was 2026-12-12T13:33:54.506021+02:00 (end 2026-12-12T13:33:56.013476+02:00, endprobe 2026-12-12T13:34:19.357178+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS220 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS221 inventory start:
  `DF_FREE 6419030016`, margin `-1022889984` vs gate `7441920000` at 2026-12-12T13:38:08.039646+02:00
  snapshot (inventory log). `6419030016 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS220 start:
  `6419030016-6455316480=-36286464` free (delta token `-36286464`).
  Second snapshot at inventory end: `6417702912`, margin `-1024217088`
  at 2026-12-12T13:38:11.413118+02:00,
  delta vs start `-1327104` (volatile within-lane, concurrent lanes),
  delta vs STATUS220 start `-37613568`. STATUS220 within-lane carried:
  end vs start `-13180928`. Third reading endprobe: `6414155776`, margin `-1027764224`
  at 2026-12-12T13:38:56.991846+02:00 (endprobe log, end 2026-12-12T13:38:57.663515+02:00 at `6414225408` margin `-1027694592`),
  delta vs snapshot start `-4874240`, delta vs snapshot-end `-3547136`, within-endprobe `69632` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS221
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS220→221 delta `-36286464` folds no growth claim;
  re-measure live before any build. Margin went from STATUS220 `-986603520` to `-1022889984` — **watch gate `7441920000` prominently: FAIL at STATUS221 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6419030016+1366644356=7785674372 > 7441920000; start-form 6419030016+1366644356=7785674372 > 7441920000; end-form 6417702912+1366644356=7784347268 > 7441920000; post-crossing margins `343754372` / `342427268`). Endprobe-end form `6414225408+1366644356=7780869764` margin `338949764`; endprobe-start form `6414155776+1366644356=7780800132` margin `338860132`. STATUS220 as-found post-crossing tokens `380040836` / `366857908` / `377241268` carried quoted (recomputed forms in endprobe log CALC lines).
- RELEASE275/HANGSYNTH209/PITGATE54/PUSH321 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between STATUS220 endprobe and STATUS221 snapshot, one commit landed between STATUS221 snapshot and endprobe (HEAD changed, living-doc blobs unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS221 snapshot
  2026-12-12T13:38:08.039646+02:00 remaining-hours note: LIVE remaining
  `6.81` h to the fd10 20:26 crossing (`6:48` remaining, 24508 s),
  `6.81` h to the pack10 20:26 crossing (`6:48` remaining, 24522 s),
  `8.31` h to the 21:56 crossing (`8:18` remaining, 29923 s)
  today 2026-12-12 (+02:00). STATUS220 carried remaining tokens:
  `6.88` / `8.38` / `6:52` / `8:22` / `24760` / `24774` / `30175`. STATUS219 carried remaining tokens:
  `7.08` / `8.58` / `7:04` / `8:34` / `25479` / `25493` / `30894`. Brief-carried TMPIMAGE310 reference `7.01` / `8.51` h at its snapshot is stale vs this live snapshot; live remaining above governs. At STATUS221 endprobe 2026-12-12T13:38:56.991846+02:00 remaining tokens: `24459` / `24473` / `29874` s, `6.79` / `6.80` / `8.30` h, `6:47` / `8:17`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE275 PRESENT at snapshot / RELEASE274 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE275-AUDIT.md` PRESENT at snapshot (30724 B, 152 lines, script `scripts/test-release275.py` PRESENT 14587 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE274-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 31032 B carried, script `scripts/test-release274.py` PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE273-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30877 B carried, script `scripts/test-release273.py` PRESENT at snapshot, logs count 6 at inventory snapshot, `tmp/phase-release273` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC53-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12095 B, script PRESENT 6400 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec53` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC51-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12901 B carried, script PRESENT 6676 B carried form, logs count 6 carried form, `tmp/phase-photorec51` ABSENT carried form, absent from HEAD-at-snapshot tree) folds none.
`STOCKSESS57-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 15415 B, script `scripts/test-stocksess57.py` PRESENT at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH209-AUDIT.md` ABSENT at snapshot (audit ABSENT at snapshot and at endprobe, script ABSENT at snapshot, logs count 1 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH208-AUDIT.md` PRESENT settled at snapshot (73817 B, 229 lines; audit PRESENT at snapshot, script PRESENT at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH207-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 67949 B, 222 lines carried form there via STATUS220, script PRESENT 14688 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there via STATUS220) folds none.
`STOCKREADY58-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 8845 B, 112 lines, script PRESENT 6560 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC52-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12174 B, script PRESENT 6458 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec52` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE54-AUDIT.md` PRESENT at snapshot (audit PRESENT 10025 B, 194 lines, script PRESENT 8182 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there) folds none.
`PITGATE53-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10016 B, 198 lines, script PRESENT 8267 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE52-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9508 B, 190 lines, script PRESENT 8097 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE51-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9406 B, 189 lines, script PRESENT 8022 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11070 B, 133 lines, script PRESENT 11709 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there) folds none.
`PHONEREADY53-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11586 B, 140 lines, script PRESENT 11778 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH321-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot and at endprobe, logs count 3 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH320-AUDIT.md` PRESENT at snapshot (audit PRESENT 4569 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push320` ABSENT at snapshot, PRESENT in HEAD-at-endprobe tree) folds none.
`PUSH319-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4566 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push319` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`PUSH318-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4390 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push318` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS220-AUDIT.md` PRESENT at snapshot (audit PRESENT 62847 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, subject quoted C1) nor HEAD-at-endprobe (`2093a462536e7c0b38b2ed21b71738c9fe4962f7`) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE275 PRESENT at snapshot nor
RELEASE274 PRESENT settled carried at snapshot nor
HANGSYNTH209 ABSENT at snapshot nor HANGSYNTH208 PRESENT settled at snapshot nor PITGATE54 PRESENT at snapshot nor PITGATE53 PRESENT settled carried at snapshot nor PITGATE52 PRESENT settled at snapshot nor PITGATE51 PRESENT settled at snapshot nor STOCKREADY58 PRESENT settled carried at snapshot nor PUSH321 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status221.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-endprobe token `2093a462` + short token `2093a46`
  + full SHA `2093a462536e7c0b38b2ed21b71738c9fe4962f7` as found, token form as found `2093a462` + HEAD-at-snapshot token `f48f69ed` — token form as found `f48f69ed` — + short token `f48f69e` + full SHA
  `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` + parent-at-snapshot token `48c32e66` — token form as found `48c32e66` — + short token `48c32e6` + full SHA
  `48c32e66559a0783056b7e75e84bec406b473792` + grandparent token `897e79cd` — token form as found `897e79cd` — + short token `897e79c` (token form as found `897e79cd`) + full SHA
  `897e79cd00d160359fec77611728cadb8a8714a5`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` == snapshot HEAD `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096`, `1 0`; endprobe `ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7` == HEAD-at-endprobe token `2093a462`, `0 0`),
  disk tokens `6419030016` / `-1022889984` / `6417702912` / `-1024217088` / `-1327104` / `6414155776` / `-1027764224` / `-4874240` / `-3547136` / `6414225408` / `-1027694592` / `69632` / `7780800132` / `338860132` / `7780869764` / `338949764` /
  `6455316480` / `-986603520` / `6442135552` / `-999784448` / `-13180928` / `6452518912` / `-989401088` / `-36286464` / `-23105536` / `-33488896` / `-32772096` / `-37613568` / `-136769536` /
  `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6419030016` / `7785674372` / `7784347268` / `343754372` / `342427268` / `380040836` / `366857908` / `377241268` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `6.81` / `8.31` / `6:48` / `8:18` / `24508` / `24522` / `29923` / `6.79` / `6.80` / `8.30` / `24459` / `24473` / `29874` / `6:47` / `8:17` /
  `6.88` / `8.38` / `6:52` / `8:22` / `24760` / `24774` / `30175` /
  `7.08` / `8.58` / `7:04` / `8:34` / `25479` / `25493` / `30894` / `7.01` / `8.51` /
  snapshot time `2026-12-12T13:38:08.039646+02:00` / `2026-12-12T13:38:11.413118+02:00` / `2026-12-12T13:38:56.991846+02:00` / `2026-12-12T13:38:57.663515+02:00` /
  `2026-12-12T13:33:54.506021+02:00` / `2026-12-12T13:33:56.013476+02:00` / `2026-12-12T13:34:19.357178+02:00`), named-source tokens per
  source file (STATUS220, RELEASE275, RELEASE274 settled carried, HANGSYNTH208 settled,
  PHONEREADY54 settled carried,
  PITGATE54 at snapshot, PITGATE53 settled carried,
  PHOTOREC53 settled carried, PHOTOREC52 settled carried, PHOTOREC51 settled carried, DEVSESS54 settled carried, PUSH321 absent-at-snapshot snapshot-only, PUSH320 in HEAD-at-endprobe tree, PUSH319 in HEAD tree, PUSH318 in HEAD tree,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release275.py` PRESENT, `scripts/test-release274.py` PRESENT, `scripts/test-hangsynth207.py` PRESENT, `scripts/test-hangsynth208.py` PRESENT settled, `scripts/test-stockready58.py` PRESENT, `scripts/test-stockready57.py` PRESENT, `scripts/test-devsess54.py` PRESENT, `scripts/test-pitgate54.py` PRESENT, `scripts/test-pitgate53.py` PRESENT, `scripts/test-pitgate52.py` PRESENT, `scripts/test-pitgate51.py` PRESENT, `scripts/test-push321.py` snapshot-only (absent at snapshot and endprobe), `scripts/test-push320.py` PRESENT, `scripts/test-push319.py` PRESENT, `scripts/test-push318.py` PRESENT, `scripts/test-phoneready54.py` PRESENT, `scripts/test-phoneready53.py` PRESENT, `scripts/test-photorec53.py` PRESENT, `scripts/test-photorec52.py` PRESENT, `scripts/test-photorec51.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH321 snapshot print only, RELEASE275 snapshot print only, HANGSYNTH209 snapshot print only, PITGATE54 snapshot print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status221/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status221.py` rc0
  `RESULT PASS` (`logs/phase-status221-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status221.py --seed` rc1
  FAIL on flipped token (`logs/phase-status221-seed.log`).
- Cleanup: `tmp/phase-status221/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status221-pass-postclean.log`,
  `logs/phase-status221-cleanup.log`).
