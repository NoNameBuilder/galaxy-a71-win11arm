# STATUS223-AUDIT — status delta since STATUS222 (report only)

Lane STATUS223. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status223/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status223-*.log`. Harness:
`scripts/test-status223.py`.

**DISK-GATE PASS (prominent)**: live free `49292083200` ABOVE gate
`7441920000` by `41850163200` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS222 snapshot start was `7907688448`
margin `465768448` PASS there; STATUS222 endprobe was `49331458048`
margin `41889538048` PASS there; STATUS223 start delta vs STATUS222
snapshot start `41384394752`, vs STATUS222 endprobe `-39374848`
(same PASS band as STATUS222 endprobe; the snapshot-to-snapshot jump
folds concurrent deletions between STATUS222 snapshot and STATUS222
endprobe, no STATUS223 deletion claimed). Trio (`phase-fd10` /
`phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS223 snapshot —
disk claim C7 below reflects LIVE df + `DELETED-BY-USER-ORDER` trio,
conditional reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size
`4194304`).

Inventory snapshot `logs/phase-status223-inventory.log`, snapshot
2026-12-12T13:49:06.638999+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T13:49:07.716765+02:00. Endprobe
`logs/phase-status223-endprobe.log` at `2026-12-12T13:54:05.957647+02:00`
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
`2026-12-12T13:54:07.084212+02:00`. STATUS222 snapshot carried was
2026-12-12T13:43:33.630679+02:00, live disk `7907688448` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `6c13e0a8b84fbf0df949b245a05cc0a40f798135`
  (full `6c13e0a8b84fbf0df949b245a05cc0a40f798135`, HEADshort-as-found token `6c13e0a8`,
  short token `6c13e0a`, token form as found `6c13e0a8`, plus
  STATUS222 HEAD-at-endprobe token `6c13e0a8` (token form as found `6c13e0a8`, plus
  brief-expected PUSH323 start `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`) for PUSH323 —
  HEAD actual full as found governs; PUSH323 may land);
  parent-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`). HEAD at endprobe was commit `7e180a82417c24bff539a6f5d1c60d70e83d09c8`
  (token form as found `7e180a82`, short token `7e180a8`). One commit landed between STATUS223 inventory snapshot and STATUS223 endprobe (HEAD changed `6c13e0a8b84fbf0df949b245a05cc0a40f798135` -> `7e180a82417c24bff539a6f5d1c60d70e83d09c8`; no commit landed between STATUS222 endprobe and STATUS223 snapshot, HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at both; remote `7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local HEAD at endprobe see C1/C3).
  HEAD subject at snapshot
  `work: push321 record, status221, release222, health248, assets235, tmpimage223`,
  12 files changed, 2317 insertions(+); HEAD subject at endprobe
  `work: push322 record, status222, release223, health249, assets236, tmpimage224`, 12 files changed, 2289 insertions(+).
  Parent-at-snapshot subject
  `work: push320 record, status220, release221, health247, assets234, tmpimage222`,
  12 files changed, 2306 insertions(+).
