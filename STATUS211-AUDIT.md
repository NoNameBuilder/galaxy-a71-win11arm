# STATUS211-AUDIT — status delta since STATUS210 (report only)

Lane STATUS211. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status211/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status211-*.log`. Harness:
`scripts/test-status211.py`.

**DISK-GATE FAIL (prominent)**: live free `6661902336` BELOW gate
`7441920000` by `780017664` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS210 start was `6365528064`
(margin `-1076391936` there); STATUS211 start moved up within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status211-inventory.log`, snapshot
2026-12-12T12:45:19.135355+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:45:19.721925+02:00. Endprobe
`logs/phase-status211-endprobe.log` at
2026-12-12T12:45:44.634118+02:00 (endprobe log; §Disk). STATUS210 snapshot carried was
2026-12-12T12:42:03.301922+02:00, live disk `6365528064` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `5a3fd42a9b6881da75b1e794daf1f53ade8be223`
  (full `5a3fd42a9b6881da75b1e794daf1f53ade8be223`, HEADshort-as-found token `5a3fd42a`,
  short token `5a3fd42` — token form as found `5a3fd42a`, plus
  STATUS210 HEAD-at-snapshot token `675777ac` (token form as found `675777ac`, plus
  brief-expected PUSH309 start `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e` — token form as found `7fe8a5e2`) for PUSH309 —
  HEAD actual full as found governs));
  parent `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short
  token `7fe8a5e` — token form as found `7fe8a5e2`). Two commits landed
  since STATUS210 snapshot (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` -> `5a3fd42a9b6881da75b1e794daf1f53ade8be223`; HEAD changed, remote == HEAD at snapshot and at endprobe see C1/C3).
  HEAD changed
  `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `5a3fd42a9b6881da75b1e794daf1f53ade8be223` between STATUS210 snapshot and STATUS211 snapshot;
  HEAD subject at snapshot
  `work: push308 record, status210, release209, health235, assets222, tmpimage210`,
  12 files changed, 2331 insertions(+); HEAD subject at endprobe
  `work: push308 record, status210, release209, health235, assets222, tmpimage210`, 12 files changed, 2331 insertions(+);
  parent-at-snapshot subject
  `work: push307 record, status209, release208, health234, assets221, tmpimage209`,
  12 files changed, 2306 insertions(+).
- `STATUS210-AUDIT.md` PRESENT settled at snapshot worktree (67439 B, 520 lines; script
  `scripts/test-status210.py` PRESENT 21889 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status210` ABSENT = lane cleaned; PRESENT in HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `6365528064` start / `6389518336` end / `6390050816` endprobe there.
- `RELEASE255-AUDIT.md` PRESENT at snapshot worktree (30248 B, 152 lines; script `scripts/test-release255.py` PRESENT 14441 B at snapshot worktree, logs count 1 at snapshot (1 at endprobe, `tmp/phase-release255` PRESENT in-flight at snapshot and at endprobe),
  `tmp/phase-release255` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled audit in flight at freeze, harness logs in-flight after snapshot; folds no gate flip).
- `acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot worktree (102241 B, 268 lines; script `scripts/test-hangsynth197.py` PRESENT 19357 B at snapshot worktree, logs count 1 at snapshot (1 at endprobe, `tmp/phase-hangsynth197` ABSENT at snapshot and at endprobe),
  `tmp/phase-hangsynth197` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze; folds no gate flip).
- `DEVSESS53-AUDIT.md` PRESENT at snapshot worktree (19733 B, 155 lines at snapshot; script `scripts/test-devsess53.py` PRESENT 6769 B at snapshot worktree, logs count 7 at snapshot (7 at endprobe),
  `tmp/phase-devsess53` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze; folds no gate flip).
- `PUSH309-AUDIT.md` ABSENT at snapshot worktree (4517 B at endprobe; script `scripts/test-push309.py` PRESENT 10552 B at snapshot worktree, logs count 4 at snapshot (8 at endprobe, `tmp/phase-push309` ABSENT at endprobe),
  `tmp/phase-push309` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree; audit PRESENT at endprobe, script PRESENT, logs count 8, `tmp/phase-push309` ABSENT at endprobe; PUSH309 record commit not landed — endprobe HEAD is push308 record) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` is parent-at-snapshot token `7fe8a5e2` at snapshot; HEAD actual governs via rev-parse; PUSH309 lane landed audit between snapshot and endprobe, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS210 claim → current evidence token → verdict)

