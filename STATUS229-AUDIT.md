# STATUS229-AUDIT — status delta since STATUS228 (report only)

Lane STATUS229. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status229/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status229-*.log`. Harness:
`scripts/test-status229.py`.

**DISK-GATE PASS (prominent)**: live free `48994738176` ABOVE gate
`7441920000` by `41552818176` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS228 snapshot start was `48422674432`
margin `40980754432` PASS there; STATUS228 endprobe was `48428761088`
margin `40986841088` PASS there; STATUS229 start delta vs STATUS228
snapshot start `572063744`, vs STATUS228 endprobe `565977088`
(same PASS band; no STATUS229 deletion claimed). Trio (`phase-fd10` /
`phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS229 snapshot —
disk claim C7 below reflects LIVE df + `DELETED-BY-USER-ORDER` trio,
conditional reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size
`4194304`).

Inventory snapshot `logs/phase-status229-inventory.log`, snapshot
2026-12-12T14:20:12.238242+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T14:20:13.716767+02:00. Endprobe
`logs/phase-status229-endprobe.log` at 2026-12-12T14:20:36.679059+02:00
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
2026-12-12T14:20:38.121553+02:00. STATUS228 snapshot carried was
2026-12-12T14:13:10.436223+02:00, live disk `48422674432` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `b66290756450194eda76a20b304e438bd7e4caad`
  (full `b66290756450194eda76a20b304e438bd7e4caad`, HEADshort-as-found token `b6629075`,
  short token `b662907`, token form as found `b6629075`), parent-at-snapshot
  `5f56509ad26b4b964b2c033275e7c6a5131a844e` (token `5f56509a`, short token `5f56509` — token form as found `5f56509a`), grandparent-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` (token `ad03f8f3`, short token `ad03f8f` — token form as found `ad03f8f3`).
  HEAD at endprobe was commit `b66290756450194eda76a20b304e438bd7e4caad`
  (token form as found `b6629075`, short token `b662907`). Two commits landed
  between STATUS228 endprobe and STATUS229 snapshot (push327 record
  `5f56509ad26b4b964b2c033275e7c6a5131a844e`, then push328 record
  `b66290756450194eda76a20b304e438bd7e4caad`, parent is STATUS228 HEAD
  `ad03f8f35512296ef8025c33f94076ca59ab743a`), and none between
  STATUS229 inventory snapshot and STATUS229 endprobe (HEAD
  `b66290756450194eda76a20b304e438bd7e4caad` at both; brief-expected
  PUSH329 record may land — PUSH329 audit ABSENT from HEAD tree at snapshot and at endprobe, see below).
  HEAD subject at snapshot and at endprobe
  `work: push328 record, status228, release229, health255, assets242, tmpimage230`,
  12 files changed, 2333 insertions(+).
  Parent-at-snapshot subject
  `work: push327 record, status227, release228, health254, assets241, tmpimage229`,
  12 files changed, 2301 insertions(+).
  Grandparent-at-snapshot subject
  `work: push326 record, status226, release227, health253, assets240, tmpimage228`,
  12 files changed, 2287 insertions(+).
- `STATUS228-AUDIT.md` PRESENT at snapshot (65312 B, 522 lines; script
  `scripts/test-status228.py` PRESENT 16970 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status228` ABSENT = lane cleaned; PRESENT in HEAD-at-snapshot tree blob `a6aab6fa4c9693b45dc158f78e3d1b010942c2b8`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `48422674432` start / `48410992640` end / `48428761088` endprobe there.
