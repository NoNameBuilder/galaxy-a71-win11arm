# STATUS228-AUDIT — status delta since STATUS227 (report only)

Lane STATUS228. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status228/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status228-*.log`. Harness:
`scripts/test-status228.py`.

**DISK-GATE PASS (prominent)**: live free `48422674432` ABOVE gate
`7441920000` by `40980754432` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS227 snapshot start was `48430174208`
margin `40988254208` PASS there; STATUS227 endprobe was `48432459776`
margin `40990539776` PASS there; STATUS228 start delta vs STATUS227
snapshot start `-7499776`, vs STATUS227 endprobe `-9785344`
(same PASS band; no STATUS228 deletion claimed). Trio (`phase-fd10` /
`phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS228 snapshot —
disk claim C7 below reflects LIVE df + `DELETED-BY-USER-ORDER` trio,
conditional reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size
`4194304`).

Inventory snapshot `logs/phase-status228-inventory.log`, snapshot
2026-12-12T14:13:10.436223+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T14:13:12.111483+02:00. Endprobe
`logs/phase-status228-endprobe.log` at 2026-12-12T14:13:32.617302+02:00
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
2026-12-12T14:13:34.619492+02:00. STATUS227 snapshot carried was
2026-12-12T14:09:15.506497+02:00, live disk `48430174208` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `ad03f8f35512296ef8025c33f94076ca59ab743a`
  (full `ad03f8f35512296ef8025c33f94076ca59ab743a`, HEADshort-as-found token `ad03f8f3`,
  short token `ad03f8f`, token form as found `ad03f8f3`), parent-at-snapshot
  `9edaaec91712d04cab09b27cff78703a10d0553f` (token `9edaaec9`, short token `9edaaec` — token form as found `9edaaec9`).
  HEAD at endprobe was commit `ad03f8f35512296ef8025c33f94076ca59ab743a`
  (token form as found `ad03f8f3`, short token `ad03f8f`). One commit landed
  between STATUS227 endprobe and STATUS228 snapshot (push326 record
  `ad03f8f35512296ef8025c33f94076ca59ab743a`, parent is STATUS227 HEAD
  `9edaaec91712d04cab09b27cff78703a10d0553f`), and none between
  STATUS228 inventory snapshot and STATUS228 endprobe (HEAD
  `ad03f8f35512296ef8025c33f94076ca59ab743a` at both; brief-expected
  PUSH327 record may land — PUSH327 audit absent from HEAD tree at snapshot and at endprobe, see below).
  HEAD subject at snapshot and at endprobe
  `work: push326 record, status226, release227, health253, assets240, tmpimage228`,
  12 files changed, 2287 insertions(+).
  Parent-at-snapshot subject
  `work: push325 record, status225, release226, health252, assets239, tmpimage227`,
  12 files changed, 2295 insertions(+).