| # | STATUS210 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `675777a`, full `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (HEADshort-as-found token `675777ac`, short token `675777a` — token form as found `675777ac`); HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`); parent-at-endprobe `084b8602c93b7afb3c05d294901737e15c15b150` (`STATUS210-AUDIT.md` C1) | HEAD at inventory snapshot short `5a3fd42`, full `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token form as found `5a3fd42a`, plus brief-expected PUSH309 start token `7fe8a5e2` — token form as found `7fe8a5e2`); HEAD actual at endprobe short `5a3fd42`, full `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (HEADshort-as-found token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`, plus STATUS210 HEAD token `675777ac` — token form as found `675777ac`); parent-at-endprobe `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e` — token form as found `7fe8a5e2`), parent-at-snapshot `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e` — token form as found `7fe8a5e2`), grandparent `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`), ancestor `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860` — token form as found `084b8602`), ancestor `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201` — token form as found `b05a2014`), ancestor `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`). Two commits landed since STATUS210 snapshot (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` -> `5a3fd42a9b6881da75b1e794daf1f53ade8be223`); no commit landed between snapshot and endprobe (HEAD unchanged `5a3fd42a9b6881da75b1e794daf1f53ade8be223`). HEAD-at-snapshot subject (quoted): `work: push308 record, status210, release209, health235, assets222, tmpimage210`, 12 files changed, 2331 insertions(+). HEAD-at-endprobe subject: `work: push308 record, status210, release209, health235, assets222, tmpimage210`, 12 files changed, 2331 insertions(+). Parent-at-snapshot subject: `work: push307 record, status209, release208, health234, assets221, tmpimage209`, 12 files changed, 2306 insertions(+). Grandparent subject: `work: push306 record, status208, release207, health233, assets220, tmpimage208`, 12 files changed, 2262 insertions(+). `STATUS210-AUDIT.md` PRESENT settled at snapshot worktree; `RELEASE255-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot; `DEVSESS53-AUDIT.md` PRESENT at snapshot; `PUSH309-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS210-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-312-g5a3fd42`; describe at endprobe `v0.1.0-alpha-312-g5a3fd42`; STATUS210 describe at endprobe `v0.1.0-alpha-310-g675777a` carried; `v0.2.0-alpha-absent` (STATUS210 carried) | UNCHANGED |
| C3 | Remote equality at STATUS210 endprobe: `git ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == local HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` at STATUS210 endprobe (`STATUS210-AUDIT.md` C3) | Equality holds at STATUS210 carried form and at STATUS211 inventory and endprobe: at inventory `ls-remote origin HEAD = 5a3fd42a9b6881da75b1e794daf1f53ade8be223` == local HEAD full SHA `5a3fd42a9b6881da75b1e794daf1f53ade8be223` at snapshot 2026-12-12T12:45:19.135355+02:00 (inventory log), `0 0`; at endprobe local HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223` and remote `5a3fd42a9b6881da75b1e794daf1f53ade8be223` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS210 precedent (remote/host equality fact unchanged; HEAD and remote both moved together between STATUS210 snapshot and STATUS211 snapshot, see §Git). Brief-expected start `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` is parent-at-snapshot token `7fe8a5e2` and STATUS210 delivery HEAD; PUSH309 audit landed between snapshot and endprobe — no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS210-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE255 PRESENT at snapshot folds no photo; HANGSYNTH197 PRESENT at snapshot folds no photo; DEVSESS53 PRESENT at snapshot folds no photo; PUSH309 ABSENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS210-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS210; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS210-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6365528064` margin `-1076391936` vs gate `7441920000`, start `6365528064` end `6389518336`, within-lane `23990272`; **DISK-GATE FAIL** there (`STATUS210-AUDIT.md` C7) | STATUS211 live `6661902336` margin `-780017664` at 2026-12-12T12:45:19.135355+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6661902336` BELOW gate `7441920000` by `780017664`** — gate watch remains gate-FAIL, not margin-shrink. STATUS210 `6365528064` / `-1076391936` start and `6389518336` / `-1052401664` end carried; delta `296374272` vs STATUS210 start (start-vs-start form). End `6661672960` margin `-780247040`, within-lane `-229376`. Endprobe `6656532480` margin `-785387520` at 2026-12-12T12:45:44.634118+02:00 (endprobe log; §Disk), delta vs start `-5369856`, delta vs end `-5140480`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS211 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS210-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` identical to STATUS210 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS210 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE255 PRESENT at snapshot folds no flash GO; HANGSYNTH197 PRESENT at snapshot folds no flash GO; DEVSESS53 PRESENT at snapshot folds no flash GO; PUSH309 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS210-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (no new bundle for PHONE-READY, §Git); RELEASE255 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH197 PRESENT at snapshot supplies no U-gap reopening; DEVSESS53 PRESENT at snapshot supplies no U-gap reopening; PUSH309 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY52 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS210-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE255 PRESENT at snapshot supplies none; HANGSYNTH197 PRESENT at snapshot supplies none; DEVSESS53 PRESENT at snapshot supplies none; PUSH309 ABSENT at snapshot supplies none; PHONEREADY52 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE253-AUDIT.md` sibling snapshot-or-absent in STATUS210 was `RELEASE253-AUDIT.md` PRESENT at snapshot in STATUS210-era (§Git form carried) (`STATUS210-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE254-AUDIT.md` PRESENT settled carried at snapshot (30374 B, 152 lines, script `scripts/test-release254.py` PRESENT at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE255-AUDIT.md` PRESENT at snapshot folds none (settled audit in flight at freeze). `acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (94108 B, 256 lines) folds none. `DEVSESS53-AUDIT.md` PRESENT at snapshot folds none. `PITGATE49-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY52-AUDIT.md` PRESENT at snapshot folds none. `PUSH309-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS210-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS210 carried + live readlink this lane). No fetch verdict since STATUS210 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS210-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot (197 PRESENT at snapshot), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE254 PRESENT settled carried at snapshot. RELEASE255 PRESENT at snapshot folds no chain flip; HANGSYNTH197 PRESENT at snapshot folds no chain flip; DEVSESS53 PRESENT at snapshot folds no chain flip; PITGATE49 PRESENT settled at snapshot folds no chain flip; PUSH309 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS210 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS210) stands; RELEASE254 PRESENT settled carried at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH197 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE255 PRESENT at snapshot,
HANGSYNTH197 PRESENT at snapshot, DEVSESS53 PRESENT at snapshot, PITGATE49 PRESENT settled at snapshot, PUSH309 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS210 snapshot (2026-12-12T12:42:03.301922+02:00, HEAD endprobe `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`):
`STATUS210-AUDIT.md` PRESENT settled at snapshot worktree (67439 B, 520 lines; script PRESENT 21889 B worktree, logs count 6, tmp ABSENT;
PRESENT in HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 1` there, disk `6365528064` start / `6389518336` end there);
`RELEASE255-AUDIT.md` PRESENT at snapshot (30248 B, 152 lines; script PRESENT 14441 B at snapshot, logs count 1 at snapshot (1 at endprobe), tmp PRESENT in-flight at snapshot and at endprobe;
absent from HEAD-at-snapshot tree; folds no gate flip);
`RELEASE254-AUDIT.md` PRESENT settled carried at snapshot (30374 B, 152 lines; script `scripts/test-release254.py` PRESENT at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot (audit PRESENT 102241 B, 268 lines, script PRESENT 19357 B at snapshot, logs count 1 at snapshot (1 at endprobe), tmp ABSENT at snapshot and at endprobe;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 94108 B, 256 lines, script PRESENT 17982 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`DEVSESS53-AUDIT.md` PRESENT at snapshot (audit PRESENT 19733 B, 155 lines at snapshot, script PRESENT 6769 B at snapshot, logs count 7 at snapshot (7 at endprobe), tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE49-AUDIT.md` PRESENT settled at snapshot (9621 B, 193 lines; script PRESENT 8059 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PHONEREADY52-AUDIT.md` PRESENT at snapshot worktree (11837 B, 140 lines; script PRESENT 11637 B, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot (12692 B, 143 lines; script `scripts/test-photorec50.py` PRESENT 7564 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PUSH309-AUDIT.md` ABSENT at snapshot (audit ABSENT, script PRESENT 10552 B at snapshot, logs count 4 at snapshot, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit PRESENT 4517 B (script PRESENT, logs count 8 at endprobe, `tmp/phase-push309` ABSENT at endprobe) at endprobe — landed between snapshot and endprobe; PUSH309 record commit not landed — endprobe HEAD is push308 record; folds no gate flip);
`PUSH308-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4563 B worktree, 50 lines; script `scripts/test-push308.py` PRESENT, logs count carried, tmp ABSENT; PRESENT in HEAD-at-snapshot tree; folds no gate flip).
HEAD changed since STATUS210 endprobe before snapshot (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `5a3fd42a9b6881da75b1e794daf1f53ade8be223` at STATUS211 snapshot, via `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`),
no commit landed between snapshot and endprobe (HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223` at both),
remote value moved with HEAD before snapshot (remote at snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` == local snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223`, `0 0` at snapshot; remote at endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223` == local endprobe HEAD, `0 0`; C3 verdict UNCHANGED),
and disk values moved among STATUS210 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE255-snapshot folds none; RELEASE254-settled folds none; HANGSYNTH197-snapshot folds none; HANGSYNTH196-settled folds none; DEVSESS53-snapshot folds none; PITGATE49-settled folds none; PHONEREADY52-snapshot folds none; PUSH309-absent-at-snapshot folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42`, subject `work: push308 record, status210, release209, health235, assets222, tmpimage210`); `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e`, subject `work: push307 record, status209, release208, health234, assets221, tmpimage209`); `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a`, subject `work: push306 record, status208, release207, health233, assets220, tmpimage208`); `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860`, subject `work: push305 record, status207, release206, health232, assets219, tmpimage207`); `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201`, subject `work: push304 record, status206, release205, health231, assets218, tmpimage206`); `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`) — token form as found `5a3fd42a` for HEAD-at-snapshot, `5a3fd42a` for HEAD-at-endprobe (STATUS211), `7fe8a5e2` for parent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push308 record, status210, release209, health235, assets222, tmpimage210`.
  Bundle = ASSETS222/HEALTH235/PUSH308/RELEASE209/STATUS210/TMPIMAGE210 audits + scripts (12 files changed, 2331 insertions(+))
  (endprobe `show --stat` at snapshot HEAD; `STATUS210-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS211-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push308 record, status210, release209, health235, assets222, tmpimage210` (12 files changed, 2331 insertions(+); PUSH309 record commit not landed `5a3fd42a9b6881da75b1e794daf1f53ade8be223` before snapshot, token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`).
  Bundle at endprobe = ASSETS222/HEALTH235/PUSH308/RELEASE209/STATUS210/TMPIMAGE210 audits + scripts (12 files changed, 2331 insertions(+)).
  Parent-at-snapshot bundle = ASSETS221/HEALTH234/PUSH307/RELEASE208/STATUS209/TMPIMAGE209 audits + scripts (12 files changed, 2306 insertions(+)) (STATUS210 delivery `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`; ancestor bundles carried: 12 files changed, 2262 insertions(+) push306 bundle).
  `RELEASE255-AUDIT.md` /
  `acpi/HANGSYNTH197-AUDIT.md` /
  `DEVSESS53-AUDIT.md` /
  `PUSH309-AUDIT.md` /
  `PUSH308-AUDIT.md` /
  `STATUS210-AUDIT.md` /
  `STATUS211-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle, except `STATUS210-AUDIT.md` and `PUSH308-AUDIT.md` PRESENT in HEAD tree as settled worktree files from the push308-record commit, not bundle-folded claims here.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS210 headline HEAD was `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`
  — HEAD changed since at snapshot (C1 CHANGED; two commits landed). Brief-expected full `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` is parent-at-snapshot (PUSH309 start expected); HEAD at inventory snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` token `5a3fd42a`, HEAD at endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223` token `5a3fd42a`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 5a3fd42a9b6881da75b1e794daf1f53ade8be223`
  == local HEAD full SHA `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223` == remote `5a3fd42a9b6881da75b1e794daf1f53ade8be223` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `5a3fd42a`;
  remote value moved with HEAD since STATUS210 snapshot).
