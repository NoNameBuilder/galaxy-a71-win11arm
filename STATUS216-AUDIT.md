# STATUS216-AUDIT — status delta since STATUS215 (report only)

Lane STATUS216. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status216/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status216-*.log`. Harness:
`scripts/test-status216.py`.

**DISK-GATE FAIL (prominent)**: live free `6399229952` BELOW gate
`7441920000` by `1042690048` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS215 start was `6458937344`
(margin `-982982656` there); STATUS216 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status216-inventory.log`, snapshot
2026-12-12T13:02:42.031630+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T13:02:43.308192+02:00. Endprobe
`logs/phase-status216-endprobe.log` at
2026-12-12T13:02:56.844782+02:00 (endprobe log; §Disk). STATUS215 snapshot carried was
2026-12-12T12:59:23.154272+02:00, live disk `6458937344` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `2dd786ee093cd00cbae83662243f9d1343ab0442`
  (full `2dd786ee093cd00cbae83662243f9d1343ab0442`, HEADshort-as-found token `2dd786ee`,
  short token `2dd786e` — token form as found `2dd786ee`, plus
  STATUS215 HEAD-at-snapshot token `2dd786ee` (token form as found `2dd786ee`, plus
  brief-expected PUSH314 start `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e` — token form as found `2dd786ee`) for PUSH314 —
  HEAD actual full as found governs));
  parent `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (token `62d86e95`, short
  token `62d86e9` — token form as found `62d86e95`). One commit landed
  between snapshot and endprobe (`2dd786ee093cd00cbae83662243f9d1343ab0442` -> `451ba728982b6820e2fc14e4eb093ed23d8ac89c`; HEAD changed, remote == HEAD at snapshot and at endprobe see C1/C3).
  HEAD changed
  `2dd786ee093cd00cbae83662243f9d1343ab0442` -> `451ba728982b6820e2fc14e4eb093ed23d8ac89c` between STATUS216 snapshot and STATUS216 endprobe;
  HEAD subject at snapshot
  `work: push312 record, status214, release213, health239, assets226, tmpimage214`,
  12 files changed, 2302 insertions(+); HEAD subject at endprobe
  `work: push313 record, status215, release214, health240, assets227, tmpimage215`, 12 files changed, 2295 insertions(+);
  parent-at-snapshot subject
  `work: push312 record, status214, release213, health239, assets226, tmpimage214`,
  12 files changed, 2302 insertions(+).
- `STATUS215-AUDIT.md` PRESENT settled at snapshot worktree (58089 B, 471 lines; script
  `scripts/test-status215.py` PRESENT 17963 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status215` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree, PRESENT in HEAD-at-endprobe tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6458937344` start / `6458822656` end / `6441934848` endprobe there.
- `RELEASE263-AUDIT.md` PRESENT at snapshot worktree (30171 B, 152 lines; script `scripts/test-release263.py` PRESENT 14522 B at snapshot worktree, logs count 5 at snapshot,
  `tmp/phase-release263` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot worktree (87448 B, 228 lines; script `scripts/test-hangsynth202.py` ABSENT at snapshot worktree, logs count 1 at snapshot,
  `tmp/phase-hangsynth202` PRESENT at snapshot; absent from HEAD-at-snapshot tree; at endprobe script PRESENT 17746 B, logs count 2, `tmp/phase-hangsynth202` ABSENT) —
  snapshot-or-absent PRESENT at snapshot (in-flight at freeze, script landed by endprobe; folds no gate flip).
- `STOCKSESS56-AUDIT.md` PRESENT at snapshot worktree (18323 B, 251 lines; script `scripts/test-stocksess56.py` PRESENT 11701 B at snapshot worktree, logs count 6,
  `tmp/phase-stocksess56` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `PUSH314-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push314.py` ABSENT at snapshot worktree, logs count 1 at snapshot (4 at endprobe, `tmp/phase-push314` PRESENT at snapshot and at endprobe),
  `tmp/phase-push314` PRESENT at snapshot; absent from HEAD-at-snapshot tree; audit ABSENT at snapshot and at endprobe; PUSH314 record commit not landed — endprobe HEAD is push313 record) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `2dd786ee093cd00cbae83662243f9d1343ab0442` is HEAD-at-snapshot token `2dd786ee` at snapshot; HEAD actual governs via rev-parse; PUSH314 lane in-flight at freeze, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS215 claim → current evidence token → verdict)

| # | STATUS215 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `2dd786e`, full `2dd786ee093cd00cbae83662243f9d1343ab0442` (HEADshort-as-found token `2dd786ee`, short token `2dd786e` — token form as found `2dd786ee`); HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e` — token form as found `2dd786ee`); parent-at-endprobe `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (`STATUS215-AUDIT.md` C1) | HEAD at inventory snapshot short `2dd786e`, full `2dd786ee093cd00cbae83662243f9d1343ab0442` (token form as found `2dd786ee`, plus brief-expected PUSH314 start token `2dd786ee` — token form as found `2dd786ee`); HEAD actual at endprobe short `451ba72`, full `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (HEADshort-as-found token `451ba728`, short token `451ba72` — token form as found `451ba728`, plus STATUS215 HEAD token `2dd786ee` — token form as found `2dd786ee`); parent-at-endprobe `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e` — token form as found `2dd786ee`), parent-at-snapshot `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (token `62d86e95`, short token `62d86e9` — token form as found `62d86e95`), grandparent `51b5981fc18f32f29436e2dc46e14815040d69a4` (token `51b5981f`, short token `51b5981` — token form as found `51b5981f`), ancestor `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`), ancestor `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`), ancestor `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e` — token form as found `7fe8a5e2`), ancestor `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`), ancestor `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860` — token form as found `084b8602`), ancestor `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201` — token form as found `b05a2014`), ancestor `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`). One commit landed between snapshot and endprobe (`2dd786ee093cd00cbae83662243f9d1343ab0442` -> `451ba728982b6820e2fc14e4eb093ed23d8ac89c`); no commit landed since STATUS215 endprobe before STATUS216 snapshot (HEAD unchanged `2dd786ee093cd00cbae83662243f9d1343ab0442` at STATUS215 endprobe and STATUS216 snapshot). HEAD-at-snapshot subject (quoted): `work: push312 record, status214, release213, health239, assets226, tmpimage214`, 12 files changed, 2302 insertions(+). HEAD-at-endprobe subject: `work: push313 record, status215, release214, health240, assets227, tmpimage215`, 12 files changed, 2295 insertions(+). Parent-at-snapshot subject: `work: push312 record, status214, release213, health239, assets226, tmpimage214`, 12 files changed, 2302 insertions(+). Grandparent subject: `work: push311 record, status213, release212, health238, assets225, tmpimage213`, 12 files changed, 2292 insertions(+). `STATUS215-AUDIT.md` PRESENT settled at snapshot worktree; `RELEASE263-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot; `STOCKSESS56-AUDIT.md` PRESENT at snapshot; `PUSH314-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS215-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-316-g2dd786e`; describe at endprobe `v0.1.0-alpha-317-g451ba72`; STATUS215 describe at endprobe `v0.1.0-alpha-316-g2dd786e` carried; `v0.2.0-alpha-absent` (STATUS215 carried) | UNCHANGED |
| C3 | Remote equality at STATUS215 endprobe: `git ls-remote origin HEAD = 2dd786ee093cd00cbae83662243f9d1343ab0442` == local HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442` at STATUS215 endprobe (`STATUS215-AUDIT.md` C3) | Equality holds at STATUS215 carried form and at STATUS216 inventory and endprobe: at inventory `ls-remote origin HEAD = 2dd786ee093cd00cbae83662243f9d1343ab0442` == local HEAD full SHA `2dd786ee093cd00cbae83662243f9d1343ab0442` at snapshot 2026-12-12T13:02:42.031630+02:00 (inventory log), `0 0`; at endprobe local HEAD `451ba728982b6820e2fc14e4eb093ed23d8ac89c` and remote `451ba728982b6820e2fc14e4eb093ed23d8ac89c` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS215 precedent (remote/host equality fact unchanged; HEAD and remote both moved together between STATUS216 snapshot and STATUS216 endprobe, see §Git). Brief-expected start `2dd786ee093cd00cbae83662243f9d1343ab0442` is HEAD-at-snapshot token `2dd786ee` and STATUS215 post-cleanup successor delivery HEAD; PUSH314 audit ABSENT at snapshot and endprobe but its probe logs present — record commit not landed, no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS215-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE263 PRESENT at snapshot folds no photo; HANGSYNTH202 PRESENT at snapshot folds no photo; STOCKSESS56 PRESENT at snapshot folds no photo; PUSH314 ABSENT at snapshot folds no photo; PHOTOREC52 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS215-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS215; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS215-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6458937344` margin `-982982656` vs gate `7441920000`, start `6458937344` end `6458822656`, within-lane `-114688`; **DISK-GATE FAIL** there (`STATUS215-AUDIT.md` C7) | STATUS216 live `6399229952` margin `-1042690048` at 2026-12-12T13:02:42.031630+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6399229952` BELOW gate `7441920000` by `1042690048`** — gate watch remains gate-FAIL, not margin-shrink. STATUS215 `6458937344` / `-982982656` start and `6458822656` / `-983097344` end carried; delta `-59707392` vs STATUS215 start (start-vs-start form). End `6411247616` margin `-1030672384`, within-lane `12017664`. Endprobe `6394589184` margin `-1047330816` at 2026-12-12T13:02:56.844782+02:00 (endprobe log; §Disk), delta vs start `-4640768`, delta vs end `-16658432`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS216 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS215-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c` identical to STATUS215 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS215 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE263 PRESENT at snapshot folds no flash GO; HANGSYNTH202 PRESENT at snapshot folds no flash GO; STOCKSESS56 PRESENT at snapshot folds no flash GO; PUSH314 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS215-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (no new bundle for PHONE-READY, §Git); RELEASE263 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH202 PRESENT at snapshot supplies no U-gap reopening; STOCKSESS56 PRESENT at snapshot supplies no U-gap reopening; PUSH314 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY53 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS215-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE263 PRESENT at snapshot supplies none; HANGSYNTH202 PRESENT at snapshot supplies none; STOCKSESS56 PRESENT at snapshot supplies none; PUSH314 ABSENT at snapshot supplies none; PHONEREADY53 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE262-AUDIT.md` sibling snapshot-or-absent in STATUS215 was `RELEASE262-AUDIT.md` ABSENT at snapshot in STATUS215-era (§Git form carried) (`STATUS215-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE263-AUDIT.md` PRESENT at snapshot (30171 B, 152 lines, script `scripts/test-release263.py` PRESENT 14522 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE262-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH201-AUDIT.md` PRESENT settled at snapshot folds none. `STOCKSESS56-AUDIT.md` PRESENT at snapshot folds none. `PITGATE51-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY53-AUDIT.md` PRESENT at snapshot folds none. `PUSH314-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS215-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS215 carried + live readlink this lane). No fetch verdict since STATUS215 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS215-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE263 PRESENT at snapshot. RELEASE262 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH202 PRESENT at snapshot folds no chain flip; STOCKSESS56 PRESENT at snapshot folds no chain flip; PITGATE51 PRESENT settled at snapshot folds no chain flip; PUSH314 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS215 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS215) stands; RELEASE263 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH202 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE263 PRESENT at snapshot,
HANGSYNTH202 PRESENT at snapshot, STOCKSESS56 PRESENT at snapshot, PITGATE51 PRESENT settled at snapshot, PUSH314 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS215 snapshot (2026-12-12T12:59:23.154272+02:00, HEAD endprobe `2dd786ee093cd00cbae83662243f9d1343ab0442`):
`STATUS215-AUDIT.md` PRESENT settled at snapshot worktree (58089 B, 471 lines; script PRESENT 17963 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree, PRESENT in HEAD-at-endprobe tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6458937344` start / `6458822656` end there);
`RELEASE263-AUDIT.md` PRESENT at snapshot (script PRESENT 14522 B at snapshot, logs count 5 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE262-AUDIT.md` PRESENT settled carried at snapshot (30397 B, 152 lines; script PRESENT 14532 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot (audit PRESENT 87448 B, 228 lines, script ABSENT at snapshot, logs count 1 at snapshot, tmp PRESENT at snapshot;
absent from HEAD-at-snapshot tree; at endprobe script PRESENT 17746 B, logs count 2, tmp ABSENT; folds no gate flip);
`acpi/HANGSYNTH201-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 84898 B, 227 lines, script PRESENT 15869 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKSESS56-AUDIT.md` PRESENT at snapshot (audit PRESENT 18323 B, 251 lines at snapshot, script PRESENT 11701 B at snapshot, logs count 6 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PHONEREADY54-AUDIT.md` PRESENT at snapshot (audit PRESENT 11070 B, 133 lines at snapshot, script PRESENT 11709 B at snapshot, logs count 7 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PHONEREADY53-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11586 B, 140 lines at snapshot, script PRESENT 11778 B, logs count 7, `tmp/phase-phoneready53` ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`DEVSESS54-AUDIT.md` PRESENT settled carried at snapshot (20288 B, 169 lines; script PRESENT 6881 B, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE51-AUDIT.md` PRESENT settled at snapshot (9406 B, 189 lines; script PRESENT 8022 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PHOTOREC52-AUDIT.md` PRESENT settled carried at snapshot (12174 B, 134 lines; script `scripts/test-photorec52.py` PRESENT 6458 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PHOTOREC51-AUDIT.md` PRESENT settled carried at snapshot (12901 B, 146 lines; script `scripts/test-photorec51.py` PRESENT 6676 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PUSH314-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 1 at snapshot (4 at endprobe), tmp PRESENT in-flight at snapshot and at endprobe;
absent from HEAD-at-snapshot tree and HEAD-at-endprobe tree; audit ABSENT at snapshot and at endprobe, settled worktree script absent; PUSH314 record commit not landed — endprobe HEAD is push313 record `451ba728982b6820e2fc14e4eb093ed23d8ac89c`; folds no gate flip);
`PUSH313-AUDIT.md` PRESENT at snapshot (4768 B, 50 lines; script `scripts/test-push313.py` PRESENT 10769 B, logs count 8, tmp ABSENT at snapshot; absent from HEAD-at-snapshot tree, PRESENT in HEAD-at-endprobe tree; folds no gate flip);
`PUSH312-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4611 B worktree, 50 lines; script `scripts/test-push312.py` PRESENT 10712 B, logs count 8, tmp ABSENT; PRESENT in HEAD-at-snapshot tree; folds no gate flip);
`PUSH311-AUDIT.md` PRESENT in HEAD-at-snapshot tree via parent (4669 B, 50 lines; script `scripts/test-push311.py` PRESENT 10762 B, logs count 8, `tmp/phase-push311` ABSENT at snapshot; folds no gate flip).
HEAD unchanged since STATUS215 endprobe before snapshot (`2dd786ee093cd00cbae83662243f9d1343ab0442` at STATUS215 endprobe and STATUS216 snapshot),
one commit landed between snapshot and endprobe (HEAD `451ba728982b6820e2fc14e4eb093ed23d8ac89c` at endprobe),
remote value moved with HEAD between snapshot and endprobe (remote at snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` == local snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442`, `0 0` at snapshot; remote at endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c` == local endprobe HEAD, `0 0`; C3 verdict UNCHANGED),
and disk values moved among STATUS215 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE263-present folds none; RELEASE262-settled folds none; HANGSYNTH202-snapshot folds none; HANGSYNTH201-settled folds none; STOCKSESS56-snapshot folds none; PHONEREADY54-snapshot folds none; PHONEREADY53-settled folds none; PITGATE51-settled folds none; PUSH314-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (token `451ba728`, short token `451ba72`, subject `work: push313 record, status215, release214, health240, assets227, tmpimage215`); `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e`, subject `work: push312 record, status214, release213, health239, assets226, tmpimage214`); `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (token `62d86e95`, short token `62d86e9`, subject `work: push311 record, status213, release212, health238, assets225, tmpimage213`); `51b5981fc18f32f29436e2dc46e14815040d69a4` (token `51b5981f`, short token `51b5981`, subject `work: push310 record, status212, release211, health237, assets224, tmpimage212`); `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c`, subject `work: push309 record, status211, release210, health236, assets223, tmpimage211`); `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42`, subject `work: push308 record, status210, release209, health235, assets222, tmpimage210`); `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e`, subject `work: push307 record, status209, release208, health234, assets221, tmpimage209`); `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a`, subject `work: push306 record, status208, release207, health233, assets220, tmpimage208`); `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860`, subject `work: push305 record, status207, release206, health232, assets219, tmpimage207`); `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201`, subject `work: push304 record, status206, release205, health231, assets218, tmpimage206`); `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`) — token form as found `2dd786ee` for HEAD-at-snapshot, `451ba728` for HEAD-at-endprobe (STATUS216), `62d86e95` for parent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push312 record, status214, release213, health239, assets226, tmpimage214`.
  Bundle = ASSETS226/HEALTH239/PUSH312/RELEASE213/STATUS214/TMPIMAGE214 audits + scripts (12 files changed, 2302 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS214-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS215-AUDIT.md` absent HEAD-at-snapshot tree, PRESENT HEAD-at-endprobe tree).
  HEAD-at-endprobe subject:
  `work: push313 record, status215, release214, health240, assets227, tmpimage215` (12 files changed, 2295 insertions(+); PUSH314 record commit not landed `451ba728982b6820e2fc14e4eb093ed23d8ac89c` before endprobe, token `451ba728`, short token `451ba72` — token form as found `451ba728`).
  Bundle at endprobe = ASSETS227/HEALTH240/PUSH313/RELEASE214/STATUS215/TMPIMAGE215 audits + scripts (12 files changed, 2295 insertions(+)).
  Parent-at-snapshot bundle = ASSETS226/HEALTH239/PUSH312/RELEASE213/STATUS214/TMPIMAGE214 audits + scripts (12 files changed, 2302 insertions(+)) (STATUS215 delivery `2dd786ee093cd00cbae83662243f9d1343ab0442`; ancestor bundles carried: 12 files changed, 2292 insertions(+) push311 bundle, 12 files changed, 2287 insertions(+) push310 bundle, 12 files changed, 2264 insertions(+) push309 bundle).
  `RELEASE263-AUDIT.md` /
  `acpi/HANGSYNTH202-AUDIT.md` /
  `STOCKSESS56-AUDIT.md` /
  `PUSH314-AUDIT.md` /
  `PUSH313-AUDIT.md` /
  `STATUS215-AUDIT.md` /
  `STATUS216-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle, except `STATUS215-AUDIT.md`, `PUSH313-AUDIT.md` and `PUSH312-AUDIT.md` PRESENT in HEAD-at-endprobe tree as settled worktree files from the push313-record commit, not bundle-folded claims here.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS215 headline HEAD was `2dd786ee093cd00cbae83662243f9d1343ab0442`
  — HEAD changed since at endprobe (C1 CHANGED; one commit landed between snapshot and endprobe). Brief-expected full `2dd786ee093cd00cbae83662243f9d1343ab0442` is HEAD-at-snapshot (PUSH314 start expected); HEAD at inventory snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` token `2dd786ee`, HEAD at endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c` token `451ba728`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 2dd786ee093cd00cbae83662243f9d1343ab0442`
  == local HEAD full SHA `2dd786ee093cd00cbae83662243f9d1343ab0442` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `451ba728982b6820e2fc14e4eb093ed23d8ac89c` == remote `451ba728982b6820e2fc14e4eb093ed23d8ac89c` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `2dd786ee` at snapshot and `451ba728` at endprobe;
  remote value moved with HEAD since snapshot).