- `RELEASE287-AUDIT.md` PRESENT at snapshot (32467 B, 158 lines; script `scripts/test-release287.py` PRESENT 15199 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release287` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (new since STATUS228 snapshot; folds no gate flip).
- `RELEASE286-AUDIT.md` PRESENT at snapshot (32496 B, 159 lines; script `scripts/test-release286.py` PRESENT 15292 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release286` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (new since STATUS228 snapshot; folds no gate flip).
- `RELEASE285-AUDIT.md` PRESENT at snapshot (32066 B, 159 lines; script `scripts/test-release285.py` PRESENT 15271 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release285` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (new since STATUS228 snapshot; folds no gate flip).
- `RELEASE284-AUDIT.md` PRESENT settled carried at snapshot worktree (31704 B, 159 lines; script `scripts/test-release284.py` PRESENT 15186 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release284` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `acpi/HANGSYNTH216-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-hangsynth216.py` ABSENT at snapshot worktree, logs count 1 at snapshot,
  `tmp/phase-hangsynth216` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot in-flight (audit PRESENT 89151 B, 224 lines at endprobe, script ABSENT at endprobe, tmp PRESENT at endprobe; folds no gate flip).
- `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot worktree (79766 B, 219 lines; script `scripts/test-hangsynth215.py` PRESENT 11883 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-hangsynth215` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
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
- `PUSH328-AUDIT.md` PRESENT at snapshot worktree (3892 B, 50 lines; script `scripts/test-push328.py` PRESENT 10254 B at snapshot worktree, logs count 4 at snapshot,
  `tmp/phase-push328` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree blob `227cd2762b2aa9aff3c0371f73e5a21eb8e9e71f`) —
  snapshot-or-absent PRESENT settled at snapshot (its record commit `b66290756450194eda76a20b304e438bd7e4caad` is HEAD-at-snapshot; folds no gate flip).
- `PUSH329-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push329.py` PRESENT 10582 B at snapshot worktree, logs count 4 at snapshot,
  `tmp/phase-push329` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot in-flight (audit PRESENT 4410 B, 50 lines at endprobe, script PRESENT 10582 B at endprobe, logs count 4 at endprobe, tmp ABSENT at endprobe; HEAD actual governs via `rev-parse` at endprobe; PUSH329 record commit successor recheck, may land; folds no gate flip).
- `PUSH327-AUDIT.md` PRESENT settled carried at snapshot worktree (4810 B, 50 lines; script `scripts/test-push327.py` PRESENT 10742 B at snapshot worktree, logs count 9 at snapshot,
  `tmp/phase-push327` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree blob `ba991a92c12b199dede332e08f5981acc76635aa`) —
  snapshot-or-absent PRESENT settled carried at snapshot (parent record; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS228 claim → current evidence token → verdict)

| # | STATUS228 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a` (token form as found `ad03f8f3`, short token `ad03f8f`); HEAD-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` (HEADshort-as-found token `ad03f8f3`, short token `ad03f8f` — token form as found `ad03f8f3`); parent-at-endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` (`STATUS228-AUDIT.md` C1) | HEAD at inventory snapshot short `b662907`, full `b66290756450194eda76a20b304e438bd7e4caad` (token form as found `b6629075`); HEAD at endprobe `b66290756450194eda76a20b304e438bd7e4caad` (token `b6629075`, short token `b662907` — token form as found `b6629075`), parent-at-snapshot `5f56509ad26b4b964b2c033275e7c6a5131a844e` (token `5f56509a`, short token `5f56509` — token form as found `5f56509a`), grandparent-at-snapshot `ad03f8f35512296ef8025c33f94076ca59ab743a` (token `ad03f8f3`, short token `ad03f8f` — token form as found `ad03f8f3`). Two commits landed between STATUS228 endprobe and STATUS229 snapshot (push327 record `5f56509ad26b4b964b2c033275e7c6a5131a844e`, push328 record HEAD `b66290756450194eda76a20b304e438bd7e4caad`), and none between STATUS229 snapshot and STATUS229 endprobe (HEAD `b66290756450194eda76a20b304e438bd7e4caad` at all STATUS229 readings). HEAD-at-snapshot subject (quoted): `work: push328 record, status228, release229, health255, assets242, tmpimage230`, 12 files changed, 2333 insertions(+). Parent-at-snapshot subject: `work: push327 record, status227, release228, health254, assets241, tmpimage229`, 12 files changed, 2301 insertions(+). Grandparent-at-snapshot subject: `work: push326 record, status226, release227, health253, assets240, tmpimage228`, 12 files changed, 2287 insertions(+). `STATUS228-AUDIT.md` PRESENT at snapshot; `RELEASE287-AUDIT.md` PRESENT at snapshot; `RELEASE286-AUDIT.md` PRESENT at snapshot; `RELEASE285-AUDIT.md` PRESENT at snapshot; `RELEASE284-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH216-AUDIT.md` ABSENT at snapshot; `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot; `PITGATE55-AUDIT.md` ABSENT at snapshot; `PITGATE56-AUDIT.md` ABSENT at snapshot; `PITGATE57-AUDIT.md` ABSENT at snapshot; `PITGATE58-AUDIT.md` ABSENT at snapshot; `PUSH328-AUDIT.md` PRESENT at snapshot; `PUSH329-AUDIT.md` ABSENT at snapshot; `PUSH327-AUDIT.md` PRESENT settled carried at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad` and at HEAD-at-endprobe `b66290756450194eda76a20b304e438bd7e4caad`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS228-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-332-gb662907`, at endprobe `v0.1.0-alpha-332-gb662907`; STATUS228 describe at endprobe `v0.1.0-alpha-330-gad03f8f` carried; STATUS228 describe at snapshot `v0.1.0-alpha-330-gad03f8f` carried; `v0.2.0-alpha-absent` (STATUS228 carried) | UNCHANGED |
| C3 | Remote equality at STATUS228 endprobe: `git ls-remote origin HEAD = ad03f8f35512296ef8025c33f94076ca59ab743a` == local HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` at STATUS228 endprobe (`STATUS228-AUDIT.md` C3) | Equality holds at snapshot and at endprobe: at snapshot `ls-remote origin HEAD = b66290756450194eda76a20b304e438bd7e4caad` == local HEAD full SHA `b66290756450194eda76a20b304e438bd7e4caad` at snapshot 2026-12-12T14:20:12.238242+02:00 (inventory log; `ls-remote` governs); at endprobe local HEAD `b66290756450194eda76a20b304e438bd7e4caad` and remote `b66290756450194eda76a20b304e438bd7e4caad` == local HEAD, `ls-remote origin HEAD = b66290756450194eda76a20b304e438bd7e4caad` — equality verdict UNCHANGED per STATUS228 precedent (remote/host equality fact unchanged at endprobe; PUSH329 audit ABSENT at endprobe HEAD tree (PUSH329 audit PRESENT 4410 B at endprobe worktree, script PRESENT 10582 B, tmp ABSENT at endprobe, absent from HEAD-at-endprobe tree), see §Git). PUSH329 record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS228-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE287 PRESENT at snapshot folds no photo; RELEASE286 PRESENT at snapshot folds no photo; RELEASE285 PRESENT at snapshot folds no photo; RELEASE284 PRESENT settled carried folds no photo; HANGSYNTH216 ABSENT at snapshot folds no photo; HANGSYNTH215 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PITGATE58 ABSENT at snapshot folds no photo; PUSH328 PRESENT at snapshot folds no photo; PUSH329 ABSENT at snapshot folds no photo; PUSH327 PRESENT settled carried folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS228-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS228; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS228-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `48422674432` margin `40980754432` vs gate `7441920000`, start `48422674432` end `48410992640`, within-lane `-11681792`; **DISK-GATE PASS** there (`STATUS228-AUDIT.md` C7) | STATUS229 live `48994738176` margin `41552818176` at 2026-12-12T14:20:12.238242+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `48994738176` ABOVE gate `7441920000` by `41552818176`** — gate PASS held on LIVE df (PASS at STATUS228 snapshot and at STATUS228 endprobe carried, PASS again at STATUS229 snapshot). STATUS228 `48422674432` / `40980754432` start and `48410992640` / `40969072640` end carried; delta `572063744` vs STATUS228 start (start-vs-start form), delta `565977088` vs STATUS228 endprobe `48428761088` (volatile same-band form). End `49008934912` margin `41567014912`, within-lane `14196736`. Endprobe `48999280640` margin `41557360640` at 2026-12-12T14:20:36.679059+02:00 (endprobe log; §Disk), delta vs snapshot start `4542464`, still above gate (concurrent activity between snapshot and endprobe; no STATUS229 deletion claimed). Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS229 snapshot (start, end above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS228-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad` and at HEAD-at-endprobe `b66290756450194eda76a20b304e438bd7e4caad` identical to STATUS228 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS228 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE287 PRESENT at snapshot folds no flash GO; HANGSYNTH216 ABSENT at snapshot folds no flash GO; PITGATE55 ABSENT at snapshot folds no flash GO; PITGATE56 ABSENT at snapshot folds no flash GO; PITGATE57 ABSENT at snapshot folds no flash GO; PITGATE58 ABSENT at snapshot folds no flash GO; PUSH328 PRESENT at snapshot folds no flash GO; PUSH329 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS228-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `b66290756450194eda76a20b304e438bd7e4caad` (no new bundle for PHONE-READY, §Git); RELEASE287 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH216 ABSENT at snapshot supplies no U-gap reopening; PITGATE55 ABSENT at snapshot supplies no U-gap reopening; PITGATE56 ABSENT at snapshot supplies no U-gap reopening; PITGATE57 ABSENT at snapshot supplies no U-gap reopening; PITGATE58 ABSENT at snapshot supplies no U-gap reopening; PUSH328 PRESENT at snapshot supplies no U-gap reopening; PUSH329 ABSENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS228-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE287 PRESENT at snapshot supplies none; HANGSYNTH216 ABSENT at snapshot supplies none; PITGATE55 ABSENT at snapshot supplies none; PITGATE56 ABSENT at snapshot supplies none; PITGATE57 ABSENT at snapshot supplies none; PITGATE58 ABSENT at snapshot supplies none; PUSH328 PRESENT at snapshot supplies none; PUSH329 ABSENT at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE284-AUDIT.md` sibling snapshot-or-absent in STATUS228 was `RELEASE284-AUDIT.md` PRESENT at STATUS228 snapshot (§Git form carried) (`STATUS228-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE287-AUDIT.md` PRESENT at snapshot (32467 B, 158 lines, script `scripts/test-release287.py` PRESENT 15199 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE286-AUDIT.md` PRESENT at snapshot folds none. `RELEASE285-AUDIT.md` PRESENT at snapshot folds none. `RELEASE284-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH216-AUDIT.md` ABSENT at snapshot folds none. `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot folds none. `PITGATE55-AUDIT.md` ABSENT at snapshot folds none. `PITGATE56-AUDIT.md` ABSENT at snapshot folds none. `PITGATE57-AUDIT.md` ABSENT at snapshot folds none. `PITGATE58-AUDIT.md` ABSENT at snapshot folds none. `PUSH328-AUDIT.md` PRESENT at snapshot folds none. `PUSH329-AUDIT.md` ABSENT at snapshot folds none. `PUSH327-AUDIT.md` PRESENT settled carried at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS228-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS228 carried + live readlink this lane). No fetch verdict since STATUS228 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS228-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE287 PRESENT at snapshot. RELEASE286 PRESENT at snapshot folds no chain flip; RELEASE285 PRESENT at snapshot folds no chain flip; RELEASE284 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH216 ABSENT at snapshot folds no chain flip; HANGSYNTH214 PRESENT settled carried at snapshot folds no chain flip; PITGATE55 ABSENT at snapshot folds no chain flip; PITGATE56 ABSENT at snapshot folds no chain flip; PITGATE57 ABSENT at snapshot folds no chain flip; PITGATE58 ABSENT at snapshot folds no chain flip; PUSH328 PRESENT at snapshot folds no chain flip; PUSH329 ABSENT at snapshot folds no chain flip; PUSH327 PRESENT settled carried at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS228 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS228) stands; RELEASE287 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH215 PRESENT settled carried at snapshot
the same `PASS-L5` fact. RELEASE287 PRESENT at snapshot,
RELEASE286 PRESENT at snapshot, RELEASE285 PRESENT at snapshot, RELEASE284 PRESENT settled carried at snapshot, HANGSYNTH216 ABSENT at snapshot, HANGSYNTH215 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PITGATE58 ABSENT at snapshot, PUSH328 PRESENT at snapshot, PUSH329 ABSENT at snapshot, PUSH327 PRESENT settled carried at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS228 snapshot (2026-12-12T14:13:10.436223+02:00, HEAD endprobe `ad03f8f35512296ef8025c33f94076ca59ab743a`):
`STATUS228-AUDIT.md` PRESENT at snapshot (65312 B, 522 lines; script PRESENT 16970 B worktree, logs count 6, tmp ABSENT;
PRESENT in HEAD-at-snapshot tree blob `a6aab6fa4c9693b45dc158f78e3d1b010942c2b8`; `CLAIMS: 13`, `CHANGED: 2` there, disk `48422674432` start / `48410992640` end there);
`RELEASE287-AUDIT.md` PRESENT at snapshot (32467 B, 158 lines; script PRESENT 15199 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip; new since STATUS228 snapshot);
`RELEASE286-AUDIT.md` PRESENT at snapshot (32496 B, 159 lines; script PRESENT 15292 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip; new since STATUS228 snapshot);
`RELEASE285-AUDIT.md` PRESENT at snapshot (32066 B, 159 lines; script PRESENT 15271 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip; new since STATUS228 snapshot);
`RELEASE284-AUDIT.md` PRESENT settled carried at snapshot (31704 B, 159 lines; script PRESENT 15186 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH216-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` lineage carried; folds no gate flip; new in-flight since STATUS228 snapshot);
`acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot (79766 B, 219 lines, script PRESENT 11883 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE55-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE56-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE57-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE58-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH328-AUDIT.md` PRESENT at snapshot (audit PRESENT 3892 B, 50 lines, script PRESENT 10254 B at snapshot, logs count 4, tmp ABSENT at snapshot;
PRESENT in HEAD-at-snapshot tree blob `227cd2762b2aa9aff3c0371f73e5a21eb8e9e71f`; record commit `b66290756450194eda76a20b304e438bd7e4caad` is HEAD-at-snapshot; folds no gate flip);
`PUSH329-AUDIT.md` ABSENT at snapshot (audit ABSENT, script PRESENT 10582 B at snapshot, logs count 4, tmp PRESENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH329 audit successor recheck — HEAD at snapshot is push328 record `b66290756450194eda76a20b304e438bd7e4caad`; folds no gate flip);
`PUSH327-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 4810 B, 50 lines, script PRESENT 10742 B at snapshot, logs count 9, tmp ABSENT at snapshot;
PRESENT in HEAD-at-snapshot tree blob `ba991a92c12b199dede332e08f5981acc76635aa`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `PUSH329-AUDIT.md` PRESENT at endprobe worktree (4410 B, 50 lines, script `scripts/test-push329.py` PRESENT 10582 B at endprobe, tmp ABSENT at endprobe; absent from HEAD-at-endprobe tree) — PUSH329 record commit successor recheck, may land; `acpi/HANGSYNTH216-AUDIT.md` PRESENT at endprobe worktree (89151 B, 224 lines, script ABSENT at endprobe, tmp PRESENT at endprobe); `STATUS228-AUDIT.md` PRESENT settled at endprobe (65312 B, script PRESENT 16970 B, logs count 6, tmp ABSENT); `RELEASE287-AUDIT.md` PRESENT settled at endprobe (32467 B, script PRESENT 15199 B, logs count 5, tmp ABSENT); `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled at endprobe (79766 B, script PRESENT 11883 B, logs count 5, tmp ABSENT); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE58-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PUSH328-AUDIT.md` PRESENT in HEAD-at-endprobe tree (3892 B, script PRESENT 10254 B, logs count 4, tmp ABSENT); folds no gate flip.
Two commits landed between STATUS228 endprobe and STATUS229 snapshot (HEAD `ad03f8f35512296ef8025c33f94076ca59ab743a` → `5f56509ad26b4b964b2c033275e7c6a5131a844e` → `b66290756450194eda76a20b304e438bd7e4caad`), and none between STATUS229 snapshot and STATUS229 endprobe (HEAD `b66290756450194eda76a20b304e438bd7e4caad` at both),
remote == HEAD at snapshot and at endprobe (remote at snapshot `b66290756450194eda76a20b304e438bd7e4caad` == local via `ls-remote`; remote at endprobe `b66290756450194eda76a20b304e438bd7e4caad` == local via `ls-remote`, C3 verdict UNCHANGED at endprobe form `b6629075` at endprobe),
and disk values moved STATUS228→229 PASS→PASS on LIVE df (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE287-present folds none; RELEASE286-present folds none; RELEASE285-present folds none; RELEASE284-settled folds none; HANGSYNTH216-absent folds none; HANGSYNTH215-settled folds none; PITGATE55-absent folds none; PITGATE56-absent folds none; PITGATE57-absent folds none; PITGATE58-absent folds none; PUSH328-present folds none; PUSH329-absent folds none; PUSH327-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `b66290756450194eda76a20b304e438bd7e4caad` (token `b6629075`, short token `b662907`, subject `work: push328 record, status228, release229, health255, assets242, tmpimage230`); `5f56509ad26b4b964b2c033275e7c6a5131a844e` (token `5f56509a`, short token `5f56509`, subject `work: push327 record, status227, release228, health254, assets241, tmpimage229`); `ad03f8f35512296ef8025c33f94076ca59ab743a` (token `ad03f8f3`, short token `ad03f8f`, subject `work: push326 record, status226, release227, health253, assets240, tmpimage228`) — token form as found `b6629075` for HEAD-at-snapshot, `5f56509a` for parent-at-snapshot, `ad03f8f3` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push328 record, status228, release229, health255, assets242, tmpimage230`.
  Bundle = ASSETS242/HEALTH255/PUSH328/RELEASE229/STATUS228/TMPIMAGE230 audits + scripts (12 files changed, 2333 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS228-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS229-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS229 successor).
  HEAD-at-endprobe bundle = same bundle (12 files changed, 2333 insertions(+)) (endprobe `show --stat` at endprobe HEAD `b66290756450194eda76a20b304e438bd7e4caad`; parent-at-endprobe bundle push327 = 12 files changed, 2301 insertions(+); grandparent-at-snapshot bundle push326 = 12 files changed, 2287 insertions(+)).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `b66290756450194eda76a20b304e438bd7e4caad` (token `b6629075`, short token `b662907` — token form as found `b6629075`), subject `work: push328 record, status228, release229, health255, assets242, tmpimage230`, 12 files changed, 2333 insertions(+); no commit landed between STATUS229 snapshot and STATUS229 endprobe (HEAD `b66290756450194eda76a20b304e438bd7e4caad` at snapshot and at endprobe, PUSH329 record not yet landed); describe at endprobe `v0.1.0-alpha-332-gb662907`; `PUSH329-AUDIT.md` PRESENT at endprobe worktree (4410 B, 50 lines, script `scripts/test-push329.py` PRESENT 10582 B at endprobe, tmp ABSENT at endprobe, absent from HEAD-at-endprobe tree); `acpi/HANGSYNTH216-AUDIT.md` PRESENT at endprobe worktree (89151 B, 224 lines, script ABSENT at endprobe, tmp PRESENT at endprobe); `RELEASE287-AUDIT.md` PRESENT settled at endprobe (32467 B, 158 lines, script PRESENT 15199 B, logs count 5, tmp ABSENT at endprobe); `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled at endprobe (79766 B, 219 lines, script PRESENT 11883 B, logs count 5, tmp ABSENT at endprobe); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE58-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE287-AUDIT.md` /
  `acpi/HANGSYNTH216-AUDIT.md` /
  `PUSH329-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS228-AUDIT.md` PRESENT in HEAD-at-snapshot tree and `PUSH328-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `227cd2762b2aa9aff3c0371f73e5a21eb8e9e71f` (3892 B, 50 lines, script `scripts/test-push328.py` PRESENT 10254 B) per `ls-tree`, not bundle-folded claims here. `PUSH328-AUDIT.md` PRESENT in HEAD tree; `PUSH329-AUDIT.md` absent from HEAD-at-snapshot tree (PUSH328 worktree PRESENT, tree PRESENT; PUSH329 worktree ABSENT in-flight, tree ABSENT).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS228 headline HEAD-at-endprobe was `ad03f8f35512296ef8025c33f94076ca59ab743a`
  — HEAD advanced by two (push327 record, push328 record) since STATUS228 endprobe (C1 CHANGED; two commits landed between STATUS228 endprobe and STATUS229 snapshot, none between STATUS229 snapshot and STATUS229 endprobe). Brief-expected PUSH329 record may land; HEAD actual governs via `rev-parse HEAD` at snapshot and at endprobe: HEAD at inventory snapshot `b66290756450194eda76a20b304e438bd7e4caad` token `b6629075`, HEAD at endprobe `b66290756450194eda76a20b304e438bd7e4caad` token `b6629075`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = b66290756450194eda76a20b304e438bd7e4caad` == local HEAD full SHA `b66290756450194eda76a20b304e438bd7e4caad` (inventory log, `ls-remote` governs); at endprobe local HEAD `b66290756450194eda76a20b304e438bd7e4caad` and remote `b66290756450194eda76a20b304e438bd7e4caad` == local HEAD, `ls-remote origin HEAD = b66290756450194eda76a20b304e438bd7e4caad` (endprobe log, equality, not transient at endprobe; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `b6629075` at snapshot / `b6629075` at endprobe; PUSH329 record not yet landed at endprobe).
- STATUS228 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS228-AUDIT.md` PRESENT at snapshot (65312 B, 522 lines; script `scripts/test-status228.py` PRESENT 16970 B at snapshot worktree;
  `logs/phase-status228-*` count 6 at snapshot;
  `tmp/phase-status228` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `48422674432` start there. Folds no gate flip.
- RELEASE287 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE287-AUDIT.md` PRESENT at snapshot (32467 B, 158 lines; script `scripts/test-release287.py` PRESENT 15199 B at snapshot;
  `logs/phase-release287-*` count 5 at snapshot;
  `tmp/phase-release287` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE286 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE286-AUDIT.md` PRESENT at snapshot (32496 B, 159 lines; script `scripts/test-release286.py` PRESENT 15292 B at snapshot;
  `logs/phase-release286-*` count 6 at snapshot;
  `tmp/phase-release286` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- RELEASE285 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE285-AUDIT.md` PRESENT at snapshot (32066 B, 159 lines; script `scripts/test-release285.py` PRESENT 15271 B at snapshot;
  `logs/phase-release285-*` count 5 at snapshot;
  `tmp/phase-release285` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- RELEASE284 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE284-AUDIT.md` PRESENT settled carried at snapshot (31704 B, 159 lines; script `scripts/test-release284.py` PRESENT 15186 B at snapshot;
  `logs/phase-release284-*` count 5 at snapshot;
  `tmp/phase-release284` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH216 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH216-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-hangsynth216.py` ABSENT at snapshot; `acpi/HANGSYNTH216-AUDIT.md` PRESENT 89151 B at endprobe);
  `logs/phase-hangsynth216-*` count 1 at snapshot;
  `tmp/phase-hangsynth216` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — folds no gate flip.
- HANGSYNTH215 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at inventory snapshot (79766 B, 219 lines; script `scripts/test-hangsynth215.py` PRESENT 11883 B at snapshot;
  `logs/phase-hangsynth215-*` count 5 at snapshot;
  `tmp/phase-hangsynth215` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — `READINESS-CHAIN: PASS-L5` there as found at snapshot. Folds no gate flip.
- PITGATE55 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE55-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate55.py` ABSENT at snapshot;
  `logs/phase-pitgate55-*` count 0 at snapshot;
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — folds no gate flip.
- PITGATE56 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE56-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate56.py` ABSENT at snapshot;
  `logs/phase-pitgate56-*` count 0 at snapshot;
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — folds no gate flip.
- PITGATE57 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE57-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate57.py` ABSENT at snapshot;
  `logs/phase-pitgate57-*` count 0 at snapshot;
  `tmp/phase-pitgate57` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — folds no gate flip.
- PITGATE58 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE58-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate58.py` ABSENT at snapshot;
  `logs/phase-pitgate58-*` count 0 at snapshot;
  `tmp/phase-pitgate58` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — folds no gate flip.
- PUSH328 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH328-AUDIT.md` PRESENT at inventory snapshot (3892 B, 50 lines; script `scripts/test-push328.py` PRESENT 10254 B at snapshot; `PUSH327-AUDIT.md` PRESENT settled carried in HEAD-at-snapshot tree blob `ba991a92c12b199dede332e08f5981acc76635aa`);
  `logs/phase-push328-*` count 4 at snapshot;
  `tmp/phase-push328` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — HEAD actual governs via rev-parse (`b66290756450194eda76a20b304e438bd7e4caad` token `b6629075` at snapshot). Folds no gate flip.
- PUSH329 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH329-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push329.py` PRESENT 10582 B at snapshot; `PUSH329-AUDIT.md` PRESENT 4410 B at endprobe);
  `logs/phase-push329-*` count 4 at snapshot;
  `tmp/phase-push329` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — HEAD actual governs via rev-parse (`b66290756450194eda76a20b304e438bd7e4caad` token `b6629075` at snapshot; PUSH329 record commit successor recheck, may land). Folds no gate flip.
- PUSH327 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PUSH327-AUDIT.md` PRESENT settled carried at inventory snapshot (4810 B, 50 lines; script `scripts/test-push327.py` PRESENT 10742 B at snapshot;
  `logs/phase-push327-*` count 9 at snapshot;
  `tmp/phase-push327` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `b66290756450194eda76a20b304e438bd7e4caad`) — folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS228). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS228). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS228 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `b66290756450194eda76a20b304e438bd7e4caad`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS228 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS228. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS228 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `b6629075` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE287 PRESENT at snapshot folds no photo; RELEASE286 PRESENT at snapshot folds no photo; RELEASE285 PRESENT at snapshot folds no photo; RELEASE284 PRESENT settled carried folds no photo; HANGSYNTH216 ABSENT at snapshot folds no photo; HANGSYNTH215 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PITGATE58 ABSENT at snapshot folds no photo; PUSH328 PRESENT at snapshot folds no photo; PUSH329 ABSENT at snapshot folds no photo; PUSH327 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE287/RELEASE286/RELEASE285/RELEASE284/HANGSYNTH216/HANGSYNTH215/PITGATE55/PITGATE56/PITGATE57/PITGATE58/PUSH328/PUSH329/PUSH327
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
   invented this lane. RELEASE287 PIT 389B rc2 there folds no dump; PITGATE55 PIT token absent there folds no dump; HANGSYNTH216 ABSENT at snapshot folds no dump; HANGSYNTH215 PRESENT settled carried folds no dump; PITGATE56 ABSENT at snapshot folds no dump; PITGATE57 ABSENT at snapshot folds no dump; PITGATE58 ABSENT at snapshot folds no dump; PUSH328 PRESENT at snapshot folds no dump; PUSH329 ABSENT at snapshot folds no dump; RELEASE286 PRESENT at snapshot folds no dump; RELEASE285 PRESENT at snapshot folds no dump; RELEASE284 PRESENT settled carried at snapshot folds no dump; PUSH327 PRESENT settled carried folds no dump.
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
   RELEASE287 PRESENT at snapshot folds no supply change; HANGSYNTH216 ABSENT at snapshot folds no supply change; HANGSYNTH215 PRESENT settled carried folds no supply change; PITGATE55 ABSENT at snapshot folds no supply change; PITGATE56 ABSENT at snapshot folds no supply change; PITGATE57 ABSENT at snapshot folds no supply change; PITGATE58 ABSENT at snapshot folds no supply change; PUSH328 PRESENT at snapshot folds no supply change; PUSH329 ABSENT at snapshot folds no supply change; PUSH327 PRESENT settled carried folds no supply change.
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
   start `48994738176` margin `41552818176`, end `49008934912` margin
   `41567014912`, endprobe `48999280640` margin `41557360640`.
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS229 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS228 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS229 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS228 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS228 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE287 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS228,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH215 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE287 PRESENT at snapshot, carried). RELEASE287 PRESENT at snapshot, RELEASE286 PRESENT at snapshot, RELEASE285 PRESENT at snapshot, RELEASE284 PRESENT settled carried at snapshot, HANGSYNTH216 ABSENT at snapshot, HANGSYNTH215 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PITGATE58 ABSENT at snapshot, PUSH328 PRESENT at snapshot, PUSH329 ABSENT at snapshot, PUSH327 PRESENT settled carried at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS228 live `48422674432`, margin `40980754432`;
  STATUS228 end `48410992640`, margin `40969072640`;
  STATUS228 endprobe `48428761088`, margin `40986841088`; STATUS228 endprobe-end `48406941696`, margin `40965021696` carried;
  STATUS227 live `48430174208`, margin `40988254208` carried;
  gate `7441920000`.
  delta STATUS229-start vs STATUS228-start `572063744`, STATUS229-start vs STATUS228-end `583745536`, STATUS229-start vs STATUS228-endprobe `565977088`, STATUS229-start vs STATUS228-endprobe-end `587796480`, STATUS229 within-lane end-vs-start `14196736`, STATUS228 within-lane end-vs-start `-11681792` carried.
  STATUS228 snapshot carried was 2026-12-12T14:13:10.436223+02:00 (end 2026-12-12T14:13:12.111483+02:00, endprobe 2026-12-12T14:13:32.617302+02:00, endprobe-end 2026-12-12T14:13:34.619492+02:00; STATUS227 snapshot carried was 2026-12-12T14:09:15.506497+02:00).
  (older carried values via STATUS228 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS229 inventory start:
  `DF_FREE 48994738176`, margin `41552818176` vs gate `7441920000` at 2026-12-12T14:20:12.238242+02:00
  snapshot (inventory log). `48994738176 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS228 start:
  `48994738176-48422674432=572063744` free (delta token `572063744`).
  Second snapshot at inventory end: `49008934912`, margin `41567014912`
  at 2026-12-12T14:20:13.716767+02:00,
  delta vs start `14196736` (volatile within-lane, concurrent lanes),
  delta vs STATUS228 start `586260480`. STATUS228 within-lane carried:
  end vs start `-11681792`. Third reading endprobe: `48999280640`, margin `41557360640` at 2026-12-12T14:20:36.679059+02:00 (endprobe log, end 2026-12-12T14:20:38.121553+02:00 at `48999038976` margin `41557036976`), delta vs snapshot start `4542464`, delta vs snapshot-end `-9654272`, within-endprobe `-241664` — still PASS, same PASS verdict (concurrent activity between snapshot and endprobe folded no STATUS229 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS229
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS228→229 snapshot delta `572063744` folds concurrent
  activity between STATUS228 snapshot and STATUS229 snapshot (tmp list
  at STATUS229 snapshot: `phase-assets308`, `phase-flash-pit.txt`,
  `phase-hangsynth216`, `phase-health294`, `phase-push329`,
  `phase-status229`, `phase-tmpimage327`, `stockxbl`) plus volatile band; re-measure live before any build.
  Margin went from STATUS228 snapshot `40980754432` to `41552818176` — **watch gate `7441920000` prominently: PASS at STATUS229 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS229 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE287/HANGSYNTH216/PITGATE55/PITGATE56/PITGATE57/PITGATE58/PUSH328/PUSH329 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between STATUS229 snapshot and endprobe (HEAD unchanged, living-doc blobs unchanged), bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS229: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS229 snapshot are concurrent
  in-flight sibling scratch (`phase-assets308`, `phase-flash-pit.txt`,
  `phase-hangsynth216`, `phase-health294`, `phase-push329`,
  `phase-status229`, `phase-tmpimage327`, `stockxbl`
  per inventory log), not the deleted trio; empty `phase-*`
  deletion is main-agent carried quoted, not re-derived here.

## Release gates (RELEASE287 PRESENT at snapshot / RELEASE286 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE287-AUDIT.md` PRESENT at snapshot (32467 B, 158 lines, script `scripts/test-release287.py` PRESENT 15199 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE286-AUDIT.md` PRESENT at snapshot (audit PRESENT 32496 B carried, script `scripts/test-release286.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE285-AUDIT.md` PRESENT at snapshot (audit PRESENT 32066 B carried, script `scripts/test-release285.py` PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE284-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 31704 B carried, script `scripts/test-release284.py` PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH216-AUDIT.md` ABSENT at snapshot (audit ABSENT at snapshot, PRESENT 89151 B at endprobe, script ABSENT at snapshot and at endprobe, logs count 1, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH215-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 79766 B, script PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` there) folds none.
`PITGATE55-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE56-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE57-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE58-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH328-AUDIT.md` PRESENT at snapshot (script PRESENT, audit PRESENT at snapshot, logs count 4, `tmp/phase-push328` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`PUSH329-AUDIT.md` ABSENT at snapshot (script PRESENT at snapshot, audit ABSENT at snapshot, PRESENT 4410 B at endprobe, logs count 4 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH327-AUDIT.md` PRESENT settled carried at snapshot (script PRESENT, audit PRESENT at snapshot, logs count 9, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree for PUSH329 only) folds none.
`STATUS228-AUDIT.md` PRESENT at snapshot (audit PRESENT 65312 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`b66290756450194eda76a20b304e438bd7e4caad`, subject quoted C1) nor HEAD-at-endprobe `b66290756450194eda76a20b304e438bd7e4caad` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE287 PRESENT at snapshot nor
RELEASE286 PRESENT at snapshot nor
RELEASE285 PRESENT at snapshot nor
RELEASE284 PRESENT settled carried at snapshot nor
HANGSYNTH216 ABSENT at snapshot nor HANGSYNTH215 PRESENT settled carried at snapshot nor PITGATE55 ABSENT at snapshot nor PITGATE56 ABSENT at snapshot nor PITGATE57 ABSENT at snapshot nor PITGATE58 ABSENT at snapshot nor PUSH328 PRESENT at snapshot nor PUSH329 ABSENT at snapshot nor PUSH327 PRESENT settled carried at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status229.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `b6629075` + short token `b662907`
  + full SHA `b66290756450194eda76a20b304e438bd7e4caad` as found, token form as found `b6629075` + parent-at-snapshot token `5f56509a` — token form as found `5f56509a` — + short token `5f56509` + full SHA
  `5f56509ad26b4b964b2c033275e7c6a5131a844e` + grandparent token `ad03f8f3` — token form as found `ad03f8f3` — + short token `ad03f8f` + full SHA `ad03f8f35512296ef8025c33f94076ca59ab743a`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 2` / `UNCHANGED: 11` carried at STATUS228),
  remote snapshot tokens
  (`ls-remote origin HEAD = b66290756450194eda76a20b304e438bd7e4caad` == snapshot HEAD `b66290756450194eda76a20b304e438bd7e4caad`; endprobe same),
  disk tokens `48994738176` / `41552818176` / `49008934912` / `41567014912` / `14196736` / `572063744` / `565977088` / `583745536` / `587796480` / `-11681792` / `586260480` / `-9654272` / `-241664` /
  `48999280640` / `41557360640` / `48999038976` / `41557036976` / `4542464` / `2026-12-12T14:20:36.679059+02:00` / `2026-12-12T14:20:38.121553+02:00` /
  `48422674432` / `40980754432` / `48410992640` / `40969072640` / `48428761088` / `40986841088` / `48406941696` / `40965021696` / `48430174208` / `40988254208` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 48994738176` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T14:20:12.238242+02:00` / `2026-12-12T14:20:13.716767+02:00` /
  `2026-12-12T14:13:10.436223+02:00` / `2026-12-12T14:13:12.111483+02:00` /
  `2026-12-12T14:13:32.617302+02:00` / `2026-12-12T14:13:34.619492+02:00` /
  `2026-12-12T14:09:15.506497+02:00`),
  named-source tokens per
  source file (STATUS228, RELEASE287, RELEASE286, RELEASE285, RELEASE284 settled carried,
  HANGSYNTH215 settled carried,
  PUSH328 (in HEAD tree), PUSH327 settled carried,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status228.py` PRESENT, `scripts/test-release287.py` PRESENT,
  `scripts/test-release286.py` PRESENT, `scripts/test-release285.py` PRESENT, `scripts/test-release284.py` PRESENT, `scripts/test-hangsynth215.py` PRESENT, `scripts/test-push328.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). PITGATE55 / PITGATE56 / PITGATE57 / PITGATE58 / HANGSYNTH216 / PUSH329 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status229/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status229.py` rc0
  `RESULT PASS` (`logs/phase-status229-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status229.py --seed` rc1
  FAIL on flipped token (`logs/phase-status229-seed.log`).
- Cleanup: `tmp/phase-status229/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status229-pass-postclean.log`,
  `logs/phase-status229-cleanup.log`).
