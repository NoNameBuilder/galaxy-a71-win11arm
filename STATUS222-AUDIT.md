# STATUS222-AUDIT — status delta since STATUS221 (report only)

Lane STATUS222. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status222/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status222-*.log`. Harness:
`scripts/test-status222.py`.

**DISK-GATE PASS (prominent)**: live free `7907688448` ABOVE gate
`7441920000` by `465768448` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS221 start was `6419030016` margin
`-1022889984` FAIL there; STATUS222 start delta vs STATUS221 start
`1488658432`. USER-ORDERED EXTREME CLEANUP (main agent, after
STATUS221): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` +
`phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED,
freed `1367084995` B (token `1367084995B` carried), DF probe after
cleanup `7903002624` margin `461082624` gate PASS at probe (main-agent
probe token carried quoted, not a STATUS222 live reading). Trio
(`phase-fd10` / `phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS222 snapshot — disk claim C7
below reflects LIVE df + `DELETED-BY-USER-ORDER` trio, conditional
reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size `4194304`).

Inventory snapshot `logs/phase-status222-inventory.log`, snapshot
2026-12-12T13:43:33.630679+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T13:43:34.405366+02:00. Endprobe
`logs/phase-status222-endprobe.log` at `2026-12-12T13:45:16.712606+02:00`
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
`2026-12-12T13:45:17.494395+02:00`. STATUS221 snapshot carried was
2026-12-12T13:38:08.039646+02:00, live disk `6419030016` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `2093a462536e7c0b38b2ed21b71738c9fe4962f7`
  (full `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, HEADshort-as-found token `2093a462`,
  short token `2093a46`, token form as found `2093a462`, plus
  STATUS221 HEAD-at-endprobe token `2093a462` (token form as found `2093a462`, plus
  brief-expected PUSH322 start `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`) for PUSH322 —
  HEAD actual full as found governs; PUSH322 may land);
  parent-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`). HEAD at endprobe was commit `6c13e0a8b84fbf0df949b245a05cc0a40f798135`
  (token form as found `6c13e0a8`). One commit landed between STATUS222 inventory snapshot and STATUS222 endprobe (HEAD changed `2093a462536e7c0b38b2ed21b71738c9fe4962f7` -> `6c13e0a8b84fbf0df949b245a05cc0a40f798135`; no commit landed between STATUS221 endprobe and STATUS222 snapshot, HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at both; remote `6c13e0a8b84fbf0df949b245a05cc0a40f798135` == local HEAD at endprobe see C1/C3).
  HEAD subject at snapshot
  `work: push320 record, status220, release221, health247, assets234, tmpimage222`,
  12 files changed, 2306 insertions(+); HEAD subject at endprobe
  `work: push321 record, status221, release222, health248, assets235, tmpimage223`, 12 files changed, 2317 insertions(+).
  Parent-at-snapshot subject
  `work: push319 record, status219, release220, health246, assets233, tmpimage221`,
  12 files changed, 1823 insertions(+), 216 deletions(-).