- STATUS215 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS215-AUDIT.md` PRESENT at snapshot (58089 B, 471 lines; script `scripts/test-status215.py` PRESENT 17963 B at snapshot worktree;
  `logs/phase-status215-*` count 6 at snapshot;
  `tmp/phase-status215` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`, PRESENT in HEAD-at-endprobe
  tree at HEAD `451ba728982b6820e2fc14e4eb093ed23d8ac89c`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6458937344` start there. Folds no gate flip.
- RELEASE263 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE263-AUDIT.md` PRESENT at snapshot (30171 B, 152 lines; script `scripts/test-release263.py` PRESENT 14522 B at snapshot;
  `logs/phase-release263-*` count 5 at snapshot;
  `tmp/phase-release263` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE262 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE262-AUDIT.md` PRESENT settled carried at snapshot (30397 B, 152 lines; script `scripts/test-release262.py` PRESENT 14532 B at snapshot;
  `logs/phase-release262-*` count 5 at snapshot;
  `tmp/phase-release262` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH202 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH202-AUDIT.md` PRESENT at inventory snapshot (87448 B, 228 lines; script `scripts/test-hangsynth202.py` ABSENT at snapshot;
  `logs/phase-hangsynth202-*` count 1 at snapshot;
  `tmp/phase-hangsynth202` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`; audit PRESENT at snapshot and endprobe (script PRESENT 17746 B at endprobe, logs count 2 at endprobe, `tmp/phase-hangsynth202` ABSENT at endprobe)) — in-flight at freeze, successor recheck. Folds no gate flip.
- HANGSYNTH201 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH201-AUDIT.md` PRESENT settled at snapshot (84898 B, 227 lines; script `scripts/test-hangsynth201.py` PRESENT 15869 B at snapshot;
  `logs/phase-hangsynth201-*` count 6 at snapshot;
  `tmp/phase-hangsynth201` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- STOCKSESS56 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKSESS56-AUDIT.md` PRESENT at inventory snapshot (18323 B, 251 lines; script `scripts/test-stocksess56.py` PRESENT 11701 B at snapshot;
  `logs/phase-stocksess56-*` count 6 at snapshot;
  `tmp/phase-stocksess56` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — `SLOT-ORDER-PROVEN` and `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` tokens there as found. Folds no gate flip.
- PHONEREADY54 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY54-AUDIT.md` PRESENT at inventory snapshot (11070 B, 133 lines; script `scripts/test-phoneready54.py` PRESENT 11709 B at snapshot;
  `logs/phase-phoneready54-*` count 7 at snapshot;
  `tmp/phase-phoneready54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — settled at freeze, successor recheck. Folds no gate flip.
- PITGATE51 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE51-AUDIT.md` PRESENT settled at snapshot (9406 B, 189 lines; script `scripts/test-pitgate51.py` PRESENT 8022 B at snapshot;
  `logs/phase-pitgate51-*` count 6 at snapshot;
  `tmp/phase-pitgate51` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PHONEREADY53 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PHONEREADY53-AUDIT.md` PRESENT at inventory snapshot (11586 B, 140 lines; script `scripts/test-phoneready53.py` PRESENT 11778 B at snapshot;
  `logs/phase-phoneready53-*` count 7 at snapshot;
  `tmp/phase-phoneready53` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PUSH314 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH314-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push314.py` ABSENT at snapshot;
  `logs/phase-push314-*` count 1 at snapshot (4 at endprobe);
  `tmp/phase-push314` PRESENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442` and absent from HEAD-at-endprobe tree at HEAD `451ba728982b6820e2fc14e4eb093ed23d8ac89c`; audit ABSENT at snapshot and at endprobe (script ABSENT); PUSH314 record commit not landed — endprobe HEAD is push313 record) — HEAD actual governs via rev-parse (`2dd786ee093cd00cbae83662243f9d1343ab0442` token `2dd786ee` at snapshot; PUSH314 start expected `2dd786ee093cd00cbae83662243f9d1343ab0442` is HEAD-at-snapshot, record commit successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS215). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS215). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS215 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `2dd786ee093cd00cbae83662243f9d1343ab0442` and at HEAD-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS215 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS215. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS215 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `2dd786ee` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE263 PRESENT at snapshot folds no photo; HANGSYNTH202 PRESENT at snapshot folds no photo; STOCKSESS56 PRESENT at snapshot folds no photo; PUSH314 ABSENT at snapshot folds no photo; PHOTOREC52 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE263/HANGSYNTH202/STOCKSESS56/PUSH314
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
   invented this lane. RELEASE263 PIT 389B rc2 there folds no dump; PITGATE51 PIT token absent there folds no dump; HANGSYNTH202 PRESENT at snapshot folds no dump; STOCKSESS56 PRESENT at snapshot folds no dump; PUSH314 ABSENT at snapshot folds no dump; RELEASE262 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE263 PRESENT at snapshot folds no supply change; HANGSYNTH202 PRESENT at snapshot folds no supply change; STOCKSESS56 PRESENT at snapshot folds no supply change; PUSH314 ABSENT at snapshot folds no supply change.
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
   start `6399229952` margin `-1042690048`, end `6411247616` margin
   `-1030672384`, endprobe `6394589184` margin `-1047330816`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS215 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS216 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS215 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS215 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE263 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS215,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH202 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE263 PRESENT at snapshot, carried). RELEASE263 PRESENT at snapshot, HANGSYNTH202 PRESENT at snapshot, STOCKSESS56 PRESENT at snapshot, PITGATE51 PRESENT settled at snapshot, PUSH314 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS215 live `6458937344`, margin `-982982656`;
  STATUS215 end `6458822656`, margin `-983097344`;
  STATUS215 endprobe `6441934848`, margin `-999985152`;
  STATUS214 live `6498340864`, margin `-943579136`;
  STATUS214 end `6498160640`, margin `-943759360`;
  STATUS214 endprobe `6497169408`, margin `-944750592`;
  gate `7441920000`.
  delta STATUS216-start vs STATUS215-start `-59707392`, STATUS216-start vs STATUS215-end `-59592704`, STATUS216-start vs STATUS215-endprobe `-42704896`, STATUS216 within-lane end-vs-start `12017664`, STATUS215 within-lane end-vs-start `-114688`, STATUS216-endprobe vs STATUS216-start `-4640768`, STATUS216-endprobe vs STATUS216-end `-16658432`.
  STATUS215 snapshot carried was 2026-12-12T12:59:23.154272+02:00 (end 2026-12-12T12:59:24.107804+02:00, endprobe 2026-12-12T12:59:38.375617+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS215 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS216 inventory start:
  `DF_FREE 6399229952`, margin `-1042690048` vs gate `7441920000` at 2026-12-12T13:02:42.031630+02:00
  snapshot (inventory log). `6399229952 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS215 start:
  `6399229952-6458937344=-59707392` free (delta token `-59707392`).
  Second snapshot at inventory end: `6411247616`, margin `-1030672384`
  at 2026-12-12T13:02:43.308192+02:00,
  delta vs start `12017664` (volatile within-lane, concurrent lanes),
  delta vs STATUS215 start `-47688728`. STATUS215 within-lane carried:
  end vs start `-114688`. Third reading endprobe: `6394589184`, margin `-1047330816`
  at 2026-12-12T13:02:56.844782+02:00 (endprobe log, end 2026-12-12T13:02:57.973072+02:00 at `6410747904` margin `-1031172096`),
  delta vs start `-4640768`, delta vs end `-16658432` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS216
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS215→216 delta `-59707392` folds no growth claim;
  re-measure live before any build. Margin went from STATUS215 `-982982656` to `-1042690048` — **watch gate `7441920000` prominently: FAIL at STATUS216 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6399229952+1366644356=7765874308 > 7441920000; start-form 6399229952+1366644356=7765874308 > 7441920000; end-form 6411247616+1366644356=7777891972 > 7441920000; endprobe-form 6394589184+1366644356=7761233540 > 7441920000; post-crossing margins `323954308` / `335971972` / `319313540`). Endprobe-end form `6410747904+1366644356=7777392260` margin `335592260`.
- RELEASE263/HANGSYNTH202/STOCKSESS56/PUSH314 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed between snapshot and endprobe (HEAD changed),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS216 snapshot
  2026-12-12T13:02:42.031630+02:00 remaining-hours note: LIVE remaining
  `7.40` h to the fd10 20:26 crossing (`7:23` remaining, 26633 s),
  `7.40` h to the pack10 20:26 crossing (`7:24` remaining, 26647 s),
  `8.90` h to the 21:56 crossing (`8:54` remaining, 32048 s)
  today 2026-12-12 (+02:00) — brief-rounded `7.44` / `8.95` h carried form at TMPIMAGE301. STATUS215 carried remaining tokens:
  `7.45` / `8.96` / `7:27` / `8:57` / `26832` / `26846` / `32247`. At STATUS216 endprobe 2026-12-12T13:02:56.844782+02:00 remaining tokens: `26619` / `26633` / `32034` s, `7.39` / `8.90` h, `7:23` / `8:53`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE263 PRESENT at snapshot / RELEASE262 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE263-AUDIT.md` PRESENT at snapshot (30171 B, 152 lines, script `scripts/test-release263.py` PRESENT 14522 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE262-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30397 B carried, script `scripts/test-release262.py` PRESENT at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE261-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30524 B carried, script `scripts/test-release261.py` PRESENT at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE260-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30254 B carried, script `scripts/test-release260.py` PRESENT at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH202-AUDIT.md` PRESENT at snapshot (87448 B, 228 lines; audit PRESENT at snapshot, script ABSENT at snapshot PRESENT 17746 B at endprobe, logs count 1 at inventory snapshot (2 at endprobe), tmp PRESENT at snapshot ABSENT at endprobe, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH201-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 84898 B, 227 lines, script PRESENT 15869 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there via STATUS215) folds none.
`STOCKSESS56-AUDIT.md` PRESENT at snapshot (audit PRESENT 18323 B, 251 lines, script PRESENT 11701 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `SPEC-CURRENT` there) folds none.
`PHONEREADY54-AUDIT.md` PRESENT at snapshot (audit PRESENT 11070 B, 133 lines, script PRESENT 11709 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there) folds none.
`PITGATE51-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9406 B, 189 lines, script PRESENT 8022 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC52-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12174 B, script PRESENT 6458 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec52` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC51-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12901 B, script PRESENT 6676 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec51` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH314-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot and at endprobe, logs count 1 at inventory snapshot (4 at endprobe), tmp PRESENT in-flight at snapshot and at endprobe, absent from HEAD-at-snapshot tree) folds none.
`PUSH313-AUDIT.md` PRESENT at snapshot (audit PRESENT 4768 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push313` ABSENT at snapshot, absent from HEAD-at-snapshot tree PRESENT in HEAD-at-endprobe tree) folds none.
`PUSH312-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4611 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push312` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS215-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 58089 B, 471 lines, script PRESENT 17963 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree PRESENT in HEAD-at-endprobe tree) folds none.
`STATUS214-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 57919 B carried, script PRESENT carried at snapshot, logs count carried, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree via parent) folds none.
Neither HEAD-at-snapshot (`2dd786ee093cd00cbae83662243f9d1343ab0442`, subject quoted C1) nor HEAD-at-endprobe (`451ba728982b6820e2fc14e4eb093ed23d8ac89c`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE263 PRESENT at snapshot nor
RELEASE262 PRESENT settled carried at snapshot nor
HANGSYNTH202 PRESENT at snapshot nor HANGSYNTH201 PRESENT settled at snapshot nor PITGATE51 PRESENT settled at snapshot nor STOCKSESS56 PRESENT at snapshot nor PUSH314 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status216.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `2dd786ee` + short token `2dd786e`
  + full SHA `2dd786ee093cd00cbae83662243f9d1343ab0442` as found, token form as found `2dd786ee` + HEAD-at-endprobe token `451ba728` — token form as found `451ba728` — + short token `451ba72` + full SHA
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c` + parent-at-snapshot token `62d86e95` — token form as found `62d86e95` — + short token `62d86e9` (token form as found `62d86e95`) + full SHA
  `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = 2dd786ee093cd00cbae83662243f9d1343ab0442` == snapshot HEAD `2dd786ee093cd00cbae83662243f9d1343ab0442`, `0 0`; endprobe `ls-remote origin HEAD = 451ba728982b6820e2fc14e4eb093ed23d8ac89c` == remote, equality verdict unchanged),
  disk tokens `6399229952` / `-1042690048` / `6394589184` / `-1047330816` / `-4640768` /
  `6458937344` / `-982982656` / `6441934848` / `-999985152` / `-59707392` / `-42704896` / `6411247616` / `-1030672384` / `12017664` / `-16658432` / `-59592704` / `6410747904` / `-1031172096` / `-47688728` /
  `6498340864` / `-943579136` / `6557204480` / `-884715520` /
  `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6399229952` / `7765874308` / `7761233540` / `323954308` / `335971972` / `319313540` / `7777891972` / `7777392260` / `335592260` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.40` / `8.90` / `7:23` / `8:54` / `26633` / `26647` / `32048` / `26619` / `32034` / `7.39` / `8.53` /
  `7.44` / `8.95` / `7.45` / `8.96` / `7:27` / `8:57` / `26832` / `26846` / `32247` /
  snapshot time `2026-12-12T13:02:42.031630+02:00` / `2026-12-12T13:02:43.308192+02:00` / `2026-12-12T13:02:56.844782+02:00` / `2026-12-12T13:02:57.973072+02:00` /
  `2026-12-12T12:59:23.154272+02:00` / `2026-12-12T12:59:24.107804+02:00` / `2026-12-12T12:59:38.375617+02:00`), named-source tokens per
  source file (STATUS215, RELEASE263 settled at snapshot, RELEASE262 settled carried, HANGSYNTH201 settled carried, HANGSYNTH202 at snapshot,
  STOCKSESS56 at snapshot,
  PHONEREADY53 settled carried, PHONEREADY54 at snapshot,
  PITGATE51 settled at snapshot, PITGATE50 settled carried,
  PHOTOREC52 settled carried, PHOTOREC51 settled carried, DEVSESS54 settled carried, PUSH312 in HEAD tree, PUSH313 at snapshot,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release263.py` PRESENT, `scripts/test-release262.py` PRESENT, `scripts/test-hangsynth201.py` PRESENT, `scripts/test-hangsynth202.py` PRESENT, `scripts/test-devsess54.py` PRESENT, `scripts/test-pitgate51.py` PRESENT, `scripts/test-pitgate50.py` PRESENT, `scripts/test-push312.py` PRESENT, `scripts/test-push313.py` PRESENT, `scripts/test-phoneready53.py` PRESENT, `scripts/test-phoneready54.py` PRESENT, `scripts/test-photorec52.py` PRESENT, `scripts/test-photorec51.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH314 snapshot print only, HANGSYNTH202 present print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status216/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status216.py` rc0
  `RESULT PASS` (`logs/phase-status216-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status216.py --seed` rc1
  FAIL on flipped token (`logs/phase-status216-seed.log`).
- Cleanup: `tmp/phase-status216/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status216-pass-postclean.log`,
  `logs/phase-status216-cleanup.log`).
