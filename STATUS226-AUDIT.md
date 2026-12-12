# STATUS226-AUDIT — status delta since STATUS225 (report only)

Lane STATUS226. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status226/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status226-*.log`. Harness:
`scripts/test-status226.py`.

**DISK-GATE PASS (prominent)**: live free `48818118656` ABOVE gate
`7441920000` by `41376198656` at inventory snapshot start — PASS
(free ≥ `7441920000`). STATUS225 snapshot start was `48898789376`
margin `41456869376` PASS there; STATUS225 endprobe was `48881332224`
margin `41439412224` PASS there; STATUS226 start delta vs STATUS225
snapshot start `-80670720`, vs STATUS225 endprobe `-63213568`
(same PASS band; no STATUS226 deletion claimed). Trio (`phase-fd10` /
`phase-drivers2` / `phase-pack10`, plus `phase-ipa` /
`phase-muperfect`) ABSENT live at STATUS226 snapshot —
disk claim C7 below reflects LIVE df + `DELETED-BY-USER-ORDER` trio,
conditional reclaim 0B. `tmp/stockxbl` keeper PRESENT (`xbl.elf` size
`4194304`).

Inventory snapshot `logs/phase-status226-inventory.log`, snapshot
2026-12-12T14:05:08.268978+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T14:05:09.596564+02:00. Endprobe
`logs/phase-status226-endprobe.log` at 2026-12-12T14:06:04.601356+02:00
(endprobe log; §Disk; values there govern C1/C3 endprobe forms), end
2026-12-12T14:06:05.793339+02:00. STATUS225 snapshot carried was
2026-12-12T14:01:52.592755+02:00, live disk `48898789376` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`
  (full `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, HEADshort-as-found token `a0f01ec0`,
  short token `a0f01ec`, token form as found `a0f01ec0`), parent-at-snapshot
  `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832` — token form as found `ae218326`).
  HEAD at endprobe was commit `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`
  (token form as found `a0f01ec0`, short token `a0f01ec`). One commit landed
  between STATUS225 endprobe and STATUS226 snapshot (push324 record
  `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, parent is STATUS225 HEAD
  `ae218326a120ab0f988219b8033d9b9945cfd6e2`), and none between
  STATUS226 inventory snapshot and STATUS226 endprobe (HEAD
  `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` at both; brief-expected
  PUSH325 start is HEAD actual as found governs via `rev-parse`; PUSH325 may land — PUSH325 audit still ABSENT at snapshot and at endprobe, see below).
  HEAD subject at snapshot and at endprobe
  `work: push324 record, status224, release225, health251, assets238, tmpimage226`,
  13 files changed, 2319 insertions(+), 10 deletions(-).
  Parent-at-snapshot subject
  `work: push323 record, status223, release224, health250, assets237, tmpimage225`,
  12 files changed, 2318 insertions(+).
