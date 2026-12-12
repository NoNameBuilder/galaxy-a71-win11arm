# STATUS224-AUDIT — status delta since STATUS223 (report only)

Lane STATUS224. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status224/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status224-*.log`. Harness:
`scripts/test-status224.py`.

**DISK-GATE PASS (prominent)**: live free `49143603200` ABOVE gate
`7441920000` by `41701683200` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS223 snapshot start was `49292083200`
margin `41850163200` PASS there; STATUS223 endprobe was `49230540800`
margin `41788620800` PASS there; STATUS224 start delta vs STATUS223
snapshot start `-148480000`, vs STATUS223 endprobe `-86937600`
(same PASS band as STATUS223 endprobe; no STATUS224 deletion claimed). Trio (`phase-fd10` /
`phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS224 snapshot —
disk claim C7 below reflects LIVE df + `DELETED-BY-USER-ORDER` trio,
conditional reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size
`4194304`).

Inventory snapshot `logs/phase-status224-inventory.log`, snapshot
2026-12-12T13:57:42.437075+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T13:57:44.140968+02:00. Endprobe
`logs/phase-status224-endprobe.log` at 2026-12-12T13:58:39.334139+02:00
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
2026-12-12T13:58:40.735719+02:00. STATUS223 snapshot carried was
2026-12-12T13:49:06.638999+02:00, live disk `49292083200` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `7e180a82417c24bff539a6f5d1c60d70e83d09c8`
  (full `7e180a82417c24bff539a6f5d1c60d70e83d09c8`, HEADshort-as-found token `7e180a82`,
  short token `7e180a8`, token form as found `7e180a82`, plus
  STATUS223 HEAD-at-endprobe token `7e180a82` (token form as found `7e180a82`, plus
  brief-expected PUSH324 start `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8` — token form as found `7e180a82`) for PUSH324 —
  HEAD actual full as found governs; PUSH324 may land);
  parent-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`). HEAD at endprobe was commit `ae218326a120ab0f988219b8033d9b9945cfd6e2`
  (token form as found `ae218326`, short token `ae21832`). One commit landed between STATUS224 inventory snapshot and STATUS224 endprobe (HEAD changed `7e180a82417c24bff539a6f5d1c60d70e83d09c8` -> `ae218326a120ab0f988219b8033d9b9945cfd6e2`; no commit landed between STATUS223 endprobe and STATUS224 snapshot, HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at both; remote `ae218326a120ab0f988219b8033d9b9945cfd6e2` == local HEAD at endprobe see C1/C3).
  HEAD subject at snapshot
  `work: push322 record, status222, release223, health249, assets236, tmpimage224`,
  12 files changed, 2289 insertions(+); HEAD subject at endprobe
  `work: push323 record, status223, release224, health250, assets237, tmpimage225`, 12 files changed, 2318 insertions(+)..
  Parent-at-snapshot subject
  `work: push321 record, status221, release222, health248, assets235, tmpimage223`,
  12 files changed, 2317 insertions(+).
- `STATUS223-AUDIT.md` PRESENT at snapshot worktree (61671 B, 486 lines; script
  `scripts/test-status223.py` PRESENT 17362 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status223` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `49292083200` start / `49292148736` end / `49230540800` endprobe there.