- `STATUS222-AUDIT.md` PRESENT at snapshot worktree (59181 B, 473 lines; script
  `scripts/test-status222.py` PRESENT 16682 B at snapshot worktree,
  logs count 7,
  `tmp/phase-status222` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7907688448` start / `7907655680` end / `49331458048` endprobe there.
- `RELEASE277-AUDIT.md` PRESENT at snapshot worktree (32366 B, 161 lines; script `scripts/test-release277.py` PRESENT 15102 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release277` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (folds no gate flip).
- `RELEASE276-AUDIT.md` PRESENT settled carried at snapshot worktree (31220 B, 152 lines; script `scripts/test-release276.py` PRESENT 14630 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release276` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (settled at freeze for audit; folds no gate flip).
- `acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot worktree (86567 B, 241 lines; script `scripts/test-hangsynth210.py` PRESENT 17560 B at snapshot worktree, logs count 8 at snapshot,
  `tmp/phase-hangsynth210` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `acpi/HANGSYNTH211-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-hangsynth211.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-hangsynth211` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (in-flight at freeze; folds no gate flip).
- `PITGATE54-AUDIT.md` PRESENT settled carried at snapshot worktree (10025 B, 194 lines; script `scripts/test-pitgate54.py` PRESENT 8182 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-pitgate54` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `PITGATE55-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate55.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PUSH322-AUDIT.md` PRESENT at snapshot worktree (4075 B, 50 lines; script `scripts/test-push322.py` PRESENT 10200 B at snapshot worktree, logs count 7 at snapshot,
  `tmp/phase-push322` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (its record commit successor recheck, may land; folds no gate flip).
- `PUSH323-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push323.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-push323` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `6c13e0a8b84fbf0df949b245a05cc0a40f798135` is HEAD-at-snapshot token `6c13e0a8`; HEAD actual governs via rev-parse at endprobe; PUSH323 record commit successor recheck, may land; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS222 claim → current evidence token → verdict)

| # | STATUS222 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token form as found `6c13e0a8`, short token `6c13e0a`); HEAD-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (HEADshort-as-found token `2093a462`, short token `2093a46` — token form as found `2093a462`); parent-at-endprobe `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (`STATUS222-AUDIT.md` C1) | HEAD at inventory snapshot short `6c13e0a`, full `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token form as found `6c13e0a8`, plus brief-expected PUSH323 start token `6c13e0a8` — token form as found `6c13e0a8`); HEAD at endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8` — token form as found `7e180a82`), parent-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`), parent-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`), grandparent-at-snapshot `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`), ancestor `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6` — token form as found `48c32e66`), ancestor `897e79cd00d160359fec77611728cadb8a8714a5` (token `897e79cd`, short token `897e79c` — token form as found `897e79cd`). No commit landed between STATUS222 endprobe and STATUS223 snapshot (HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at both); one commit landed between STATUS223 snapshot and STATUS223 endprobe (HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` -> `7e180a82417c24bff539a6f5d1c60d70e83d09c8`, PUSH322 record bundle; §Git endprobe paragraph). HEAD-at-snapshot subject (quoted): `work: push321 record, status221, release222, health248, assets235, tmpimage223`, 12 files changed, 2317 insertions(+). HEAD-at-endprobe subject: `work: push322 record, status222, release223, health249, assets236, tmpimage224`, 12 files changed, 2289 insertions(+). Parent-at-snapshot subject: `work: push320 record, status220, release221, health247, assets234, tmpimage222`, 12 files changed, 2306 insertions(+). Grandparent subject: `work: push319 record, status219, release220, health246, assets233, tmpimage221`, 12 files changed, 1823 insertions(+), 216 deletions(-). Ancestor subject: `work: push318 record, status220, release219, health245, assets232, tmpimage220`, 10 files changed, 1598 insertions(+). `STATUS222-AUDIT.md` PRESENT at snapshot; `RELEASE277-AUDIT.md` PRESENT at snapshot; `RELEASE276-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH211-AUDIT.md` ABSENT at snapshot; `PITGATE54-AUDIT.md` PRESENT settled carried at snapshot; `PITGATE55-AUDIT.md` ABSENT at snapshot; `PUSH322-AUDIT.md` PRESENT at snapshot; `PUSH323-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` and at HEAD-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS222-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-325-g6c13e0a`, at endprobe `v0.1.0-alpha-326-g7e180a8`; STATUS222 describe at endprobe `v0.1.0-alpha-325-g6c13e0a` carried; STATUS221 describe at endprobe `v0.1.0-alpha-324-g2093a46` carried; STATUS220 describe at endprobe `v0.1.0-alpha-323-gf48f69e` carried; `v0.2.0-alpha-absent` (STATUS222 carried) | UNCHANGED |
| C3 | Remote equality at STATUS222 endprobe: `git ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135` == local HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at STATUS222 endprobe (`STATUS222-AUDIT.md` C3) | Equality holds at endprobe form: at snapshot `ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135` == local HEAD full SHA `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at snapshot 2026-12-12T13:49:06.638999+02:00 (inventory log; local `origin/main` ref `0 0` there, `ls-remote` governs); at endprobe local HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` and remote `7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local HEAD, `ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8`, revlist `0 0` — equality verdict UNCHANGED per STATUS222 precedent (remote/host equality fact unchanged at endprobe; PUSH322 record bundle landed at endprobe, PUSH323 audit PRESENT at endprobe worktree (4464 B, 50 lines, script PRESENT 10471 B, logs count 7, tmp ABSENT, absent from HEAD-at-endprobe tree), see §Git). Brief-expected start `6c13e0a8b84fbf0df949b245a05cc0a40f798135` is HEAD-at-snapshot token `6c13e0a8`; PUSH323 audit ABSENT at snapshot — record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS222-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE277 PRESENT at snapshot folds no photo; RELEASE276 PRESENT settled carried folds no photo; HANGSYNTH210 PRESENT settled carried folds no photo; HANGSYNTH211 ABSENT at snapshot folds no photo; PITGATE54 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PUSH322 PRESENT at snapshot folds no photo; PUSH323 ABSENT at snapshot folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS222-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS222; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS222-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7907688448` margin `465768448` vs gate `7441920000`, start `7907688448` end `7907655680`, within-lane `-32768`; **DISK-GATE PASS** there (`STATUS222-AUDIT.md` C7) | STATUS223 live `49292083200` margin `41850163200` at 2026-12-12T13:49:06.638999+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `49292083200` ABOVE gate `7441920000` by `41850163200`** — gate PASS held on LIVE df (PASS at STATUS222 snapshot and at STATUS222 endprobe carried, PASS again at STATUS223 snapshot). STATUS222 `7907688448` / `465768448` start and `7907655680` / `465735680` end carried; delta `41384394752` vs STATUS222 start (start-vs-start form), delta `-39374848` vs STATUS222 endprobe `49331458048` (volatile same-band form). End `49292148736` margin `41850228736`, within-lane `65536`. Endprobe `49230540800` margin `41788620800` at 2026-12-12T13:54:05.957647+02:00 (endprobe log; §Disk), delta vs snapshot start `-61542400`, still above gate (concurrent activity between snapshot and endprobe; no STATUS223 deletion claimed). Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS223 snapshot (start, end above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS222-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` and at HEAD-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` identical to STATUS222 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS222 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE277 PRESENT at snapshot folds no flash GO; HANGSYNTH210 PRESENT settled carried folds no flash GO; HANGSYNTH211 ABSENT at snapshot folds no flash GO; PITGATE54 PRESENT settled carried folds no flash GO; PITGATE55 ABSENT at snapshot folds no flash GO; PUSH322 PRESENT at snapshot folds no flash GO; PUSH323 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS222-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (no new bundle for PHONE-READY, §Git); RELEASE277 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH210 PRESENT settled carried supplies no U-gap reopening; HANGSYNTH211 ABSENT at snapshot supplies no U-gap reopening; PITGATE54 PRESENT settled carried supplies no U-gap reopening; PITGATE55 ABSENT at snapshot supplies no U-gap reopening; PUSH322 PRESENT at snapshot supplies no U-gap reopening; PUSH323 ABSENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS222-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE277 PRESENT at snapshot supplies none; HANGSYNTH210 PRESENT settled carried supplies none; HANGSYNTH211 ABSENT at snapshot supplies none; PITGATE54 PRESENT settled carried supplies none; PITGATE55 ABSENT at snapshot supplies none; PUSH322 PRESENT at snapshot supplies none; PUSH323 ABSENT at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE276-AUDIT.md` sibling snapshot-or-absent in STATUS222 was `RELEASE276-AUDIT.md` PRESENT at STATUS222 snapshot (§Git form carried) (`STATUS222-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE277-AUDIT.md` PRESENT at snapshot (32366 B, 161 lines, script `scripts/test-release277.py` PRESENT 15102 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE276-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH211-AUDIT.md` ABSENT at snapshot folds none. `PITGATE54-AUDIT.md` PRESENT settled carried at snapshot folds none. `PITGATE55-AUDIT.md` ABSENT at snapshot folds none. `PUSH322-AUDIT.md` PRESENT at snapshot folds none. `PUSH323-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS222-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS222 carried + live readlink this lane). No fetch verdict since STATUS222 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS222-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE277 PRESENT at snapshot. RELEASE276 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH211 ABSENT at snapshot folds no chain flip; PITGATE54 PRESENT settled carried at snapshot folds no chain flip; PITGATE55 ABSENT at snapshot folds no chain flip; PUSH322 PRESENT at snapshot folds no chain flip; PUSH323 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS222 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS222) stands; RELEASE277 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH210 PRESENT settled carried at snapshot
the same `PASS-L5` fact. RELEASE277 PRESENT at snapshot,
RELEASE276 PRESENT settled carried at snapshot, HANGSYNTH210 PRESENT settled carried at snapshot, HANGSYNTH211 ABSENT at snapshot, PITGATE54 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PUSH322 PRESENT at snapshot, PUSH323 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS222 snapshot (2026-12-12T13:43:33.630679+02:00, HEAD endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135`):
`STATUS222-AUDIT.md` PRESENT at snapshot (59181 B, 473 lines; script PRESENT 16682 B worktree, logs count 7, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7907688448` start / `7907655680` end there);
`RELEASE277-AUDIT.md` PRESENT at snapshot (32366 B, 161 lines; script PRESENT 15102 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE276-AUDIT.md` PRESENT settled carried at snapshot (31220 B, 152 lines; script PRESENT 14630 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 86567 B, 241 lines, script PRESENT 17560 B, logs count 8, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip; was PRESENT at STATUS222 snapshot in-flight there, settled here);
`acpi/HANGSYNTH211-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp PRESENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10025 B, 194 lines at snapshot, script PRESENT 8182 B at snapshot, logs count 6 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there; folds no gate flip);
`PITGATE55-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH322-AUDIT.md` PRESENT at snapshot (audit PRESENT 4075 B, 50 lines, script PRESENT 10200 B at snapshot, logs count 7, tmp ABSENT;
absent from HEAD-at-snapshot tree; record commit successor recheck — HEAD at snapshot is push321 record `6c13e0a8b84fbf0df949b245a05cc0a40f798135`; folds no gate flip; was PRESENT at STATUS222 endprobe);
`PUSH323-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH323 audit successor recheck — HEAD at snapshot is push321 record `6c13e0a8b84fbf0df949b245a05cc0a40f798135`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `acpi/HANGSYNTH211-AUDIT.md` PRESENT at endprobe (77407 B, 225 lines; script `scripts/test-hangsynth211.py` PRESENT 14534 B, logs count 7, tmp ABSENT at endprobe; absent from HEAD-at-endprobe tree); `PUSH323-AUDIT.md` PRESENT at endprobe worktree (4464 B, 50 lines; script `scripts/test-push323.py` PRESENT 10471 B, logs count 7, tmp ABSENT; absent from HEAD-at-endprobe tree) — PUSH323 record commit successor recheck, may land; `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PUSH322-AUDIT.md` PRESENT in HEAD-at-endprobe tree blob `35d4d9a5dc78a00e5fafb09d28af80e6bb6972f6`; `STATUS222-AUDIT.md` PRESENT in HEAD-at-endprobe tree blob `9856b7dc47c08f0a1f27efac35421f6a8505567c`; folds no gate flip.
No commit landed between STATUS222 endprobe and STATUS223 snapshot (HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at both); one commit landed between STATUS223 snapshot and STATUS223 endprobe (HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` -> `7e180a82417c24bff539a6f5d1c60d70e83d09c8`),
remote == HEAD at snapshot (remote at snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` == local snapshot via `ls-remote`; C3 verdict UNCHANGED at endprobe form `7e180a82` at endprobe, `6c13e0a8` at snapshot, equality `0 0`)),
and disk values moved STATUS222→223 PASS→PASS on LIVE df (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE277-present folds none; RELEASE276-settled folds none; HANGSYNTH210-settled folds none; HANGSYNTH211-absent folds none; PITGATE54-settled folds none; PITGATE55-absent folds none; PUSH322-present folds none; PUSH323-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a`, subject `work: push321 record, status221, release222, health248, assets235, tmpimage223`); `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46`, subject `work: push320 record, status220, release221, health247, assets234, tmpimage222`); `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e`, subject `work: push319 record, status219, release220, health246, assets233, tmpimage221`); `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6`, subject `work: push318 record, status220, release219, health245, assets232, tmpimage220`) — token form as found `6c13e0a8` for HEAD-at-snapshot, `2093a462` for parent-at-snapshot, `f48f69ed` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push321 record, status221, release222, health248, assets235, tmpimage223`.
  Bundle = ASSETS235/HEALTH248/PUSH321/RELEASE222/STATUS221/TMPIMAGE223 audits + scripts (12 files changed, 2317 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS221-AUDIT.md` PRESENT HEAD-at-snapshot tree, `STATUS222-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS223 successor).
  HEAD-at-endprobe bundle = ASSETS236/HEALTH249/PUSH322/RELEASE223/STATUS222/TMPIMAGE224 audits + scripts (12 files changed, 2289 insertions(+)) (endprobe `show --stat` at endprobe HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`; parent-at-endprobe bundle push321 = 12 files changed, 2317 insertions(+)).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8` — token form as found `7e180a82`), subject `work: push322 record, status222, release223, health249, assets236, tmpimage224`, 12 files changed, 2289 insertions(+); one commit landed between STATUS223 snapshot and STATUS223 endprobe (HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135` at snapshot -> `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at endprobe, PUSH323 record not yet landed); describe at endprobe `v0.1.0-alpha-326-g7e180a8`; `PUSH323-AUDIT.md` PRESENT at endprobe worktree (4464 B, 50 lines, script PRESENT 10471 B, logs count 7, tmp ABSENT at endprobe, absent from HEAD-at-endprobe tree — brief start `6c13e0a8b84fbf0df949b245a05cc0a40f798135` HEAD-at-snapshot/parent-at-endprobe); `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled at endprobe (77407 B, script PRESENT 14534 B, logs count 7, tmp ABSENT at endprobe); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PUSH322-AUDIT.md` PRESENT in HEAD-at-endprobe tree (4075 B, 50 lines, script PRESENT 10200 B, logs count 7, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE277-AUDIT.md` /
  `acpi/HANGSYNTH211-AUDIT.md` /
  `PUSH323-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS221-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `56072e51e302ad420e370fe2a172b8c85b5b72c3` and `PUSH321-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `ed08e1df6046b136c817787b2fc47ef5a7bdbbab` (4509 B, 50 lines, script `scripts/test-push321.py` PRESENT 10514 B) per `ls-tree`, not bundle-folded claims here. `PUSH322-AUDIT.md` / `PUSH323-AUDIT.md` ABSENT at snapshot tree-wise (PUSH322 worktree PRESENT, tree ABSENT; PUSH323 ABSENT both).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS222 headline HEAD-at-endprobe was `6c13e0a8b84fbf0df949b245a05cc0a40f798135`
  — HEAD changed since snapshot (C1 CHANGED; one commit landed between STATUS223 snapshot and STATUS223 endprobe, none between STATUS222 endprobe and STATUS223 snapshot). Brief-expected full `6c13e0a8b84fbf0df949b245a05cc0a40f798135` is HEAD-at-snapshot (PUSH323 start expected); HEAD at inventory snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` token `6c13e0a8`, HEAD at endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` token `7e180a82`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135`
  == local HEAD full SHA `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (inventory log,
  `ls-remote` governs; revlist `0 0` at inventory); at endprobe at endprobe local HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` and remote `7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local HEAD, `ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8`, revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `6c13e0a8` at snapshot / `7e180a82` at endprobe; PUSH323 record not yet landed at endprobe).
- STATUS222 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS222-AUDIT.md` PRESENT at snapshot (59181 B, 473 lines; script `scripts/test-status222.py` PRESENT 16682 B at snapshot worktree;
  `logs/phase-status222-*` count 7 at snapshot;
  `tmp/phase-status222` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7907688448` start there. Folds no gate flip.
- RELEASE277 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE277-AUDIT.md` PRESENT at snapshot (32366 B, 161 lines; script `scripts/test-release277.py` PRESENT 15102 B at snapshot;
  `logs/phase-release277-*` count 6 at snapshot;
  `tmp/phase-release277` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE276 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE276-AUDIT.md` PRESENT settled carried at snapshot (31220 B, 152 lines; script `scripts/test-release276.py` PRESENT 14630 B at snapshot;
  `logs/phase-release276-*` count 6 at snapshot;
  `tmp/phase-release276` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH210 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at inventory snapshot (86567 B, 241 lines; script `scripts/test-hangsynth210.py` PRESENT 17560 B at snapshot;
  `logs/phase-hangsynth210-*` count 8 at snapshot;
  `tmp/phase-hangsynth210` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH211 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH211-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-hangsynth211.py` ABSENT at snapshot;
  `logs/phase-hangsynth211-*` count 0 at snapshot;
  `tmp/phase-hangsynth211` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — in-flight at freeze. Folds no gate flip.
- PITGATE54 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PITGATE54-AUDIT.md` PRESENT settled carried at inventory snapshot (10025 B, 194 lines; script `scripts/test-pitgate54.py` PRESENT 8182 B at snapshot;
  `logs/phase-pitgate54-*` count 6 at snapshot;
  `tmp/phase-pitgate54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — `BOOT-SIZE-NOT-FOUND` there as found, `Flash STOP unchanged` there. Folds no gate flip, no dump.
- PITGATE55 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE55-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate55.py` ABSENT at snapshot;
  `logs/phase-pitgate55-*` count 0 at snapshot;
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — folds no gate flip.
- PUSH322 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH322-AUDIT.md` PRESENT at inventory snapshot (4075 B, 50 lines; script `scripts/test-push322.py` PRESENT 10200 B at snapshot;
  `logs/phase-push322-*` count 7 at snapshot;
  `tmp/phase-push322` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — HEAD actual governs via rev-parse (`6c13e0a8b84fbf0df949b245a05cc0a40f798135` token `6c13e0a8` at snapshot; PUSH322 start expected `2093a462536e7c0b38b2ed21b71738c9fe4962f7` there). Folds no gate flip.
- PUSH323 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH323-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push323.py` ABSENT at snapshot;
  `logs/phase-push323-*` count 0 at snapshot;
  `tmp/phase-push323` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`) — HEAD actual governs via rev-parse (`6c13e0a8b84fbf0df949b245a05cc0a40f798135` token `6c13e0a8` at snapshot; PUSH323 start expected `6c13e0a8b84fbf0df949b245a05cc0a40f798135` is HEAD-at-snapshot, PUSH323 record commit successor recheck, may land). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS222). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS222). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS222 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS222 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS222. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS222 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `6c13e0a8` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE277 PRESENT at snapshot folds no photo; RELEASE276 PRESENT settled carried folds no photo; HANGSYNTH210 PRESENT settled carried folds no photo; HANGSYNTH211 ABSENT at snapshot folds no photo; PITGATE54 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PUSH322 PRESENT at snapshot folds no photo; PUSH323 ABSENT at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE277/HANGSYNTH210/HANGSYNTH211/PITGATE54/PITGATE55/PUSH322/PUSH323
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
   invented this lane. RELEASE277 PIT 389B rc2 there folds no dump; PITGATE54 PIT token absent there folds no dump; HANGSYNTH210 PRESENT settled carried folds no dump; HANGSYNTH211 ABSENT at snapshot folds no dump; PITGATE55 ABSENT at snapshot folds no dump; PUSH322 PRESENT at snapshot folds no dump; PUSH323 ABSENT at snapshot folds no dump; RELEASE276 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE277 PRESENT at snapshot folds no supply change; HANGSYNTH210 PRESENT settled carried folds no supply change; HANGSYNTH211 ABSENT at snapshot folds no supply change; PITGATE54 PRESENT settled carried folds no supply change; PITGATE55 ABSENT at snapshot folds no supply change; PUSH322 PRESENT at snapshot folds no supply change; PUSH323 ABSENT at snapshot folds no supply change.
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
   start `49292083200` margin `41850163200`, end `49292148736` margin
   `41850228736`, endprobe `49230540800` margin `41788620800`.
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS223 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS222 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS223 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS222 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS222 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE277 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS222,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH210 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE277 PRESENT at snapshot, carried). RELEASE277 PRESENT at snapshot, RELEASE276 PRESENT settled carried at snapshot, HANGSYNTH210 PRESENT settled carried at snapshot, HANGSYNTH211 ABSENT at snapshot, PITGATE54 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PUSH322 PRESENT at snapshot, PUSH323 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS222 live `7907688448`, margin `465768448`;
  STATUS222 end `7907655680`, margin `465735680`;
  STATUS222 endprobe `49331458048`, margin `41889538048`; STATUS222 endprobe-end `49331679232`, margin `41889759232` carried;
  STATUS221 live `6419030016`, margin `-1022889984` carried;
  gate `7441920000`.
  delta STATUS223-start vs STATUS222-start `41384394752`, STATUS223-start vs STATUS222-end `41384427520`, STATUS223-start vs STATUS222-endprobe `-39374848`, STATUS223-start vs STATUS222-endprobe-end `-39596032`, STATUS223 within-lane end-vs-start `65536`, STATUS222 within-lane end-vs-start `-32768`, STATUS221 within-lane end-vs-start `-1327104` carried.
  STATUS222 snapshot carried was 2026-12-12T13:43:33.630679+02:00 (end 2026-12-12T13:43:34.405366+02:00, endprobe 2026-12-12T13:45:16.712606+02:00, endprobe-end 2026-12-12T13:45:17.494395+02:00; STATUS221 snapshot carried was 2026-12-12T13:38:08.039646+02:00).
  (older carried values via STATUS222 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS223 inventory start:
  `DF_FREE 49292083200`, margin `41850163200` vs gate `7441920000` at 2026-12-12T13:49:06.638999+02:00
  snapshot (inventory log). `49292083200 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS222 start:
  `49292083200-7907688448=41384394752` free (delta token `41384394752`).
  Second snapshot at inventory end: `49292148736`, margin `41850228736`
  at 2026-12-12T13:49:07.716765+02:00,
  delta vs start `65536` (volatile within-lane, concurrent lanes),
  delta vs STATUS222 start `41384460288`. STATUS222 within-lane carried:
  end vs start `-32768`. Third reading endprobe: `49230540800`, margin `41788620800` at 2026-12-12T13:54:05.957647+02:00 (endprobe log, end 2026-12-12T13:54:07.084212+02:00 at `49230491648` margin `41788571648`), delta vs snapshot start `-61542400`, delta vs snapshot-end `-61607936`, within-endprobe `-49152` — still PASS, same PASS verdict (concurrent activity between snapshot and endprobe folded no STATUS223 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS223
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS222→223 snapshot delta `41384394752` folds concurrent
  deletions between STATUS222 snapshot and STATUS222 endprobe (tmp list
  at STATUS223 snapshot: `phase-assets299`, `phase-health285`,
  `phase-hangsynth211`, `phase-status223` plus files `phase-flash-pit.txt`,
  `stockxbl`) plus volatile band; re-measure live before any build.
  Margin went from STATUS222 snapshot `465768448` to `41850163200` — **watch gate `7441920000` prominently: PASS at STATUS223 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS223 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE277/HANGSYNTH210/HANGSYNTH211/PITGATE54/PITGATE55/PUSH322/PUSH323 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed between STATUS223 snapshot and endprobe (HEAD changed, living-doc blobs unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS223: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS223 snapshot are concurrent
  in-flight sibling scratch (`phase-assets299`, `phase-hangsynth211`,
  `phase-health285`, `phase-status223` plus files `phase-flash-pit.txt`,
  `stockxbl` per inventory log), not the deleted trio; empty `phase-*`
  deletion is main-agent carried quoted, not re-derived here.

## Release gates (RELEASE277 PRESENT at snapshot / RELEASE276 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE277-AUDIT.md` PRESENT at snapshot (32366 B, 161 lines, script `scripts/test-release277.py` PRESENT 15102 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE276-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 31220 B carried, script `scripts/test-release276.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH210-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 86567 B, script PRESENT at snapshot, logs count 8, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH211-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10025 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there) folds none.
`PITGATE55-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH322-AUDIT.md` PRESENT at snapshot (audit PRESENT 4075 B, script PRESENT at snapshot, logs count 7, `tmp/phase-push322` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH323-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS222-AUDIT.md` PRESENT at snapshot (audit PRESENT 59181 B, script PRESENT at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`6c13e0a8b84fbf0df949b245a05cc0a40f798135`, subject quoted C1) nor HEAD-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE277 PRESENT at snapshot nor
RELEASE276 PRESENT settled carried at snapshot nor
HANGSYNTH210 PRESENT settled carried at snapshot nor HANGSYNTH211 ABSENT at snapshot nor PITGATE54 PRESENT settled carried at snapshot nor PITGATE55 ABSENT at snapshot nor PUSH322 PRESENT at snapshot nor PUSH323 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status223.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `6c13e0a8` + short token `6c13e0a`
  + full SHA `6c13e0a8b84fbf0df949b245a05cc0a40f798135` as found, token form as found `6c13e0a8` + parent-at-snapshot token `2093a462` — token form as found `2093a462` — + short token `2093a46` + full SHA
  `2093a462536e7c0b38b2ed21b71738c9fe4962f7` + grandparent token `f48f69ed` — token form as found `f48f69ed` — + short token `f48f69e` + full SHA
  `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` + ancestor token `48c32e66` — token form as found `48c32e66` — + short token `48c32e6` + full SHA
  `48c32e66559a0783056b7e75e84bec406b473792` + ancestor token `897e79cd` — token form as found `897e79cd` — + short token `897e79c` + full SHA
  `897e79cd00d160359fec77611728cadb8a8714a5`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 2` / `UNCHANGED: 11` at endprobe HEAD `7e180a82` (C1+C7)),
  remote snapshot tokens
  (`ls-remote origin HEAD = 6c13e0a8b84fbf0df949b245a05cc0a40f798135` == snapshot HEAD `6c13e0a8b84fbf0df949b245a05cc0a40f798135`, `0 0`; endprobe `ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8` == HEAD-at-endprobe token `7e180a82`, `0 0`),
  disk tokens `49292083200` / `41850163200` / `49292148736` / `41850228736` / `65536` / `41384394752` / `41384427520` / `-39374848` / `-39596032` / `41384460288` / `49230540800` / `41788620800` / `-61542400` / `-61607936` / `49230491648` / `41788571648` / `-49152` / `2026-12-12T13:54:05.957647+02:00` / `2026-12-12T13:54:07.084212+02:00` /
  `7907688448` / `465768448` / `7907655680` / `465735680` / `-32768` / `49331458048` / `41889538048` / `49331679232` / `41889759232` /
  `6419030016` / `-1022889984` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 49292083200` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T13:49:06.638999+02:00` / `2026-12-12T13:49:07.716765+02:00` /
  `2026-12-12T13:43:33.630679+02:00` / `2026-12-12T13:43:34.405366+02:00` / `2026-12-12T13:45:16.712606+02:00` / `2026-12-12T13:45:17.494395+02:00` /
  `2026-12-12T13:38:08.039646+02:00`), named-source tokens per
  source file (STATUS222, RELEASE277, RELEASE276 settled carried,
  HANGSYNTH210 settled carried, PITGATE54 settled carried,
  PUSH322 settled (record commit successor),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status222.py` PRESENT, `scripts/test-release277.py` PRESENT,
  `scripts/test-hangsynth210.py` PRESENT, `scripts/test-pitgate54.py` PRESENT, `scripts/test-push322.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). HANGSYNTH211 / PITGATE55 / PUSH323 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status223/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status223.py` rc0
  `RESULT PASS` (`logs/phase-status223-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status223.py --seed` rc1
  FAIL on flipped token (`logs/phase-status223-seed.log`).
- Cleanup: `tmp/phase-status223/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status223-pass-postclean.log`,
  `logs/phase-status223-cleanup.log`).