- `STATUS225-AUDIT.md` PRESENT at snapshot worktree (60678 B, 492 lines; script
  `scripts/test-status225.py` PRESENT 16857 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status225` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `48898789376` start / `48904429568` end / `48881332224` endprobe there.
- `RELEASE281-AUDIT.md` PRESENT at snapshot worktree (32648 B, 159 lines; script `scripts/test-release281.py` PRESENT 15124 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release281` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (was PRESENT endprobe-only in STATUS225; folds no gate flip).
- `RELEASE280-AUDIT.md` PRESENT settled carried at snapshot worktree (32371 B, 160 lines; script `scripts/test-release280.py` PRESENT 15129 B at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-release280` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled carried at snapshot (folds no gate flip).
- `acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot worktree (85860 B, 237 lines; script `scripts/test-hangsynth213.py` PRESENT 11684 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-hangsynth213` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (was PRESENT endprobe-only in STATUS225; folds no gate flip).
- `acpi/HANGSYNTH212-AUDIT.md` PRESENT settled carried at snapshot worktree (79588 B, 231 lines; script `scripts/test-hangsynth212.py` PRESENT 11435 B at snapshot worktree, logs count 7 at snapshot,
  `tmp/phase-hangsynth212` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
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
- `PUSH324-AUDIT.md` PRESENT at snapshot worktree (4577 B, 50 lines; script `scripts/test-push324.py` PRESENT 10558 B at snapshot worktree, logs count 8 at snapshot,
  `tmp/phase-push324` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree blob `4f2e6a2f027505cc2dffa0cb262d86c29b91f91b`) —
  snapshot-or-absent PRESENT settled at snapshot (its record commit `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` is HEAD-at-snapshot; folds no gate flip).
- `PUSH325-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push325.py` ABSENT at snapshot worktree, logs count 6 at snapshot,
  `tmp/phase-push325` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (HEAD actual governs via rev-parse at endprobe; PUSH325 record commit successor recheck, may land; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS225 claim → current evidence token → verdict)

| # | STATUS225 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token form as found `ae218326`, short token `ae21832`); HEAD-at-snapshot `ae218326a120ab0f988219b8033d9b9945cfd6e2` (HEADshort-as-found token `ae218326`, short token `ae21832` — token form as found `ae218326`); parent-at-endprobe `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (`STATUS225-AUDIT.md` C1) | HEAD at inventory snapshot short `a0f01ec`, full `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token form as found `a0f01ec0`); HEAD at endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec` — token form as found `a0f01ec0`), parent-at-snapshot `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832` — token form as found `ae218326`), grandparent-at-snapshot `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8` — token form as found `7e180a82`). One commit landed between STATUS225 endprobe and STATUS226 snapshot (push324 record, HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`), and none between STATUS226 snapshot and STATUS226 endprobe (HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` at all STATUS226 readings). HEAD-at-snapshot subject (quoted): `work: push324 record, status224, release225, health251, assets238, tmpimage226`, 13 files changed, 2319 insertions(+), 10 deletions(-). Parent-at-snapshot subject: `work: push323 record, status223, release224, health250, assets237, tmpimage225`, 12 files changed, 2318 insertions(+). `STATUS225-AUDIT.md` PRESENT at snapshot; `RELEASE281-AUDIT.md` PRESENT at snapshot; `RELEASE280-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH212-AUDIT.md` PRESENT settled carried at snapshot; `PITGATE55-AUDIT.md` ABSENT at snapshot; `PITGATE56-AUDIT.md` ABSENT at snapshot; `PITGATE57-AUDIT.md` ABSENT at snapshot; `PUSH324-AUDIT.md` PRESENT at snapshot; `PUSH325-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` and at HEAD-at-endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS225-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-328-ga0f01ec`, at endprobe `v0.1.0-alpha-328-ga0f01ec`; STATUS225 describe at endprobe `v0.1.0-alpha-327-gae21832` carried; STATUS225 describe at snapshot `v0.1.0-alpha-327-gae21832` carried; `v0.2.0-alpha-absent` (STATUS225 carried) | UNCHANGED |
| C3 | Remote equality at STATUS225 endprobe: `git ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2` == local HEAD `ae218326a120ab0f988219b8033d9b9945cfd6e2` at STATUS225 endprobe (`STATUS225-AUDIT.md` C3) | Equality holds at endprobe form: at snapshot `ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2` != local HEAD full SHA `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` at snapshot 2026-12-12T14:05:08.268978+02:00 (inventory log; local revlist `1 0` there, `ls-remote` governs — transient, push324 not yet pushed at snapshot); at endprobe local HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` and remote `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` == local HEAD, `ls-remote origin HEAD = a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, revlist `0 0` — equality verdict UNCHANGED per STATUS225 precedent (remote/host equality fact unchanged at endprobe; PUSH325 audit ABSENT at endprobe worktree (script `scripts/test-push325.py` PRESENT 11047 B at endprobe, logs count 8, tmp PRESENT, absent from HEAD-at-endprobe tree), see §Git). PUSH325 audit ABSENT at snapshot — record commit successor recheck only | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS225-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE281 PRESENT at snapshot folds no photo; RELEASE280 PRESENT settled carried folds no photo; HANGSYNTH213 PRESENT at snapshot folds no photo; HANGSYNTH212 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PUSH324 PRESENT at snapshot folds no photo; PUSH325 ABSENT at snapshot folds no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS225-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS225; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS225-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `48898789376` margin `41456869376` vs gate `7441920000`, start `48898789376` end `48904429568`, within-lane `5640192`; **DISK-GATE PASS** there (`STATUS225-AUDIT.md` C7) | STATUS226 live `48818118656` margin `41376198656` at 2026-12-12T14:05:08.268978+02:00 snapshot (inventory log; §Disk). **DISK-GATE PASS: live free `48818118656` ABOVE gate `7441920000` by `41376198656`** — gate PASS held on LIVE df (PASS at STATUS225 snapshot and at STATUS225 endprobe carried, PASS again at STATUS226 snapshot). STATUS225 `48898789376` / `41456869376` start and `48904429568` / `41462509568` end carried; delta `-80670720` vs STATUS225 start (start-vs-start form), delta `-63213568` vs STATUS225 endprobe `48881332224` (volatile same-band form). End `48808587264` margin `41366667264`, within-lane `-9531392`. Endprobe `48799387648` margin `41357467648` at 2026-12-12T14:06:04.601356+02:00 (endprobe log; §Disk), delta vs snapshot start `-18731008`, still above gate (concurrent activity between snapshot and endprobe; no STATUS226 deletion claimed). Volatile dip/rebound band (see §Disk); no growth claim folded beyond live readings; **watch gate `7441920000` prominently — PASS at STATUS226 snapshot (start, end above gate `7441920000`), re-measure live before any build**. Trio DELETED-BY-USER-ORDER: `tmp/phase-fd10` ABSENT, `tmp/phase-drivers2` ABSENT, `tmp/phase-pack10` ABSENT, `tmp/phase-ipa` ABSENT, `tmp/phase-muperfect` ABSENT (live listdir/stat, harness live); main-agent cleanup freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe carried quoted; conditional reclaim 0B (trio already deleted, nothing left conditional on crossing); `tmp/stockxbl` keeper PRESENT (`tmp/stockxbl/xbl.elf` size `4194304`, `_FirmwareInfo_Samfw.com.txt` size `719`) | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS225-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` and at HEAD-at-endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` identical to STATUS225 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS225 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE281 PRESENT at snapshot folds no flash GO; HANGSYNTH213 PRESENT at snapshot (`Flash STOP unchanged` there) folds no flash GO; PITGATE55 ABSENT at snapshot folds no flash GO; PITGATE56 ABSENT at snapshot folds no flash GO; PITGATE57 ABSENT at snapshot folds no flash GO; PUSH324 PRESENT at snapshot folds no flash GO; PUSH325 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS225-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (no new bundle for PHONE-READY, §Git); RELEASE281 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH213 PRESENT at snapshot supplies no U-gap reopening; PITGATE55 ABSENT at snapshot supplies no U-gap reopening; PITGATE56 ABSENT at snapshot supplies no U-gap reopening; PITGATE57 ABSENT at snapshot supplies no U-gap reopening; PUSH324 PRESENT at snapshot supplies no U-gap reopening; PUSH325 ABSENT at snapshot supplies no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS225-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE281 PRESENT at snapshot supplies none; HANGSYNTH213 PRESENT at snapshot supplies none; PITGATE55 ABSENT at snapshot supplies none; PITGATE56 ABSENT at snapshot supplies none; PITGATE57 ABSENT at snapshot supplies none; PUSH324 PRESENT at snapshot supplies none; PUSH325 ABSENT at snapshot supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE280-AUDIT.md` sibling snapshot-or-absent in STATUS225 was `RELEASE280-AUDIT.md` PRESENT at STATUS225 snapshot (§Git form carried) (`STATUS225-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE281-AUDIT.md` PRESENT at snapshot (32648 B, 159 lines, script `scripts/test-release281.py` PRESENT 15124 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE280-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH212-AUDIT.md` PRESENT settled carried at snapshot folds none. `PITGATE55-AUDIT.md` ABSENT at snapshot folds none. `PITGATE56-AUDIT.md` ABSENT at snapshot folds none. `PITGATE57-AUDIT.md` ABSENT at snapshot folds none. `PUSH324-AUDIT.md` PRESENT at snapshot folds none. `PUSH325-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS225-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS225 carried + live readlink this lane). No fetch verdict since STATUS225 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS225-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE281 PRESENT at snapshot. RELEASE280 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH212 PRESENT settled carried at snapshot folds no chain flip; PITGATE55 ABSENT at snapshot folds no chain flip; PITGATE56 ABSENT at snapshot folds no chain flip; PITGATE57 ABSENT at snapshot folds no chain flip; PUSH324 PRESENT at snapshot folds no chain flip; PUSH325 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS225 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS225) stands; RELEASE281 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH213 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE281 PRESENT at snapshot,
RELEASE280 PRESENT settled carried at snapshot, HANGSYNTH213 PRESENT at snapshot, HANGSYNTH212 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PUSH324 PRESENT at snapshot, PUSH325 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS225 snapshot (2026-12-12T14:01:52.592755+02:00, HEAD endprobe `ae218326a120ab0f988219b8033d9b9945cfd6e2`):
`STATUS225-AUDIT.md` PRESENT at snapshot (60678 B, 492 lines; script PRESENT 16857 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 1` there, disk `48898789376` start / `48904429568` end there);
`RELEASE281-AUDIT.md` PRESENT at snapshot (32648 B, 159 lines; script PRESENT 15124 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip; was PRESENT endprobe-only at STATUS225, settled here);
`RELEASE280-AUDIT.md` PRESENT settled carried at snapshot (32371 B, 160 lines; script PRESENT 15129 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot (audit PRESENT 85860 B, 237 lines, script PRESENT 11684 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip; was PRESENT endprobe-only at STATUS225, settled here);
`acpi/HANGSYNTH212-AUDIT.md` PRESENT settled carried at snapshot (79588 B, 231 lines; script PRESENT 11435 B at snapshot, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE55-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE56-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE57-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH324-AUDIT.md` PRESENT at snapshot (audit PRESENT 4577 B, 50 lines, script PRESENT 10558 B at snapshot, logs count 8, tmp ABSENT at snapshot;
PRESENT in HEAD-at-snapshot tree blob `4f2e6a2f027505cc2dffa0cb262d86c29b91f91b`; record commit `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` is HEAD-at-snapshot; folds no gate flip);
`PUSH325-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 6, tmp PRESENT at snapshot; absent from HEAD-at-snapshot tree; record commit for PUSH325 audit successor recheck — HEAD at snapshot is push324 record `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`; folds no gate flip).
Endprobe sibling completions (not folded except HEAD/remote/disk readings): `PUSH325-AUDIT.md` ABSENT at endprobe worktree (script `scripts/test-push325.py` PRESENT 11047 B at endprobe, logs count 8, tmp PRESENT at endprobe; absent from HEAD-at-endprobe tree) — PUSH325 record commit successor recheck, may land; `STATUS225-AUDIT.md` PRESENT settled at endprobe (60678 B, script PRESENT 16857 B, logs count 6, tmp ABSENT); `RELEASE281-AUDIT.md` PRESENT settled at endprobe (32648 B, script PRESENT 15124 B, logs count 6, tmp ABSENT); `acpi/HANGSYNTH213-AUDIT.md` PRESENT settled at endprobe (85860 B, script PRESENT 11684 B, logs count 5, tmp ABSENT); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT); `PUSH324-AUDIT.md` PRESENT in HEAD-at-endprobe tree (4577 B, script PRESENT 10558 B, logs count 8, tmp ABSENT); folds no gate flip.
One commit landed between STATUS225 endprobe and STATUS226 snapshot (HEAD `ae218326a120ab0f988219b8033d9b9945cfd6e2` → `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`), and none between STATUS226 snapshot and STATUS226 endprobe (HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` at both),
remote == HEAD at endprobe (remote at snapshot `ae218326a120ab0f988219b8033d9b9945cfd6e2` != local snapshot via `ls-remote`, transient `1 0`; remote at endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` == local via `ls-remote`, C3 verdict UNCHANGED at endprobe form `a0f01ec0` at endprobe, equality `0 0`)),
and disk values moved STATUS225→226 PASS→PASS on LIVE df (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE281-present folds none; RELEASE280-settled folds none; HANGSYNTH213-present folds none; HANGSYNTH212-settled folds none; PITGATE55-absent folds none; PITGATE56-absent folds none; PITGATE57-absent folds none; PUSH324-present folds none; PUSH325-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec`, subject `work: push324 record, status224, release225, health251, assets238, tmpimage226`); `ae218326a120ab0f988219b8033d9b9945cfd6e2` (token `ae218326`, short token `ae21832`, subject `work: push323 record, status223, release224, health250, assets237, tmpimage225`); `7e180a82417c24bff539a6f5d1c60d70e83d09c8` (token `7e180a82`, short token `7e180a8`, subject `work: push322 record, status222, release223, health249, assets236, tmpimage224`) — token form as found `a0f01ec0` for HEAD-at-snapshot, `ae218326` for parent-at-snapshot, `7e180a82` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push324 record, status224, release225, health251, assets238, tmpimage226`.
  Bundle = ASSETS238/HEALTH251/PUSH324/RELEASE225/STATUS224/TMPIMAGE226 audits + scripts (13 files changed, 2319 insertions(+), 10 deletions(-))
  (snapshot `show --stat` at snapshot HEAD; `STATUS224-AUDIT.md` PRESENT HEAD-at-snapshot tree blob `46c35c3e518c11cc7eff64ba71585a76982870d9`, `STATUS225-AUDIT.md` absent from HEAD-at-snapshot tree at freeze, this lane is STATUS226 successor).
  HEAD-at-endprobe bundle = same bundle (13 files changed, 2319 insertions(+), 10 deletions(-)) (endprobe `show --stat` at endprobe HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`; parent-at-endprobe bundle push323 = 12 files changed, 2318 insertions(+)).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (token `a0f01ec0`, short token `a0f01ec` — token form as found `a0f01ec0`), subject `work: push324 record, status224, release225, health251, assets238, tmpimage226`, 13 files changed, 2319 insertions(+), 10 deletions(-); no commit landed between STATUS226 snapshot and STATUS226 endprobe (HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` at snapshot and at endprobe, PUSH325 record not yet landed); describe at endprobe `v0.1.0-alpha-328-ga0f01ec`; `PUSH325-AUDIT.md` ABSENT at endprobe worktree (script `scripts/test-push325.py` PRESENT 11047 B at endprobe, logs count 8, tmp PRESENT at endprobe, absent from HEAD-at-endprobe tree); `RELEASE281-AUDIT.md` PRESENT settled at endprobe (32648 B, 159 lines, script PRESENT 15124 B, logs count 6, tmp ABSENT at endprobe); `acpi/HANGSYNTH213-AUDIT.md` PRESENT settled at endprobe (85860 B, 237 lines, script PRESENT 11684 B, logs count 5, tmp ABSENT at endprobe); `PITGATE55-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE56-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe); `PITGATE57-AUDIT.md` ABSENT at endprobe (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT at endprobe) — endprobe completions folds no gate flip.
  `RELEASE281-AUDIT.md` /
  `acpi/HANGSYNTH213-AUDIT.md` /
  `PUSH325-AUDIT.md` /
  named nowhere as audit files in the HEAD-at-snapshot subject are NOT in the HEAD-at-snapshot bundle, except `STATUS224-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `46c35c3e518c11cc7eff64ba71585a76982870d9` and `PUSH324-AUDIT.md` PRESENT in HEAD-at-snapshot tree blob `4f2e6a2f027505cc2dffa0cb262d86c29b91f91b` (4577 B, 50 lines, script `scripts/test-push324.py` PRESENT 10558 B) per `ls-tree`, not bundle-folded claims here. `PUSH324-AUDIT.md` PRESENT in HEAD tree; `PUSH325-AUDIT.md` ABSENT at snapshot tree-wise (PUSH324 worktree PRESENT, tree PRESENT; PUSH325 ABSENT both).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS225 headline HEAD-at-endprobe was `ae218326a120ab0f988219b8033d9b9945cfd6e2`
  — HEAD advanced by one (push324 record) since STATUS225 endprobe (C1 CHANGED; one commit landed between STATUS225 endprobe and STATUS226 snapshot, none between STATUS226 snapshot and STATUS226 endprobe). Brief-expected PUSH325 record may land; HEAD actual governs via `rev-parse HEAD` at snapshot and at endprobe: HEAD at inventory snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` token `a0f01ec0`, HEAD at endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` token `a0f01ec0`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2` != local HEAD full SHA `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` (inventory log, `ls-remote` governs; revlist `1 0` at inventory — transient, push324 not yet pushed at snapshot); at endprobe local HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` and remote `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` == local HEAD, `ls-remote origin HEAD = a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, revlist `0 0` (endprobe log, equality, not transient at endprobe; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `a0f01ec0` at snapshot / `a0f01ec0` at endprobe; PUSH325 record not yet landed at endprobe).