- `STATUS221-AUDIT.md` PRESENT at snapshot worktree (66300 B, 505 lines; script
  `scripts/test-status221.py` PRESENT 19944 B at snapshot worktree,
  logs count 7,
  `tmp/phase-status221` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6419030016` start / `6417702912` end / `6414155776` endprobe there.
- `RELEASE276-AUDIT.md` PRESENT at snapshot worktree (31121 B, 152 lines; script `scripts/test-release276.py` ABSENT at snapshot worktree, logs count 1 at snapshot,
  `tmp/phase-release276` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (in-flight at freeze, folds no gate flip).
- `RELEASE275-AUDIT.md` PRESENT settled carried at snapshot worktree (30724 B, 152 lines; script `scripts/test-release275.py` PRESENT 14587 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release275` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (settled at freeze for audit; folds no gate flip).
- `acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot worktree (78954 B, 236 lines; script `scripts/test-hangsynth209.py` PRESENT 16055 B at snapshot worktree, logs count 9 at snapshot,
  `tmp/phase-hangsynth209` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (folded since STATUS221 where it was ABSENT at snapshot; folds no gate flip).
- `acpi/HANGSYNTH210-AUDIT.md` PRESENT at snapshot worktree (86567 B, 241 lines; script `scripts/test-hangsynth210.py` ABSENT at snapshot worktree, logs count 2 at snapshot,
  `tmp/phase-hangsynth210` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (in-flight at freeze; folds no gate flip).
- `PITGATE54-AUDIT.md` PRESENT at snapshot worktree (10025 B, 194 lines; script `scripts/test-pitgate54.py` PRESENT 8182 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-pitgate54` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `PUSH321-AUDIT.md` PRESENT at snapshot worktree (4509 B, 50 lines; script `scripts/test-push321.py` PRESENT 10514 B at snapshot worktree, logs count 8 at snapshot,
  `tmp/phase-push321` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (its record commit is HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` per PUSH321 audit; folded since STATUS221 where it was ABSENT at snapshot and at endprobe; folds no gate flip).
- `PUSH322-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push322.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-push322` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `2093a462536e7c0b38b2ed21b71738c9fe4962f7` is HEAD-at-snapshot token `2093a462` and parent-at-endprobe if it lands; HEAD actual governs via rev-parse at endprobe; PUSH322 record commit successor recheck, may land; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS221 claim → current evidence token → verdict)

| # | STATUS221 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token form as found `2093a462`, short token `2093a46`); HEAD-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (HEADshort-as-found token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`); parent-at-endprobe `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (`STATUS221-AUDIT.md` C1) | HEAD at inventory snapshot short `2093a46`, full `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token form as found `2093a462`, plus brief-expected PUSH322 start token `2093a462` — token form as found `2093a462`); HEAD at endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`), parent-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`), parent-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`), grandparent-at-snapshot `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6` — token form as found `48c32e66`), ancestor `897e79cd00d160359fec77611728cadb8a8714a5` (token `897e79cd`, short token `897e79c` — token form as found `897e79cd`). No commit landed between STATUS221 endprobe and STATUS222 snapshot (HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at both); one commit landed between STATUS222 snapshot and STATUS222 endprobe (HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` -> `6c13e0a8b84fbf0df949b245a05cc0a40f798135`, PUSH321 record bundle; §Git endprobe paragraph). HEAD-at-snapshot subject (quoted): `work: push320 record, status220, release221, health247, assets234, tmpimage222`, 12 files changed, 2306 insertions(+). HEAD-at-endprobe subject: `work: push321 record, status221, release222, health248, assets235, tmpimage223`, 12 files changed, 2317 insertions(+). Parent-at-snapshot subject: `work: push319 record, status219, release220, health246, assets233, tmpimage221`, 12 files changed, 1823 insertions(+), 216 deletions(-). Grandparent subject: `work: push318 record, status220, release219, health245, assets232, tmpimage220`, 10 files changed, 1598 insertions(+). `STATUS221-AUDIT.md` PRESENT at snapshot; `RELEASE276-AUDIT.md` PRESENT at snapshot; `RELEASE275-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH210-AUDIT.md` PRESENT at snapshot; `PITGATE54-AUDIT.md` PRESENT at snapshot; `PUSH321-AUDIT.md` PRESENT at snapshot; `PUSH322-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` and at HEAD-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS221-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-324-g2093a46`, at endprobe `v0.1.0-alpha-325-g6c13e0a`; STATUS221 describe at endprobe `v0.1.0-alpha-324-g2093a46` carried; STATUS220 describe at endprobe `v0.1.0-alpha-323-gf48f69e` carried; `v0.2.0-alpha-absent` (STATUS221 carried) | UNCHANGED |
| C3 | Remote equality at STATUS221 endprobe: `git ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7` == local HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at STATUS221 endprobe (`STATUS221-AUDIT.md` C3) | Equality holds at endprobe form: at snapshot `ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7` == local HEAD full SHA `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at snapshot 2026-12-12T13:43:33.630679+02:00 (inventory log; local `origin/main` ref `0 0` there, `ls-remote` governs); at endprobe local HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` and remote `6c13e0a8b84fbf0df949b245a05cc0a40f798135` == local HEAD, `ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135`, revlist `0 0` — equality verdict UNCHANGED per STATUS221 precedent (remote/host equality fact unchanged at endprobe; PUSH322 record not yet landed at endprobe ; PUSH322 audit PRESENT at endprobe worktree (4075 B, 50 lines, script PRESENT 10200 B, logs count 7, tmp ABSENT, absent from HEAD-at-endprobe tree), see §Git). Brief-expected start `2093a462536e7c0b38b2ed21b71738c9fe4962f7` is HEAD-at-snapshot token `2093a462`; PUSH322 audit ABSENT at snapshot — record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS221-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE276 PRESENT at snapshot folds no photo; RELEASE275 PRESENT settled carried folds no photo; HANGSYNTH209 PRESENT at snapshot folds no photo; HANGSYNTH210 PRESENT at snapshot folds no photo; PITGATE54 PRESENT at snapshot folds no photo; PUSH321 PRESENT at snapshot folds no photo; PUSH322 ABSENT at snapshot folds no photo; PHOTOREC53 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS221-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS221; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS221-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6419030016` margin `-1022889984` vs gate `7441920000`, start `6419030016` end `6417702912`, within-lane `-1327104`; **DISK-GATE FAIL** there (`STATUS221-AUDIT.md` C7) | STATUS222 live `7907688448` margin `465768448` at 2026-12-12T13:43:33.630679+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `7907688448` ABOVE gate `7441920000` by `465768448`** — gate flips FAIL→PASS on LIVE df after USER-ORDERED EXTREME CLEANUP. STATUS221 `6419030016` / `-1022889984` start and `6417702912` / `-1024217088` end carried; delta `1488658432` vs STATUS221 start (start-vs-start form). End `7907655680` margin `465735680`, within-lane `-32768`. Endprobe `49331458048` margin `41889538048` at 2026-12-12T13:45:16.712606+02:00 (endprobe log; §Disk), delta vs snapshot start `41423769600`, still above gate (concurrent deletions between snapshot and endprobe; no STATUS222 deletion claimed).  Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS222 snapshot (start, end , endprobe all above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS221-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` and at HEAD-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` identical to STATUS221 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS221 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE276 PRESENT at snapshot folds no flash GO; HANGSYNTH209 PRESENT at snapshot folds no flash GO; HANGSYNTH210 PRESENT at snapshot folds no flash GO; PITGATE54 PRESENT at snapshot folds no flash GO; PUSH321 PRESENT at snapshot folds no flash GO; PUSH322 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS221-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (no new bundle for PHONE-READY, §Git); RELEASE276 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH209 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH210 PRESENT at snapshot supplies no U-gap reopening; PITGATE54 PRESENT at snapshot supplies no U-gap reopening; PUSH321 PRESENT at snapshot supplies no U-gap reopening; PUSH322 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY53 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS221-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE276 PRESENT at snapshot supplies none; HANGSYNTH209 PRESENT at snapshot supplies none; HANGSYNTH210 PRESENT at snapshot supplies none; PITGATE54 PRESENT at snapshot supplies none; PUSH321 PRESENT at snapshot supplies none; PUSH322 ABSENT at snapshot supplies none; PHONEREADY53 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE275-AUDIT.md` sibling snapshot-or-absent in STATUS221 was `RELEASE275-AUDIT.md` PRESENT at STATUS221 snapshot (§Git form carried) (`STATUS221-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE276-AUDIT.md` PRESENT at snapshot (31121 B, 152 lines, script `scripts/test-release276.py` ABSENT at snapshot, logs count 1 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE275-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH210-AUDIT.md` PRESENT at snapshot folds none. `PITGATE54-AUDIT.md` PRESENT at snapshot folds none. `PUSH321-AUDIT.md` PRESENT at snapshot folds none. `PUSH322-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS221-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS221 carried + live readlink this lane). No fetch verdict since STATUS221 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS221-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE276 PRESENT at snapshot. RELEASE275 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH210 PRESENT at snapshot folds no chain flip; PITGATE54 PRESENT at snapshot folds no chain flip; PUSH321 PRESENT at snapshot folds no chain flip; PUSH322 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS221 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS221) stands; RELEASE276 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH209 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE276 PRESENT at snapshot,
RELEASE275 PRESENT settled carried at snapshot, HANGSYNTH209 PRESENT at snapshot, HANGSYNTH210 PRESENT at snapshot, PITGATE54 PRESENT at snapshot, PUSH321 PRESENT at snapshot, PUSH322 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS221 snapshot (2026-12-12T13:38:08.039646+02:00, HEAD endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7`):
`STATUS221-AUDIT.md` PRESENT at snapshot (66300 B, 505 lines; script PRESENT 19944 B worktree, logs count 7, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6419030016` start / `6417702912` end there);
`RELEASE276-AUDIT.md` PRESENT at snapshot (31121 B, 152 lines; script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE275-AUDIT.md` PRESENT settled carried at snapshot (30724 B, 152 lines; script PRESENT 14587 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot (audit PRESENT 78954 B, 236 lines, script PRESENT 16055 B, logs count 9, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip; was ABSENT at STATUS221 snapshot);
`acpi/HANGSYNTH210-AUDIT.md` PRESENT at snapshot (audit PRESENT 86567 B, 241 lines, script ABSENT at snapshot, logs count 2, tmp PRESENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE54-AUDIT.md` PRESENT at snapshot (audit PRESENT 10025 B, 194 lines at snapshot, script PRESENT 8182 B at snapshot, logs count 6 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there; folds no gate flip);
`PUSH321-AUDIT.md` PRESENT at snapshot (audit PRESENT 4509 B, 50 lines, script PRESENT 10514 B at snapshot, logs count 8, tmp ABSENT;
absent from HEAD-at-snapshot tree; its record commit is HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7`; folds no gate flip; was ABSENT at STATUS221 snapshot and endprobe);
`PUSH322-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH322 audit successor recheck — HEAD at snapshot is push320 record `2093a462536e7c0b38b2ed21b71738c9fe4962f7`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `RELEASE276-AUDIT.md` script PRESENT 14630 B logs count 6 tmp ABSENT at endprobe (size 31220 B at endprobe, was 31121 B in-flight at snapshot); `acpi/HANGSYNTH210-AUDIT.md` script PRESENT 17568 B logs count 4 tmp ABSENT at endprobe; `PUSH322-AUDIT.md` PRESENT at endprobe worktree (4075 B, 50 lines; script `scripts/test-push322.py` PRESENT 10200 B, logs count 7, tmp ABSENT; absent from HEAD-at-endprobe tree) — PUSH322 record commit successor recheck, may land; `PUSH321-AUDIT.md` PRESENT in HEAD-at-endprobe tree blob `ed08e1df6046b136c817787b2fc47ef5a7bdbbab`; `STATUS221-AUDIT.md` PRESENT in HEAD-at-endprobe tree blob `56072e51e302ad420e370fe2a172b8c85b5b72c3`; folds no gate flip.

No commit landed between STATUS221 endprobe and STATUS222 snapshot (HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at both); one commit landed between STATUS222 snapshot and STATUS222 endprobe (HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` -> `6c13e0a8b84fbf0df949b245a05cc0a40f798135`),
remote == HEAD at snapshot (remote at snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` == local snapshot via `ls-remote`; C3 verdict UNCHANGED at endprobe form `6c13e0a8` at endprobe, `2093a462` at snapshot, equality `0 0`)),
and disk values moved STATUS221→222 FAIL→PASS after DELETED-BY-USER-ORDER cleanup (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE276-present folds none; RELEASE275-settled folds none; HANGSYNTH209-present folds none; HANGSYNTH210-present folds none; PITGATE54-present folds none; PUSH321-present folds none; PUSH322-absent-at-snapshot folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46`, subject `work: push320 record, status220, release221, health247, assets234, tmpimage222`); `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e`, subject `work: push319 record, status219, release220, health246, assets233, tmpimage221`); `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6`, subject `work: push318 record, status220, release219, health245, assets232, tmpimage220`); `897e79cd00d160359fec77611728cadb8a8714a5` (token `897e79cd`, short token `897e79c`, subject `work: push317 record, status219, release218, health244, assets231, tmpimage219`) — token form as found `2093a462` for HEAD-at-snapshot, `f48f69ed` for parent-at-snapshot, `48c32e66` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push320 record, status220, release221, health247, assets234, tmpimage222`.
  Bundle = ASSETS234/HEALTH247/PUSH320/RELEASE221/STATUS220/TMPIMAGE222 audits + scripts (12 files changed, 2306 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS220-AUDIT.md` PRESENT HEAD-at-snapshot tree, `STATUS221-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS222 successor).
  HEAD-at-endprobe bundle = ASSETS235/HEALTH248/PUSH321/RELEASE222/STATUS221/TMPIMAGE223 audits + scripts (12 files changed, 2317 insertions(+)) (endprobe `show --stat` at endprobe HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`; parent-at-endprobe bundle push320 = 12 files changed, 2306 insertions(+)).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`), subject `work: push321 record, status221, release222, health248, assets235, tmpimage223`, 12 files changed, 2317 insertions(+); one commit landed between STATUS222 snapshot and STATUS222 endprobe (HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7` at snapshot -> `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at endprobe, PUSH322 record not yet landed); describe at endprobe `v0.1.0-alpha-325-g6c13e0a`; `PUSH322-AUDIT.md` PRESENT at endprobe worktree (4075 B, 50 lines, script PRESENT 10200 B, logs count 7, tmp ABSENT at endprobe, absent from HEAD-at-endprobe tree — brief start `2093a462536e7c0b38b2ed21b71738c9fe4962f7` HEAD-at-snapshot/parent-at-endprobe); `RELEASE276-AUDIT.md` PRESENT at endprobe (31220 B, script PRESENT 14630 B, logs count 6, tmp ABSENT at endprobe); `acpi/HANGSYNTH210-AUDIT.md` PRESENT at endprobe (86567 B, script PRESENT 17568 B, logs count 4, tmp ABSENT at endprobe); `PITGATE54-AUDIT.md` script PRESENT 8182 B logs count 6 tmp ABSENT at endprobe; `PUSH321-AUDIT.md` PRESENT in HEAD-at-endprobe tree (4509 B, 50 lines, script PRESENT 10514 B, logs count 8, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE276-AUDIT.md` /
  `acpi/HANGSYNTH210-AUDIT.md` /
  `PUSH322-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS220-AUDIT.md` / `PUSH320-AUDIT.md` PRESENT in HEAD-at-snapshot tree per `ls-tree`, not bundle-folded claims here. `PUSH322-AUDIT.md` ABSENT at snapshot, not in HEAD-at-snapshot tree.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS221 headline HEAD-at-endprobe was `2093a462536e7c0b38b2ed21b71738c9fe4962f7`
  — HEAD changed since snapshot (C1 CHANGED; one commit landed between STATUS222 snapshot and STATUS222 endprobe, none between STATUS221 endprobe and STATUS222 snapshot). Brief-expected full `2093a462536e7c0b38b2ed21b71738c9fe4962f7` is HEAD-at-snapshot (PUSH322 start expected); HEAD at inventory snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` token `2093a462`, HEAD at endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` token `6c13e0a8`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7`
  == local HEAD full SHA `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (inventory log,
  `ls-remote` governs; revlist `0 0` at inventory); at endprobe at endprobe local HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` and remote `6c13e0a8b84fbf0df949b245a05cc0a40f798135` == local HEAD, `ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135`, revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `2093a462` at snapshot / `6c13e0a8` at endprobe; PUSH322 record not yet landed at endprobe)..
- STATUS221 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS221-AUDIT.md` PRESENT at snapshot (66300 B, 505 lines; script `scripts/test-status221.py` PRESENT 19944 B at snapshot worktree;
  `logs/phase-status221-*` count 7 at snapshot;
  `tmp/phase-status221` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6419030016` start there. Folds no gate flip.
- RELEASE276 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE276-AUDIT.md` PRESENT at snapshot (31121 B, 152 lines; script `scripts/test-release276.py` ABSENT at snapshot;
  `logs/phase-release276-*` count 1 at snapshot;
  `tmp/phase-release276` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE275 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE275-AUDIT.md` PRESENT settled carried at snapshot (30724 B, 152 lines; script `scripts/test-release275.py` PRESENT 14587 B at snapshot;
  `logs/phase-release275-*` count 6 at snapshot;
  `tmp/phase-release275` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH209 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH209-AUDIT.md` PRESENT at inventory snapshot (78954 B, 236 lines; script `scripts/test-hangsynth209.py` PRESENT 16055 B at snapshot;
  `logs/phase-hangsynth209-*` count 9 at snapshot;
  `tmp/phase-hangsynth209` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH210 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH210-AUDIT.md` PRESENT at inventory snapshot (86567 B, 241 lines; script `scripts/test-hangsynth210.py` ABSENT at snapshot;
  `logs/phase-hangsynth210-*` count 2 at snapshot;
  `tmp/phase-hangsynth210` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — in-flight at freeze. Folds no gate flip.
- PITGATE54 sibling snapshot-or-absent PRESENT at snapshot:
  `PITGATE54-AUDIT.md` PRESENT at inventory snapshot (10025 B, 194 lines; script `scripts/test-pitgate54.py` PRESENT 8182 B at snapshot;
  `logs/phase-pitgate54-*` count 6 at snapshot;
  `tmp/phase-pitgate54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — `BOOT-SIZE-NOT-FOUND` there as found, `Flash STOP unchanged` there. Folds no gate flip, no dump.
- PUSH321 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH321-AUDIT.md` PRESENT at inventory snapshot (4509 B, 50 lines; script `scripts/test-push321.py` PRESENT 10514 B at snapshot;
  `logs/phase-push321-*` count 8 at snapshot;
  `tmp/phase-push321` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — HEAD actual governs via rev-parse (`2093a462536e7c0b38b2ed21b71738c9fe4962f7` token `2093a462` at snapshot; PUSH321 record commit `2093a462536e7c0b38b2ed21b71738c9fe4962f7` subject `work: push320 record, status220, release221, health247, assets234, tmpimage222` there). Folds no gate flip.
- PUSH322 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH322-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push322.py` ABSENT at snapshot;
  `logs/phase-push322-*` count 0 at snapshot;
  `tmp/phase-push322` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`) — HEAD actual governs via rev-parse (`2093a462536e7c0b38b2ed21b71738c9fe4962f7` token `2093a462` at snapshot; PUSH322 start expected `2093a462536e7c0b38b2ed21b71738c9fe4962f7` is HEAD-at-snapshot, PUSH322 record commit successor recheck, may land). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS221). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS221). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS221 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS221 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS221. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS221 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `2093a462` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE276 PRESENT at snapshot folds no photo; RELEASE275 PRESENT settled carried folds no photo; HANGSYNTH209 PRESENT at snapshot folds no photo; HANGSYNTH210 PRESENT at snapshot folds no photo; PITGATE54 PRESENT at snapshot folds no photo; PUSH321 PRESENT at snapshot folds no photo; PUSH322 ABSENT at snapshot folds no photo; PHOTOREC53 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE276/HANGSYNTH209/HANGSYNTH210/PITGATE54/PUSH321/PUSH322
   sibling states (words/harness/bundle only).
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
   At HEAD-at-snapshot, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane. RELEASE276 PIT 389B rc2 there folds no dump; PITGATE54 PIT token absent there folds no dump; HANGSYNTH209 PRESENT at snapshot folds no dump; HANGSYNTH210 PRESENT at snapshot folds no dump; PUSH321 PRESENT at snapshot folds no dump; PUSH322 ABSENT at snapshot folds no dump; RELEASE275 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE276 PRESENT at snapshot folds no supply change; HANGSYNTH209 PRESENT at snapshot folds no supply change; HANGSYNTH210 PRESENT at snapshot folds no supply change; PITGATE54 PRESENT at snapshot folds no supply change; PUSH321 PRESENT at snapshot folds no supply change; PUSH322 ABSENT at snapshot folds no supply change.
   Those folds are committed @HEAD-at-snapshot in parent chain blobs unchanged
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
4. **Disk gate verdict LIVE PASS (host-capacity, re-measure before build)** — live free above gate
   `7441920000` at snapshot start and end (C7/§Disk, `DISK-GATE PASS`):
   start `7907688448` margin `465768448`, end `7907655680` margin
   `465735680`, endprobe `49331458048` margin `41889538048`.
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS222 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS221 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS222 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS221 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS221 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE276 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS221,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH209 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE276 PRESENT at snapshot, carried). RELEASE276 PRESENT at snapshot, RELEASE275 PRESENT settled carried at snapshot, HANGSYNTH209 PRESENT at snapshot, HANGSYNTH210 PRESENT at snapshot, PITGATE54 PRESENT at snapshot, PUSH321 PRESENT at snapshot, PUSH322 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS221 live `6419030016`, margin `-1022889984`;
  STATUS221 end `6417702912`, margin `-1024217088`;
  STATUS221 endprobe `6414155776`, margin `-1027764224`; STATUS221 endprobe-end `6414225408`, margin `-1027694592` carried;
  STATUS220 live `6455316480`, margin `-986603520` carried;
  gate `7441920000`.
  delta STATUS222-start vs STATUS221-start `1488658432`, STATUS222-start vs STATUS221-end `1489985536`, STATUS222-start vs STATUS221-endprobe `1493532672`, STATUS222-start vs STATUS221-endprobe-end `1493463040`, STATUS222 within-lane end-vs-start `-32768`, STATUS221 within-lane end-vs-start `-1327104`, STATUS220 within-lane end-vs-start `-13180928` carried.
  STATUS221 snapshot carried was 2026-12-12T13:38:08.039646+02:00 (end 2026-12-12T13:38:11.413118+02:00, endprobe 2026-12-12T13:38:56.991846+02:00, endprobe-end 2026-12-12T13:38:57.663515+02:00; STATUS220 snapshot carried was 2026-12-12T13:33:54.506021+02:00).
  (older carried values via STATUS221 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS222 inventory start:
  `DF_FREE 7907688448`, margin `465768448` vs gate `7441920000` at 2026-12-12T13:43:33.630679+02:00
  snapshot (inventory log). `7907688448 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS221 start:
  `7907688448-6419030016=1488658432` free (delta token `1488658432`).
  Second snapshot at inventory end: `7907655680`, margin `465735680`
  at 2026-12-12T13:43:34.405366+02:00,
  delta vs start `-32768` (volatile within-lane, concurrent lanes),
  delta vs STATUS221 start `1488625664`. STATUS221 within-lane carried:
  end vs start `-1327104`. Third reading endprobe: `49331458048`, margin `41889538048` at 2026-12-12T13:45:16.712606+02:00 (endprobe log, end 2026-12-12T13:45:17.494395+02:00 at `49331679232` margin `41889759232`), delta vs snapshot start `41423769600`, delta vs snapshot-end `41423802368`, within-endprobe `221184` — still PASS, same PASS verdict at a sharply higher live reading (concurrent deletions between snapshot and endprobe folded no STATUS222 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS222
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS221→222 delta `1488658432` folds the DELETED-BY-USER-ORDER
  cleanup below plus volatile band; re-measure live before any build.
  Margin went from STATUS221 `-1022889984` to `465768448` — **watch gate `7441920000` prominently: PASS at STATUS222 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS222 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE276/HANGSYNTH209/HANGSYNTH210/PITGATE54/PUSH321/PUSH322 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed between STATUS222 snapshot and endprobe (HEAD changed, living-doc blobs unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS222: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS222 snapshot are concurrent
  in-flight sibling scratch (`phase-assets298`, `phase-hangsynth210`,
  `phase-health284`, `phase-photorec55`, `phase-release276`,
  `phase-status222` plus files `phase-flash-pit.txt`,
  `phase-mcfgint-validate.txt`, `phase-push42-tree.txt` per inventory
  log), not the deleted trio; empty `phase-*` deletion is main-agent
  carried quoted, not re-derived here.

## Release gates (RELEASE276 PRESENT at snapshot / RELEASE275 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE276-AUDIT.md` PRESENT at snapshot (31121 B, 152 lines, script `scripts/test-release276.py` ABSENT at snapshot, logs count 1 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE275-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30724 B carried, script `scripts/test-release275.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH209-AUDIT.md` PRESENT at snapshot (audit PRESENT 78954 B, script PRESENT at snapshot, logs count 9, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH210-AUDIT.md` PRESENT at snapshot (audit PRESENT 86567 B, script ABSENT at snapshot, logs count 2 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE54-AUDIT.md` PRESENT at snapshot (audit PRESENT 10025 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there) folds none.
`PUSH321-AUDIT.md` PRESENT at snapshot (audit PRESENT 4509 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push321` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH322-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS221-AUDIT.md` PRESENT at snapshot (audit PRESENT 66300 B, script PRESENT at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`2093a462536e7c0b38b2ed21b71738c9fe4962f7`, subject quoted C1) nor HEAD-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE276 PRESENT at snapshot nor
RELEASE275 PRESENT settled carried at snapshot nor
HANGSYNTH209 PRESENT at snapshot nor HANGSYNTH210 PRESENT at snapshot nor PITGATE54 PRESENT at snapshot nor PUSH321 PRESENT at snapshot nor PUSH322 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status222.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `2093a462` + short token `2093a46`
  + full SHA `2093a462536e7c0b38b2ed21b71738c9fe4962f7` as found, token form as found `2093a462` + parent-at-snapshot token `f48f69ed` — token form as found `f48f69ed` — + short token `f48f69e` + full SHA
  `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` + grandparent token `48c32e66` — token form as found `48c32e66` — + short token `48c32e6` + full SHA
  `48c32e66559a0783056b7e75e84bec406b473792` + ancestor token `897e79cd` — token form as found `897e79cd` — + short token `897e79c` + full SHA
  `897e79cd00d160359fec77611728cadb8a8714a5`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 2` / `UNCHANGED: 11` at endprobe HEAD `6c13e0a8` (C1+C7)),
  remote snapshot tokens
  (`ls-remote origin HEAD = 2093a462536e7c0b38b2ed21b71738c9fe4962f7` == snapshot HEAD `2093a462536e7c0b38b2ed21b71738c9fe4962f7`, `0 0`; endprobe `ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135` == HEAD-at-endprobe token `6c13e0a8`, `0 0`),
  disk tokens `7907688448` / `465768448` / `7907655680` / `465735680` / `-32768` / `49331458048` / `41889538048` / `41423769600` / `41423802368` / `49331679232` / `41889759232` / `221184` / `1488625664` / /
  `6419030016` / `-1022889984` / `6417702912` / `-1024217088` / `-1327104` / `6414155776` / `-1027764224` / `6414225408` / `-1027694592` / `1488658432` / `1489985536` / `1493532672` / `1493463040` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7907688448` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T13:43:33.630679+02:00` / `2026-12-12T13:43:34.405366+02:00` /
  `2026-12-12T13:38:08.039646+02:00` / `2026-12-12T13:38:11.413118+02:00` / `2026-12-12T13:38:56.991846+02:00` / `2026-12-12T13:38:57.663515+02:00` /
  `2026-12-12T13:33:54.506021+02:00`), named-source tokens per
  source file (STATUS221, RELEASE275 settled carried,
  HANGSYNTH209 at snapshot, PITGATE54 at snapshot,
  PUSH321 at snapshot (settled record commit HEAD),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status221.py` PRESENT, `scripts/test-release275.py` PRESENT,
  `scripts/test-hangsynth209.py` PRESENT, `scripts/test-pitgate54.py` PRESENT, `scripts/test-push321.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). RELEASE276 / HANGSYNTH210 / PUSH322 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only + gate PASS/FAIL
  printed live (not asserted, volatile); PIT gate
  stat/`Entry #` count, trio ABSENT (`phase-fd10` / `phase-drivers2` /
  `phase-pack10` / `phase-ipa` / `phase-muperfect` lexists=False asserted
  live), `tmp/stockxbl` keeper PRESENT asserted live
  (`xbl.elf` size `4194304`), TEST-GUIDE gate token, STOCK-READY slot-order
  + CP/CSC token, PHONE-READY GUIDE44 tokens asserted live
  (52 lines), BISECT-PROTOCOL GUIDE45 tokens asserted live (543 lines,
  BOOT gate line `:63`, stale absent tokens absent), OUTCOME GUIDE46
  tokens asserted live (189 lines, `DECISION-ROWS: 27`, `67108864` 0),
  PHOTO gates asserted live (48 lines, 0 `67108864`),
  Downloads CP/CSC DXB1 count 0 asserted live, sibling audits/logs/HEAD/remote
  printed snapshot-only, not asserted (volatile HEAD/remote/in-flight lanes;
  sibling audit presence snapshot-only for volatile items, stable named-source tokens asserted).
- Seed `--seed`: copies this audit to `tmp/phase-status222/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status222.py` rc0
  `RESULT PASS` (`logs/phase-status222-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status222.py --seed` rc1
  FAIL on flipped token (`logs/phase-status222-seed.log`).
- Cleanup: `tmp/phase-status222/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status222-pass-postclean.log`,
  `logs/phase-status222-cleanup.log`).