- `RELEASE278-AUDIT.md` PRESENT at snapshot worktree (32426 B, 161 lines; script `scripts/test-release278.py` PRESENT 15138 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release278` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (folds no gate flip).
- `RELEASE277-AUDIT.md` PRESENT settled carried at snapshot worktree (32366 B, 161 lines; script `scripts/test-release277.py` PRESENT 15102 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release277` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (settled at freeze for audit; folds no gate flip).
- `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot worktree (77407 B, 225 lines; script `scripts/test-hangsynth211.py` PRESENT 14534 B at snapshot worktree, logs count 7 at snapshot,
  `tmp/phase-hangsynth211` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `acpi/HANGSYNTH212-AUDIT.md` PRESENT at snapshot worktree (79519 B, 231 lines; script `scripts/test-hangsynth212.py` PRESENT 11435 B at snapshot worktree, logs count 3 at snapshot,
  `tmp/phase-hangsynth212` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (folds no gate flip).
- `PITGATE55-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate55.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PITGATE56-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate56.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PUSH323-AUDIT.md` PRESENT at snapshot worktree (4464 B, 50 lines; script `scripts/test-push323.py` PRESENT 10471 B at snapshot worktree, logs count 7 at snapshot,
  `tmp/phase-push323` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (its record commit successor recheck, may land; folds no gate flip).
- `PUSH324-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push324.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-push324` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `7e180a82417c24bff539a6f5d1c60d70e83d09c8` is HEAD-at-snapshot token `7e180a82`; HEAD actual governs via rev-parse at endprobe; PUSH324 record commit successor recheck, may land; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS223 claim → current evidence token → verdict)

| # | STATUS223 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token form as found `7e180a82`, short token `7e180a8`); HEAD-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (HEADshort-as-found token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`); parent-at-endprobe `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (`STATUS223-AUDIT.md` C1) | HEAD at inventory snapshot short `7e180a8`, full `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token form as found `7e180a82`, plus brief-expected PUSH324 start token `7e180a82` — token form as found `7e180a82`); HEAD at endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832` — token form as found `ae218326`), parent-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8` — token form as found `7e180a82`), parent-at-endprobe ``7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8` — token form as found `7e180a82`)`, parent-at-snapshot `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a` — token form as found `6c13e0a8`), grandparent-at-snapshot `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46` — token form as found `2093a462`), ancestor `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e` — token form as found `f48f69ed`), ancestor `48c32e66559a0783056b7e75e84bec406b473792` (token `48c32e66`, short token `48c32e6` — token form as found `48c32e66`), ancestor `897e79cd00d160359fec77611728cadb8a8714a5` (token `897e79cd`, short token `897e79c` — token form as found `897e79cd`). No commit landed between STATUS223 endprobe and STATUS224 snapshot (HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at both); one commit landed between STATUS224 snapshot and STATUS224 endprobe (HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` -> `ae218326a120ab0f988219b8033d9b9945cfd6e2`, PUSH323 record bundle; §Git endprobe paragraph). HEAD-at-snapshot subject (quoted): `work: push322 record, status222, release223, health249, assets236, tmpimage224`, 12 files changed, 2289 insertions(+). HEAD-at-endprobe subject: `work: push323 record, status223, release224, health250, assets237, tmpimage225`, 12 files changed, 2318 insertions(+).. Parent-at-snapshot subject: `work: push321 record, status221, release222, health248, assets235, tmpimage223`, 12 files changed, 2317 insertions(+). Grandparent subject: `work: push320 record, status220, release221, health247, assets234, tmpimage222`, 12 files changed, 2306 insertions(+). Ancestor subject: `work: push319 record, status219, release220, health246, assets233, tmpimage221`, 12 files changed, 1823 insertions(+), 216 deletions(-). `STATUS223-AUDIT.md` PRESENT at snapshot; `RELEASE278-AUDIT.md` PRESENT at snapshot; `RELEASE277-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH212-AUDIT.md` PRESENT at snapshot; `PITGATE55-AUDIT.md` ABSENT at snapshot; `PITGATE56-AUDIT.md` ABSENT at snapshot; `PUSH323-AUDIT.md` PRESENT at snapshot; `PUSH324-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8` and at HEAD-at-endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS223-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-326-g7e180a8`, at endprobe `v0.1.0-alpha-327-gae21832`; STATUS223 describe at endprobe `v0.1.0-alpha-326-g7e180a8` carried; STATUS222 describe at endprobe `v0.1.0-alpha-325-g6c13e0a` carried; STATUS221 describe at endprobe `v0.1.0-alpha-324-g2093a46` carried; `v0.2.0-alpha-absent` (STATUS223 carried) | UNCHANGED |
| C3 | Remote equality at STATUS223 endprobe: `git ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at STATUS223 endprobe (`STATUS223-AUDIT.md` C3) | Equality holds at endprobe form: at snapshot `ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local HEAD full SHA `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at snapshot 2026-12-12T13:57:42.437075+02:00 (inventory log; local `origin/main` ref `0 0` there, `ls-remote` governs); at endprobe local HEAD `ae218326a120ab0f988219b8033d9b9945cfd6e2` and remote `ae218326a120ab0f988219b8033d9b9945cfd6e2` == local HEAD, `ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2`, revlist `0 0` — equality verdict UNCHANGED per STATUS223 precedent (remote/host equality fact unchanged at endprobe; PUSH323 record bundle landed at endprobe, PUSH324 audit ABSENT at endprobe worktree (script PRESENT 10558 B, logs count 0, tmp PRESENT, absent from HEAD-at-endprobe tree), see §Git). Brief-expected start `7e180a82417c24bff539a6f5d1c60d70e83d09c8` is HEAD-at-snapshot token `7e180a82`; PUSH324 audit ABSENT at snapshot — record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS223-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE278 PRESENT at snapshot folds no photo; RELEASE277 PRESENT settled carried folds no photo; HANGSYNTH211 PRESENT settled carried folds no photo; HANGSYNTH212 PRESENT at snapshot folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PUSH323 PRESENT at snapshot folds no photo; PUSH324 ABSENT at snapshot folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS223-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS223; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS223-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `49292083200` margin `41850163200` vs gate `7441920000`, start `49292083200` end `49292148736`, within-lane `65536`; **DISK-GATE PASS** there (`STATUS223-AUDIT.md` C7) | STATUS224 live `49143603200` margin `41701683200` at 2026-12-12T13:57:42.437075+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `49143603200` ABOVE gate `7441920000` by `41701683200`** — gate PASS held on LIVE df (PASS at STATUS223 snapshot and at STATUS223 endprobe carried, PASS again at STATUS224 snapshot). STATUS223 `49292083200` / `41850163200` start and `49292148736` / `41850228736` end carried; delta `-148480000` vs STATUS223 start (start-vs-start form), delta `-86937600` vs STATUS223 endprobe `49230540800` (volatile same-band form). End `49142665216` margin `41700745216`, within-lane `-937984`. Endprobe Endprobe `49025351680` margin `41583431680` at 2026-12-12T13:58:39.334139+02:00 (endprobe log; §Disk), delta vs snapshot start `-118251520`, still above gate (concurrent activity between snapshot and endprobe; no STATUS224 deletion claimed).. Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS224 snapshot (start, end above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS223-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8` and at HEAD-at-endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` identical to STATUS223 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS223 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE278 PRESENT at snapshot folds no flash GO; HANGSYNTH211 PRESENT settled carried (`Flash STOP unchanged` there) folds no flash GO; HANGSYNTH212 PRESENT at snapshot folds no flash GO; PITGATE55 ABSENT at snapshot folds no flash GO; PITGATE56 ABSENT at snapshot folds no flash GO; PUSH323 PRESENT at snapshot folds no flash GO; PUSH324 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS223-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` (no new bundle for PHONE-READY, §Git); RELEASE278 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH211 PRESENT settled carried supplies no U-gap reopening; HANGSYNTH212 PRESENT at snapshot supplies no U-gap reopening; PITGATE55 ABSENT at snapshot supplies no U-gap reopening; PITGATE56 ABSENT at snapshot supplies no U-gap reopening; PUSH323 PRESENT at snapshot supplies no U-gap reopening; PUSH324 ABSENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS223-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE278 PRESENT at snapshot supplies none; HANGSYNTH211 PRESENT settled carried supplies none; HANGSYNTH212 PRESENT at snapshot supplies none; PITGATE55 ABSENT at snapshot supplies none; PITGATE56 ABSENT at snapshot supplies none; PUSH323 PRESENT at snapshot supplies none; PUSH324 ABSENT at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE277-AUDIT.md` sibling snapshot-or-absent in STATUS223 was `RELEASE277-AUDIT.md` PRESENT at STATUS223 snapshot (§Git form carried) (`STATUS223-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE278-AUDIT.md` PRESENT at snapshot (32426 B, 161 lines, script `scripts/test-release278.py` PRESENT 15138 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE277-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH212-AUDIT.md` PRESENT at snapshot folds none. `PITGATE55-AUDIT.md` ABSENT at snapshot folds none. `PITGATE56-AUDIT.md` ABSENT at snapshot folds none. `PUSH323-AUDIT.md` PRESENT at snapshot folds none. `PUSH324-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS223-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS223 carried + live readlink this lane). No fetch verdict since STATUS223 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS223-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE278 PRESENT at snapshot. RELEASE277 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH212 PRESENT at snapshot folds no chain flip; PITGATE55 ABSENT at snapshot folds no chain flip; PITGATE56 ABSENT at snapshot folds no chain flip; PUSH323 PRESENT at snapshot folds no chain flip; PUSH324 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS223 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS223) stands; RELEASE278 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH211 PRESENT settled carried at snapshot
the same `PASS-L5` fact. RELEASE278 PRESENT at snapshot,
RELEASE277 PRESENT settled carried at snapshot, HANGSYNTH211 PRESENT settled carried at snapshot, HANGSYNTH212 PRESENT at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PUSH323 PRESENT at snapshot, PUSH324 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS223 snapshot (2026-12-12T13:49:06.638999+02:00, HEAD endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8`):
`STATUS223-AUDIT.md` PRESENT at snapshot (61671 B, 486 lines; script PRESENT 17362 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `49292083200` start / `49292148736` end there);
`RELEASE278-AUDIT.md` PRESENT at snapshot (32426 B, 161 lines; script PRESENT 15138 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE277-AUDIT.md` PRESENT settled carried at snapshot (32366 B, 161 lines; script PRESENT 15102 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 77407 B, 225 lines, script PRESENT 14534 B, logs count 7, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip; was PRESENT at STATUS223 endprobe, settled here);
`acpi/HANGSYNTH212-AUDIT.md` PRESENT at snapshot (audit PRESENT 79519 B, 231 lines, script PRESENT 11435 B, logs count 3, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE55-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE56-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH323-AUDIT.md` PRESENT at snapshot (audit PRESENT 4464 B, 50 lines, script PRESENT 10471 B at snapshot, logs count 7, tmp ABSENT;
absent from HEAD-at-snapshot tree; record commit successor recheck — HEAD at snapshot is push322 record `7e180a82417c24bff539a6f5d1c60d70e83d09c8`; folds no gate flip; was PRESENT at STATUS223 endprobe);
`PUSH324-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp PRESENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH324 audit successor recheck — HEAD at snapshot is push322 record `7e180a82417c24bff539a6f5d1c60d70e83d09c8`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `acpi/HANGSYNTH212-AUDIT.md` PRESENT at endprobe (79588 B, 231 lines; script `scripts/test-hangsynth212.py` PRESENT 11435 B, logs count 7, tmp ABSENT at endprobe; absent from HEAD-at-endprobe tree); `PUSH324-AUDIT.md` ABSENT at endprobe worktree (script `scripts/test-push324.py` PRESENT 10558 B, logs count 0, tmp PRESENT at endprobe; absent from HEAD-at-endprobe tree) — PUSH324 record commit successor recheck, may land; `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PUSH323-AUDIT.md` PRESENT in HEAD-at-endprobe tree blob `cc1fab6b4d7ee30d8f5d571cf138503956203e7f`; `STATUS223-AUDIT.md` PRESENT in HEAD-at-endprobe tree blob `3017eed8363e47cc3ce0b56691a603d3293e90b3`; folds no gate flip.
No commit landed between STATUS223 endprobe and STATUS224 snapshot (HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at both); one commit landed between STATUS224 snapshot and STATUS224 endprobe (HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` -> `ae218326a120ab0f988219b8033d9b9945cfd6e2`),
remote == HEAD at snapshot (remote at snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local snapshot via `ls-remote`; C3 verdict UNCHANGED at endprobe form `ae218326` at endprobe, `7e180a82` at snapshot, equality `0 0`)),
and disk values moved STATUS223→224 PASS→PASS on LIVE df (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE278-present folds none; RELEASE277-settled folds none; HANGSYNTH211-settled folds none; HANGSYNTH212-present folds none; PITGATE55-absent folds none; PITGATE56-absent folds none; PUSH323-present folds none; PUSH324-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8`, subject `work: push322 record, status222, release223, health249, assets236, tmpimage224`); `6c13e0a8b84fbf0df949b245a05cc0a40f798135` (token `6c13e0a8`, short token `6c13e0a`, subject `work: push321 record, status221, release222, health248, assets235, tmpimage223`); `2093a462536e7c0b38b2ed21b71738c9fe4962f7` (token `2093a462`, short token `2093a46`, subject `work: push320 record, status220, release221, health247, assets234, tmpimage222`); `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` (token `f48f69ed`, short token `f48f69e`, subject `work: push319 record, status219, release220, health246, assets233, tmpimage221`) — token form as found `7e180a82` for HEAD-at-snapshot, `6c13e0a8` for parent-at-snapshot, `2093a462` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push322 record, status222, release223, health249, assets236, tmpimage224`.
  Bundle = ASSETS236/HEALTH249/PUSH322/RELEASE223/STATUS222/TMPIMAGE224 audits + scripts (12 files changed, 2289 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS222-AUDIT.md` PRESENT HEAD-at-snapshot tree, `STATUS223-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS224 successor).
  HEAD-at-endprobe bundle = ASSETS237/HEALTH250/PUSH323/RELEASE224/STATUS223/TMPIMAGE225 audits + scripts (12 files changed, 2318 insertions(+)) (endprobe `show --stat` at endprobe HEAD `ae218326a120ab0f988219b8033d9b9945cfd6e2`; parent-at-endprobe bundle push322 = 12 files changed, 2289 insertions(+))..
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe HEAD at endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832` — token form as found `ae218326`), subject `work: push323 record, status223, release224, health250, assets237, tmpimage225`, 12 files changed, 2318 insertions(+); one commit landed between STATUS224 snapshot and STATUS224 endprobe (HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8` at snapshot -> `ae218326a120ab0f988219b8033d9b9945cfd6e2` at endprobe, PUSH324 record not yet landed); describe at endprobe `v0.1.0-alpha-327-gae21832`; `PUSH324-AUDIT.md` ABSENT at endprobe worktree (script PRESENT 10558 B, logs count 0, tmp PRESENT at endprobe, absent from HEAD-at-endprobe tree — brief start `7e180a82417c24bff539a6f5d1c60d70e83d09c8` HEAD-at-snapshot/parent-at-endprobe); `acpi/HANGSYNTH212-AUDIT.md` PRESENT at endprobe (79588 B, script PRESENT 11435 B, logs count 7, tmp ABSENT at endprobe); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PUSH323-AUDIT.md` PRESENT in HEAD-at-endprobe tree (4464 B, 50 lines, script PRESENT 10471 B, logs count 7, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.; folds no gate flip.
  `RELEASE278-AUDIT.md` /
  `acpi/HANGSYNTH212-AUDIT.md` /
  `PUSH324-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS222-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `9856b7dc47c08f0a1f27efac35421f6a8505567c` and `PUSH322-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `35d4d9a5dc78a00e5fafb09d28af80e6bb6972f6` (4075 B, 50 lines, script `scripts/test-push322.py` PRESENT 10200 B) per `ls-tree`, not bundle-folded claims here. `PUSH323-AUDIT.md` / `PUSH324-AUDIT.md` ABSENT at snapshot tree-wise (PUSH323 worktree PRESENT, tree ABSENT; PUSH324 ABSENT both).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS223 headline HEAD-at-endprobe was `7e180a82417c24bff539a6f5d1c60d70e83d09c8`
  — — HEAD changed since snapshot (C1 CHANGED; one commit landed between STATUS224 snapshot and STATUS224 endprobe, none between STATUS223 endprobe and STATUS224 snapshot). Brief-expected full `7e180a82417c24bff539a6f5d1c60d70e83d09c8` is HEAD-at-snapshot (PUSH324 start expected); HEAD at inventory snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8` token `7e180a82`, HEAD at endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` token `ae218326`..
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8` == local HEAD full SHA `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (inventory log, `ls-remote` governs; revlist `0 0` at inventory); at endprobe at endprobe local HEAD `ae218326a120ab0f988219b8033d9b9945cfd6e2` and remote `ae218326a120ab0f988219b8033d9b9945cfd6e2` == local HEAD, `ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2`, revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `7e180a82` at snapshot / `ae218326` at endprobe; PUSH324 record not yet landed at endprobe).
- STATUS223 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS223-AUDIT.md` PRESENT at snapshot (61671 B, 486 lines; script `scripts/test-status223.py` PRESENT 17362 B at snapshot worktree;
  `logs/phase-status223-*` count 6 at snapshot;
  `tmp/phase-status223` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `49292083200` start there. Folds no gate flip.
- RELEASE278 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE278-AUDIT.md` PRESENT at snapshot (32426 B, 161 lines; script `scripts/test-release278.py` PRESENT 15138 B at snapshot;
  `logs/phase-release278-*` count 5 at snapshot;
  `tmp/phase-release278` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE277 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE277-AUDIT.md` PRESENT settled carried at snapshot (32366 B, 161 lines; script `scripts/test-release277.py` PRESENT 15102 B at snapshot;
  `logs/phase-release277-*` count 6 at snapshot;
  `tmp/phase-release277` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH211 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at inventory snapshot (77407 B, 225 lines; script `scripts/test-hangsynth211.py` PRESENT 14534 B at snapshot;
  `logs/phase-hangsynth211-*` count 7 at snapshot;
  `tmp/phase-hangsynth211` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH212 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH212-AUDIT.md` PRESENT at inventory snapshot (79519 B, 231 lines; script `scripts/test-hangsynth212.py` PRESENT 11435 B at snapshot;
  `logs/phase-hangsynth212-*` count 3 at snapshot;
  `tmp/phase-hangsynth212` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — `READINESS-CHAIN: PASS-L5` there as found at snapshot. Folds no gate flip.
- PITGATE55 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE55-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate55.py` ABSENT at snapshot;
  `logs/phase-pitgate55-*` count 0 at snapshot;
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — folds no gate flip.
- PITGATE56 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE56-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate56.py` ABSENT at snapshot;
  `logs/phase-pitgate56-*` count 0 at snapshot;
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — folds no gate flip.
- PUSH323 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH323-AUDIT.md` PRESENT at inventory snapshot (4464 B, 50 lines; script `scripts/test-push323.py` PRESENT 10471 B at snapshot;
  `logs/phase-push323-*` count 7 at snapshot;
  `tmp/phase-push323` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — HEAD actual governs via rev-parse (`7e180a82417c24bff539a6f5d1c60d70e83d09c8` token `7e180a82` at snapshot; PUSH323 start expected `6c13e0a8b84fbf0df949b245a05cc0a40f798135` there). Folds no gate flip.
- PUSH324 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH324-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push324.py` ABSENT at snapshot;
  `logs/phase-push324-*` count 0 at snapshot;
  `tmp/phase-push324` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`) — HEAD actual governs via rev-parse (`7e180a82417c24bff539a6f5d1c60d70e83d09c8` token `7e180a82` at snapshot; PUSH324 start expected `7e180a82417c24bff539a6f5d1c60d70e83d09c8` is HEAD-at-snapshot, PUSH324 record commit successor recheck, may land). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS223). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS223). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS223 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS223 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS223. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS223 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `7e180a82` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE278 PRESENT at snapshot folds no photo; RELEASE277 PRESENT settled carried folds no photo; HANGSYNTH211 PRESENT settled carried folds no photo; HANGSYNTH212 PRESENT at snapshot folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PUSH323 PRESENT at snapshot folds no photo; PUSH324 ABSENT at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE278/HANGSYNTH211/HANGSYNTH212/PITGATE55/PITGATE56/PUSH323/PUSH324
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
   invented this lane. RELEASE278 PIT 389B rc2 there folds no dump; PITGATE55 PIT token absent there folds no dump; HANGSYNTH211 PRESENT settled carried folds no dump; HANGSYNTH212 PRESENT at snapshot folds no dump; PITGATE56 ABSENT at snapshot folds no dump; PUSH323 PRESENT at snapshot folds no dump; PUSH324 ABSENT at snapshot folds no dump; RELEASE277 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE278 PRESENT at snapshot folds no supply change; HANGSYNTH211 PRESENT settled carried folds no supply change; HANGSYNTH212 PRESENT at snapshot folds no supply change; PITGATE55 ABSENT at snapshot folds no supply change; PITGATE56 ABSENT at snapshot folds no supply change; PUSH323 PRESENT at snapshot folds no supply change; PUSH324 ABSENT at snapshot folds no supply change.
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
   start `49143603200` margin `41701683200`, end `49142665216` margin
   `41700745216`, endprobe endprobe `49025351680` margin `41583431680`..
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS224 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS223 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS224 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS223 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS223 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE278 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS223,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH211 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE278 PRESENT at snapshot, carried). RELEASE278 PRESENT at snapshot, RELEASE277 PRESENT settled carried at snapshot, HANGSYNTH211 PRESENT settled carried at snapshot, HANGSYNTH212 PRESENT at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PUSH323 PRESENT at snapshot, PUSH324 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS223 live `49292083200`, margin `41850163200`;
  STATUS223 end `49292148736`, margin `41850228736`;
  STATUS223 endprobe `49230540800`, margin `41788620800`; STATUS223 endprobe-end `49230491648`, margin `41788571648` carried;
  STATUS222 live `7907688448`, margin `465768448` carried;
  gate `7441920000`.
  delta STATUS224-start vs STATUS223-start `-148480000`, STATUS224-start vs STATUS223-end `-148545536`, STATUS224-start vs STATUS223-endprobe `-86937600`, STATUS224-start vs STATUS223-endprobe-end `-86888448`, STATUS224 within-lane end-vs-start `-937984`, STATUS223 within-lane end-vs-start `65536`, STATUS222 within-lane end-vs-start `-32768` carried.
  STATUS223 snapshot carried was 2026-12-12T13:49:06.638999+02:00 (end 2026-12-12T13:49:07.716765+02:00, endprobe 2026-12-12T13:54:05.957647+02:00, endprobe-end 2026-12-12T13:54:07.084212+02:00; STATUS222 snapshot carried was 2026-12-12T13:43:33.630679+02:00).
  (older carried values via STATUS223 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS224 inventory start:
  `DF_FREE 49143603200`, margin `41701683200` vs gate `7441920000` at 2026-12-12T13:57:42.437075+02:00
  snapshot (inventory log). `49143603200 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS223 start:
  `49143603200-49292083200=-148480000` free (delta token `-148480000`).
  Second snapshot at inventory end: `49142665216`, margin `41700745216`
  at 2026-12-12T13:57:44.140968+02:00,
  delta vs start `-937984` (volatile within-lane, concurrent lanes),
  delta vs STATUS223 start `-149417984`. STATUS223 within-lane carried:
  end vs start `65536`. Third reading endprobe: `49025351680`, margin `41583431680` at 2026-12-12T13:58:39.334139+02:00 (endprobe log, end 2026-12-12T13:58:40.735719+02:00 at `49024950272` margin `41583030272`), delta vs snapshot start `-118251520`, delta vs snapshot-end `-117313536`, within-endprobe `-401408` — still PASS, same PASS verdict (concurrent activity between snapshot and endprobe folded no STATUS224 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS224
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS223→224 snapshot delta `-148480000` folds concurrent
  activity between STATUS223 snapshot and STATUS224 snapshot (tmp list
  at STATUS224 snapshot: `phase-assets301`, `phase-push324`,
  `phase-status224`, `phase-tmpimage320` plus files `phase-flash-pit.txt`,
  `stockxbl`) plus volatile band; re-measure live before any build.
  Margin went from STATUS223 snapshot `41850163200` to `41701683200` — **watch gate `7441920000` prominently: PASS at STATUS224 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS224 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE278/HANGSYNTH211/HANGSYNTH212/PITGATE55/PITGATE56/PUSH323/PUSH324 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed between STATUS224 snapshot and endprobe (HEAD changed, living-doc blobs unchanged), bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS224: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS224 snapshot are concurrent
  in-flight sibling scratch (`phase-assets301`, `phase-push324`,
  `phase-status224`, `phase-tmpimage320` plus files `phase-flash-pit.txt`,
  `stockxbl` per inventory log), not the deleted trio; empty `phase-*`
  deletion is main-agent carried quoted, not re-derived here.

## Release gates (RELEASE278 PRESENT at snapshot / RELEASE277 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE278-AUDIT.md` PRESENT at snapshot (32426 B, 161 lines, script `scripts/test-release278.py` PRESENT 15138 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE277-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 32366 B carried, script `scripts/test-release277.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH211-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 77407 B, script PRESENT at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH212-AUDIT.md` PRESENT at snapshot (script PRESENT, audit PRESENT at snapshot, logs count 3 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE55-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE56-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH323-AUDIT.md` PRESENT at snapshot (audit PRESENT 4464 B, script PRESENT at snapshot, logs count 7, `tmp/phase-push323` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH324-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS223-AUDIT.md` PRESENT at snapshot (audit PRESENT 61671 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`7e180a82417c24bff539a6f5d1c60d70e83d09c8`, subject quoted C1) nor HEAD-at-endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE278 PRESENT at snapshot nor
RELEASE277 PRESENT settled carried at snapshot nor
HANGSYNTH211 PRESENT settled carried at snapshot nor HANGSYNTH212 PRESENT at snapshot nor PITGATE55 ABSENT at snapshot nor PITGATE56 ABSENT at snapshot nor PUSH323 PRESENT at snapshot nor PUSH324 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status224.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `7e180a82` + short token `7e180a8`
  + full SHA `7e180a82417c24bff539a6f5d1c60d70e83d09c8` as found, token form as found `7e180a82` + parent-at-snapshot token `6c13e0a8` — token form as found `6c13e0a8` — + short token `6c13e0a` + full SHA
  `6c13e0a8b84fbf0df949b245a05cc0a40f798135` + grandparent token `2093a462` — token form as found `2093a462` — + short token `2093a46` + full SHA
  `2093a462536e7c0b38b2ed21b71738c9fe4962f7` + ancestor token `f48f69ed` — token form as found `f48f69ed` — + short token `f48f69e` + full SHA
  `f48f69eda5f0bd8bddb9b263b6a54e5e35b54096` + ancestor token `48c32e66` — token form as found `48c32e66` — + short token `48c32e6` + full SHA
  `48c32e66559a0783056b7e75e84bec406b473792` + ancestor token `897e79cd` — token form as found `897e79cd` — + short token `897e79c` + full SHA
  `897e79cd00d160359fec77611728cadb8a8714a5`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 2` / `UNCHANGED: 11` at endprobe HEAD `ae218326`),
  remote snapshot tokens
  (`ls-remote origin HEAD = 7e180a82417c24bff539a6f5d1c60d70e83d09c8` == snapshot HEAD `7e180a82417c24bff539a6f5d1c60d70e83d09c8`, `0 0`; endprobe endprobe `ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2` == HEAD-at-endprobe token `ae218326`, `0 0`),
  disk tokens `49143603200` / `41701683200` / `49142665216` / `41700745216` / `-937984` / `-148480000` / `-148545536` / `-86937600` / `-86888448` / `-149417984` / `49025351680` / `41583431680` / `-118251520` / `-117313536` / `49024950272` / `41583030272` / `-401408` / `2026-12-12T13:58:39.334139+02:00` / `2026-12-12T13:58:40.735719+02:00` / /
  `49292083200` / `41850163200` / `49292148736` / `41850228736` / `65536` / `49230540800` / `41788620800` / `49230491648` / `41788571648` /
  `7907688448` / `465768448` / `-32768` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 49143603200` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T13:57:42.437075+02:00` / `2026-12-12T13:57:44.140968+02:00` /
  `2026-12-12T13:49:06.638999+02:00` / `2026-12-12T13:49:07.716765+02:00` / `2026-12-12T13:54:05.957647+02:00` / `2026-12-12T13:54:07.084212+02:00` /
  `2026-12-12T13:43:33.630679+02:00`),
  named-source tokens per
  source file (STATUS223, RELEASE278, RELEASE277 settled carried,
  HANGSYNTH211 settled carried, HANGSYNTH212,
  PUSH323 settled (record commit successor),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status223.py` PRESENT, `scripts/test-release278.py` PRESENT,
  `scripts/test-hangsynth211.py` PRESENT, `scripts/test-hangsynth212.py` PRESENT, `scripts/test-push323.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). PITGATE55 / PITGATE56 / PUSH324 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status224/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status224.py` rc0
  `RESULT PASS` (`logs/phase-status224-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status224.py --seed` rc1
  FAIL on flipped token (`logs/phase-status224-seed.log`).
- Cleanup: `tmp/phase-status224/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status224-pass-postclean.log`,
  `logs/phase-status224-cleanup.log`).