- STATUS225 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS225-AUDIT.md` PRESENT at snapshot (60678 B, 492 lines; script `scripts/test-status225.py` PRESENT 16857 B at snapshot worktree;
  `logs/phase-status225-*` count 6 at snapshot;
  `tmp/phase-status225` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `48898789376` start there. Folds no gate flip.
- RELEASE281 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE281-AUDIT.md` PRESENT at snapshot (32648 B, 159 lines; script `scripts/test-release281.py` PRESENT 15124 B at snapshot;
  `logs/phase-release281-*` count 6 at snapshot;
  `tmp/phase-release281` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE280 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE280-AUDIT.md` PRESENT settled carried at snapshot (32371 B, 160 lines; script `scripts/test-release280.py` PRESENT 15129 B at snapshot;
  `logs/phase-release280-*` count 6 at snapshot;
  `tmp/phase-release280` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH213 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH213-AUDIT.md` PRESENT at inventory snapshot (85860 B, 237 lines; script `scripts/test-hangsynth213.py` PRESENT 11684 B at snapshot;
  `logs/phase-hangsynth213-*` count 5 at snapshot;
  `tmp/phase-hangsynth213` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH212 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH212-AUDIT.md` PRESENT settled carried at inventory snapshot (79588 B, 231 lines; script `scripts/test-hangsynth212.py` PRESENT 11435 B at snapshot;
  `logs/phase-hangsynth212-*` count 7 at snapshot;
  `tmp/phase-hangsynth212` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — `READINESS-CHAIN: PASS-L5` there as found at snapshot. Folds no gate flip.
- PITGATE55 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE55-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate55.py` ABSENT at snapshot;
  `logs/phase-pitgate55-*` count 0 at snapshot;
  `tmp/phase-pitgate55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — folds no gate flip.
- PITGATE56 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE56-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate56.py` ABSENT at snapshot;
  `logs/phase-pitgate56-*` count 0 at snapshot;
  `tmp/phase-pitgate56` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — folds no gate flip.
- PITGATE57 sibling snapshot-or-absent ABSENT at snapshot:
  `PITGATE57-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-pitgate57.py` ABSENT at snapshot;
  `logs/phase-pitgate57-*` count 0 at snapshot;
  `tmp/phase-pitgate57` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — folds no gate flip.
- PUSH324 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH324-AUDIT.md` PRESENT at inventory snapshot (4577 B, 50 lines; script `scripts/test-push324.py` PRESENT 10558 B at snapshot;
  `logs/phase-push324-*` count 8 at snapshot;
  `tmp/phase-push324` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — HEAD actual governs via rev-parse (`a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` token `a0f01ec0` at snapshot). Folds no gate flip.
- PUSH325 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH325-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push325.py` ABSENT at snapshot;
  `logs/phase-push325-*` count 6 at snapshot;
  `tmp/phase-push325` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`) — HEAD actual governs via rev-parse (`a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` token `a0f01ec0` at snapshot; PUSH325 record commit successor recheck, may land). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS225). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS225). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS225 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS225 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS225. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS225 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate verdict LIVE PASS):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS liner, no photo landed. `PHOTO-CURRENT` form
   (token form as found `a0f01ec0` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE281 PRESENT at snapshot folds no photo; RELEASE280 PRESENT settled carried folds no photo; HANGSYNTH213 PRESENT at snapshot folds no photo; HANGSYNTH212 PRESENT settled carried folds no photo; PITGATE55 ABSENT at snapshot folds no photo; PITGATE56 ABSENT at snapshot folds no photo; PITGATE57 ABSENT at snapshot folds no photo; PUSH324 PRESENT at snapshot folds no photo; PUSH325 ABSENT at snapshot folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE281/RELEASE280/HANGSYNTH212/HANGSYNTH213/PITGATE55/PITGATE56/PITGATE57/PUSH324/PUSH325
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
   invented this lane. RELEASE281 PIT 389B rc2 there folds no dump; PITGATE55 PIT token absent there folds no dump; HANGSYNTH213 PRESENT at snapshot folds no dump; HANGSYNTH212 PRESENT settled carried folds no dump; PITGATE56 ABSENT at snapshot folds no dump; PITGATE57 ABSENT at snapshot folds no dump; PUSH324 PRESENT at snapshot folds no dump; PUSH325 ABSENT at snapshot folds no dump; RELEASE280 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE281 PRESENT at snapshot folds no supply change; HANGSYNTH213 PRESENT at snapshot folds no supply change; HANGSYNTH212 PRESENT settled carried folds no supply change; PITGATE55 ABSENT at snapshot folds no supply change; PITGATE56 ABSENT at snapshot folds no supply change; PITGATE57 ABSENT at snapshot folds no supply change; PUSH324 PRESENT at snapshot folds no supply change; PUSH325 ABSENT at snapshot folds no supply change.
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
   start `48818118656` margin `41376198656`, end `48808587264` margin
   `41366667264`, endprobe `48799387648` margin `41357467648`.
   Trio `DELETED-BY-USER-ORDER` already freed `1367084995` B (main-agent
   carried, probe `7903002624` PASS at probe); conditional reclaim 0B —
   nothing remains reclaimable from the named trio dirs (all ABSENT live),
   `tmp/stockxbl` keeper PRESENT not deleted. Re-measure live before any
   build; PASS (free ≥ `7441920000`) required at build time — PASS at
   STATUS226 snapshot readings, volatile band applies (§Disk). No
   deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS225 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS226 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS225 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS225 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE281 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS225,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH213 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE281 PRESENT at snapshot, carried). RELEASE281 PRESENT at snapshot, RELEASE280 PRESENT settled carried at snapshot, HANGSYNTH213 PRESENT at snapshot, HANGSYNTH212 PRESENT settled carried at snapshot, PITGATE55 ABSENT at snapshot, PITGATE56 ABSENT at snapshot, PITGATE57 ABSENT at snapshot, PUSH324 PRESENT at snapshot, PUSH325 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS225 live `48898789376`, margin `41456869376`;
  STATUS225 end `48904429568`, margin `41462509568`;
  STATUS225 endprobe `48881332224`, margin `41439412224`; STATUS225 endprobe-end `48865771520`, margin `41423851520` carried;
  STATUS224 live `49143603200`, margin `41701683200` carried;
  gate `7441920000`.
  delta STATUS226-start vs STATUS225-start `-80670720`, STATUS226-start vs STATUS225-end `-95810912`, STATUS226-start vs STATUS225-endprobe `-63213568`, STATUS226-start vs STATUS225-endprobe-end `-47652864`, STATUS226 within-lane end-vs-start `-9531392`, STATUS225 within-lane end-vs-start `5640192` carried.
  STATUS225 snapshot carried was 2026-12-12T14:01:52.592755+02:00 (end 2026-12-12T14:01:53.756783+02:00, endprobe 2026-12-12T14:02:12.572021+02:00, endprobe-end 2026-12-12T14:02:13.730667+02:00; STATUS224 snapshot carried was 2026-12-12T13:57:42.437075+02:00).
  (older carried values via STATUS225 §Disk, not re-counted here.)
- **DISK-GATE PASS (prominent)**: Live at STATUS226 inventory start:
  `DF_FREE 48818118656`, margin `41376198656` vs gate `7441920000` at 2026-12-12T14:05:08.268978+02:00
  snapshot (inventory log). `48818118656 ≥ 7441920000` — **PASS, above gate**.
  Trend vs STATUS225 start:
  `48818118656-48898789376=-80670720` free (delta token `-80670720`).
  Second snapshot at inventory end: `48808587264`, margin `41366667264`
  at 2026-12-12T14:05:09.596564+02:00,
  delta vs start `-9531392` (volatile within-lane, concurrent lanes),
  delta vs STATUS225 start `-90202112`. STATUS225 within-lane carried:
  end vs start `5640192`. Third reading endprobe: `48799387648`, margin `41357467648` at 2026-12-12T14:06:04.601356+02:00 (endprobe log, end 2026-12-12T14:06:05.793339+02:00 at `48805203968` margin `41363283968`), delta vs snapshot start `-18731008`, delta vs snapshot-end `-9199616`, within-endprobe `5816320` — still PASS, same PASS verdict (concurrent activity between snapshot and endprobe folded no STATUS226 deletion claim; snapshot values above govern C7 snapshot form, endprobe values govern endprobe form).
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot values frozen above, not re-asserted live; no STATUS226
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS225→226 snapshot delta `-80670720` folds concurrent
  activity between STATUS225 snapshot and STATUS226 snapshot (tmp list
  at STATUS226 snapshot: `phase-assets303`, `phase-flash-pit.txt`,
  `phase-fuzzfix1`, `phase-health290`, `phase-push325`, `phase-status226`, `phase-tmpimage322`, `stockxbl`) plus volatile band; re-measure live before any build.
  Margin went from STATUS225 snapshot `41456869376` to `41376198656` — **watch gate `7441920000` prominently: PASS at STATUS226 snapshot readings, PASS required before any build**. USER-ORDERED EXTREME CLEANUP (main agent, after STATUS221, carried quoted): `tmp/phase-fd10` + `phase-drivers2` + `phase-pack10` + `phase-ipa` + `phase-muperfect` + empty `phase-*` DELETED, freed `1367084995` B (`1367084995B` carried), DF probe after cleanup `7903002624` margin `461082624` PASS at probe. STATUS226 live verify (inventory log + harness live): `tmp/phase-fd10` lexists=False ABSENT, `tmp/phase-drivers2` lexists=False ABSENT, `tmp/phase-pack10` lexists=False ABSENT, `tmp/phase-ipa` lexists=False ABSENT, `tmp/phase-muperfect` lexists=False ABSENT — token `DELETED-BY-USER-ORDER`; conditional reclaim 0B (already deleted; superseded conditional total `1366644356` from STATUS221 is carried quoted only, reclaimable now `0B`); `tmp/stockxbl` keeper PRESENT (listdir `_FirmwareInfo_Samfw.com.txt` size `719`, `xbl.elf` size `4194304`, token `stockxbl keeper PRESENT`).
- RELEASE281/HANGSYNTH213/PITGATE55/PITGATE56/PITGATE57/PUSH324/PUSH325 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between STATUS226 snapshot and endprobe (HEAD unchanged, living-doc blobs unchanged), bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY superseded by deletion (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6 in STATUS221;
  `HOLD-now reclaimable 0 B` there). STATUS226: named trio dirs already
  `DELETED-BY-USER-ORDER` before those crossings (freed `1367084995` B
  carried, probe `7903002624` PASS at probe); no remaining-hours token
  governs (crossings superseded quoted tokens only:
  `2026-12-12T20:26:37+02:00` / `2026-12-12T20:26:51+02:00` /
  `2026-12-12T21:56:52+02:00` / `1366644356` carried). Conditional
  reclaim 0B. No file deleted by this lane; recheck after crossing is
  moot for the named trio (already ABSENT), successor lanes verify live
  listdir only. Live `tmp/phase-*` at STATUS226 snapshot are concurrent
  in-flight sibling scratch (`phase-assets303`, `phase-flash-pit.txt`,
  `phase-fuzzfix1`, `phase-health290`, `phase-push325`, `phase-status226`, `phase-tmpimage322`, `stockxbl`
  per inventory log), not the deleted trio; empty `phase-*`
  deletion is main-agent carried quoted, not re-derived here.

## Release gates (RELEASE281 PRESENT at snapshot / RELEASE280 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE281-AUDIT.md` PRESENT at snapshot (32648 B, 159 lines, script `scripts/test-release281.py` PRESENT 15124 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE280-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 32371 B carried, script `scripts/test-release280.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH213-AUDIT.md` PRESENT at snapshot (audit PRESENT 85860 B, script PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH212-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 79588 B, script PRESENT at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE55-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE56-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE57-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH324-AUDIT.md` PRESENT at snapshot (audit PRESENT 4577 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push324` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`PUSH325-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 6 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS225-AUDIT.md` PRESENT at snapshot (audit PRESENT 60678 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, subject quoted C1) nor HEAD-at-endprobe `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE281 PRESENT at snapshot nor
RELEASE280 PRESENT settled carried at snapshot nor
HANGSYNTH213 PRESENT at snapshot nor HANGSYNTH212 PRESENT settled carried at snapshot nor PITGATE55 ABSENT at snapshot nor PITGATE56 ABSENT at snapshot nor PITGATE57 ABSENT at snapshot nor PUSH324 PRESENT at snapshot nor PUSH325 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status226.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `a0f01ec0` + short token `a0f01ec`
  + full SHA `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` as found, token form as found `a0f01ec0` + parent-at-snapshot token `ae218326` — token form as found `ae218326` — + short token `ae21832` + full SHA
  `ae218326a120ab0f988219b8033d9b9945cfd6e2` + grandparent token `7e180a82` — token form as found `7e180a82` — + short token `7e180a8` + full SHA `7e180a82417c24bff539a6f5d1c60d70e83d09c8`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11` (counts `CHANGED: 1` / `UNCHANGED: 12` carried at STATUS225),
  remote snapshot tokens
  (`ls-remote origin HEAD = ae218326a120ab0f988219b8033d9b9945cfd6e2` != snapshot HEAD `a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2`, `1 0`; endprobe `ls-remote origin HEAD = a0f01ec0aab01c24c5092e8b6ad2b9eefbf675b2` == HEAD-at-endprobe token `a0f01ec0`, `0 0`),
  disk tokens `48818118656` / `41376198656` / `48808587264` / `41366667264` / `-9531392` / `-80670720` / `-95810912` / `-63213568` / `-47652864` / `-90202112` / `48799387648` / `41357467648` / `-18731008` / `-9199616` / `48805203968` / `41363283968` / `5816320` / `2026-12-12T14:06:04.601356+02:00` / `2026-12-12T14:06:05.793339+02:00` /
  `48898789376` / `41456869376` / `48904429568` / `41462509568` / `5640192` / `48881332224` / `41439412224` / `48865771520` / `41423851520` /
  `49143603200` / `41701683200` /
  `7441920000` / `DISK-GATE PASS` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 48818118656` / `1367084995` / `1367084995B` / `7903002624` / `461082624` / `DELETED-BY-USER-ORDER` / `conditional reclaim 0B` / `1366644356`,
  trio crossing carried tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  snapshot time `2026-12-12T14:05:08.268978+02:00` / `2026-12-12T14:05:09.596564+02:00` /
  `2026-12-12T14:01:52.592755+02:00` / `2026-12-12T14:01:53.756783+02:00` / `2026-12-12T14:02:12.572021+02:00` / `2026-12-12T14:02:13.730667+02:00` /
  `2026-12-12T13:57:42.437075+02:00`),
  named-source tokens per
  source file (STATUS225, RELEASE281, RELEASE280 settled carried,
  HANGSYNTH213, HANGSYNTH212 settled carried,
  PUSH324 (in HEAD tree),
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `scripts/test-status225.py` PRESENT, `scripts/test-release281.py` PRESENT,
  `scripts/test-release280.py` PRESENT, `scripts/test-hangsynth213.py` PRESENT, `scripts/test-hangsynth212.py` PRESENT, `scripts/test-push324.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). PITGATE55 / PITGATE56 / PITGATE57 / PUSH325 siblings are snapshot-only in harness live print for volatile in-flight lanes (present/absent/script/logs/tmp printed only, not asserted), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status226/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status226.py` rc0
  `RESULT PASS` (`logs/phase-status226-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status226.py --seed` rc1
  FAIL on flipped token (`logs/phase-status226-seed.log`).
- Cleanup: `tmp/phase-status226/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status226-pass-postclean.log`,
  `logs/phase-status226-cleanup.log`).