- `STATUS227-AUDIT.md` PRESENT at snapshot (61213 B, 493 lines; script
  `scripts/test-status227.py` PRESENT 16709 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status227` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `48430174208` start / `48483909632` end / `48432459776` endprobe there.
- `RELEASE284-AUDIT.md` PRESENT at snapshot (31704 B, 159 lines; script `scripts/test-release284.py` PRESENT 15186 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release284` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (new since STATUS227 snapshot; folds no gate flip).
- `RELEASE283-AUDIT.md` PRESENT at snapshot (31837 B, 159 lines; script `scripts/test-release283.py` PRESENT 15165 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release283` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (new since STATUS227 snapshot; folds no gate flip).
- `RELEASE282-AUDIT.md` PRESENT settled carried at snapshot worktree (31986 B, 159 lines; script `scripts/test-release282.py` PRESENT 15180 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release282` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot worktree (79766 B, 219 lines; script `scripts/test-hangsynth215.py` PRESENT 11883 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-hangsynth215` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (new since STATUS227 snapshot; folds no gate flip).
- `acpi/HANGSYNTH214-AUDIT.md` PRESENT settled carried at snapshot worktree (84021 B, 218 lines; script `scripts/test-hangsynth214.py` PRESENT 12325 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-hangsynth214` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `PITGATE55-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate55.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PITGATE56-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate56.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PITGATE57-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate57.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate57` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PITGATE58-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-pitgate58.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-pitgate58` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (folds no gate flip).
- `PUSH326-AUDIT.md` PRESENT at snapshot worktree (4706 B, 50 lines; script `scripts/test-push326.py` PRESENT 10626 B at snapshot worktree, logs count 9 at snapshot,
  `tmp/phase-push326` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree blob `3142e9d0d10cae5582d646e342685dfd4a870adb`) —
  snapshot-or-absent PRESENT settled at snapshot (was PRESENT in-flight at STATUS227 snapshot; its record commit `ad03f8f35512296ef8025c33f94076ca59ab743a` is HEAD-at-snapshot; folds no gate flip).
- `PUSH327-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push327.py` ABSENT at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-push327` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot in-flight (script PRESENT 10742 B at endprobe, logs count 7 at endprobe, tmp PRESENT at endprobe; HEAD actual governs via rev-parse at endprobe; PUSH327 record commit successor recheck, may land; folds no gate flip).
- `PUSH325-AUDIT.md` PRESENT settled carried at snapshot worktree (5492 B, 51 lines; script `scripts/test-push325.py` PRESENT 11047 B at snapshot worktree, logs count 10 at snapshot,
  `tmp/phase-push325` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree blob `7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10`) —
  snapshot-or-absent PRESENT settled carried at snapshot (parent record; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS227 claim → current evidence token → verdict)

| # | STATUS227 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` (token form as found `9edaaec9`, short token `9edaaec`); HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` (HEADshort-as-found token `9edaaec9`, short token `9edaaec` — token form as found `9edaaec9`); parent-at-endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (`STATUS227-AUDIT.md` C1) | HEAD at inventory snapshot short `ad03f8f`, full `ad03f8f35512296ef8025c33f94076ca59ab743a` (token form as found `ad03f8f3`); HEAD at endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` (token `ad03f8f3`, short token `ad03f8f` — token form as found `ad03f8f3`), parent-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` (token `9edaaec9`, short token `9edaaec` — token form as found `9edaaec9`), grandparent-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec` — token form as found `a0f01ec0`). One commit landed between STATUS227 endprobe and STATUS228 snapshot (push326 record, HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`), and none between STATUS228 snapshot and STATUS228 endprobe (HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` at all STATUS228 readings). HEAD-at-snapshot subject (quoted): `work: push326 record, status226, release227, health253, assets240, tmpimage228`, 12 files changed, 2287 insertions(+). Parent-at-snapshot subject: `work: push325 record, status225, release226, health252, assets239, tmpimage227`, 12 files changed, 2295 insertions(+). `STATUS227-AUDIT.md` PRESENT at snapshot; `RELEASE284-AUDIT.md` PRESENT at snapshot; `RELEASE283-AUDIT.md` PRESENT at snapshot; `RELEASE282-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH214-AUDIT.md` PRESENT settled carried at snapshot; `PITGATE55-AUDIT.md` ABSENT at snapshot; `PITGATE56-AUDIT.md` ABSENT at snapshot; `PITGATE57-AUDIT.md` ABSENT at snapshot; `PITGATE58-AUDIT.md` ABSENT at snapshot; `PUSH326-AUDIT.md` PRESENT at snapshot; `PUSH327-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` and at HEAD-at-endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS227-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-330-gad03f8f`, at endprobe `v0.1.0-alpha-330-gad03f8f`; STATUS227 describe at endprobe `v0.1.0-alpha-329-g9edaaec` carried; STATUS227 describe at snapshot `v0.1.0-alpha-329-g9edaaec` carried; `v0.2.0-alpha-absent` (STATUS227 carried) | UNCHANGED |
| C3 | Remote equality at STATUS227 endprobe: `git ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f` == local HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` at STATUS227 endprobe (`STATUS227-AUDIT.md` C3) | Equality holds at snapshot and at endprobe: at snapshot `ls-remote origin HEAD = ad03f8f35512296ef8025c33f94076ca59ab743a` == local HEAD full SHA `ad03f8f35512296ef8025c33f94076ca59ab743a` at snapshot 2026-12-12T14:13:10.436223+02:00 (inventory log; local revlist `0 0` there, `ls-remote` governs); at endprobe local HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` and remote `ad03f8f35512296ef8025c33f94076ca59ab743a` == local HEAD, `ls-remote origin HEAD = ad03f8f35512296ef8025c33f94076ca59ab743a`, revlist `0 0` — equality verdict UNCHANGED per STATUS227 precedent (remote/host equality fact unchanged at endprobe; PUSH327 audit ABSENT at endprobe worktree (script `scripts/test-push327.py` PRESENT 10742 B at endprobe, logs count 7, tmp PRESENT at endprobe, absent from HEAD-at-endprobe tree), see §Git). PUSH327 record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS227-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE284 PRESENT at snapshot folds no photo; RELEASE283 PRESENT at snapshot folds no photo; RELEASE282 PRESENT settled carried folds no photo; HANGSYNTH215 PRESENT at snapshot folds no photo; HANGSYNTH214 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PITGATE58 ABSENT at snapshot folds no photo; PUSH326 PRESENT at snapshot folds no photo; PUSH327 ABSENT at snapshot folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS227-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS227; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS227-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `48430174208` margin `40988254208` vs gate `7441920000`, start `48430174208` end `48483909632`, within-lane `53735424`; **DISK-GATE PASS** there (`STATUS227-AUDIT.md` C7) | STATUS228 live `48422674432` margin `40980754432` at 2026-12-12T14:13:10.436223+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `48422674432` ABOVE gate `7441920000` by `40980754432`** — gate PASS held on LIVE df (PASS at STATUS227 snapshot and at STATUS227 endprobe carried, PASS again at STATUS228 snapshot). STATUS227 `48430174208` / `40988254208` start and `48483909632` / `41041989632` end carried; delta `-7499776` vs STATUS227 start (start-vs-start form), delta `-9785344` vs STATUS227 endprobe `48432459776` (volatile same-band form). End `48410992640` margin `40969072640`, within-lane `-11681792`. Endprobe `48428761088` margin `40986841088` at 2026-12-12T14:13:32.617302+02:00 (endprobe log; §Disk), delta vs snapshot start `6086656`, still above gate (concurrent activity between snapshot and endprobe; no STATUS228 deletion claimed). Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS228 snapshot (start, end above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS227-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` and at HEAD-at-endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` identical to STATUS227 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS227 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE284 PRESENT at snapshot folds no flash GO; HANGSYNTH215 PRESENT at snapshot (`Flash STOP unchanged` there) folds no flash GO; PITGATE55 ABSENT at snapshot folds no flash GO; PITGATE56 ABSENT at snapshot folds no flash GO; PITGATE57 ABSENT at snapshot folds no flash GO; PITGATE58 ABSENT at snapshot folds no flash GO; PUSH326 PRESENT at snapshot folds no flash GO; PUSH327 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS227-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` (no new bundle for PHONE-READY, §Git); RELEASE284 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH215 PRESENT at snapshot supplies no U-gap reopening; PITGATE55 ABSENT at snapshot supplies no U-gap reopening; PITGATE56 ABSENT at snapshot supplies no U-gap reopening; PITGATE57 ABSENT at snapshot supplies no U-gap reopening; PITGATE58 ABSENT at snapshot supplies no U-gap reopening; PUSH326 PRESENT at snapshot supplies no U-gap reopening; PUSH327 ABSENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS227-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE284 PRESENT at snapshot supplies none; HANGSYNTH215 PRESENT at snapshot supplies none; PITGATE55 ABSENT at snapshot supplies none; PITGATE56 ABSENT at snapshot supplies none; PITGATE57 ABSENT at snapshot supplies none; PITGATE58 ABSENT at snapshot supplies none; PUSH326 PRESENT at snapshot supplies none; PUSH327 ABSENT at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE282-AUDIT.md` sibling snapshot-or-absent in STATUS227 was `RELEASE282-AUDIT.md` PRESENT at STATUS227 snapshot (§Git form carried) (`STATUS227-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE284-AUDIT.md` PRESENT at snapshot (31704 B, 159 lines, script `scripts/test-release284.py` PRESENT 15186 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE283-AUDIT.md` PRESENT at snapshot folds none. `RELEASE282-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH214-AUDIT.md` PRESENT settled carried at snapshot folds none. `PITGATE55-AUDIT.md` ABSENT at snapshot folds none. `PITGATE56-AUDIT.md` ABSENT at snapshot folds none. `PITGATE57-AUDIT.md` ABSENT at snapshot folds none. `PITGATE58-AUDIT.md` ABSENT at snapshot folds none. `PUSH326-AUDIT.md` PRESENT at snapshot folds none. `PUSH327-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS227-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS227 carried + live readlink this lane). No fetch verdict since STATUS227 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS227-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE284 PRESENT at snapshot. RELEASE283 PRESENT at snapshot folds no chain flip; RELEASE282 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH214 PRESENT settled carried at snapshot folds no chain flip; PITGATE55 ABSENT at snapshot folds no chain flip; PITGATE56 ABSENT at snapshot folds no chain flip; PITGATE57 ABSENT at snapshot folds no chain flip; PITGATE58 ABSENT at snapshot folds no chain flip; PUSH326 PRESENT at snapshot folds no chain flip; PUSH327 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS227 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS227) stands; RELEASE284 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH215 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE284 PRESENT at snapshot,
RELEASE283 PRESENT at snapshot, RELEASE282 PRESENT settled carried at snapshot, HANGSYNTH215 PRESENT at snapshot, HANGSYNTH214 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PITGATE58 ABSENT at snapshot, PUSH326 PRESENT at snapshot, PUSH327 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS227 snapshot (2026-12-12T14:09:15.506497+02:00, HEAD endprobe `9edaaec91712d04cab09b27cff78703a10d0553f`):
`STATUS227-AUDIT.md` PRESENT at snapshot (61213 B, 493 lines; script PRESENT 16709 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `48430174208` start / `48483909632` end there);
`RELEASE284-AUDIT.md` PRESENT at snapshot (31704 B, 159 lines; script PRESENT 15186 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip; new since STATUS227 snapshot);
`RELEASE283-AUDIT.md` PRESENT at snapshot (31837 B, 159 lines; script PRESENT 15165 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip; new since STATUS227 snapshot);
`RELEASE282-AUDIT.md` PRESENT settled carried at snapshot (31986 B, 159 lines; script PRESENT 15180 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot (audit PRESENT 79766 B, 219 lines, script PRESENT 11883 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip; new since STATUS227 snapshot);
`acpi/HANGSYNTH214-AUDIT.md` PRESENT settled carried at snapshot (84021 B, 218 lines; script PRESENT 12325 B at snapshot, logs count 5, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE55-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE56-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE57-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE58-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH326-AUDIT.md` PRESENT at snapshot (audit PRESENT 4706 B, 50 lines, script PRESENT 10626 B at snapshot, logs count 9, tmp ABSENT at snapshot;
PRESENT in HEAD-at-snapshot tree blob `3142e9d0d10cae5582d646e342685dfd4a870adb`; record commit `ad03f8f35512296ef8025c33f94076ca59ab743a` is HEAD-at-snapshot; folds no gate flip; was PRESENT in-flight at STATUS227 snapshot);
`PUSH327-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 5, tmp PRESENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH327 audit successor recheck — HEAD at snapshot is push326 record `ad03f8f35512296ef8025c33f94076ca59ab743a`; folds no gate flip);
`PUSH325-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 5492 B, 51 lines, script PRESENT 11047 B at snapshot, logs count 10, tmp ABSENT at snapshot;
PRESENT in HEAD-at-snapshot tree blob `7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `PUSH327-AUDIT.md` ABSENT at endprobe worktree (script `scripts/test-push327.py` PRESENT 10742 B at endprobe, logs count 7, tmp PRESENT at endprobe; absent from HEAD-at-endprobe tree) — PUSH327 record commit successor recheck, may land; `STATUS227-AUDIT.md` PRESENT settled at endprobe (61213 B, script PRESENT 16709 B, logs count 6, tmp ABSENT); `RELEASE284-AUDIT.md` PRESENT settled at endprobe (31704 B, script PRESENT 15186 B, logs count 5, tmp ABSENT); `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled at endprobe (79766 B, script PRESENT 11883 B, logs count 5, tmp ABSENT); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE58-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PUSH326-AUDIT.md` PRESENT in HEAD-at-endprobe tree (4706 B, script PRESENT 10626 B, logs count 9, tmp ABSENT); folds no gate flip.
One commit landed between STATUS227 endprobe and STATUS228 snapshot (HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` → `ad03f8f35512296ef8025c33f94076ca59ab743a`), and none between STATUS228 snapshot and STATUS228 endprobe (HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` at both),
remote == HEAD at snapshot and at endprobe (remote at snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` == local via `ls-remote`, equality `0 0`; remote at endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` == local via `ls-remote`, C3 verdict UNCHANGED at endprobe form `ad03f8f3` at endprobe, equality `0 0`),
and disk values moved STATUS227→228 PASS→PASS on LIVE df (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE284-present folds none; RELEASE283-present folds none; RELEASE282-settled folds none; HANGSYNTH215-present folds none; HANGSYNTH214-settled folds none; PITGATE55-absent folds none; PITGATE56-absent folds none; PITGATE57-absent folds none; PITGATE58-absent folds none; PUSH326-present folds none; PUSH327-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `ad03f8f35512296ef8025c33f94076ca59ab743a` (token `ad03f8f3`, short token `ad03f8f`, subject `work: push326 record, status226, release227, health253, assets240, tmpimage228`); `9edaaec91712d04cab09b27cff78703a10d0553f` (token `9edaaec9`, short token `9edaaec`, subject `work: push325 record, status225, release226, health252, assets239, tmpimage227`); `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec`, subject `work: push324 record, status224, release225, health251, assets238, tmpimage226`) — token form as found `ad03f8f3` for HEAD-at-snapshot, `9edaaec9` for parent-at-snapshot, `a0f01ec0` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push326 record, status226, release227, health253, assets240, tmpimage228`.
  Bundle = ASSETS240/HEALTH253/PUSH326/RELEASE227/STATUS226/TMPIMAGE228 audits + scripts (12 files changed, 2287 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS226-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS227-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS228 successor).
  HEAD-at-endprobe bundle = same bundle (12 files changed, 2287 insertions(+)) (endprobe `show --stat` at endprobe HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`; parent-at-endprobe bundle push325 = 12 files changed, 2295 insertions(+); grandparent-at-snapshot bundle push324 = 13 files changed, 2319 insertions(+), 10 deletions(-) carried).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` (token `ad03f8f3`, short token `ad03f8f` — token form as found `ad03f8f3`), subject `work: push326 record, status226, release227, health253, assets240, tmpimage228`, 12 files changed, 2287 insertions(+); no commit landed between STATUS228 snapshot and STATUS228 endprobe (HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` at snapshot and at endprobe, PUSH327 record not yet landed); describe at endprobe `v0.1.0-alpha-330-gad03f8f`; `PUSH327-AUDIT.md` ABSENT at endprobe worktree (script `scripts/test-push327.py` PRESENT 10742 B at endprobe, logs count 7, tmp PRESENT at endprobe, absent from HEAD-at-endprobe tree); `RELEASE284-AUDIT.md` PRESENT settled at endprobe (31704 B, 159 lines, script PRESENT 15186 B, logs count 5, tmp ABSENT at endprobe); `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled at endprobe (79766 B, 219 lines, script PRESENT 11883 B, logs count 5, tmp ABSENT at endprobe); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE58-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE284-AUDIT.md` /
  `acpi/HANGSYNTH215-AUDIT.md` /
  `PUSH327-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS226-AUDIT.md` PRESENT in HEAD-at-snapshot tree and `PUSH326-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `3142e9d0d10cae5582d646e342685dfd4a870adb` (4706 B, 50 lines, script `scripts/test-push326.py` PRESENT 10626 B) per `ls-tree`, not bundle-folded claims here. `PUSH326-AUDIT.md` PRESENT in HEAD tree; `PUSH327-AUDIT.md` absent from HEAD-at-snapshot tree (PUSH326 worktree PRESENT, tree PRESENT; PUSH327 worktree ABSENT in-flight, tree ABSENT).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS227 headline HEAD-at-endprobe was `9edaaec91712d04cab09b27cff78703a10d0553f`
  — HEAD advanced by one (push326 record) since STATUS227 endprobe (C1 CHANGED; one commit landed between STATUS227 endprobe and STATUS228 snapshot, none between STATUS228 snapshot and STATUS228 endprobe). Brief-expected PUSH327 record may land; HEAD actual governs via `rev-parse HEAD` at snapshot and at endprobe: HEAD at inventory snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` token `ad03f8f3`, HEAD at endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` token `ad03f8f3`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = ad03f8f35512296ef8025c33f94076ca59ab743a` == local HEAD full SHA `ad03f8f35512296ef8025c33f94076ca59ab743a` (inventory log, `ls-remote` governs; revlist `0 0` at inventory); at endprobe local HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` and remote `ad03f8f35512296ef8025c33f94076ca59ab743a` == local HEAD, `ls-remote origin HEAD = ad03f8f35512296ef8025c33f94076ca59ab743a`, revlist `0 0` (endprobe log, equality, not transient at endprobe; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `ad03f8f3` at snapshot / `ad03f8f3` at endprobe; PUSH327 record not yet landed at endprobe).
- STATUS227 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS227-AUDIT.md` PRESENT at snapshot (61213 B, 493 lines; script `scripts/test-status227.py` PRESENT 16709 B at snapshot worktree;
  `logs/phase-status227-*` count 6 at snapshot;
  `tmp/phase-status227` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `48430174208` start there. Folds no gate flip.
- RELEASE284 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE284-AUDIT.md` PRESENT at snapshot (31704 B, 159 lines; script `scripts/test-release284.py` PRESENT 15186 B at snapshot;
  `logs/phase-release284-*` count 5 at snapshot;
  `tmp/phase-release284` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE283 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE283-AUDIT.md` PRESENT at snapshot (31837 B, 159 lines; script `scripts/test-release283.py` PRESENT 15165 B at snapshot;
  `logs/phase-release283-*` count 5 at snapshot;
  `tmp/phase-release283` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- RELEASE282 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE282-AUDIT.md` PRESENT settled carried at snapshot (31986 B, 159 lines; script `scripts/test-release282.py` PRESENT 15180 B at snapshot;
  `logs/phase-release282-*` count 5 at snapshot;
  `tmp/phase-release282` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH215 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH215-AUDIT.md` PRESENT at inventory snapshot (79766 B, 219 lines; script `scripts/test-hangsynth215.py` PRESENT 11883 B at snapshot;
  `logs/phase-hangsynth215-*` count 5 at snapshot;
  `tmp/phase-hangsynth215` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH214 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH214-AUDIT.md` PRESENT settled carried at inventory snapshot (84021 B, 218 lines; script `scripts/test-hangsynth214.py` PRESENT 12325 B at snapshot;
  `logs/phase-hangsynth214-*` count 5 at snapshot;
  `tmp/phase-hangsynth214` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — `READINESS-CHAIN: PASS-L5` there as found at snapshot. Folds no gate flip.
- PITGATE55 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE55-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate55.py` ABSENT at snapshot;
  `logs/phase-pitgate55-*` count 0 at snapshot;
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — folds no gate flip.
- PITGATE56 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE56-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate56.py` ABSENT at snapshot;
  `logs/phase-pitgate56-*` count 0 at snapshot;
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — folds no gate flip.
- PITGATE57 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE57-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate57.py` ABSENT at snapshot;
  `logs/phase-pitgate57-*` count 0 at snapshot;
  `tmp/phase-pitgate57` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — folds no gate flip.
- PITGATE58 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE58-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate58.py` ABSENT at snapshot;
  `logs/phase-pitgate58-*` count 0 at snapshot;
  `tmp/phase-pitgate58` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — folds no gate flip.
- PUSH326 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH326-AUDIT.md` PRESENT at inventory snapshot (4706 B, 50 lines; script `scripts/test-push326.py` PRESENT 10626 B, 216 lines at snapshot; `PUSH325-AUDIT.md` PRESENT settled carried in HEAD-at-snapshot tree blob `7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10`);
  `logs/phase-push326-*` count 9 at snapshot;
  `tmp/phase-push326` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — HEAD actual governs via rev-parse (`ad03f8f35512296ef8025c33f94076ca59ab743a` token `ad03f8f3` at snapshot). Folds no gate flip.
- PUSH327 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH327-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push327.py` ABSENT at snapshot; `PUSH327-AUDIT.md` ABSENT at snapshot worktree, script PRESENT 10742 B at endprobe);
  `logs/phase-push327-*` count 5 at snapshot;
  `tmp/phase-push327` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`) — HEAD actual governs via rev-parse (`ad03f8f35512296ef8025c33f94076ca59ab743a` token `ad03f8f3` at snapshot; PUSH327 record commit successor recheck, may land). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS227). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS227). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS227 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS227 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS227. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS227 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `ad03f8f3` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE284 PRESENT at snapshot folds no photo; RELEASE283 PRESENT at snapshot folds no photo; RELEASE282 PRESENT settled carried folds no photo; HANGSYNTH215 PRESENT at snapshot folds no photo; HANGSYNTH214 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PITGATE58 ABSENT at snapshot folds no photo; PUSH326 PRESENT at snapshot folds no photo; PUSH327 ABSENT at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE284/RELEASE283/RELEASE282/HANGSYNTH215/HANGSYNTH214/PITGATE55/PITGATE56/PITGATE57/PITGATE58/PUSH326/PUSH327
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
   invented this lane. RELEASE284 PIT 389B rc2 there folds no dump; PITGATE55 PIT token absent there folds no dump; HANGSYNTH215 PRESENT at snapshot folds no dump; HANGSYNTH214 PRESENT settled carried folds no dump; PITGATE56 ABSENT at snapshot folds no dump; PITGATE57 ABSENT at snapshot folds no dump; PITGATE58 ABSENT at snapshot folds no dump; PUSH326 PRESENT at snapshot folds no dump; PUSH327 ABSENT at snapshot folds no dump; RELEASE283 PRESENT at snapshot folds no dump; RELEASE282 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE284 PRESENT at snapshot folds no supply change; HANGSYNTH215 PRESENT at snapshot folds no supply change; HANGSYNTH214 PRESENT settled carried folds no supply change; PITGATE55 ABSENT at snapshot folds no supply change; PITGATE56 ABSENT at snapshot folds no supply change; PITGATE57 ABSENT at snapshot folds no supply change; PITGATE58 ABSENT at snapshot folds no supply change; PUSH326 PRESENT at snapshot folds no supply change; PUSH327 ABSENT at snapshot folds no supply change.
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
   start `48422674432` margin `40980754432`, end `48410992640` margin
   `40969072640`, endprobe `48428761088` margin `40986841088`.
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS228 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS227 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS228 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS227 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS227 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE284 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS227,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH215 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE284 PRESENT at snapshot, carried). RELEASE284 PRESENT at snapshot, RELEASE283 PRESENT at snapshot, RELEASE282 PRESENT settled carried at snapshot, HANGSYNTH215 PRESENT at snapshot, HANGSYNTH214 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PITGATE58 ABSENT at snapshot, PUSH326 PRESENT at snapshot, PUSH327 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS227 live `48430174208`, margin `40988254208`;
  STATUS227 end `48483909632`, margin `41041989632`;
  STATUS227 endprobe `48432459776`, margin `40990539776`; STATUS227 endprobe-end `48431730688`, margin `40989810688` carried;
  STATUS226 live `48818118656`, margin `41376198656` carried;
  gate `7441920000`.
  delta STATUS228-start vs STATUS227-start `-7499776`, STATUS228-start vs STATUS227-end `-61235200`, STATUS228-start vs STATUS227-endprobe `-9785344`, STATUS228-start vs STATUS227-endprobe-end `-9056256`, STATUS228 within-lane end-vs-start `-11681792`, STATUS227 within-lane end-vs-start `53735424` carried.
  STATUS227 snapshot carried was 2026-12-12T14:09:15.506497+02:00 (end 2026-12-12T14:09:19.300631+02:00, endprobe 2026-12-12T14:09:59.953404+02:00, endprobe-end 2026-12-12T14:10:02.091126+02:00; STATUS226 snapshot carried was 2026-12-12T14:05:08.268978+02:00).
  (older carried values via STATUS227 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS228 inventory start:
  `DF_FREE 48422674432`, margin `40980754432` vs gate `7441920000` at 2026-12-12T14:13:10.436223+02:00
  snapshot (inventory log). `48422674432 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS227 start:
  `48422674432-48430174208=-7499776` free (delta token `-7499776`).
  Second snapshot at inventory end: `48410992640`, margin `40969072640`
  at 2026-12-12T14:13:12.111483+02:00,
  delta vs start `-11681792` (volatile within-lane, concurrent lanes),
  delta vs STATUS227 start `-19181568`. STATUS227 within-lane carried:
  end vs start `53735424`. Third reading endprobe: `48428761088`, margin `40986841088` at 2026-12-12T14:13:32.617302+02:00 (endprobe log, end 2026-12-12T14:13:34.619492+02:00 at `48406941696` margin `40965021696`), delta vs snapshot start `6086656`, delta vs snapshot-end `17768448`, within-endprobe `-21819392` — still PASS, same PASS verdict (concurrent activity between snapshot and endprobe folded no STATUS228 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS228
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS227→228 snapshot delta `-7499776` folds concurrent
  activity between STATUS227 snapshot and STATUS228 snapshot (tmp list
  at STATUS228 snapshot: `phase-assets306`, `phase-flash-pit.txt`,
  `phase-fuzz2`, `phase-push327`, `phase-status228`, `stockxbl`) plus volatile band; re-measure live before any build.
  Margin went from STATUS227 snapshot `40988254208` to `40980754432` — **watch gate `7441920000` prominently: PASS at STATUS228 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS228 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE284/HANGSYNTH215/PITGATE55/PITGATE56/PITGATE57/PITGATE58/PUSH326/PUSH327 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between STATUS228 snapshot and endprobe (HEAD unchanged, living-doc blobs unchanged), bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS228: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS228 snapshot are concurrent
  in-flight sibling scratch (`phase-assets306`, `phase-flash-pit.txt`,
  `phase-fuzz2`, `phase-push327`, `phase-status228`, `stockxbl`
  per inventory log), not the deleted trio; empty `phase-*`
  deletion is main-agent carried quoted, not re-derived here.

## Release gates (RELEASE284 PRESENT at snapshot / RELEASE283 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE284-AUDIT.md` PRESENT at snapshot (31704 B, 159 lines, script `scripts/test-release284.py` PRESENT 15186 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE283-AUDIT.md` PRESENT at snapshot (audit PRESENT 31837 B carried, script `scripts/test-release283.py` PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE282-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 31986 B carried, script `scripts/test-release282.py` PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH215-AUDIT.md` PRESENT at snapshot (audit PRESENT 79766 B, script PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH214-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 84021 B, script PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE55-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE56-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE57-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE58-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH326-AUDIT.md` PRESENT at snapshot (script PRESENT, audit PRESENT at snapshot, logs count 9, `tmp/phase-push326` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`PUSH327-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, audit ABSENT at snapshot, logs count 5 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS227-AUDIT.md` PRESENT at snapshot (audit PRESENT 61213 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`ad03f8f35512296ef8025c33f94076ca59ab743a`, subject quoted C1) nor HEAD-at-endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE284 PRESENT at snapshot nor
RELEASE283 PRESENT at snapshot nor
RELEASE282 PRESENT settled carried at snapshot nor
HANGSYNTH215 PRESENT at snapshot nor HANGSYNTH214 PRESENT settled carried at snapshot nor PITGATE55 ABSENT at snapshot nor PITGATE56 ABSENT at snapshot nor PITGATE57 ABSENT at snapshot nor PITGATE58 ABSENT at snapshot nor PUSH326 PRESENT at snapshot nor PUSH327 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status228.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `ad03f8f3` + short token `ad03f8f`
  + full SHA `ad03f8f35512296ef8025c33f94076ca59ab743a` as found, token form as found `ad03f8f3` + parent-at-snapshot token `9edaaec9` — token form as found `9edaaec9` — + short token `9edaaec` + full SHA
  `9edaaec91712d04cab09b27cff78703a10d0553f` + grandparent token `a0f01ec0` — token form as found `a0f01ec0` — + short token `a0f01ec` + full SHA `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 2` / `UNCHANGED: 11` carried at STATUS227),
  remote snapshot tokens
  (`ls-remote origin HEAD = ad03f8f35512296ef8025c33f94076ca59ab743a` == snapshot HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a`, `0 0`; endprobe same `0 0`),
  disk tokens `48422674432` / `40980754432` / `48410992640` / `40969072640` / `-11681792` / `-7499776` / `-9785344` / `-61235200` / `-9056256` /
  `48428761088` / `40986841088` / `6086656` / `48406941696` / `40965021696` / `-21819392` / `2026-12-12T14:13:32.617302+02:00` / `2026-12-12T14:13:34.619492+02:00` /
  `48430174208` / `40988254208` / `48483909632` / `41041989632` / `53735424` / `48432459776` / `40990539776` / `48431730688` / `40989810688` /
  `48818118656` / `41376198656` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 48422674432` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T14:13:10.436223+02:00` / `2026-12-12T14:13:12.111483+02:00` /
  `2026-12-12T14:09:15.506497+02:00` / `2026-12-12T14:09:19.300631+02:00` /
  `2026-12-12T14:09:59.953404+02:00` / `2026-12-12T14:10:02.091126+02:00` /
  `2026-12-12T14:05:08.268978+02:00`),
  named-source tokens per
  source file (STATUS227, RELEASE284, RELEASE283, RELEASE282 settled carried,
  HANGSYNTH215, HANGSYNTH214 settled carried,
  PUSH326 (in HEAD tree),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status227.py` PRESENT, `scripts/test-release284.py` PRESENT,
  `scripts/test-release283.py` PRESENT, `scripts/test-release282.py` PRESENT, `scripts/test-hangsynth215.py` PRESENT, `scripts/test-hangsynth214.py` PRESENT, `scripts/test-push326.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). PITGATE55 / PITGATE56 / PITGATE57 / PITGATE58 / PUSH327 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df printed snapshot-only + gate PASS/FAIL
  printed live as `DISK-GATE PASS` or `DISK-GATE FAIL` (not asserted, volatile); PIT gate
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
- Seed `--seed`: copies this audit to `tmp/phase-status228/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status228.py` rc0
  `RESULT PASS` (`logs/phase-status228-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status228.py --seed` rc1
  FAIL on flipped token (`logs/phase-status228-seed.log`).
- Cleanup: `tmp/phase-status228/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status228-pass-postclean.log`,
  `logs/phase-status228-cleanup.log`).