- STATUS210 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS210-AUDIT.md` PRESENT at snapshot (67439 B, 520 lines; script `scripts/test-status210.py` PRESENT 21889 B at snapshot worktree;
  `logs/phase-status210-*` count 6 at snapshot;
  `tmp/phase-status210` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `6365528064` start there. Folds no gate flip.
- RELEASE255 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE255-AUDIT.md` PRESENT at snapshot (30248 B, 152 lines; script `scripts/test-release255.py` PRESENT 14441 B at snapshot;
  `logs/phase-release255-*` count 1 at snapshot (1 at endprobe);
  `tmp/phase-release255` PRESENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — settled audit in flight at freeze, successor recheck. Folds no gate flip.
- RELEASE254 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE254-AUDIT.md` PRESENT settled carried at snapshot (30374 B, 152 lines; script `scripts/test-release254.py` PRESENT at snapshot;
  `logs/phase-release254-*` count 5 at snapshot;
  `tmp/phase-release254` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH197 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH197-AUDIT.md` PRESENT at inventory snapshot (102241 B, 268 lines; script `scripts/test-hangsynth197.py` PRESENT 19357 B at snapshot;
  `logs/phase-hangsynth197-*` count 1 at snapshot (1 at endprobe);
  `tmp/phase-hangsynth197` ABSENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — settled at freeze. Folds no gate flip.
- HANGSYNTH196 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (94108 B, 256 lines; script `scripts/test-hangsynth196.py` PRESENT 17982 B at snapshot;
  `logs/phase-hangsynth196-*` count 5 at snapshot;
  `tmp/phase-hangsynth196` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- DEVSESS53 sibling snapshot-or-absent PRESENT at snapshot:
  `DEVSESS53-AUDIT.md` PRESENT at inventory snapshot (19733 B, 155 lines at snapshot; script `scripts/test-devsess53.py` PRESENT 6769 B at snapshot;
  `logs/phase-devsess53-*` count 7 at snapshot (7 at endprobe);
  `tmp/phase-devsess53` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — settled at freeze, successor recheck. Folds no gate flip.
- PITGATE49 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE49-AUDIT.md` PRESENT settled at snapshot (9621 B, 193 lines; script `scripts/test-pitgate49.py` PRESENT 8059 B at snapshot;
  `logs/phase-pitgate49-*` count 6 at snapshot;
  `tmp/phase-pitgate49` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PHONEREADY52 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY52-AUDIT.md` PRESENT at inventory snapshot (11837 B, 140 lines; script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot;
  `logs/phase-phoneready52-*` count 7 at snapshot;
  `tmp/phase-phoneready52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PUSH309 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH309-AUDIT.md` ABSENT at inventory snapshot (4517 B at endprobe; script `scripts/test-push309.py` PRESENT 10552 B at snapshot;
  `logs/phase-push309-*` count 4 at snapshot (8 at endprobe);
  `tmp/phase-push309` PRESENT at snapshot (in-flight), ABSENT at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`; audit PRESENT at endprobe (script PRESENT, logs count 8, `tmp/phase-push309` ABSENT); PUSH309 record commit not landed — endprobe HEAD is push308 record) — HEAD actual governs via rev-parse (`5a3fd42a9b6881da75b1e794daf1f53ade8be223` token `5a3fd42a` at snapshot; PUSH309 lane in flight at snapshot, successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS210). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS210). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS210 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS210 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS210. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS210 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `5a3fd42a` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE255 PRESENT at snapshot folds no photo; HANGSYNTH197 PRESENT at snapshot folds no photo; DEVSESS53 PRESENT at snapshot folds no photo; PUSH309 ABSENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE255/HANGSYNTH197/DEVSESS53/PUSH309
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
   At HEAD-at-snapshot, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane. RELEASE254 PIT 389B rc2 there folds no dump; PITGATE49 PIT token absent there folds no dump; HANGSYNTH197 PRESENT at snapshot folds no dump; PHONEREADY52 PRESENT at snapshot folds no dump; PUSH309 ABSENT at snapshot folds no dump; RELEASE255 PRESENT at snapshot folds no dump.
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
   RELEASE255 PRESENT at snapshot folds no supply change; HANGSYNTH197 PRESENT at snapshot folds no supply change; DEVSESS53 PRESENT at snapshot folds no supply change; PUSH309 ABSENT at snapshot folds no supply change.
   Those folds are committed @HEAD-at-snapshot / in parent chain blobs unchanged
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
   start `6661902336` margin `-780017664`, end `6661672960` margin
   `-780247040`, endprobe `6656532480` margin `-785387520`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS210 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS211 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS210 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS210 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE254 PRESENT settled carried at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS210,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH197 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE254 PRESENT settled carried at snapshot, carried). RELEASE255 PRESENT at snapshot, HANGSYNTH197 PRESENT at snapshot, DEVSESS53 PRESENT at snapshot, PITGATE49 PRESENT settled at snapshot, PUSH309 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS210 live `6365528064`, margin `-1076391936`;
  STATUS210 end `6389518336`, margin `-1052401664`;
  STATUS210 endprobe `6390050816`, margin `-1051869184`;
  STATUS209 live `6425878528`, margin `-1016041472`;
  STATUS209 end `6399717376`, margin `-1042202624`;
  STATUS209 endprobe `6423674880`, margin `-1018245120`;
  gate `7441920000`.
  delta STATUS211-start vs STATUS210-start `296374272`, STATUS211-start vs STATUS210-end `272384000`, STATUS211-start vs STATUS210-endprobe `271851520`, STATUS211 within-lane end-vs-start `-229376`, STATUS210 within-lane end-vs-start `23990272`, STATUS211-endprobe vs STATUS211-start `-5369856`, STATUS211-endprobe vs STATUS211-end `-5140480`.
  STATUS210 snapshot carried was 2026-12-12T12:42:03.301922+02:00 (end 2026-12-12T12:42:05.873801+02:00, endprobe 2026-12-12T12:42:12.382503+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS210 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS211 inventory start:
  `DF_FREE 6661902336`, margin `-780017664` vs gate `7441920000` at 2026-12-12T12:45:19.135355+02:00
  snapshot (inventory log). `6661902336 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS210 start:
  `6661902336-6365528064=296374272` free (delta token `296374272`).
  Second snapshot at inventory end: `6661672960`, margin `-780247040`
  at 2026-12-12T12:45:19.721925+02:00,
  delta vs start `-229376` (volatile within-lane, concurrent lanes),
  delta vs STATUS210 start `296144896`. STATUS210 within-lane carried:
  end vs start `23990272`. Third reading endprobe: `6656532480`, margin `-785387520`
  at 2026-12-12T12:45:44.634118+02:00 (endprobe log),
  delta vs start `-5369856`, delta vs end `-5140480` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS211
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS210→211 delta `296374272` folds no growth claim;
  re-measure live before any build. Margin went from STATUS210 `-1076391936` to `-780017664` — **watch gate `7441920000` prominently: FAIL at STATUS211 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6661902336+1366644356=8028546692 > 7441920000; start-form 6661902336+1366644356=8028546692 > 7441920000; end-form 6661672960+1366644356=8028317316 > 7441920000; endprobe-form 6656532480+1366644356=8023176836 > 7441920000; post-crossing margins `586626692` / `586397316` / `581256836`).
- RELEASE255/HANGSYNTH197/DEVSESS53/PUSH309 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between snapshot and endprobe (HEAD unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS211 snapshot
  2026-12-12T12:45:19.135355+02:00 remaining-hours note: LIVE remaining
  `7.69` h to the fd10 20:26 crossing (`7:41` remaining, 27677 s),
  `7.69` h to the pack10 20:26 crossing (`7:41` remaining, 27691 s),
  `9.19` h to the 21:56 crossing (`9:11` remaining, 33092 s)
  today 2026-12-12 (+02:00) — brief-rounded `7.73` / `9.24` h carried form at TMPIMAGE292. STATUS210 carried remaining tokens:
  `7.74` / `7.75` / `9.25` / `7:44` / `9:14` / `27871` / `27885` / `33286`. At STATUS211 endprobe 2026-12-12T12:45:44.634118+02:00 remaining tokens: `27652` / `27666` / `33067` s, `7.68` / `9.19` h, `7:40` / `9:11`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE254 PRESENT settled carried at snapshot / RELEASE255 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE254-AUDIT.md` PRESENT settled carried at snapshot (30374 B, 152 lines, script `scripts/test-release254.py` PRESENT at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE253-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30238 B carried, script `scripts/test-release253.py` PRESENT at snapshot, logs count carried, tmp at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE255-AUDIT.md` PRESENT at snapshot (audit PRESENT 30248 B, 152 lines, script PRESENT 14441 B at snapshot, logs count 1 at inventory snapshot (1 at endprobe), tmp PRESENT in-flight at snapshot and at endprobe, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH197-AUDIT.md` PRESENT at snapshot (audit PRESENT 102241 B, 268 lines, script PRESENT 19357 B at snapshot, logs count 1 at inventory snapshot (1 at endprobe), tmp ABSENT at snapshot and at endprobe, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 94108 B, 256 lines, script PRESENT 17982 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there) folds none.
`DEVSESS53-AUDIT.md` PRESENT at snapshot (audit PRESENT 19733 B, 155 lines, script PRESENT 6769 B at snapshot, logs count 7 at inventory snapshot (7 at endprobe), tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `SPEC-CURRENT` there) folds none.
`PITGATE49-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9621 B, 193 lines, script `scripts/test-pitgate49.py` PRESENT 8059 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY52-AUDIT.md` PRESENT at snapshot (audit PRESENT 11837 B, 140 lines, script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12692 B, script PRESENT 7564 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH309-AUDIT.md` ABSENT at snapshot (4517 B at endprobe; audit ABSENT at snapshot (script PRESENT 10552 B, logs count 4 at inventory snapshot (8 at endprobe), tmp PRESENT in-flight at snapshot, ABSENT at endprobe), absent from HEAD-at-snapshot tree) folds none.
`PUSH308-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4563 B, script PRESENT at snapshot, logs count carried, `tmp/phase-push308` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS210-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 67439 B, 520 lines, script PRESENT 21889 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS209-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 64470 B carried, script PRESENT carried at snapshot, logs count carried, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree via parent) folds none.
Neither HEAD-at-snapshot (`5a3fd42a9b6881da75b1e794daf1f53ade8be223`, subject quoted C1) nor HEAD-at-endprobe (`5a3fd42a9b6881da75b1e794daf1f53ade8be223`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE255 PRESENT at snapshot nor
RELEASE254 PRESENT settled carried at snapshot nor
HANGSYNTH197 PRESENT at snapshot nor HANGSYNTH196 PRESENT settled at snapshot nor PITGATE49 PRESENT settled at snapshot nor PHONEREADY52 PRESENT at snapshot nor PUSH309 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status211.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `5a3fd42a` + short token `5a3fd42`
  + full SHA `5a3fd42a9b6881da75b1e794daf1f53ade8be223` as found, token form as found `5a3fd42a` + HEAD-at-endprobe token `5a3fd42a` — token form as found `5a3fd42a` — + short token `5a3fd42` + full SHA
  `5a3fd42a9b6881da75b1e794daf1f53ade8be223` + parent-at-snapshot token `7fe8a5e2` — token form as found `7fe8a5e2` — + short token `7fe8a5e` (token form as found `7fe8a5e2`) + full SHA
  `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = 5a3fd42a9b6881da75b1e794daf1f53ade8be223` == snapshot HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223`, `0 0`; endprobe `ls-remote origin HEAD = 5a3fd42a9b6881da75b1e794daf1f53ade8be223` == remote, equality verdict unchanged),
  disk tokens `6661902336` / `-780017664` / `6656532480` / `-785387520` / `-5369856` / `296374272` / `272384000` / `271851520` / `-5140480` /
  `6365528064` / `-1076391936` / `6389518336` / `-1052401664` / `6390050816` / `-1051869184` / `6661672960` / `-780247040` / `-229376` / `23990272` /
  `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6661902336` / `8028546692` / `8028317316` / `8023176836` / `586626692` / `586397316` / `581256836` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.69` / `9.19` / `7:41` / `9:11` / `27677` / `27691` / `33092` / `27652` / `27666` / `33067` / `7.68` / `7:40` /
  `7.74` / `7.75` / `9.25` / `7:44` / `9:14` / `27871` / `27885` / `33286` /
  snapshot time `2026-12-12T12:45:19.135355+02:00` / `2026-12-12T12:45:19.721925+02:00` / `2026-12-12T12:45:44.634118+02:00` /
  `2026-12-12T12:42:03.301922+02:00` / `2026-12-12T12:42:05.873801+02:00` / `2026-12-12T12:42:12.382503+02:00`), named-source tokens per
  source file (STATUS210, RELEASE254 settled carried, RELEASE255 at snapshot,
  HANGSYNTH197 at snapshot, HANGSYNTH196 settled carried,
  DEVSESS53 at snapshot, PITGATE49 settled at snapshot, PHONEREADY52 at snapshot,
  PHOTOREC50 settled carried, PUSH309 at endprobe, PUSH308 in HEAD tree,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release254.py` PRESENT, `scripts/test-release255.py` PRESENT, `scripts/test-hangsynth197.py` PRESENT, `scripts/test-hangsynth196.py` PRESENT, `scripts/test-devsess53.py` PRESENT, `scripts/test-push309.py` PRESENT, `scripts/test-push308.py` PRESENT, `scripts/test-phoneready52.py` PRESENT, `scripts/test-photorec50.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH309 present print only, HANGSYNTH197 present print only, DEVSESS53 present print only, RELEASE255 present print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status211/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status211.py` rc0
  `RESULT PASS` (`logs/phase-status211-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status211.py --seed` rc1
  FAIL on flipped token (`logs/phase-status211-seed.log`).
- Cleanup: `tmp/phase-status211/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status211-pass-postclean.log`,
  `logs/phase-status211-cleanup.log`).
