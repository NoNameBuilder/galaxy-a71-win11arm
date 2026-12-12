# STATUS227-AUDIT — status delta since STATUS226 (report only)

Lane STATUS227. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status227/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status227-*.log`. Harness:
`scripts/test-status227.py`.

**DISK-GATE PASS (prominent)**: live free `48430174208` ABOVE gate
`7441920000` by `40988254208` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS226 snapshot start was `48818118656`
margin `41376198656` PASS there; STATUS226 endprobe was `48799387648`
margin `41357467648` PASS there; STATUS227 start delta vs STATUS226
snapshot start `-387944448`, vs STATUS226 endprobe `-369213440`
(same PASS band; no STATUS227 deletion claimed). Trio (`phase-fd10` /
`phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS227 snapshot —
disk claim C7 below reflects LIVE df + `DELETED-BY-USER-ORDER` trio,
conditional reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size
`4194304`).

Inventory snapshot `logs/phase-status227-inventory.log`, snapshot
2026-12-12T14:09:15.506497+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T14:09:19.300631+02:00. Endprobe
`logs/phase-status227-endprobe.log` at 2026-12-12T14:09:59.953404+02:00
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
2026-12-12T14:10:02.091126+02:00. STATUS226 snapshot carried was
2026-12-12T14:05:08.268978+02:00, live disk `48818118656` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `9edaaec91712d04cab09b27cff78703a10d0553f`
  (full `9edaaec91712d04cab09b27cff78703a10d0553f`, HEADshort-as-found token `9edaaec9`,
  short token `9edaaec`, token form as found `9edaaec9`), parent-at-snapshot
  `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec` — token form as found `a0f01ec0`).
  HEAD at endprobe was commit `9edaaec91712d04cab09b27cff78703a10d0553f`
  (token form as found `9edaaec9`, short token `9edaaec`). One commit landed
  between STATUS226 endprobe and STATUS227 snapshot (push325 record
  `9edaaec91712d04cab09b27cff78703a10d0553f`, parent is STATUS226 HEAD
  `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`), and none between
  STATUS227 inventory snapshot and STATUS227 endprobe (HEAD
  `9edaaec91712d04cab09b27cff78703a10d0553f` at both; brief-expected
  PUSH326 start is HEAD actual as found governs via `rev-parse`; PUSH326 may land — PUSH326 audit absent from HEAD tree at snapshot and at endprobe, see below).
  HEAD subject at snapshot and at endprobe
  `work: push325 record, status225, release226, health252, assets239, tmpimage227`,
  12 files changed, 2295 insertions(+).
  Parent-at-snapshot subject
  `work: push324 record, status224, release225, health251, assets238, tmpimage226`,
  13 files changed, 2319 insertions(+), 10 deletions(-).
