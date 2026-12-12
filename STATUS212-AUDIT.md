# STATUS212-AUDIT — status delta since STATUS211 (report only)

Lane STATUS212. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status212/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status212-*.log`. Harness:
`scripts/test-status212.py`.

**DISK-GATE FAIL (prominent)**: live free `6618652672` BELOW gate
`7441920000` by `823267328` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS211 start was `6661902336`
(margin `-780017664` there); STATUS212 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status212-inventory.log`, snapshot
2026-12-12T12:48:01.650671+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:48:02.317413+02:00. Endprobe
`logs/phase-status212-endprobe.log` at
2026-12-12T12:48:11.558709+02:00 (endprobe log; §Disk). STATUS211 snapshot carried was
2026-12-12T12:45:19.135355+02:00, live disk `6661902336` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`
  (full `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, HEADshort-as-found token `e3a889c3`,
  short token `e3a889c` — token form as found `e3a889c3`, plus
  STATUS211 HEAD-at-snapshot token `5a3fd42a` (token form as found `5a3fd42a`, plus
  brief-expected PUSH310 start `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`) for PUSH310 —
  HEAD actual full as found governs));
  parent `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short
  token `5a3fd42` — token form as found `5a3fd42a`). One commit landed
  since STATUS211 snapshot (`5a3fd42a9b6881da75b1e794daf1f53ade8be223` -> `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`; HEAD changed, remote == HEAD at snapshot and at endprobe see C1/C3).
  HEAD changed
  `5a3fd42a9b6881da75b1e794daf1f53ade8be223` -> `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` between STATUS211 snapshot and STATUS212 snapshot;
  HEAD subject at snapshot
  `work: push309 record, status211, release210, health236, assets223, tmpimage211`,
  12 files changed, 2264 insertions(+); HEAD subject at endprobe
  `work: push309 record, status211, release210, health236, assets223, tmpimage211`, 12 files changed, 2264 insertions(+);
  parent-at-snapshot subject
  `work: push308 record, status210, release209, health235, assets222, tmpimage210`,
  12 files changed, 2331 insertions(+).
- `STATUS211-AUDIT.md` PRESENT settled at snapshot worktree (56172 B, 465 lines; script
  `scripts/test-status211.py` PRESENT 16760 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status211` ABSENT = lane cleaned; PRESENT in HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6661902336` start / `6661672960` end / `6656532480` endprobe there.
- `RELEASE256-AUDIT.md` PRESENT at snapshot worktree (30316 B, 152 lines; script `scripts/test-release256.py` PRESENT 14531 B at snapshot worktree, logs count 5 at snapshot (5 at endprobe, `tmp/phase-release256` ABSENT at snapshot and at endprobe),
  `tmp/phase-release256` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze; folds no gate flip).
- `acpi/HANGSYNTH198-AUDIT.md` ABSENT at snapshot worktree (112263 B at endprobe; script `scripts/test-hangsynth198.py` ABSENT at snapshot worktree, logs count 1 at snapshot (1 at endprobe, `tmp/phase-hangsynth198` PRESENT at snapshot and at endprobe),
  `tmp/phase-hangsynth198` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree; audit PRESENT at endprobe, script ABSENT at endprobe, logs count 1, `tmp/phase-hangsynth198` PRESENT at endprobe) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `5a3fd42a9b6881da75b1e794daf1f53ade8be223` is parent-at-snapshot token `5a3fd42a` at snapshot; HEAD actual governs via rev-parse; HANGSYNTH198 lane landed audit between snapshot and endprobe, successor recheck; folds no gate flip).
- `PHOTOREC51-AUDIT.md` PRESENT at snapshot worktree (12901 B, 146 lines at snapshot; script `scripts/test-photorec51.py` PRESENT 6676 B at snapshot worktree, logs count 6 at snapshot (6 at endprobe),
  `tmp/phase-photorec51` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze; folds no gate flip).
- `PUSH310-AUDIT.md` ABSENT at snapshot worktree (4550 B at endprobe; script `scripts/test-push310.py` PRESENT 10552 B at snapshot worktree, logs count 6 at snapshot (8 at endprobe, `tmp/phase-push310` ABSENT at endprobe),
  `tmp/phase-push310` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree; audit PRESENT at endprobe, script PRESENT, logs count 8, `tmp/phase-push310` ABSENT at endprobe; PUSH310 record commit not landed — endprobe HEAD is push309 record) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `5a3fd42a9b6881da75b1e794daf1f53ade8be223` is parent-at-snapshot token `5a3fd42a` at snapshot; HEAD actual governs via rev-parse; PUSH310 lane landed audit between snapshot and endprobe, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS211 claim → current evidence token → verdict)

| # | STATUS211 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `5a3fd42`, full `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (HEADshort-as-found token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`); HEAD-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`); parent-at-endprobe `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (`STATUS211-AUDIT.md` C1) | HEAD at inventory snapshot short `e3a889c`, full `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token form as found `e3a889c3`, plus brief-expected PUSH310 start token `5a3fd42a` — token form as found `5a3fd42a`); HEAD actual at endprobe short `e3a889c`, full `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (HEADshort-as-found token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`, plus STATUS211 HEAD token `5a3fd42a` — token form as found `5a3fd42a`); parent-at-endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`), parent-at-snapshot `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`), grandparent `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e` — token form as found `7fe8a5e2`), ancestor `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`), ancestor `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860` — token form as found `084b8602`), ancestor `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201` — token form as found `b05a2014`), ancestor `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`). One commit landed since STATUS211 snapshot (`5a3fd42a9b6881da75b1e794daf1f53ade8be223` -> `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`); no commit landed between snapshot and endprobe (HEAD unchanged `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`). HEAD-at-snapshot subject (quoted): `work: push309 record, status211, release210, health236, assets223, tmpimage211`, 12 files changed, 2264 insertions(+). HEAD-at-endprobe subject: `work: push309 record, status211, release210, health236, assets223, tmpimage211`, 12 files changed, 2264 insertions(+). Parent-at-snapshot subject: `work: push308 record, status210, release209, health235, assets222, tmpimage210`, 12 files changed, 2331 insertions(+). Grandparent subject: `work: push307 record, status209, release208, health234, assets221, tmpimage209`, 12 files changed, 2306 insertions(+). `STATUS211-AUDIT.md` PRESENT settled at snapshot worktree; `RELEASE256-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH198-AUDIT.md` ABSENT at snapshot; `PHOTOREC51-AUDIT.md` PRESENT at snapshot; `PUSH310-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS211-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-313-ge3a889c`; describe at endprobe `v0.1.0-alpha-313-ge3a889c`; STATUS211 describe at endprobe `v0.1.0-alpha-312-g5a3fd42` carried; `v0.2.0-alpha-absent` (STATUS211 carried) | UNCHANGED |
| C3 | Remote equality at STATUS211 endprobe: `git ls-remote origin HEAD = 5a3fd42a9b6881da75b1e794daf1f53ade8be223` == local HEAD `5a3fd42a9b6881da75b1e794daf1f53ade8be223` at STATUS211 endprobe (`STATUS211-AUDIT.md` C3) | Equality holds at STATUS211 carried form and at STATUS212 inventory and endprobe: at inventory `ls-remote origin HEAD = e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == local HEAD full SHA `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` at snapshot 2026-12-12T12:48:01.650671+02:00 (inventory log), `0 0`; at endprobe local HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` and remote `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS211 precedent (remote/host equality fact unchanged; HEAD and remote both moved together between STATUS211 snapshot and STATUS212 snapshot, see §Git). Brief-expected start `5a3fd42a9b6881da75b1e794daf1f53ade8be223` is parent-at-snapshot token `5a3fd42a` and STATUS211 delivery HEAD; PUSH310 audit landed between snapshot and endprobe — no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS211-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE256 PRESENT at snapshot folds no photo; HANGSYNTH198 ABSENT at snapshot folds no photo; PHOTOREC51 PRESENT at snapshot folds no photo; PUSH310 ABSENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS211-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS211; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS211-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6661902336` margin `-780017664` vs gate `7441920000`, start `6661902336` end `6661672960`, within-lane `-229376`; **DISK-GATE FAIL** there (`STATUS211-AUDIT.md` C7) | STATUS212 live `6618652672` margin `-823267328` at 2026-12-12T12:48:01.650671+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6618652672` BELOW gate `7441920000` by `823267328`** — gate watch remains gate-FAIL, not margin-shrink. STATUS211 `6661902336` / `-780017664` start and `6661672960` / `-780247040` end carried; delta `-43249664` vs STATUS211 start (start-vs-start form). End `6618652672` margin `-823267328`, within-lane `0`. Endprobe `6593347584` margin `-848572416` at 2026-12-12T12:48:11.558709+02:00 (endprobe log; §Disk), delta vs start `-25305088`, delta vs end `-25305088`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS212 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS211-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` identical to STATUS211 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS211 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE256 PRESENT at snapshot folds no flash GO; HANGSYNTH198 ABSENT at snapshot folds no flash GO; PHOTOREC51 PRESENT at snapshot folds no flash GO; PUSH310 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS211-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (no new bundle for PHONE-READY, §Git); RELEASE256 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH198 ABSENT at snapshot supplies no U-gap reopening; PHOTOREC51 PRESENT at snapshot supplies no U-gap reopening; PUSH310 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY52 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS211-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE256 PRESENT at snapshot supplies none; HANGSYNTH198 ABSENT at snapshot supplies none; PHOTOREC51 PRESENT at snapshot supplies none; PUSH310 ABSENT at snapshot supplies none; PHONEREADY52 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE254-AUDIT.md` sibling snapshot-or-absent in STATUS211 was `RELEASE254-AUDIT.md` PRESENT at snapshot in STATUS211-era (§Git form carried) (`STATUS211-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE255-AUDIT.md` PRESENT settled carried at snapshot (30248 B, 152 lines, script `scripts/test-release255.py` PRESENT at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE256-AUDIT.md` PRESENT at snapshot folds none (settled audit at freeze). `acpi/HANGSYNTH198-AUDIT.md` ABSENT at snapshot folds none. `acpi/HANGSYNTH197-AUDIT.md` PRESENT settled at snapshot (102241 B, 268 lines) folds none. `PHOTOREC51-AUDIT.md` PRESENT at snapshot folds none. `PITGATE50-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY52-AUDIT.md` PRESENT at snapshot folds none. `PUSH310-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS211-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS211 carried + live readlink this lane). No fetch verdict since STATUS211 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS211-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH198-AUDIT.md` PRESENT at endprobe (198 ABSENT at snapshot, PRESENT at endprobe), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE255 PRESENT settled carried at snapshot. RELEASE256 PRESENT at snapshot folds no chain flip; HANGSYNTH198 ABSENT at snapshot folds no chain flip; PHOTOREC51 PRESENT at snapshot folds no chain flip; PITGATE50 PRESENT settled at snapshot folds no chain flip; PUSH310 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS211 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS211) stands; RELEASE255 PRESENT settled carried at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH198 PRESENT at endprobe
the same `PASS-L5` fact. RELEASE256 PRESENT at snapshot,
HANGSYNTH198 ABSENT at snapshot, PHOTOREC51 PRESENT at snapshot, PITGATE50 PRESENT settled at snapshot, PUSH310 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS211 snapshot (2026-12-12T12:45:19.135355+02:00, HEAD endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223`):
`STATUS211-AUDIT.md` PRESENT settled at snapshot worktree (56172 B, 465 lines; script PRESENT 16760 B worktree, logs count 6, tmp ABSENT;
PRESENT in HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6661902336` start / `6661672960` end there);
`RELEASE256-AUDIT.md` PRESENT at snapshot (30316 B, 152 lines; script PRESENT 14531 B at snapshot, logs count 5 at snapshot (5 at endprobe), tmp ABSENT at snapshot and at endprobe;
absent from HEAD-at-snapshot tree; folds no gate flip);
`RELEASE255-AUDIT.md` PRESENT settled carried at snapshot (30248 B, 152 lines; script `scripts/test-release255.py` PRESENT at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH198-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1 at snapshot, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit PRESENT 112263 B (280 lines, script ABSENT at endprobe, logs count 1 at endprobe, `tmp/phase-hangsynth198` PRESENT at endprobe) at endprobe — landed between snapshot and endprobe; folds no gate flip);
`acpi/HANGSYNTH197-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 102241 B, 268 lines, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PHOTOREC51-AUDIT.md` PRESENT at snapshot (audit PRESENT 12901 B, 146 lines, script PRESENT 6676 B at snapshot, logs count 6 at snapshot (6 at endprobe), tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`DEVSESS53-AUDIT.md` PRESENT at snapshot (audit PRESENT 19733 B, 155 lines at snapshot, logs count 7 at snapshot (7 at endprobe), tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE50-AUDIT.md` PRESENT settled at snapshot (9152 B, 185 lines; script PRESENT 7900 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PHONEREADY52-AUDIT.md` PRESENT at snapshot worktree (11837 B, 140 lines; script PRESENT 11637 B, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot (12692 B, 143 lines; script `scripts/test-photorec50.py` PRESENT 7564 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PUSH310-AUDIT.md` ABSENT at snapshot (audit ABSENT, script PRESENT 10552 B at snapshot, logs count 6 at snapshot, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit PRESENT 4550 B (50 lines, script PRESENT, logs count 8 at endprobe, `tmp/phase-push310` ABSENT at endprobe) at endprobe — landed between snapshot and endprobe; PUSH310 record commit not landed — endprobe HEAD is push309 record; folds no gate flip);
`PUSH309-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4517 B worktree, 50 lines; script `scripts/test-push309.py` PRESENT, logs count 8, tmp ABSENT; PRESENT in HEAD-at-snapshot tree; folds no gate flip).
HEAD changed since STATUS211 endprobe before snapshot (`5a3fd42a9b6881da75b1e794daf1f53ade8be223` -> `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` at STATUS212 snapshot),
no commit landed between snapshot and endprobe (HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` at both),
remote value moved with HEAD before snapshot (remote at snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == local snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, `0 0` at snapshot; remote at endprobe `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == local endprobe HEAD, `0 0`; C3 verdict UNCHANGED),
and disk values moved among STATUS211 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE256-snapshot folds none; RELEASE255-settled folds none; HANGSYNTH198-absent-at-snapshot folds none; HANGSYNTH197-settled folds none; PHOTOREC51-snapshot folds none; DEVSESS53-snapshot folds none; PITGATE50-settled folds none; PHONEREADY52-snapshot folds none; PUSH310-absent-at-snapshot folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c`, subject `work: push309 record, status211, release210, health236, assets223, tmpimage211`); `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42`, subject `work: push308 record, status210, release209, health235, assets222, tmpimage210`); `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e`, subject `work: push307 record, status209, release208, health234, assets221, tmpimage209`); `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a`, subject `work: push306 record, status208, release207, health233, assets220, tmpimage208`); `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860`, subject `work: push305 record, status207, release206, health232, assets219, tmpimage207`); `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201`, subject `work: push304 record, status206, release205, health231, assets218, tmpimage206`); `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`) — token form as found `e3a889c3` for HEAD-at-snapshot, `e3a889c3` for HEAD-at-endprobe (STATUS212), `5a3fd42a` for parent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push309 record, status211, release210, health236, assets223, tmpimage211`.
  Bundle = ASSETS223/HEALTH236/PUSH309/RELEASE210/STATUS211/TMPIMAGE211 audits + scripts (12 files changed, 2264 insertions(+))
  (endprobe `show --stat` at snapshot HEAD; `STATUS211-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS212-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push309 record, status211, release210, health236, assets223, tmpimage211` (12 files changed, 2264 insertions(+); PUSH310 record commit not landed `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` before snapshot, token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`).
  Bundle at endprobe = ASSETS223/HEALTH236/PUSH309/RELEASE210/STATUS211/TMPIMAGE211 audits + scripts (12 files changed, 2264 insertions(+)).
  Parent-at-snapshot bundle = ASSETS222/HEALTH235/PUSH308/RELEASE209/STATUS210/TMPIMAGE210 audits + scripts (12 files changed, 2331 insertions(+)) (STATUS211 delivery `5a3fd42a9b6881da75b1e794daf1f53ade8be223`; ancestor bundles carried: 12 files changed, 2306 insertions(+) push307 bundle).
  `RELEASE256-AUDIT.md` /
  `acpi/HANGSYNTH198-AUDIT.md` /
  `PHOTOREC51-AUDIT.md` /
  `PUSH310-AUDIT.md` /
  `PUSH309-AUDIT.md` /
  `STATUS211-AUDIT.md` /
  `STATUS212-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle, except `STATUS211-AUDIT.md` and `PUSH309-AUDIT.md` PRESENT in HEAD tree as settled worktree files from the push309-record commit, not bundle-folded claims here.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS211 headline HEAD was `5a3fd42a9b6881da75b1e794daf1f53ade8be223`
  — HEAD changed since at snapshot (C1 CHANGED; one commit landed). Brief-expected full `5a3fd42a9b6881da75b1e794daf1f53ade8be223` is parent-at-snapshot (PUSH310 start expected); HEAD at inventory snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` token `e3a889c3`, HEAD at endprobe `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` token `e3a889c3`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`
  == local HEAD full SHA `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == remote `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `e3a889c3`;
  remote value moved with HEAD since STATUS211 snapshot).
- STATUS211 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS211-AUDIT.md` PRESENT at snapshot (56172 B, 465 lines; script `scripts/test-status211.py` PRESENT 16760 B at snapshot worktree;
  `logs/phase-status211-*` count 6 at snapshot;
  `tmp/phase-status211` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6661902336` start there. Folds no gate flip.
- RELEASE256 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE256-AUDIT.md` PRESENT at snapshot (30316 B, 152 lines; script `scripts/test-release256.py` PRESENT 14531 B at snapshot;
  `logs/phase-release256-*` count 5 at snapshot (5 at endprobe);
  `tmp/phase-release256` ABSENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — settled at freeze. Folds no gate flip.
- RELEASE255 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE255-AUDIT.md` PRESENT settled carried at snapshot (30248 B, 152 lines; script `scripts/test-release255.py` PRESENT at snapshot;
  `logs/phase-release255-*` count 5 at snapshot;
  `tmp/phase-release255` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH198 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH198-AUDIT.md` ABSENT at inventory snapshot (112263 B at endprobe; script `scripts/test-hangsynth198.py` ABSENT at snapshot;
  `logs/phase-hangsynth198-*` count 1 at snapshot (1 at endprobe);
  `tmp/phase-hangsynth198` PRESENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`; audit PRESENT at endprobe (script ABSENT at endprobe, logs count 1, `tmp/phase-hangsynth198` PRESENT at endprobe)) — in-flight lane at snapshot, successor recheck. Folds no gate flip.
- HANGSYNTH197 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH197-AUDIT.md` PRESENT settled at snapshot (102241 B, 268 lines;
  `logs/phase-hangsynth197-*` count 6 at snapshot;
  `tmp/phase-hangsynth197` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHOTOREC51 sibling snapshot-or-absent PRESENT at snapshot:
  `PHOTOREC51-AUDIT.md` PRESENT at inventory snapshot (12901 B, 146 lines at snapshot; script `scripts/test-photorec51.py` PRESENT 6676 B at snapshot;
  `logs/phase-photorec51-*` count 6 at snapshot (6 at endprobe);
  `tmp/phase-photorec51` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — settled at freeze, successor recheck. Folds no gate flip.
- PITGATE50 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE50-AUDIT.md` PRESENT settled at snapshot (9152 B, 185 lines; script `scripts/test-pitgate50.py` PRESENT 7900 B at snapshot;
  `logs/phase-pitgate50-*` count 6 at snapshot;
  `tmp/phase-pitgate50` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PHONEREADY52 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY52-AUDIT.md` PRESENT at inventory snapshot (11837 B, 140 lines; script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot;
  `logs/phase-phoneready52-*` count 7 at snapshot;
  `tmp/phase-phoneready52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PUSH310 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH310-AUDIT.md` ABSENT at inventory snapshot (4550 B at endprobe; script `scripts/test-push310.py` PRESENT 10552 B at snapshot;
  `logs/phase-push310-*` count 6 at snapshot (8 at endprobe);
  `tmp/phase-push310` PRESENT at snapshot (in-flight), ABSENT at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`; audit PRESENT at endprobe (script PRESENT, logs count 8, `tmp/phase-push310` ABSENT); PUSH310 record commit not landed — endprobe HEAD is push309 record) — HEAD actual governs via rev-parse (`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` token `e3a889c3` at snapshot; PUSH310 lane in flight at snapshot, successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS211). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS211). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS211 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS211 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS211. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS211 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `e3a889c3` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE256 PRESENT at snapshot folds no photo; HANGSYNTH198 ABSENT at snapshot folds no photo; PHOTOREC51 PRESENT at snapshot folds no photo; PUSH310 ABSENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE256/HANGSYNTH198/PHOTOREC51/PUSH310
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
   invented this lane. RELEASE255 PIT 389B rc2 there folds no dump; PITGATE50 PIT token absent there folds no dump; HANGSYNTH198 ABSENT at snapshot folds no dump; PHONEREADY52 PRESENT at snapshot folds no dump; PUSH310 ABSENT at snapshot folds no dump; RELEASE256 PRESENT at snapshot folds no dump.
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
   RELEASE256 PRESENT at snapshot folds no supply change; HANGSYNTH198 ABSENT at snapshot folds no supply change; PHOTOREC51 PRESENT at snapshot folds no supply change; PUSH310 ABSENT at snapshot folds no supply change.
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
   start `6618652672` margin `-823267328`, end `6618652672` margin
   `-823267328`, endprobe `6593347584` margin `-848572416`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS211 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS212 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS211 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS211 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH198-AUDIT.md` PRESENT at endprobe: `READINESS-CHAIN: PASS-L5`; RELEASE255 PRESENT settled carried at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS211,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH198 PRESENT at endprobe, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE255 PRESENT settled carried at snapshot, carried). RELEASE256 PRESENT at snapshot, HANGSYNTH198 ABSENT at snapshot, PHOTOREC51 PRESENT at snapshot, PITGATE50 PRESENT settled at snapshot, PUSH310 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS211 live `6661902336`, margin `-780017664`;
  STATUS211 end `6661672960`, margin `-780247040`;
  STATUS211 endprobe `6656532480`, margin `-785387520`;
  STATUS210 live `6365528064`, margin `-1076391936`;
  STATUS210 end `6389518336`, margin `-1052401664`;
  STATUS210 endprobe `6390050816`, margin `-1051869184`;
  STATUS209 live `6425878528`, margin `-1016041472`;
  STATUS209 end `6399717376`, margin `-1042202624`;
  STATUS209 endprobe `6423674880`, margin `-1018245120`;
  gate `7441920000`.
  delta STATUS212-start vs STATUS211-start `-43249664`, STATUS212-start vs STATUS211-end `-43020288`, STATUS212-start vs STATUS211-endprobe `-37879808`, STATUS212 within-lane end-vs-start `0`, STATUS211 within-lane end-vs-start `-229376`, STATUS212-endprobe vs STATUS212-start `-25305088`, STATUS212-endprobe vs STATUS212-end `-25305088`.
  STATUS211 snapshot carried was 2026-12-12T12:45:19.135355+02:00 (end 2026-12-12T12:45:19.721925+02:00, endprobe 2026-12-12T12:45:44.634118+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS211 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS212 inventory start:
  `DF_FREE 6618652672`, margin `-823267328` vs gate `7441920000` at 2026-12-12T12:48:01.650671+02:00
  snapshot (inventory log). `6618652672 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS211 start:
  `6618652672-6661902336=-43249664` free (delta token `-43249664`).
  Second snapshot at inventory end: `6618652672`, margin `-823267328`
  at 2026-12-12T12:48:02.317413+02:00,
  delta vs start `0` (volatile within-lane, concurrent lanes),
  delta vs STATUS211 start `-43249664`. STATUS211 within-lane carried:
  end vs start `-229376`. Third reading endprobe: `6593347584`, margin `-848572416`
  at 2026-12-12T12:48:11.558709+02:00 (endprobe log),
  delta vs start `-25305088`, delta vs end `-25305088` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS212
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS211→212 delta `-43249664` folds no growth claim;
  re-measure live before any build. Margin went from STATUS211 `-780017664` to `-823267328` — **watch gate `7441920000` prominently: FAIL at STATUS212 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6618652672+1366644356=7985297028 > 7441920000; start-form 6618652672+1366644356=7985297028 > 7441920000; end-form 6618652672+1366644356=7985297028 > 7441920000; endprobe-form 6593347584+1366644356=7959991940 > 7441920000; post-crossing margins `543377028` / `543377028` / `518071940`).
- RELEASE256/HANGSYNTH198/PHOTOREC51/PUSH310 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between snapshot and endprobe (HEAD unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS212 snapshot
  2026-12-12T12:48:01.650671+02:00 remaining-hours note: LIVE remaining
  `7.64` h to the fd10 20:26 crossing (`7:38` remaining, 27515 s),
  `7.65` h to the pack10 20:26 crossing (`7:38` remaining, 27529 s),
  `9.15` h to the 21:56 crossing (`9:08` remaining, 32930 s)
  today 2026-12-12 (+02:00) — brief-rounded `7.70` / `9.20` h carried form at TMPIMAGE293 (exact `7.699` / `7.703` / `9.204` there). STATUS211 carried remaining tokens:
  `7.69` / `9.19` / `7:41` / `9:11` / `27677` / `27691` / `33092`. At STATUS212 endprobe 2026-12-12T12:48:11.558709+02:00 remaining tokens: `27505` / `27519` / `32920` s, `7.64` / `9.14` h, `7:38` / `9:08`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE255 PRESENT settled carried at snapshot / RELEASE256 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE255-AUDIT.md` PRESENT settled carried at snapshot (30248 B, 152 lines, script `scripts/test-release255.py` PRESENT at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE254-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30374 B carried, script `scripts/test-release254.py` PRESENT at snapshot, logs count carried, tmp at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE256-AUDIT.md` PRESENT at snapshot (audit PRESENT 30316 B, 152 lines, script PRESENT 14531 B at snapshot, logs count 5 at inventory snapshot (5 at endprobe), tmp ABSENT at snapshot and at endprobe, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH198-AUDIT.md` ABSENT at snapshot (112263 B at endprobe; audit ABSENT at snapshot, script ABSENT at snapshot and at endprobe, logs count 1 at inventory snapshot (1 at endprobe), tmp PRESENT in-flight at snapshot and at endprobe, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH197-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 102241 B, 268 lines, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there) folds none.
`PHOTOREC51-AUDIT.md` PRESENT at snapshot (audit PRESENT 12901 B, 146 lines, script PRESENT 6676 B at snapshot, logs count 6 at inventory snapshot (6 at endprobe), tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there) folds none.
`DEVSESS53-AUDIT.md` PRESENT at snapshot (audit PRESENT 19733 B, 155 lines at snapshot, logs count 7 at inventory snapshot (7 at endprobe), tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `SPEC-CURRENT` there) folds none.
`PITGATE50-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9152 B, 185 lines, script `scripts/test-pitgate50.py` PRESENT 7900 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY52-AUDIT.md` PRESENT at snapshot (audit PRESENT 11837 B, 140 lines, script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12692 B, script PRESENT 7564 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH310-AUDIT.md` ABSENT at snapshot (4550 B at endprobe; audit ABSENT at snapshot, script PRESENT 10552 B, logs count 6 at inventory snapshot (8 at endprobe), tmp PRESENT in-flight at snapshot, ABSENT at endprobe, absent from HEAD-at-snapshot tree) folds none.
`PUSH309-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4517 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push309` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS211-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 56172 B, 465 lines, script PRESENT 16760 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS210-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 67439 B carried, script PRESENT carried at snapshot, logs count carried, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree via parent) folds none.
Neither HEAD-at-snapshot (`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, subject quoted C1) nor HEAD-at-endprobe (`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE256 PRESENT at snapshot nor
RELEASE255 PRESENT settled carried at snapshot nor
HANGSYNTH198 ABSENT at snapshot nor HANGSYNTH197 PRESENT settled at snapshot nor PITGATE50 PRESENT settled at snapshot nor PHONEREADY52 PRESENT at snapshot nor PUSH310 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status212.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `e3a889c3` + short token `e3a889c`
  + full SHA `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` as found, token form as found `e3a889c3` + HEAD-at-endprobe token `e3a889c3` — token form as found `e3a889c3` — + short token `e3a889c` + full SHA
  `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` + parent-at-snapshot token `5a3fd42a` — token form as found `5a3fd42a` — + short token `5a3fd42` (token form as found `5a3fd42a`) + full SHA
  `5a3fd42a9b6881da75b1e794daf1f53ade8be223`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == snapshot HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`, `0 0`; endprobe `ls-remote origin HEAD = e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == remote, equality verdict unchanged),
  disk tokens `6618652672` / `-823267328` / `6593347584` / `-848572416` / `-25305088` /
  `6661902336` / `-780017664` / `6661672960` / `-780247040` / `6656532480` / `-785387520` / `-43249664` / `-43020288` / `-37879808` /
  `6365528064` / `-1076391936` / `6389518336` / `-1052401664` / `6390050816` / `-1051869184` /
  `6425878528` / `-1016041472` / `6399717376` / `-1042202624` / `6423674880` / `-1018245120` /
  `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6618652672` / `7985297028` / `7959991940` / `543377028` / `518071940` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.64` / `7.65` / `9.15` / `7:38` / `9:08` / `27515` / `27529` / `32930` / `27505` / `27519` / `32920` / `9.14` /
  `7.69` / `9.19` / `7:41` / `9:11` / `27677` / `27691` / `33092` / `7.70` / `9.20` / `7.699` / `9.204` / `7.703` /
  snapshot time `2026-12-12T12:48:01.650671+02:00` / `2026-12-12T12:48:02.317413+02:00` / `2026-12-12T12:48:11.558709+02:00` /
  `2026-12-12T12:45:19.135355+02:00` / `2026-12-12T12:45:19.721925+02:00` / `2026-12-12T12:45:44.634118+02:00`), named-source tokens per
  source file (STATUS211, RELEASE255 settled carried, RELEASE256 at snapshot,
  HANGSYNTH197 settled carried,
  DEVSESS53 at snapshot, PITGATE50 settled at snapshot, PHONEREADY52 at snapshot,
  PHOTOREC51 at snapshot, PHOTOREC50 settled carried, PUSH309 in HEAD tree,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release255.py` PRESENT, `scripts/test-release256.py` PRESENT, `scripts/test-hangsynth197.py` PRESENT, `scripts/test-pitgate50.py` PRESENT, `scripts/test-devsess53.py` PRESENT, `scripts/test-push309.py` PRESENT, `scripts/test-phoneready52.py` PRESENT, `scripts/test-photorec51.py` PRESENT, `scripts/test-photorec50.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH310 present print only, HANGSYNTH198 present print only, PHOTOREC51 present print only, RELEASE256 present print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status212/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status212.py` rc0
  `RESULT PASS` (`logs/phase-status212-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status212.py --seed` rc1
  FAIL on flipped token (`logs/phase-status212-seed.log`).
- Cleanup: `tmp/phase-status212/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status212-pass-postclean.log`,
  `logs/phase-status212-cleanup.log`).
