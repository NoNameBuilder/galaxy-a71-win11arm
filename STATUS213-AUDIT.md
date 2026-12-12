# STATUS213-AUDIT — status delta since STATUS212 (report only)

Lane STATUS213. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status213/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status213-*.log`. Harness:
`scripts/test-status213.py`.

**DISK-GATE FAIL (prominent)**: live free `6539218944` BELOW gate
`7441920000` by `902701056` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS212 start was `6618652672`
(margin `-823267328` there); STATUS213 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status213-inventory.log`, snapshot
2026-12-12T12:51:45.895891+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:51:46.642131+02:00. Endprobe
`logs/phase-status213-endprobe.log` at
2026-12-12T12:52:02.761099+02:00 (endprobe log; §Disk). STATUS212 snapshot carried was
2026-12-12T12:48:01.650671+02:00, live disk `6618652672` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `51b5981fc18f32f29436e2dc46e14815040d69a4`
  (full `51b5981fc18f32f29436e2dc46e14815040d69a4`, HEADshort-as-found token `51b5981f`,
  short token `51b5981` — token form as found `51b5981f`, plus
  STATUS212 HEAD-at-snapshot token `e3a889c3` (token form as found `e3a889c3`, plus
  brief-expected PUSH311 start `51b5981fc18f32f29436e2dc46e14815040d69a4` (token `51b5981f`, short token `51b5981` — token form as found `51b5981f`) for PUSH311 —
  HEAD actual full as found governs));
  parent `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short
  token `e3a889c` — token form as found `e3a889c3`). One commit landed
  since STATUS212 snapshot (`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` -> `51b5981fc18f32f29436e2dc46e14815040d69a4`; HEAD changed, remote == HEAD at snapshot and at endprobe see C1/C3).
  HEAD changed
  `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` -> `51b5981fc18f32f29436e2dc46e14815040d69a4` between STATUS212 snapshot and STATUS213 snapshot;
  HEAD subject at snapshot
  `work: push310 record, status212, release211, health237, assets224, tmpimage212`,
  12 files changed, 2287 insertions(+); HEAD subject at endprobe
  `work: push310 record, status212, release211, health237, assets224, tmpimage212`, 12 files changed, 2287 insertions(+);
  parent-at-snapshot subject
  `work: push309 record, status211, release210, health236, assets223, tmpimage211`,
  12 files changed, 2264 insertions(+).
- `STATUS212-AUDIT.md` PRESENT settled at snapshot worktree (57527 B, 473 lines; script
  `scripts/test-status212.py` PRESENT 16891 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status212` ABSENT = lane cleaned; PRESENT in HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6618652672` start / `6618652672` end / `6593347584` endprobe there.
- `RELEASE258-AUDIT.md` PRESENT at snapshot worktree (30155 B, 152 lines; script `scripts/test-release258.py` ABSENT at snapshot worktree, PRESENT 14514 B at endprobe, logs count 1 at snapshot (6 at endprobe, `tmp/phase-release258` PRESENT at snapshot (in-flight lane scratch, not folded), ABSENT at endprobe),
  `tmp/phase-release258` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; script landed between snapshot and endprobe, successor recheck; folds no gate flip).
- `acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot worktree (124288 B at snapshot, 124376 B at endprobe, 293 lines; script `scripts/test-hangsynth199.py` ABSENT at snapshot worktree, PRESENT 26155 B at endprobe, logs count 1 at snapshot (3 at endprobe, `tmp/phase-hangsynth199` PRESENT at snapshot (in-flight lane scratch, not folded), ABSENT at endprobe),
  `tmp/phase-hangsynth199` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (audit settled at freeze; script landed between snapshot and endprobe, successor recheck; folds no gate flip).
- `STOCKSESS55-AUDIT.md` PRESENT at snapshot worktree (17762 B, 243 lines at snapshot; script `scripts/test-stocksess55.py` PRESENT 11389 B at snapshot worktree, logs count 6 at snapshot (6 at endprobe),
  `tmp/phase-stocksess55` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze; folds no gate flip).
- `PUSH311-AUDIT.md` PRESENT at snapshot worktree (4669 B, 50 lines; script `scripts/test-push311.py` PRESENT 10762 B at snapshot worktree, logs count 8 at snapshot (8 at endprobe, `tmp/phase-push311` ABSENT at snapshot and at endprobe),
  `tmp/phase-push311` ABSENT at snapshot; absent from HEAD-at-snapshot tree; audit PRESENT at snapshot and at endprobe, script PRESENT, logs count 8, `tmp/phase-push311` ABSENT at endprobe; PUSH311 record commit not landed — endprobe HEAD is push310 record) —
  snapshot-or-absent PRESENT at snapshot (brief-expected start `51b5981fc18f32f29436e2dc46e14815040d69a4` is HEAD-at-snapshot token `51b5981f` at snapshot; HEAD actual governs via rev-parse; PUSH311 lane settled audit at freeze but record commit not landed, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS212 claim → current evidence token → verdict)

| # | STATUS212 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `e3a889c`, full `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (HEADshort-as-found token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`); HEAD-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`); parent-at-endprobe `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (`STATUS212-AUDIT.md` C1) | HEAD at inventory snapshot short `51b5981`, full `51b5981fc18f32f29436e2dc46e14815040d69a4` (token form as found `51b5981f`, plus brief-expected PUSH311 start token `51b5981f` — token form as found `51b5981f`); HEAD actual at endprobe short `51b5981`, full `51b5981fc18f32f29436e2dc46e14815040d69a4` (HEADshort-as-found token `51b5981f`, short token `51b5981` — token form as found `51b5981f`, plus STATUS212 HEAD token `e3a889c3` — token form as found `e3a889c3`); parent-at-endprobe `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`), parent-at-snapshot `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`), grandparent `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42` — token form as found `5a3fd42a`), ancestor `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e` — token form as found `7fe8a5e2`), ancestor `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`), ancestor `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860` — token form as found `084b8602`), ancestor `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201` — token form as found `b05a2014`), ancestor `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`). One commit landed since STATUS212 snapshot (`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` -> `51b5981fc18f32f29436e2dc46e14815040d69a4`); no commit landed between snapshot and endprobe (HEAD unchanged `51b5981fc18f32f29436e2dc46e14815040d69a4`). HEAD-at-snapshot subject (quoted): `work: push310 record, status212, release211, health237, assets224, tmpimage212`, 12 files changed, 2287 insertions(+). HEAD-at-endprobe subject: `work: push310 record, status212, release211, health237, assets224, tmpimage212`, 12 files changed, 2287 insertions(+). Parent-at-snapshot subject: `work: push309 record, status211, release210, health236, assets223, tmpimage211`, 12 files changed, 2264 insertions(+). Grandparent subject: `work: push308 record, status210, release209, health235, assets222, tmpimage210`, 12 files changed, 2331 insertions(+). `STATUS212-AUDIT.md` PRESENT settled at snapshot worktree; `RELEASE258-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot; `STOCKSESS55-AUDIT.md` PRESENT at snapshot; `PUSH311-AUDIT.md` PRESENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS212-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-314-g51b5981`; describe at endprobe `v0.1.0-alpha-314-g51b5981`; STATUS212 describe at endprobe `v0.1.0-alpha-313-ge3a889c` carried; `v0.2.0-alpha-absent` (STATUS212 carried) | UNCHANGED |
| C3 | Remote equality at STATUS212 endprobe: `git ls-remote origin HEAD = e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` == local HEAD `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` at STATUS212 endprobe (`STATUS212-AUDIT.md` C3) | Equality holds at STATUS212 carried form and at STATUS213 inventory and endprobe: at inventory `ls-remote origin HEAD = 51b5981fc18f32f29436e2dc46e14815040d69a4` == local HEAD full SHA `51b5981fc18f32f29436e2dc46e14815040d69a4` at snapshot 2026-12-12T12:51:45.895891+02:00 (inventory log), `0 0`; at endprobe local HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4` and remote `51b5981fc18f32f29436e2dc46e14815040d69a4` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS212 precedent (remote/host equality fact unchanged; HEAD and remote both moved together between STATUS212 snapshot and STATUS213 snapshot, see §Git). Brief-expected start `51b5981fc18f32f29436e2dc46e14815040d69a4` is HEAD-at-snapshot token `51b5981f` and STATUS212 post-cleanup successor delivery HEAD; PUSH311 audit PRESENT at snapshot and endprobe but its record commit not landed — no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS212-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE258 PRESENT at snapshot folds no photo; HANGSYNTH199 PRESENT at snapshot folds no photo; STOCKSESS55 PRESENT at snapshot folds no photo; PUSH311 PRESENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS212-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS212; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS212-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6618652672` margin `-823267328` vs gate `7441920000`, start `6618652672` end `6618652672`, within-lane `0`; **DISK-GATE FAIL** there (`STATUS212-AUDIT.md` C7) | STATUS213 live `6539218944` margin `-902701056` at 2026-12-12T12:51:45.895891+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6539218944` BELOW gate `7441920000` by `902701056`** — gate watch remains gate-FAIL, not margin-shrink. STATUS212 `6618652672` / `-823267328` start and `6618652672` / `-823267328` end carried; delta `-79433728` vs STATUS212 start (start-vs-start form). End `6564442112` margin `-877477888`, within-lane `25223168`. Endprobe `6557204480` margin `-884715520` at 2026-12-12T12:52:02.761099+02:00 (endprobe log; §Disk), delta vs start `17985536`, delta vs end `-7237632`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS213 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS212-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4` identical to STATUS212 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `51b5981fc18f32f29436e2dc46e14815040d69a4`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS212 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE258 PRESENT at snapshot folds no flash GO; HANGSYNTH199 PRESENT at snapshot folds no flash GO; STOCKSESS55 PRESENT at snapshot folds no flash GO; PUSH311 PRESENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS212-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4` (no new bundle for PHONE-READY, §Git); RELEASE258 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH199 PRESENT at snapshot supplies no U-gap reopening; STOCKSESS55 PRESENT at snapshot supplies no U-gap reopening; PUSH311 PRESENT at snapshot supplies no U-gap reopening; PHONEREADY52 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS212-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE258 PRESENT at snapshot supplies none; HANGSYNTH199 PRESENT at snapshot supplies none; STOCKSESS55 PRESENT at snapshot supplies none; PUSH311 PRESENT at snapshot supplies none; PHONEREADY52 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE256-AUDIT.md` sibling snapshot-or-absent in STATUS212 was `RELEASE256-AUDIT.md` PRESENT at snapshot in STATUS212-era (§Git form carried) (`STATUS212-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE257-AUDIT.md` PRESENT settled carried at snapshot (29756 B, 152 lines, script `scripts/test-release257.py` PRESENT at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE258-AUDIT.md` PRESENT at snapshot folds none (settled audit at freeze). `acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot folds none. `acpi/HANGSYNTH198-AUDIT.md` PRESENT settled at snapshot (113174 B, 280 lines) folds none. `STOCKSESS55-AUDIT.md` PRESENT at snapshot folds none. `PITGATE50-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY52-AUDIT.md` PRESENT at snapshot folds none. `PUSH311-AUDIT.md` PRESENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS212-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS212 carried + live readlink this lane). No fetch verdict since STATUS212 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS212-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE257 PRESENT settled carried at snapshot. RELEASE258 PRESENT at snapshot folds no chain flip; HANGSYNTH199 PRESENT at snapshot folds no chain flip; STOCKSESS55 PRESENT at snapshot folds no chain flip; PITGATE50 PRESENT settled at snapshot folds no chain flip; PUSH311 PRESENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS212 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS212) stands; RELEASE257 PRESENT settled carried at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH199 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE258 PRESENT at snapshot,
HANGSYNTH199 PRESENT at snapshot, STOCKSESS55 PRESENT at snapshot, PITGATE50 PRESENT settled at snapshot, PUSH311 PRESENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS212 snapshot (2026-12-12T12:48:01.650671+02:00, HEAD endprobe `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`):
`STATUS212-AUDIT.md` PRESENT settled at snapshot worktree (57527 B, 473 lines; script PRESENT 16891 B worktree, logs count 6, tmp ABSENT;
PRESENT in HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6618652672` start / `6618652672` end there);
`RELEASE258-AUDIT.md` PRESENT at snapshot (30155 B, 152 lines; script ABSENT at snapshot, PRESENT 14514 B at endprobe (157 lines), logs count 1 at snapshot (6 at endprobe), tmp PRESENT in-flight at snapshot (ABSENT at endprobe);
absent from HEAD-at-snapshot tree; script landed between snapshot and endprobe; folds no gate flip);
`RELEASE257-AUDIT.md` PRESENT settled carried at snapshot (29756 B, 152 lines; script `scripts/test-release257.py` PRESENT 14493 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot (audit PRESENT 124288 B at snapshot (124376 B at endprobe, 293 lines), script ABSENT at snapshot (PRESENT 26155 B at endprobe, 144 lines), logs count 1 at snapshot (3 at endprobe), tmp PRESENT in-flight at snapshot (ABSENT at endprobe);
absent from HEAD-at-snapshot tree; script landed between snapshot and endprobe; folds no gate flip);
`acpi/HANGSYNTH198-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 113174 B, 280 lines, script PRESENT 23102 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKSESS55-AUDIT.md` PRESENT at snapshot (audit PRESENT 17762 B, 243 lines at snapshot, script PRESENT 11389 B at snapshot, logs count 6 at snapshot (6 at endprobe), tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`STOCKSESS54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 17766 B, 240 lines at snapshot, script PRESENT 11291 B, logs count 6, `tmp/phase-stocksess54` ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE50-AUDIT.md` PRESENT settled at snapshot (9152 B, 185 lines; script PRESENT 7900 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PHONEREADY52-AUDIT.md` PRESENT at snapshot worktree (11837 B, 140 lines; script PRESENT 11637 B, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot (12692 B, 143 lines; script `scripts/test-photorec50.py` PRESENT 7564 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PUSH311-AUDIT.md` PRESENT at snapshot (audit PRESENT 4669 B, 50 lines, script PRESENT 10762 B at snapshot, logs count 8 at snapshot (8 at endprobe), tmp ABSENT at snapshot and at endprobe;
absent from HEAD-at-snapshot tree; audit PRESENT at snapshot and at endprobe, settled worktree file; PUSH311 record commit not landed — endprobe HEAD is push310 record `51b5981fc18f32f29436e2dc46e14815040d69a4`; folds no gate flip);
`PUSH310-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4550 B worktree, 50 lines; script `scripts/test-push310.py` PRESENT 10552 B, logs count 8, tmp ABSENT; PRESENT in HEAD-at-snapshot tree; folds no gate flip);
`PUSH309-AUDIT.md` PRESENT settled carried at snapshot (4517 B, 50 lines; script `scripts/test-push309.py` PRESENT, logs count 8, `tmp/phase-push309` ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree via parent; folds no gate flip).
HEAD changed since STATUS212 endprobe before snapshot (`e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` -> `51b5981fc18f32f29436e2dc46e14815040d69a4` at STATUS213 snapshot),
no commit landed between snapshot and endprobe (HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4` at both),
remote value moved with HEAD before snapshot (remote at snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4` == local snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4`, `0 0` at snapshot; remote at endprobe `51b5981fc18f32f29436e2dc46e14815040d69a4` == local endprobe HEAD, `0 0`; C3 verdict UNCHANGED),
and disk values moved among STATUS212 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE258-snapshot folds none; RELEASE257-settled folds none; HANGSYNTH199-snapshot folds none; HANGSYNTH198-settled folds none; STOCKSESS55-snapshot folds none; STOCKSESS54-settled folds none; PITGATE50-settled folds none; PHONEREADY52-snapshot folds none; PUSH311-snapshot folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `51b5981fc18f32f29436e2dc46e14815040d69a4` (token `51b5981f`, short token `51b5981`, subject `work: push310 record, status212, release211, health237, assets224, tmpimage212`); `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c`, subject `work: push309 record, status211, release210, health236, assets223, tmpimage211`); `5a3fd42a9b6881da75b1e794daf1f53ade8be223` (token `5a3fd42a`, short token `5a3fd42`, subject `work: push308 record, status210, release209, health235, assets222, tmpimage210`); `7fe8a5e2a3f1c98255cf861d20526f6ed666fa51` (token `7fe8a5e2`, short token `7fe8a5e`, subject `work: push307 record, status209, release208, health234, assets221, tmpimage209`); `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a`, subject `work: push306 record, status208, release207, health233, assets220, tmpimage208`); `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860`, subject `work: push305 record, status207, release206, health232, assets219, tmpimage207`); `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201`, subject `work: push304 record, status206, release205, health231, assets218, tmpimage206`); `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`) — token form as found `51b5981f` for HEAD-at-snapshot, `51b5981f` for HEAD-at-endprobe (STATUS213), `e3a889c3` for parent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push310 record, status212, release211, health237, assets224, tmpimage212`.
  Bundle = ASSETS224/HEALTH237/PUSH310/RELEASE211/STATUS212/TMPIMAGE212 audits + scripts (12 files changed, 2287 insertions(+))
  (endprobe `show --stat` at snapshot HEAD; `STATUS212-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS213-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push310 record, status212, release211, health237, assets224, tmpimage212` (12 files changed, 2287 insertions(+); PUSH311 record commit not landed `51b5981fc18f32f29436e2dc46e14815040d69a4` before snapshot, token `51b5981f`, short token `51b5981` — token form as found `51b5981f`).
  Bundle at endprobe = ASSETS224/HEALTH237/PUSH310/RELEASE211/STATUS212/TMPIMAGE212 audits + scripts (12 files changed, 2287 insertions(+)).
  Parent-at-snapshot bundle = ASSETS223/HEALTH236/PUSH309/RELEASE210/STATUS211/TMPIMAGE211 audits + scripts (12 files changed, 2264 insertions(+)) (STATUS212 delivery `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`; ancestor bundles carried: 12 files changed, 2331 insertions(+) push308 bundle).
  `RELEASE258-AUDIT.md` /
  `acpi/HANGSYNTH199-AUDIT.md` /
  `STOCKSESS55-AUDIT.md` /
  `PUSH311-AUDIT.md` /
  `PUSH310-AUDIT.md` /
  `STATUS212-AUDIT.md` /
  `STATUS213-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle, except `STATUS212-AUDIT.md` and `PUSH310-AUDIT.md` PRESENT in HEAD tree as settled worktree files from the push310-record commit, not bundle-folded claims here.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS212 headline HEAD was `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`
  — HEAD changed since at snapshot (C1 CHANGED; one commit landed). Brief-expected full `51b5981fc18f32f29436e2dc46e14815040d69a4` is HEAD-at-snapshot (PUSH311 start expected); HEAD at inventory snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4` token `51b5981f`, HEAD at endprobe `51b5981fc18f32f29436e2dc46e14815040d69a4` token `51b5981f`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 51b5981fc18f32f29436e2dc46e14815040d69a4`
  == local HEAD full SHA `51b5981fc18f32f29436e2dc46e14815040d69a4` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4` == remote `51b5981fc18f32f29436e2dc46e14815040d69a4` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `51b5981f`;
  remote value moved with HEAD since STATUS212 snapshot).
- STATUS212 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS212-AUDIT.md` PRESENT at snapshot (57527 B, 473 lines; script `scripts/test-status212.py` PRESENT 16891 B at snapshot worktree;
  `logs/phase-status212-*` count 6 at snapshot;
  `tmp/phase-status212` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6618652672` start there. Folds no gate flip.
- RELEASE258 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE258-AUDIT.md` PRESENT at snapshot (30155 B, 152 lines; script `scripts/test-release258.py` ABSENT at snapshot, PRESENT 14514 B at endprobe;
  `logs/phase-release258-*` count 1 at snapshot (6 at endprobe);
  `tmp/phase-release258` PRESENT at snapshot (in-flight), ABSENT at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — settled audit at freeze, script landed between snapshot and endprobe, successor recheck. Folds no gate flip.
- RELEASE257 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE257-AUDIT.md` PRESENT settled carried at snapshot (29756 B, 152 lines; script `scripts/test-release257.py` PRESENT 14493 B at snapshot;
  `logs/phase-release257-*` count 6 at snapshot;
  `tmp/phase-release257` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH199 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH199-AUDIT.md` PRESENT at inventory snapshot (124288 B at snapshot, 124376 B at endprobe, 293 lines; script `scripts/test-hangsynth199.py` ABSENT at snapshot, PRESENT 26155 B at endprobe;
  `logs/phase-hangsynth199-*` count 1 at snapshot (3 at endprobe);
  `tmp/phase-hangsynth199` PRESENT at snapshot (in-flight), ABSENT at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`; audit PRESENT at snapshot and endprobe (script PRESENT at endprobe, logs count 3, `tmp/phase-hangsynth199` ABSENT at endprobe)) — in-flight script at snapshot, successor recheck. Folds no gate flip.
- HANGSYNTH198 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH198-AUDIT.md` PRESENT settled at snapshot (113174 B, 280 lines; script `scripts/test-hangsynth198.py` PRESENT 23102 B at snapshot;
  `logs/phase-hangsynth198-*` count 5 at snapshot;
  `tmp/phase-hangsynth198` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- STOCKSESS55 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKSESS55-AUDIT.md` PRESENT at inventory snapshot (17762 B, 243 lines at snapshot; script `scripts/test-stocksess55.py` PRESENT 11389 B at snapshot;
  `logs/phase-stocksess55-*` count 6 at snapshot (6 at endprobe);
  `tmp/phase-stocksess55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — settled at freeze, successor recheck. Folds no gate flip.
- PITGATE50 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE50-AUDIT.md` PRESENT settled at snapshot (9152 B, 185 lines; script `scripts/test-pitgate50.py` PRESENT 7900 B at snapshot;
  `logs/phase-pitgate50-*` count 6 at snapshot;
  `tmp/phase-pitgate50` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PHONEREADY52 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY52-AUDIT.md` PRESENT at inventory snapshot (11837 B, 140 lines; script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot;
  `logs/phase-phoneready52-*` count 7 at snapshot;
  `tmp/phase-phoneready52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PUSH311 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH311-AUDIT.md` PRESENT at inventory snapshot (4669 B, 50 lines; script `scripts/test-push311.py` PRESENT 10762 B at snapshot;
  `logs/phase-push311-*` count 8 at snapshot (8 at endprobe);
  `tmp/phase-push311` ABSENT at snapshot and at endprobe; absent from HEAD-at-snapshot
  tree at HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`; audit PRESENT at snapshot and at endprobe (script PRESENT, logs count 8, `tmp/phase-push311` ABSENT); PUSH311 record commit not landed — endprobe HEAD is push310 record) — HEAD actual governs via rev-parse (`51b5981fc18f32f29436e2dc46e14815040d69a4` token `51b5981f` at snapshot; PUSH311 start expected matches HEAD-at-snapshot, record commit successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS212). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS212). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS212 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `51b5981fc18f32f29436e2dc46e14815040d69a4`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS212 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS212. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS212 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `51b5981f` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE258 PRESENT at snapshot folds no photo; HANGSYNTH199 PRESENT at snapshot folds no photo; STOCKSESS55 PRESENT at snapshot folds no photo; PUSH311 PRESENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE258/HANGSYNTH199/STOCKSESS55/PUSH311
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
   invented this lane. RELEASE257 PIT 389B rc2 there folds no dump; PITGATE50 PIT token absent there folds no dump; HANGSYNTH199 PRESENT at snapshot folds no dump; PHONEREADY52 PRESENT at snapshot folds no dump; PUSH311 PRESENT at snapshot folds no dump; RELEASE258 PRESENT at snapshot folds no dump.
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
   RELEASE258 PRESENT at snapshot folds no supply change; HANGSYNTH199 PRESENT at snapshot folds no supply change; STOCKSESS55 PRESENT at snapshot folds no supply change; PUSH311 PRESENT at snapshot folds no supply change.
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
   start `6539218944` margin `-902701056`, end `6564442112` margin
   `-877477888`, endprobe `6557204480` margin `-884715520`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS212 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS213 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS212 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS212 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE257 PRESENT settled carried at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS212,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH199 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE257 PRESENT settled carried at snapshot, carried). RELEASE258 PRESENT at snapshot, HANGSYNTH199 PRESENT at snapshot, STOCKSESS55 PRESENT at snapshot, PITGATE50 PRESENT settled at snapshot, PUSH311 PRESENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS212 live `6618652672`, margin `-823267328`;
  STATUS212 end `6618652672`, margin `-823267328`;
  STATUS212 endprobe `6593347584`, margin `-848572416`;
  STATUS211 live `6661902336`, margin `-780017664`;
  STATUS211 end `6661672960`, margin `-780247040`;
  STATUS211 endprobe `6656532480`, margin `-785387520`;
  gate `7441920000`.
  delta STATUS213-start vs STATUS212-start `-79433728`, STATUS213-start vs STATUS212-end `-79433728`, STATUS213-start vs STATUS212-endprobe `-54128640`, STATUS213 within-lane end-vs-start `25223168`, STATUS212 within-lane end-vs-start `0`, STATUS213-endprobe vs STATUS213-start `17985536`, STATUS213-endprobe vs STATUS213-end `-7237632`.
  STATUS212 snapshot carried was 2026-12-12T12:48:01.650671+02:00 (end 2026-12-12T12:48:02.317413+02:00, endprobe 2026-12-12T12:48:11.558709+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS212 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS213 inventory start:
  `DF_FREE 6539218944`, margin `-902701056` vs gate `7441920000` at 2026-12-12T12:51:45.895891+02:00
  snapshot (inventory log). `6539218944 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS212 start:
  `6539218944-6618652672=-79433728` free (delta token `-79433728`).
  Second snapshot at inventory end: `6564442112`, margin `-877477888`
  at 2026-12-12T12:51:46.642131+02:00,
  delta vs start `25223168` (volatile within-lane, concurrent lanes),
  delta vs STATUS212 start `-54210560`. STATUS212 within-lane carried:
  end vs start `0`. Third reading endprobe: `6557204480`, margin `-884715520`
  at 2026-12-12T12:52:02.761099+02:00 (endprobe log, end 2026-12-12T12:52:03.442082+02:00),
  delta vs start `17985536`, delta vs end `-7237632` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS213
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS212→213 delta `-79433728` folds no growth claim;
  re-measure live before any build. Margin went from STATUS212 `-823267328` to `-902701056` — **watch gate `7441920000` prominently: FAIL at STATUS213 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6539218944+1366644356=7905863300 > 7441920000; start-form 6539218944+1366644356=7905863300 > 7441920000; end-form 6564442112+1366644356=7931086468 > 7441920000; endprobe-form 6557204480+1366644356=7923848836 > 7441920000; post-crossing margins `463943300` / `489166468` / `481926836`).
- RELEASE258/HANGSYNTH199/STOCKSESS55/PUSH311 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed between snapshot and endprobe (HEAD unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS213 snapshot
  2026-12-12T12:51:45.895891+02:00 remaining-hours note: LIVE remaining
  `7.58` h to the fd10 20:26 crossing (`7:34` remaining, 27290 s),
  `7.58` h to the pack10 20:26 crossing (`7:35` remaining, 27304 s),
  `9.08` h to the 21:56 crossing (`9:05` remaining, 32705 s)
  today 2026-12-12 (+02:00) — brief-rounded `7.70` / `9.20` h carried form at TMPIMAGE293 (exact `7.699` / `7.703` / `9.204` there). STATUS212 carried remaining tokens:
  `7.64` / `9.15` / `7:38` / `9:08` / `27515` / `27529` / `32930`. At STATUS213 endprobe 2026-12-12T12:52:02.761099+02:00 remaining tokens: `27273` / `27287` / `32688` s, `7.58` / `9.08` h, `7:34` / `9:04`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE257 PRESENT settled carried at snapshot / RELEASE258 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE257-AUDIT.md` PRESENT settled carried at snapshot (29756 B, 152 lines, script `scripts/test-release257.py` PRESENT at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE256-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30316 B carried, script `scripts/test-release256.py` PRESENT at snapshot, logs count carried, tmp at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE258-AUDIT.md` PRESENT at snapshot (audit PRESENT 30155 B, 152 lines, script ABSENT at snapshot PRESENT 14514 B at endprobe, logs count 1 at inventory snapshot (6 at endprobe), tmp PRESENT in-flight at snapshot (ABSENT at endprobe), absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH199-AUDIT.md` PRESENT at snapshot (124288 B at snapshot, 124376 B at endprobe; audit PRESENT at snapshot, script ABSENT at snapshot and PRESENT 26155 B at endprobe, logs count 1 at inventory snapshot (3 at endprobe), tmp PRESENT in-flight at snapshot (ABSENT at endprobe), absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH198-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 113174 B, 280 lines, script PRESENT 23102 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there) folds none.
`STOCKSESS55-AUDIT.md` PRESENT at snapshot (audit PRESENT 17762 B, 243 lines, script PRESENT 11389 B at snapshot, logs count 6 at inventory snapshot (6 at endprobe), tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `SLOT-ORDER-PROVEN` there) folds none.
`STOCKSESS54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 17766 B, 240 lines, script PRESENT 11291 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE50-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9152 B, 185 lines, script `scripts/test-pitgate50.py` PRESENT 7900 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY52-AUDIT.md` PRESENT at snapshot (audit PRESENT 11837 B, 140 lines, script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12692 B, script PRESENT 7564 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH311-AUDIT.md` PRESENT at snapshot (4669 B, 50 lines; audit PRESENT at snapshot, script PRESENT 10762 B, logs count 8 at inventory snapshot (8 at endprobe), tmp ABSENT at snapshot and at endprobe, absent from HEAD-at-snapshot tree) folds none.
`PUSH310-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4550 B, script PRESENT at snapshot, logs count 8, `tmp/phase-push310` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS212-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 57527 B, 473 lines, script PRESENT 16891 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS211-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 56172 B carried, script PRESENT carried at snapshot, logs count carried, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree via parent) folds none.
Neither HEAD-at-snapshot (`51b5981fc18f32f29436e2dc46e14815040d69a4`, subject quoted C1) nor HEAD-at-endprobe (`51b5981fc18f32f29436e2dc46e14815040d69a4`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE258 PRESENT at snapshot nor
RELEASE257 PRESENT settled carried at snapshot nor
HANGSYNTH199 PRESENT at snapshot nor HANGSYNTH198 PRESENT settled at snapshot nor PITGATE50 PRESENT settled at snapshot nor PHONEREADY52 PRESENT at snapshot nor PUSH311 PRESENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status213.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `51b5981f` + short token `51b5981`
  + full SHA `51b5981fc18f32f29436e2dc46e14815040d69a4` as found, token form as found `51b5981f` + HEAD-at-endprobe token `51b5981f` — token form as found `51b5981f` — + short token `51b5981` + full SHA
  `51b5981fc18f32f29436e2dc46e14815040d69a4` + parent-at-snapshot token `e3a889c3` — token form as found `e3a889c3` — + short token `e3a889c` (token form as found `e3a889c3`) + full SHA
  `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = 51b5981fc18f32f29436e2dc46e14815040d69a4` == snapshot HEAD `51b5981fc18f32f29436e2dc46e14815040d69a4`, `0 0`; endprobe `ls-remote origin HEAD = 51b5981fc18f32f29436e2dc46e14815040d69a4` == remote, equality verdict unchanged),
  disk tokens `6539218944` / `-902701056` / `6557204480` / `-884715520` / `17985536` /
  `6618652672` / `-823267328` / `6593347584` / `-848572416` / `-79433728` / `-54128640` / `6564442112` / `-877477888` / `25223168` / `-7237632` / `-54210560` /
  `6661902336` / `-780017664` / `6661672960` / `-780247040` / `6656532480` / `-785387520` /
  `6365528064` / `-1076391936` / `6389518336` / `-1052401664` / `6390050816` / `-1051869184` /
  `6425878528` / `-1016041472` / `6399717376` / `-1042202624` / `6423674880` / `-1018245120` /
  `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6539218944` / `7905863300` / `7923848836` / `7985297028` / `7959991940` / `543377028` / `518071940` / `463943300` / `489166468` / `481926836` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.58` / `9.08` / `7:34` / `7:35` / `9:05` / `27290` / `27304` / `32705` / `27273` / `27287` / `32688` / `9:04` /
  `7.64` / `9.15` / `7:38` / `9:08` / `27515` / `27529` / `32930` / `7.69` / `9.19` / `7:41` / `9:11` / `27677` / `27691` / `33092` / `7.70` / `9.20` / `7.699` / `9.204` / `7.703` /
  snapshot time `2026-12-12T12:51:45.895891+02:00` / `2026-12-12T12:51:46.642131+02:00` / `2026-12-12T12:52:02.761099+02:00` /
  `2026-12-12T12:48:01.650671+02:00` / `2026-12-12T12:48:02.317413+02:00` / `2026-12-12T12:48:11.558709+02:00`), named-source tokens per
  source file (STATUS212, RELEASE257 settled carried, RELEASE258 at snapshot,
  HANGSYNTH198 settled carried, HANGSYNTH199 at snapshot,
  STOCKSESS54 settled carried, STOCKSESS55 at snapshot,
  DEVSESS53 at snapshot, PITGATE50 settled at snapshot, PHONEREADY52 at snapshot,
  PHOTOREC50 settled carried, PUSH309 in HEAD tree, PUSH310 in HEAD tree, PUSH311 at snapshot,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release257.py` PRESENT, `scripts/test-release258.py` PRESENT, `scripts/test-hangsynth198.py` PRESENT, `scripts/test-hangsynth199.py` PRESENT, `scripts/test-stocksess54.py` PRESENT, `scripts/test-stocksess55.py` PRESENT, `scripts/test-pitgate50.py` PRESENT, `scripts/test-devsess53.py` PRESENT, `scripts/test-push310.py` PRESENT, `scripts/test-push311.py` PRESENT, `scripts/test-push309.py` PRESENT, `scripts/test-phoneready52.py` PRESENT, `scripts/test-photorec50.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH311 present print only, HANGSYNTH199 present print only, STOCKSESS55 present print only, RELEASE258 present print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status213/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status213.py` rc0
  `RESULT PASS` (`logs/phase-status213-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status213.py --seed` rc1
  FAIL on flipped token (`logs/phase-status213-seed.log`).
- Cleanup: `tmp/phase-status213/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status213-pass-postclean.log`,
  `logs/phase-status213-cleanup.log`).