- `STATUS226-AUDIT.md` PRESENT at snapshot worktree (61186 B, 492 lines; script
  `scripts/test-status226.py` PRESENT 16654 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status226` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `48818118656` start / `48808587264` end / `48799387648` endprobe there.
- `RELEASE282-AUDIT.md` PRESENT at snapshot worktree (31986 B, 159 lines; script `scripts/test-release282.py` PRESENT 15180 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release282` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (new since STATUS226 snapshot; folds no gate flip).
- `RELEASE281-AUDIT.md` PRESENT settled carried at snapshot worktree (32648 B, 159 lines; script `scripts/test-release281.py` PRESENT 15124 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release281` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot worktree (84021 B, 218 lines; script `scripts/test-hangsynth214.py` PRESENT 12325 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-hangsynth214` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (new since STATUS226 snapshot; folds no gate flip).
- `acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried at snapshot worktree (85860 B, 237 lines; script `scripts/test-hangsynth213.py` PRESENT 11684 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-hangsynth213` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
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
- `PUSH325-AUDIT.md` PRESENT at snapshot worktree (5492 B, 51 lines; script `scripts/test-push325.py` PRESENT 11047 B at snapshot worktree, logs count 10 at snapshot,
  `tmp/phase-push325` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree blob `7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10`) —
  snapshot-or-absent PRESENT settled at snapshot (was ABSENT at STATUS226 snapshot; its record commit `9edaaec91712d04cab09b27cff78703a10d0553f` is HEAD-at-snapshot; folds no gate flip).
- `PUSH326-AUDIT.md` PRESENT at snapshot worktree (4706 B, 50 lines; script `scripts/test-push326.py` PRESENT 10626 B at snapshot worktree, logs count 7 at snapshot,
  `tmp/phase-push326` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot in-flight (HEAD actual governs via rev-parse at endprobe; PUSH326 record commit successor recheck, may land; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS226 claim → current evidence token → verdict)

| # | STATUS226 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token form as found `a0f01ec0`, short token `a0f01ec`); HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (HEADshort-as-found token `a0f01ec0`, short token `a0f01ec` — token form as found `a0f01ec0`); parent-at-endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` (`STATUS226-AUDIT.md` C1) | HEAD at inventory snapshot short `9edaaec`, full `9edaaec91712d04cab09b27cff78703a10d0553f` (token form as found `9edaaec9`); HEAD at endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` (token `9edaaec9`, short token `9edaaec` — token form as found `9edaaec9`), parent-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec` — token form as found `a0f01ec0`), grandparent-at-snapshot `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832` — token form as found `ae218326`). One commit landed between STATUS226 endprobe and STATUS227 snapshot (push325 record, HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`), and none between STATUS227 snapshot and STATUS227 endprobe (HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` at all STATUS227 readings). HEAD-at-snapshot subject (quoted): `work: push325 record, status225, release226, health252, assets239, tmpimage227`, 12 files changed, 2295 insertions(+). Parent-at-snapshot subject: `work: push324 record, status224, release225, health251, assets238, tmpimage226`, 13 files changed, 2319 insertions(+), 10 deletions(-). `STATUS226-AUDIT.md` PRESENT at snapshot; `RELEASE282-AUDIT.md` PRESENT at snapshot; `RELEASE281-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried at snapshot; `PITGATE55-AUDIT.md` ABSENT at snapshot; `PITGATE56-AUDIT.md` ABSENT at snapshot; `PITGATE57-AUDIT.md` ABSENT at snapshot; `PUSH325-AUDIT.md` PRESENT at snapshot; `PUSH326-AUDIT.md` PRESENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` and at HEAD-at-endprobe `9edaaec91712d04cab09b27cff78703a10d0553f`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS226-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-329-g9edaaec`, at endprobe `v0.1.0-alpha-329-g9edaaec`; STATUS226 describe at endprobe `v0.1.0-alpha-328-ga0f01ec` carried; STATUS226 describe at snapshot `v0.1.0-alpha-328-ga0f01ec` carried; `v0.2.0-alpha-absent` (STATUS226 carried) | UNCHANGED |
| C3 | Remote equality at STATUS226 endprobe: `git ls-remote origin HEAD = a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` == local HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` at STATUS226 endprobe (`STATUS226-AUDIT.md` C3) | Equality holds at snapshot and at endprobe: at snapshot `ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f` == local HEAD full SHA `9edaaec91712d04cab09b27cff78703a10d0553f` at snapshot 2026-12-12T14:09:15.506497+02:00 (inventory log; local revlist `0 0` there, `ls-remote` governs); at endprobe local HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` and remote `9edaaec91712d04cab09b27cff78703a10d0553f` == local HEAD, `ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f`, revlist `0 0` — equality verdict UNCHANGED per STATUS226 precedent (remote/host equality fact unchanged at endprobe; PUSH326 audit PRESENT at endprobe worktree (script `scripts/test-push326.py` PRESENT 10626 B at endprobe, logs count 9, tmp ABSENT at endprobe, absent from HEAD-at-endprobe tree), see §Git). PUSH326 record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS226-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE282 PRESENT at snapshot folds no photo; RELEASE281 PRESENT settled carried folds no photo; HANGSYNTH214 PRESENT at snapshot folds no photo; HANGSYNTH213 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PUSH325 PRESENT at snapshot folds no photo; PUSH326 PRESENT at snapshot folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS226-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS226; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS226-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `48818118656` margin `41376198656` vs gate `7441920000`, start `48818118656` end `48808587264`, within-lane `-9531392`; **DISK-GATE PASS** there (`STATUS226-AUDIT.md` C7) | STATUS227 live `48430174208` margin `40988254208` at 2026-12-12T14:09:15.506497+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `48430174208` ABOVE gate `7441920000` by `40988254208`** — gate PASS held on LIVE df (PASS at STATUS226 snapshot and at STATUS226 endprobe carried, PASS again at STATUS227 snapshot). STATUS226 `48818118656` / `41376198656` start and `48808587264` / `41366667264` end carried; delta `-387944448` vs STATUS226 start (start-vs-start form), delta `-369213440` vs STATUS226 endprobe `48799387648` (volatile same-band form). End `48483909632` margin `41041989632`, within-lane `53735424`. Endprobe `48432459776` margin `40990539776` at 2026-12-12T14:09:59.953404+02:00 (endprobe log; §Disk), delta vs snapshot start `2285568`, still above gate (concurrent activity between snapshot and endprobe; no STATUS227 deletion claimed). Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS227 snapshot (start, end above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS226-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` and at HEAD-at-endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` identical to STATUS226 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS226 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE282 PRESENT at snapshot folds no flash GO; HANGSYNTH214 PRESENT at snapshot (`Flash STOP unchanged` there) folds no flash GO; PITGATE55 ABSENT at snapshot folds no flash GO; PITGATE56 ABSENT at snapshot folds no flash GO; PITGATE57 ABSENT at snapshot folds no flash GO; PUSH325 PRESENT at snapshot folds no flash GO; PUSH326 PRESENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS226-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` (no new bundle for PHONE-READY, §Git); RELEASE282 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH214 PRESENT at snapshot supplies no U-gap reopening; PITGATE55 ABSENT at snapshot supplies no U-gap reopening; PITGATE56 ABSENT at snapshot supplies no U-gap reopening; PITGATE57 ABSENT at snapshot supplies no U-gap reopening; PUSH325 PRESENT at snapshot supplies no U-gap reopening; PUSH326 PRESENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS226-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE282 PRESENT at snapshot supplies none; HANGSYNTH214 PRESENT at snapshot supplies none; PITGATE55 ABSENT at snapshot supplies none; PITGATE56 ABSENT at snapshot supplies none; PITGATE57 ABSENT at snapshot supplies none; PUSH325 PRESENT at snapshot supplies none; PUSH326 PRESENT at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE281-AUDIT.md` sibling snapshot-or-absent in STATUS226 was `RELEASE281-AUDIT.md` PRESENT at STATUS226 snapshot (§Git form carried) (`STATUS226-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE282-AUDIT.md` PRESENT at snapshot (31986 B, 159 lines, script `scripts/test-release282.py` PRESENT 15180 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE281-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried at snapshot folds none. `PITGATE55-AUDIT.md` ABSENT at snapshot folds none. `PITGATE56-AUDIT.md` ABSENT at snapshot folds none. `PITGATE57-AUDIT.md` ABSENT at snapshot folds none. `PUSH325-AUDIT.md` PRESENT at snapshot folds none. `PUSH326-AUDIT.md` PRESENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS226-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS226 carried + live readlink this lane). No fetch verdict since STATUS226 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS226-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE282 PRESENT at snapshot. RELEASE281 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH213 PRESENT settled carried at snapshot folds no chain flip; PITGATE55 ABSENT at snapshot folds no chain flip; PITGATE56 ABSENT at snapshot folds no chain flip; PITGATE57 ABSENT at snapshot folds no chain flip; PUSH325 PRESENT at snapshot folds no chain flip; PUSH326 PRESENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS226 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS226) stands; RELEASE282 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH214 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE282 PRESENT at snapshot,
RELEASE281 PRESENT settled carried at snapshot, HANGSYNTH214 PRESENT at snapshot, HANGSYNTH213 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PUSH325 PRESENT at snapshot, PUSH326 PRESENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS226 snapshot (2026-12-12T14:05:08.268978+02:00, HEAD endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`):
`STATUS226-AUDIT.md` PRESENT at snapshot (61186 B, 492 lines; script PRESENT 16654 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `48818118656` start / `48808587264` end there);
`RELEASE282-AUDIT.md` PRESENT at snapshot (31986 B, 159 lines; script PRESENT 15180 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip; new since STATUS226 snapshot);
`RELEASE281-AUDIT.md` PRESENT settled carried at snapshot (32648 B, 159 lines; script PRESENT 15124 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot (audit PRESENT 84021 B, 218 lines, script PRESENT 12325 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip; new since STATUS226 snapshot);
`acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried at snapshot (85860 B, 237 lines; script PRESENT 11684 B at snapshot, logs count 5, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE55-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE56-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE57-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH325-AUDIT.md` PRESENT at snapshot (audit PRESENT 5492 B, 51 lines, script PRESENT 11047 B at snapshot, logs count 10, tmp ABSENT at snapshot;
PRESENT in HEAD-at-snapshot tree blob `7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10`; record commit `9edaaec91712d04cab09b27cff78703a10d0553f` is HEAD-at-snapshot; folds no gate flip; was ABSENT at STATUS226 snapshot);
`PUSH326-AUDIT.md` PRESENT at snapshot (audit PRESENT 4706 B, 50 lines, script PRESENT 10626 B at snapshot, logs count 7, tmp PRESENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH326 audit successor recheck — HEAD at snapshot is push325 record `9edaaec91712d04cab09b27cff78703a10d0553f`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `PUSH326-AUDIT.md` PRESENT at endprobe worktree (script `scripts/test-push326.py` PRESENT 10626 B at endprobe, logs count 9, tmp ABSENT at endprobe; absent from HEAD-at-endprobe tree) — PUSH326 record commit successor recheck, may land; `STATUS226-AUDIT.md` PRESENT settled at endprobe (61186 B, script PRESENT 16654 B, logs count 6, tmp ABSENT); `RELEASE282-AUDIT.md` PRESENT settled at endprobe (31986 B, script PRESENT 15180 B, logs count 5, tmp ABSENT); `acpi/HANGSYNTH214-AUDIT.md` PRESENT settled at endprobe (84021 B, script PRESENT 12325 B, logs count 5, tmp ABSENT); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PUSH325-AUDIT.md` PRESENT in HEAD-at-endprobe tree (5492 B, script PRESENT 11047 B, logs count 10, tmp ABSENT); folds no gate flip.
One commit landed between STATUS226 endprobe and STATUS227 snapshot (HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` → `9edaaec91712d04cab09b27cff78703a10d0553f`), and none between STATUS227 snapshot and STATUS227 endprobe (HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` at both),
remote == HEAD at snapshot and at endprobe (remote at snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` == local via `ls-remote`, equality `0 0`; remote at endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` == local via `ls-remote`, C3 verdict UNCHANGED at endprobe form `9edaaec9` at endprobe, equality `0 0`),
and disk values moved STATUS226→227 PASS→PASS on LIVE df (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE282-present folds none; RELEASE281-settled folds none; HANGSYNTH214-present folds none; HANGSYNTH213-settled folds none; PITGATE55-absent folds none; PITGATE56-absent folds none; PITGATE57-absent folds none; PUSH325-present folds none; PUSH326-present folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `9edaaec91712d04cab09b27cff78703a10d0553f` (token `9edaaec9`, short token `9edaaec`, subject `work: push325 record, status225, release226, health252, assets239, tmpimage227`); `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec`, subject `work: push324 record, status224, release225, health251, assets238, tmpimage226`); `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832`, subject `work: push323 record, status223, release224, health250, assets237, tmpimage225`) — token form as found `9edaaec9` for HEAD-at-snapshot, `a0f01ec0` for parent-at-snapshot, `ae218326` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push325 record, status225, release226, health252, assets239, tmpimage227`.
  Bundle = ASSETS239/HEALTH252/PUSH325/RELEASE226/STATUS225/TMPIMAGE227 audits + scripts (12 files changed, 2295 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS225-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS226-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS227 successor).
  HEAD-at-endprobe bundle = same bundle (12 files changed, 2295 insertions(+)) (endprobe `show --stat` at endprobe HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`; parent-at-endprobe bundle push324 = 13 files changed, 2319 insertions(+), 10 deletions(-); grandparent-at-snapshot bundle push323 = 12 files changed, 2318 insertions(+) carried).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` (token `9edaaec9`, short token `9edaaec` — token form as found `9edaaec9`), subject `work: push325 record, status225, release226, health252, assets239, tmpimage227`, 12 files changed, 2295 insertions(+); no commit landed between STATUS227 snapshot and STATUS227 endprobe (HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` at snapshot and at endprobe, PUSH326 record not yet landed); describe at endprobe `v0.1.0-alpha-329-g9edaaec`; `PUSH326-AUDIT.md` PRESENT at endprobe worktree (script `scripts/test-push326.py` PRESENT 10626 B at endprobe, logs count 9, tmp ABSENT at endprobe, absent from HEAD-at-endprobe tree); `RELEASE282-AUDIT.md` PRESENT settled at endprobe (31986 B, 159 lines, script PRESENT 15180 B, logs count 5, tmp ABSENT at endprobe); `acpi/HANGSYNTH214-AUDIT.md` PRESENT settled at endprobe (84021 B, 218 lines, script PRESENT 12325 B, logs count 5, tmp ABSENT at endprobe); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE282-AUDIT.md` /
  `acpi/HANGSYNTH214-AUDIT.md` /
  `PUSH326-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS225-AUDIT.md` PRESENT in HEAD-at-snapshot tree and `PUSH325-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `7e6f7aea18f4b4222e9747208a5afe8c3f4f7c10` (5492 B, 51 lines, script `scripts/test-push325.py` PRESENT 11047 B) per `ls-tree`, not bundle-folded claims here. `PUSH325-AUDIT.md` PRESENT in HEAD tree; `PUSH326-AUDIT.md` absent from HEAD-at-snapshot tree (PUSH325 worktree PRESENT, tree PRESENT; PUSH326 worktree PRESENT in-flight, tree ABSENT).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS226 headline HEAD-at-endprobe was `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`
  — HEAD advanced by one (push325 record) since STATUS226 endprobe (C1 CHANGED; one commit landed between STATUS226 endprobe and STATUS227 snapshot, none between STATUS227 snapshot and STATUS227 endprobe). Brief-expected PUSH326 record may land; HEAD actual governs via `rev-parse HEAD` at snapshot and at endprobe: HEAD at inventory snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` token `9edaaec9`, HEAD at endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` token `9edaaec9`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f` == local HEAD full SHA `9edaaec91712d04cab09b27cff78703a10d0553f` (inventory log, `ls-remote` governs; revlist `0 0` at inventory); at endprobe local HEAD `9edaaec91712d04cab09b27cff78703a10d0553f` and remote `9edaaec91712d04cab09b27cff78703a10d0553f` == local HEAD, `ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f`, revlist `0 0` (endprobe log, equality, not transient at endprobe; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `9edaaec9` at snapshot / `9edaaec9` at endprobe; PUSH326 record not yet landed at endprobe).
- STATUS226 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS226-AUDIT.md` PRESENT at snapshot (61186 B, 492 lines; script `scripts/test-status226.py` PRESENT 16654 B at snapshot worktree;
  `logs/phase-status226-*` count 6 at snapshot;
  `tmp/phase-status226` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `48818118656` start there. Folds no gate flip.
- RELEASE282 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE282-AUDIT.md` PRESENT at snapshot (31986 B, 159 lines; script `scripts/test-release282.py` PRESENT 15180 B at snapshot;
  `logs/phase-release282-*` count 5 at snapshot;
  `tmp/phase-release282` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE281 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE281-AUDIT.md` PRESENT settled carried at snapshot (32648 B, 159 lines; script `scripts/test-release281.py` PRESENT 15124 B at snapshot;
  `logs/phase-release281-*` count 6 at snapshot;
  `tmp/phase-release281` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH214 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH214-AUDIT.md` PRESENT at inventory snapshot (84021 B, 218 lines; script `scripts/test-hangsynth214.py` PRESENT 12325 B at snapshot;
  `logs/phase-hangsynth214-*` count 5 at snapshot;
  `tmp/phase-hangsynth214` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH213 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried at inventory snapshot (85860 B, 237 lines; script `scripts/test-hangsynth213.py` PRESENT 11684 B at snapshot;
  `logs/phase-hangsynth213-*` count 5 at snapshot;
  `tmp/phase-hangsynth213` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — `READINESS-CHAIN: PASS-L5` there as found at snapshot. Folds no gate flip.
- PITGATE55 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE55-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate55.py` ABSENT at snapshot;
  `logs/phase-pitgate55-*` count 0 at snapshot;
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — folds no gate flip.
- PITGATE56 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE56-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate56.py` ABSENT at snapshot;
  `logs/phase-pitgate56-*` count 0 at snapshot;
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — folds no gate flip.
- PITGATE57 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE57-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate57.py` ABSENT at snapshot;
  `logs/phase-pitgate57-*` count 0 at snapshot;
  `tmp/phase-pitgate57` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — folds no gate flip.
- PUSH325 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH325-AUDIT.md` PRESENT at inventory snapshot (5492 B, 51 lines; script `scripts/test-push325.py` PRESENT 11047 B at snapshot;
  `logs/phase-push325-*` count 10 at snapshot;
  `tmp/phase-push325` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — HEAD actual governs via rev-parse (`9edaaec91712d04cab09b27cff78703a10d0553f` token `9edaaec9` at snapshot). Folds no gate flip.
- PUSH326 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH326-AUDIT.md` PRESENT at inventory snapshot (4706 B, 50 lines; script `scripts/test-push326.py` PRESENT 10626 B, 216 lines at snapshot; `PUSH324-AUDIT.md` PRESENT settled carried in HEAD-at-snapshot tree blob `4f2e6a2f027505cc2dffa0cb262d86c29b91f91b`);
  `logs/phase-push326-*` count 7 at snapshot;
  `tmp/phase-push326` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`) — HEAD actual governs via rev-parse (`9edaaec91712d04cab09b27cff78703a10d0553f` token `9edaaec9` at snapshot; PUSH326 record commit successor recheck, may land). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS226). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS226). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS226 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `9edaaec91712d04cab09b27cff78703a10d0553f`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS226 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS226. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS226 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `9edaaec9` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE282 PRESENT at snapshot folds no photo; RELEASE281 PRESENT settled carried folds no photo; HANGSYNTH214 PRESENT at snapshot folds no photo; HANGSYNTH213 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PUSH325 PRESENT at snapshot folds no photo; PUSH326 PRESENT at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE282/RELEASE281/HANGSYNTH213/HANGSYNTH214/PITGATE55/PITGATE56/PITGATE57/PUSH325/PUSH326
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
   invented this lane. RELEASE282 PIT 389B rc2 there folds no dump; PITGATE55 PIT token absent there folds no dump; HANGSYNTH214 PRESENT at snapshot folds no dump; HANGSYNTH213 PRESENT settled carried folds no dump; PITGATE56 ABSENT at snapshot folds no dump; PITGATE57 ABSENT at snapshot folds no dump; PUSH325 PRESENT at snapshot folds no dump; PUSH326 PRESENT at snapshot folds no dump; RELEASE281 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE282 PRESENT at snapshot folds no supply change; HANGSYNTH214 PRESENT at snapshot folds no supply change; HANGSYNTH213 PRESENT settled carried folds no supply change; PITGATE55 ABSENT at snapshot folds no supply change; PITGATE56 ABSENT at snapshot folds no supply change; PITGATE57 ABSENT at snapshot folds no supply change; PUSH325 PRESENT at snapshot folds no supply change; PUSH326 PRESENT at snapshot folds no supply change.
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
   start `48430174208` margin `40988254208`, end `48483909632` margin
   `41041989632`, endprobe `48432459776` margin `40990539776`.
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS227 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS226 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS227 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS226 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS226 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE282 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS226,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH214 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE282 PRESENT at snapshot, carried). RELEASE282 PRESENT at snapshot, RELEASE281 PRESENT settled carried at snapshot, HANGSYNTH214 PRESENT at snapshot, HANGSYNTH213 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PUSH325 PRESENT at snapshot, PUSH326 PRESENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS226 live `48818118656`, margin `41376198656`;
  STATUS226 end `48808587264`, margin `41366667264`;
  STATUS226 endprobe `48799387648`, margin `41357467648`; STATUS226 endprobe-end `48805203968`, margin `41363283968` carried;
  STATUS225 live `48898789376`, margin `41456869376` carried;
  gate `7441920000`.
  delta STATUS227-start vs STATUS226-start `-387944448`, STATUS227-start vs STATUS226-end `-378413056`, STATUS227-start vs STATUS226-endprobe `-369213440`, STATUS227-start vs STATUS226-endprobe-end `-375029760`, STATUS227 within-lane end-vs-start `53735424`, STATUS226 within-lane end-vs-start `-9531392` carried.
  STATUS226 snapshot carried was 2026-12-12T14:05:08.268978+02:00 (end 2026-12-12T14:05:09.596564+02:00, endprobe 2026-12-12T14:06:04.601356+02:00, endprobe-end 2026-12-12T14:06:05.793339+02:00; STATUS225 snapshot carried was 2026-12-12T14:01:52.592755+02:00).
  (older carried values via STATUS226 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS227 inventory start:
  `DF_FREE 48430174208`, margin `40988254208` vs gate `7441920000` at 2026-12-12T14:09:15.506497+02:00
  snapshot (inventory log). `48430174208 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS226 start:
  `48430174208-48818118656=-387944448` free (delta token `-387944448`).
  Second snapshot at inventory end: `48483909632`, margin `41041989632`
  at 2026-12-12T14:09:19.300631+02:00,
  delta vs start `53735424` (volatile within-lane, concurrent lanes),
  delta vs STATUS226 start `-334209024`. STATUS226 within-lane carried:
  end vs start `-9531392`. Third reading endprobe: `48432459776`, margin `40990539776` at 2026-12-12T14:09:59.953404+02:00 (endprobe log, end 2026-12-12T14:10:02.091126+02:00 at `48431730688` margin `40989810688`), delta vs snapshot start `2285568`, delta vs snapshot-end `-51449856`, within-endprobe `-729088` — still PASS, same PASS verdict (concurrent activity between snapshot and endprobe folded no STATUS227 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS227
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS226→227 snapshot delta `-387944448` folds concurrent
  activity between STATUS226 snapshot and STATUS227 snapshot (tmp list
  at STATUS227 snapshot: `phase-assets305`, `phase-flash-pit.txt`,
  `phase-fuzz2`, `phase-health291`, `phase-push326`, `phase-status227`, `stockxbl`) plus volatile band; re-measure live before any build.
  Margin went from STATUS226 snapshot `41376198656` to `40988254208` — **watch gate `7441920000` prominently: PASS at STATUS227 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS227 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE282/HANGSYNTH214/PITGATE55/PITGATE56/PITGATE57/PUSH325/PUSH326 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between STATUS227 snapshot and endprobe (HEAD unchanged, living-doc blobs unchanged), bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS227: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS227 snapshot are concurrent
  in-flight sibling scratch (`phase-assets305`, `phase-flash-pit.txt`,
  `phase-fuzz2`, `phase-health291`, `phase-push326`, `phase-status227`, `stockxbl`
  per inventory log), not the deleted trio; empty `phase-*`
  deletion is main-agent carried quoted, not re-derived here.

## Release gates (RELEASE282 PRESENT at snapshot / RELEASE281 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE282-AUDIT.md` PRESENT at snapshot (31986 B, 159 lines, script `scripts/test-release282.py` PRESENT 15180 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE281-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 32648 B carried, script `scripts/test-release281.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH214-AUDIT.md` PRESENT at snapshot (audit PRESENT 84021 B, script PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH213-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 85860 B, script PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE55-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE56-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE57-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH325-AUDIT.md` PRESENT at snapshot (audit PRESENT 5492 B, script PRESENT at snapshot, logs count 10, `tmp/phase-push325` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`PUSH326-AUDIT.md` PRESENT at snapshot (script PRESENT, audit PRESENT at snapshot, logs count 7 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS226-AUDIT.md` PRESENT at snapshot (audit PRESENT 61186 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`9edaaec91712d04cab09b27cff78703a10d0553f`, subject quoted C1) nor HEAD-at-endprobe `9edaaec91712d04cab09b27cff78703a10d0553f` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE282 PRESENT at snapshot nor
RELEASE281 PRESENT settled carried at snapshot nor
HANGSYNTH214 PRESENT at snapshot nor HANGSYNTH213 PRESENT settled carried at snapshot nor PITGATE55 ABSENT at snapshot nor PITGATE56 ABSENT at snapshot nor PITGATE57 ABSENT at snapshot nor PUSH325 PRESENT at snapshot nor PUSH326 PRESENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status227.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `9edaaec9` + short token `9edaaec`
  + full SHA `9edaaec91712d04cab09b27cff78703a10d0553f` as found, token form as found `9edaaec9` + parent-at-snapshot token `a0f01ec0` — token form as found `a0f01ec0` — + short token `a0f01ec` + full SHA
  `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` + grandparent token `ae218326` — token form as found `ae218326` — + short token `ae21832` + full SHA `ae218326a120ab0f988219b8033d9b9945cfd6e2`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 2` / `UNCHANGED: 11` carried at STATUS226),
  remote snapshot tokens
  (`ls-remote origin HEAD = 9edaaec91712d04cab09b27cff78703a10d0553f` == snapshot HEAD `9edaaec91712d04cab09b27cff78703a10d0553f`, `0 0`; endprobe same `0 0`),
  disk tokens `48430174208` / `40988254208` / `48483909632` / `41041989632` / `53735424` / `-387944448` / `-369213440` / `-378413056` / `-375029760` /
  `48432459776` / `40990539776` / `2285568` / `48431730688` / `40989810688` / `-729088` / `2026-12-12T14:09:59.953404+02:00` / `2026-12-12T14:10:02.091126+02:00` /
  `48818118656` / `41376198656` / `48808587264` / `41366667264` / `-9531392` / `-80670720` / `48799387648` / `41357467648` / `-18731008` / `48805203968` / `41363283968` / `5816320` /
  `48898789376` / `41456869376` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 48430174208` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T14:09:15.506497+02:00` / `2026-12-12T14:09:19.300631+02:00` /
  `2026-12-12T14:05:08.268978+02:00` / `2026-12-12T14:05:09.596564+02:00` / `2026-12-12T14:06:04.601356+02:00` / `2026-12-12T14:06:05.793339+02:00` /
  `2026-12-12T14:01:52.592755+02:00`),
  named-source tokens per
  source file (STATUS226, RELEASE282, RELEASE281 settled carried,
  HANGSYNTH214, HANGSYNTH213 settled carried,
  PUSH325 (in HEAD tree),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status226.py` PRESENT, `scripts/test-release282.py` PRESENT,
  `scripts/test-release281.py` PRESENT, `scripts/test-hangsynth214.py` PRESENT, `scripts/test-hangsynth213.py` PRESENT, `scripts/test-push325.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). PITGATE55 / PITGATE56 / PITGATE57 / PUSH326 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status227/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status227.py` rc0
  `RESULT PASS` (`logs/phase-status227-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status227.py --seed` rc1
  FAIL on flipped token (`logs/phase-status227-seed.log`).
- Cleanup: `tmp/phase-status227/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status227-pass-postclean.log`,
  `logs/phase-status227-cleanup.log`).
