# STATUS219-AUDIT — status delta since STATUS218 (report only)

Lane STATUS219. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits beyond this audit + harness + logs. Python harness
only (`nice -n 10`, ≤60s; named audits + live df/listdir/stat). Scratch
ONLY `tmp/phase-status219/` (removed at end, verified absent). Git
read-only only. Logs: `logs/phase-status219-*.log`. Harness:
`scripts/test-status219.py`.

**DISK-GATE FAIL (prominent)**: live free `6330810368` BELOW gate
`7441920000` by `1111109632` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS218 start was `6392897536`
(margin `-1049022464` there); STATUS219 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status219-inventory.log`, snapshot
2026-12-12T13:11:05.628413+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T13:11:06.637713+02:00. Endprobe
`logs/phase-status219-endprobe.log` at
2026-12-12T13:11:55.601545+02:00 (endprobe log; §Disk; values there govern C1/C3
endprobe forms), end 2026-12-12T13:11:56.562299+02:00. STATUS218 snapshot carried was
2026-12-12T13:08:30.343945+02:00, live disk `6392897536` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `7dade916729b866e0e002ee50d21e131d666a44c`
  (full `7dade916729b866e0e002ee50d21e131d666a44c`, HEADshort-as-found token `7dade916`,
  short token `7dade91`, token form as found `7dade916`, plus
  STATUS218 HEAD-at-snapshot token `7564aa7e` (token form as found `7564aa7e`, plus
  brief-expected PUSH317 start `7dade916729b866e0e002ee50d21e131d666a44c` (token `7dade916`, short token `7dade91` — token form as found `7dade916`) for PUSH317 —
  HEAD actual full as found governs));
  parent `7564aa7ec437ca04f751583c3fcf84a77c224c98` (token `7564aa7e`, short
  token `7564aa7` — token form as found `7564aa7e`). One commit landed
  between STATUS218 endprobe and STATUS219 snapshot (HEAD changed `7564aa7ec437ca04f751583c3fcf84a77c224c98` -> `7dade916729b866e0e002ee50d21e131d666a44c`;
  HEAD changed count between STATUS218 endprobe and STATUS219 snapshot is 1; remote `7dade916729b866e0e002ee50d21e131d666a44c` == local HEAD at snapshot see C1/C3).
  HEAD subject at snapshot
  `work: push315 record, status217, release216, health242, assets229, tmpimage217`,
  12 files changed, 2246 insertions(+); HEAD subject at STATUS218 endprobe
  `work: push314 record, status216, release215, health241, assets228, tmpimage216`, 12 files changed, 2268 insertions(+);
  parent-at-snapshot subject
  `work: push314 record, status216, release215, health241, assets228, tmpimage216`,
  12 files changed, 2268 insertions(+).
- `STATUS218-AUDIT.md` PRESENT at snapshot worktree (58653 B, 492 lines; script
  `scripts/test-status218.py` PRESENT 18229 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status218` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `6392897536` start / `6392451072` end / `6391287808` endprobe there.
- `RELEASE269-AUDIT.md` PRESENT at snapshot worktree (30070 B, 152 lines; script `scripts/test-release269.py` PRESENT 14506 B at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-release269` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `acpi/HANGSYNTH205-AUDIT.md` ABSENT at snapshot worktree (audit ABSENT, script `scripts/test-hangsynth205.py` ABSENT at snapshot worktree, logs count 1 at snapshot,
  `tmp/phase-hangsynth205` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (PRESENT at endprobe, see §Git; folds no gate flip).
- `PITGATE53-AUDIT.md` PRESENT at snapshot worktree (10016 B, 198 lines; script `scripts/test-pitgate53.py` PRESENT 8267 B at snapshot worktree, logs count 3 at snapshot,
  `tmp/phase-pitgate53` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze for audit; folds no gate flip).
- `PUSH317-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push317.py` ABSENT at snapshot worktree, logs count 2 at snapshot,
  `tmp/phase-push317` PRESENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `7dade916729b866e0e002ee50d21e131d666a44c` is HEAD-at-snapshot token `7dade916` at snapshot; HEAD actual `7dade916729b866e0e002ee50d21e131d666a44c` governs via rev-parse; PUSH317 lane in-flight at freeze, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS218 claim → current evidence token → verdict)

| # | STATUS218 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `7564aa7`, full `7564aa7ec437ca04f751583c3fcf84a77c224c98` (HEADshort-as-found token `7564aa7e`, short token `7564aa7` — token form as found `7564aa7e`); HEAD-at-snapshot `7564aa7ec437ca04f751583c3fcf84a77c224c98` (token `7564aa7e`, short token `7564aa7` — token form as found `7564aa7e`); parent-at-endprobe `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (`STATUS218-AUDIT.md` C1) | HEAD at inventory snapshot short `7dade91`, full `7dade916729b866e0e002ee50d21e131d666a44c` (token form as found `7dade916`, plus brief-expected PUSH317 start token `7dade916` — token form as found `7dade916`); parent-at-snapshot `7564aa7ec437ca04f751583c3fcf84a77c224c98` (token `7564aa7e`, short token `7564aa7` — token form as found `7564aa7e`), grandparent `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (token `451ba728`, short token `451ba72` — token form as found `451ba728`), ancestor `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e` — token form as found `2dd786ee`), ancestor `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (token `62d86e95`, short token `62d86e9` — token form as found `62d86e95`), ancestor `51b5981fc18f32f29436e2dc46e14815040d69a4` (token `51b5981f`, short token `51b5981` — token form as found `51b5981f`), ancestor `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c` — token form as found `e3a889c3`). One commit landed between STATUS218 endprobe and STATUS219 snapshot (HEAD `7564aa7ec437ca04f751583c3fcf84a77c224c98` -> `7dade916729b866e0e002ee50d21e131d666a44c`); HEAD-at-endprobe form see §Git endprobe paragraph (a further commit landed between snapshot and endprobe). HEAD-at-snapshot subject (quoted): `work: push315 record, status217, release216, health242, assets229, tmpimage217`, 12 files changed, 2246 insertions(+). Parent-at-snapshot subject: `work: push314 record, status216, release215, health241, assets228, tmpimage216`, 12 files changed, 2268 insertions(+). Grandparent subject: `work: push313 record, status215, release214, health240, assets227, tmpimage215`, 12 files changed, 2295 insertions(+). `STATUS218-AUDIT.md` PRESENT at snapshot; `RELEASE269-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH205-AUDIT.md` ABSENT at snapshot; `PITGATE53-AUDIT.md` PRESENT at snapshot; `PUSH317-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS218-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-319-g7dade91`; STATUS218 describe at endprobe `v0.1.0-alpha-318-g7564aa7` carried; `v0.2.0-alpha-absent` (STATUS218 carried) | UNCHANGED |
| C3 | Remote equality at STATUS218 endprobe: `git ls-remote origin HEAD = 7564aa7ec437ca04f751583c3fcf84a77c224c98` == local HEAD `7564aa7ec437ca04f751583c3fcf84a77c224c98` at STATUS218 endprobe (`STATUS218-AUDIT.md` C3) | Equality held at snapshot but fails at endprobe form: at snapshot `ls-remote origin HEAD = 7dade916729b866e0e002ee50d21e131d666a44c` == local HEAD full SHA `7dade916729b866e0e002ee50d21e131d666a44c` at snapshot 2026-12-12T13:11:05.628413+02:00 (inventory log), `0 0`; at endprobe local HEAD `24345ae1435fedf1264af37af4244d9eeec4c22a` and remote `7dade916729b866e0e002ee50d21e131d666a44c` != local HEAD, `ls-remote origin HEAD = 7dade916729b866e0e002ee50d21e131d666a44c`, revlist `1 0` — equality verdict CHANGED at endprobe (push316 record landed locally between snapshot and endprobe, not yet pushed; PUSH317 in-flight at snapshot/endprobe, successor recheck after its push, see §Git). Brief-expected start `7dade916729b866e0e002ee50d21e131d666a44c` is HEAD-at-snapshot token `7dade916`; PUSH317 audit ABSENT at snapshot but its probe logs present — record commit successor recheck, transient count folded only at endprobe form here | CHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS218-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE269 PRESENT at snapshot folds no photo; HANGSYNTH205 ABSENT at snapshot (PRESENT at endprobe) folds no photo; PITGATE53 PRESENT at snapshot folds no photo; PUSH317 ABSENT at snapshot folds no photo; PHOTOREC53 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS218-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS218; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS218-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6392897536` margin `-1049022464` vs gate `7441920000`, start `6392897536` end `6392451072`, within-lane `-446464`; **DISK-GATE FAIL** there (`STATUS218-AUDIT.md` C7) | STATUS219 live `6330810368` margin `-1111109632` at 2026-12-12T13:11:05.628413+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6330810368` BELOW gate `7441920000` by `1111109632`** — gate watch remains gate-FAIL, not margin-shrink. STATUS218 `6392897536` / `-1049022464` start and `6392451072` / `-1049468928` end carried; delta `-62087168` vs STATUS218 start (start-vs-start form). End `6330327040` margin `-1111592960`, within-lane `-483328`. Endprobe `6324080640` margin `-1117839360` at 2026-12-12T13:11:55.601545+02:00 (endprobe log; §Disk), delta vs start `-6729728`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS219 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS218-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c` identical to STATUS218 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS218 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE269 PRESENT at snapshot folds no flash GO; HANGSYNTH205 ABSENT at snapshot folds no flash GO; PITGATE53 PRESENT at snapshot folds no flash GO; PUSH317 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS218-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c` (no new bundle for PHONE-READY, §Git); RELEASE269 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH205 ABSENT at snapshot supplies no U-gap reopening; PITGATE53 PRESENT at snapshot supplies no U-gap reopening; PUSH317 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY53 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS218-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE269 PRESENT at snapshot supplies none; HANGSYNTH205 ABSENT at snapshot supplies none; PITGATE53 PRESENT at snapshot supplies none; PUSH317 ABSENT at snapshot supplies none; PHONEREADY53 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE268-AUDIT.md` sibling snapshot-or-absent in STATUS218 was `RELEASE268-AUDIT.md` PRESENT settled carried at STATUS218 snapshot-era (§Git form carried) (`STATUS218-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE269-AUDIT.md` PRESENT at snapshot (30070 B, 152 lines, script `scripts/test-release269.py` PRESENT 14506 B at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE268-AUDIT.md` PRESENT settled carried at snapshot folds none. `acpi/HANGSYNTH205-AUDIT.md` ABSENT at snapshot folds none. `acpi/HANGSYNTH204-AUDIT.md` PRESENT settled at snapshot folds none. `PITGATE53-AUDIT.md` PRESENT at snapshot folds none. `PITGATE52-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY53-AUDIT.md` PRESENT at snapshot folds none. `PUSH317-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS218-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS218 carried + live readlink this lane). No fetch verdict since STATUS218 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS218-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH204-AUDIT.md` PRESENT at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE269 PRESENT at snapshot. RELEASE268 PRESENT settled carried at snapshot folds no chain flip; HANGSYNTH205 ABSENT at snapshot (PRESENT at endprobe, `READINESS-CHAIN: PASS-L5` there) folds no chain flip; PITGATE53 PRESENT at snapshot folds no chain flip; PUSH317 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS218 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS218) stands; RELEASE269 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH204 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE269 PRESENT at snapshot,
HANGSYNTH205 ABSENT at snapshot, PITGATE53 PRESENT at snapshot, PUSH317 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS218 snapshot (2026-12-12T13:08:30.343945+02:00, HEAD endprobe `7564aa7ec437ca04f751583c3fcf84a77c224c98`):
`STATUS218-AUDIT.md` PRESENT at snapshot (58653 B, 492 lines; script PRESENT 18229 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 1` there, disk `6392897536` start / `6392451072` end there);
`RELEASE269-AUDIT.md` PRESENT at snapshot (30070 B, 152 lines; script PRESENT 14506 B at snapshot, logs count 0 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE268-AUDIT.md` PRESENT settled carried at snapshot (29955 B, 152 lines; script PRESENT 14480 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH205-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1 at snapshot, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; PRESENT at endprobe 60836 B 221 lines script ABSENT logs count 1 tmp PRESENT; folds no gate flip);
`acpi/HANGSYNTH204-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 56434 B, 213 lines, script PRESENT 14017 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PITGATE53-AUDIT.md` PRESENT at snapshot (audit PRESENT 10016 B, 198 lines at snapshot, script PRESENT 8267 B at snapshot, logs count 3 at snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there; folds no gate flip);
`PITGATE52-AUDIT.md` PRESENT settled carried at snapshot (9508 B, 190 lines; script `scripts/test-pitgate52.py` PRESENT 8097 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PHOTOREC53-AUDIT.md` PRESENT settled carried at snapshot (12095 B, 133 lines; script `scripts/test-photorec53.py` PRESENT 6400 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PHONEREADY54-AUDIT.md` PRESENT at snapshot (11070 B, 133 lines; script PRESENT 11709 B at snapshot, logs count 7, `tmp/phase-phoneready54` ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PUSH317-AUDIT.md` ABSENT at snapshot (script ABSENT at snapshot, logs count 2 at snapshot, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit ABSENT at snapshot, settled worktree script absent; PUSH317 record commit (push of push316 record) not landed — snapshot HEAD is push315 record `7dade916729b866e0e002ee50d21e131d666a44c`; folds no gate flip);
`PUSH316-AUDIT.md` PRESENT at snapshot (4577 B, 50 lines; script `scripts/test-push316.py` PRESENT 10366 B, logs count 10, tmp ABSENT at snapshot; absent from HEAD-at-snapshot tree, PRESENT in HEAD-at-endprobe tree; folds no gate flip);
`PUSH315-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4165 B, 50 lines; script `scripts/test-push315.py` PRESENT 10140 B, logs count 7, tmp ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree; folds no gate flip);
`PUSH314-AUDIT.md` PRESENT in HEAD-at-snapshot tree (4620 B, 50 lines; script `scripts/test-push314.py` PRESENT 10720 B, logs count 8, tmp ABSENT at snapshot; PRESENT in HEAD-at-snapshot tree; folds no gate flip);
`STOCKREADY57-AUDIT.md` PRESENT settled carried at snapshot (8483 B, 109 lines; script `scripts/test-stockready57.py` PRESENT 6438 B, logs count 6, `tmp/phase-stockready57` ABSENT at snapshot, `tmp/phase-hangsynth203` ABSENT at snapshot, `tmp/phase-pitgate51` ABSENT at snapshot; absent from HEAD-at-snapshot tree; folds no gate flip; STATUS217 `CHANGED: 2` there carried).
One commit landed between STATUS218 endprobe and STATUS219 snapshot (HEAD `7dade916729b866e0e002ee50d21e131d666a44c` at snapshot),
remote == HEAD at snapshot (remote at snapshot `7dade916729b866e0e002ee50d21e131d666a44c` == local snapshot `7dade916729b866e0e002ee50d21e131d666a44c`, `0 0` at snapshot; C3 verdict CHANGED at endprobe form), a further commit landed between snapshot and endprobe (HEAD `24345ae1435fedf1264af37af4244d9eeec4c22a` at endprobe, remote still `7dade916729b866e0e002ee50d21e131d666a44c`, `1 0`),
and disk values moved among STATUS218 claims (§Delta C7, `CHANGED: 3`,
`UNCHANGED: 10`). No gate verdict folded by any sibling (RELEASE269-present folds none; RELEASE268-settled folds none; HANGSYNTH205-absent-at-snapshot folds none; HANGSYNTH204-settled folds none; PITGATE53-present folds none; PUSH317-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `7dade916729b866e0e002ee50d21e131d666a44c` (token `7dade916`, short token `7dade91`, subject `work: push315 record, status217, release216, health242, assets229, tmpimage217`); `7564aa7ec437ca04f751583c3fcf84a77c224c98` (token `7564aa7e`, short token `7564aa7`, subject `work: push314 record, status216, release215, health241, assets228, tmpimage216`); `451ba728982b6820e2fc14e4eb093ed23d8ac89c` (token `451ba728`, short token `451ba72`, subject `work: push313 record, status215, release214, health240, assets227, tmpimage215`); `2dd786ee093cd00cbae83662243f9d1343ab0442` (token `2dd786ee`, short token `2dd786e`, subject `work: push312 record, status214, release213, health239, assets226, tmpimage214`); `62d86e9520239bfe2eca67df3c2bf5b4b7cf298c` (token `62d86e95`, short token `62d86e9`, subject `work: push311 record, status213, release212, health238, assets225, tmpimage213`); `51b5981fc18f32f29436e2dc46e14815040d69a4` (token `51b5981f`, short token `51b5981`, subject `work: push310 record, status212, release211, health237, assets224, tmpimage212`); `e3a889c3ea8739e3022764b65fe7e9b6d64bb15f` (token `e3a889c3`, short token `e3a889c`, subject `work: push309 record, status211, release210, health236, assets223, tmpimage211`) — token form as found `7dade916` for HEAD-at-snapshot, `7564aa7e` for parent-at-snapshot (STATUS219), `451ba728` for grandparent.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push315 record, status217, release216, health242, assets229, tmpimage217`.
  Bundle = ASSETS229/HEALTH242/PUSH315/RELEASE216/STATUS217/TMPIMAGE217 audits + scripts (12 files changed, 2246 insertions(+))
  (snapshot `show --stat` at snapshot HEAD; `STATUS217-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS218-AUDIT.md` absent HEAD-at-snapshot tree; `STATUS219-AUDIT.md` absent HEAD-at-snapshot tree).
  Parent-at-snapshot bundle = ASSETS228/HEALTH241/PUSH314/RELEASE215/STATUS216/TMPIMAGE216 audits + scripts (12 files changed, 2268 insertions(+)) (STATUS218 delivery parent `7564aa7ec437ca04f751583c3fcf84a77c224c98`; ancestor bundles carried: 12 files changed, 2295 insertions(+) push313 bundle, 12 files changed, 2302 insertions(+) push312 bundle, 12 files changed, 2292 insertions(+) push311 bundle, 12 files changed, 2287 insertions(+) push310 bundle).
  Endprobe paragraph (HEAD/remote/tags at endprobe govern here): HEAD at endprobe `24345ae1435fedf1264af37af4244d9eeec4c22a` (token `24345ae1`, short token `24345ae` — token form as found `24345ae1`), subject `work: push316 record, status218, release217, health243, assets230, tmpimage218`, 12 files changed, 2281 insertions(+); one commit landed between STATUS219 snapshot and STATUS219 endprobe (HEAD `7dade916729b866e0e002ee50d21e131d666a44c` at snapshot -> `24345ae1435fedf1264af37af4244d9eeec4c22a` at endprobe); describe at endprobe `v0.1.0-alpha-320-g24345ae`; `PUSH317-AUDIT.md` ABSENT at endprobe (script `scripts/test-push317.py` ABSENT, logs count 5, `tmp/phase-push317` PRESENT at endprobe; absent from HEAD-at-endprobe tree — in-flight at endprobe, record commit successor recheck); `acpi/HANGSYNTH205-AUDIT.md` PRESENT at endprobe (60836 B, 221 lines, script ABSENT, logs count 1, tmp PRESENT at endprobe); `RELEASE269-AUDIT.md` script PRESENT 14506 B logs count 2 tmp PRESENT at endprobe; `PITGATE53-AUDIT.md` script PRESENT 8267 B logs count 6 tmp ABSENT at endprobe — endprobe completions folds no gate flip.
  `RELEASE269-AUDIT.md` /
  `acpi/HANGSYNTH205-AUDIT.md` /
  `PITGATE53-AUDIT.md` /
  `PUSH317-AUDIT.md` /
  `PUSH315-AUDIT.md` /
  `STATUS218-AUDIT.md` /
  `STATUS219-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle, except `PUSH315-AUDIT.md` PRESENT in HEAD-at-snapshot tree as settled worktree files from the push315-record commit, not bundle-folded claims here.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS218 headline HEAD-at-endprobe was `7564aa7ec437ca04f751583c3fcf84a77c224c98`
  — HEAD changed since before snapshot (C1 CHANGED; one commit landed between STATUS218 endprobe and STATUS219 snapshot). Brief-expected full `7dade916729b866e0e002ee50d21e131d666a44c` is HEAD-at-snapshot (PUSH317 start expected); HEAD at inventory snapshot `7dade916729b866e0e002ee50d21e131d666a44c` token `7dade916`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 7dade916729b866e0e002ee50d21e131d666a44c`
  == local HEAD full SHA `7dade916729b866e0e002ee50d21e131d666a44c` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `24345ae1435fedf1264af37af4244d9eeec4c22a` and remote `7dade916729b866e0e002ee50d21e131d666a44c` != local HEAD, `ls-remote origin HEAD = 7dade916729b866e0e002ee50d21e131d666a44c`, revlist `1 0` (endprobe log, local ahead by 1, not yet pushed; §Delta C3 CHANGED equality verdict at actual HEAD tokens `7dade916` at snapshot / `24345ae1` at endprobe; PUSH317 in-flight at endprobe, push successor recheck).
- STATUS218 sibling snapshot-or-absent PRESENT at snapshot:
  `STATUS218-AUDIT.md` PRESENT at snapshot (58653 B, 492 lines; script `scripts/test-status218.py` PRESENT 18229 B at snapshot worktree;
  `logs/phase-status218-*` count 6 at snapshot;
  `tmp/phase-status218` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — baseline, `CLAIMS: 13`, `CHANGED: 1` there, disk `6392897536` start there. Folds no gate flip.
- RELEASE269 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE269-AUDIT.md` PRESENT at snapshot (30070 B, 152 lines; script `scripts/test-release269.py` PRESENT 14506 B at snapshot;
  `logs/phase-release269-*` count 0 at snapshot;
  `tmp/phase-release269` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE268 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE268-AUDIT.md` PRESENT settled carried at snapshot (29955 B, 152 lines; script `scripts/test-release268.py` PRESENT 14480 B at snapshot;
  `logs/phase-release268-*` count 6 at snapshot;
  `tmp/phase-release268` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there as found. Folds no gate flip.
- HANGSYNTH205 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH205-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-hangsynth205.py` ABSENT at snapshot;
  `logs/phase-hangsynth205-*` count 1 at snapshot;
  `tmp/phase-hangsynth205` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — in-flight at snapshot, PRESENT at endprobe (60836 B, 221 lines, script ABSENT, logs count 1, tmp PRESENT), `READINESS-CHAIN: PASS-L5` there at endprobe as found. Folds no gate flip.
- HANGSYNTH204 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH204-AUDIT.md` PRESENT settled at snapshot (56434 B, 213 lines; script `scripts/test-hangsynth204.py` PRESENT 14017 B at snapshot;
  `logs/phase-hangsynth204-*` count 6 at snapshot;
  `tmp/phase-hangsynth204` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PITGATE53 sibling snapshot-or-absent PRESENT at snapshot:
  `PITGATE53-AUDIT.md` PRESENT at inventory snapshot (10016 B, 198 lines; script `scripts/test-pitgate53.py` PRESENT 8267 B at snapshot;
  `logs/phase-pitgate53-*` count 3 at snapshot;
  `tmp/phase-pitgate53` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `BOOT-SIZE-NOT-FOUND` there as found, `Flash STOP unchanged` there. Folds no gate flip, no dump.
- PITGATE52 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE52-AUDIT.md` PRESENT settled at snapshot (9508 B, 190 lines; script `scripts/test-pitgate52.py` PRESENT 8097 B at snapshot;
  `logs/phase-pitgate52-*` count 6 at snapshot;
  `tmp/phase-pitgate52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PUSH317 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH317-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push317.py` ABSENT at snapshot;
  `logs/phase-push317-*` count 2 at snapshot;
  `tmp/phase-push317` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`; audit ABSENT at snapshot (script ABSENT); PUSH317 record commit not landed — snapshot HEAD is push315 record, endprobe HEAD is push316 record `24345ae1435fedf1264af37af4244d9eeec4c22a`) — HEAD actual governs via rev-parse (`7dade916729b866e0e002ee50d21e131d666a44c` token `7dade916` at snapshot; PUSH317 start expected `7dade916729b866e0e002ee50d21e131d666a44c` is HEAD-at-snapshot, record commit successor recheck). Folds no gate flip.
- PUSH316 sibling snapshot-or-absent PRESENT at snapshot:
  `PUSH316-AUDIT.md` PRESENT at snapshot (4577 B, 50 lines; script `scripts/test-push316.py` PRESENT 10366 B at snapshot;
  `logs/phase-push316-*` count 10 at snapshot;
  `tmp/phase-push316` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`, PRESENT in HEAD-at-endprobe tree) — settled record. Folds no gate flip.
- PUSH315 sibling snapshot-or-absent PRESENT in HEAD-at-snapshot tree:
  `PUSH315-AUDIT.md` PRESENT at snapshot (4165 B, 50 lines; script `scripts/test-push315.py` PRESENT 10140 B at snapshot;
  `logs/phase-push315-*` count 7 at snapshot;
  `tmp/phase-push315` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — settled record. Folds no gate flip.
- PHOTOREC53 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PHOTOREC53-AUDIT.md` PRESENT at inventory snapshot (12095 B, 133 lines; script `scripts/test-photorec53.py` PRESENT 6400 B at snapshot;
  `logs/phase-photorec53-*` count 6 at snapshot;
  `tmp/phase-photorec53` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PHONEREADY54 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY54-AUDIT.md` PRESENT at inventory snapshot (11070 B, 133 lines; script `scripts/test-phoneready54.py` PRESENT 11709 B at snapshot;
  `logs/phase-phoneready54-*` count 7 at snapshot;
  `tmp/phase-phoneready54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- STOCKREADY58 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKREADY58-AUDIT.md` PRESENT at inventory snapshot (8845 B, 112 lines; script `scripts/test-stockready58.py` PRESENT 6560 B at snapshot;
  `logs/phase-stockready58-*` count 6 at snapshot;
  `tmp/phase-stockready58` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `7dade916729b866e0e002ee50d21e131d666a44c`) — `RUNBOOK-CURRENT` there as found, `SLOT-ORDER-PROVEN` there. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS218). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS218). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS218 HEAD-at-snapshot). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `7dade916729b866e0e002ee50d21e131d666a44c`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS218 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS218. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS218 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `7dade916` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE269 PRESENT at snapshot folds no photo; HANGSYNTH205 ABSENT at snapshot folds no photo; PITGATE53 PRESENT at snapshot folds no photo; PUSH317 ABSENT at snapshot folds no photo; PHOTOREC53 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE269/HANGSYNTH205/PITGATE53/PUSH317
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
   invented this lane. RELEASE269 PIT 389B rc2 there folds no dump; PITGATE53 PIT token absent there folds no dump; HANGSYNTH205 ABSENT at snapshot folds no dump; PUSH317 ABSENT at snapshot folds no dump; RELEASE268 PRESENT settled carried at snapshot folds no dump.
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
   RELEASE269 PRESENT at snapshot folds no supply change; HANGSYNTH205 ABSENT at snapshot folds no supply change; PITGATE53 PRESENT at snapshot folds no supply change; PUSH317 ABSENT at snapshot folds no supply change.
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
   start `6330810368` margin `-1111109632`, end `6330327040` margin
   `-1111592960`, endprobe `6324080640` margin `-1117839360`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS218 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS219 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS218 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS218 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH204-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE269 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS218,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH204 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE269 PRESENT at snapshot, carried). RELEASE269 PRESENT at snapshot, HANGSYNTH205 ABSENT at snapshot, PITGATE53 PRESENT at snapshot, PUSH317 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS218 live `6392897536`, margin `-1049022464`;
  STATUS218 end `6392451072`, margin `-1049468928`;
  STATUS218 endprobe `6391287808`, margin `-1050632192`;
  STATUS217 live `6373842944`, margin `-1068077056`;
  STATUS217 end `6373752832`, margin `-1068167168` carried;
  STATUS216 end `6411247616` carried;
  gate `7441920000`.
  delta STATUS219-start vs STATUS218-start `-62087168`, STATUS219-start vs STATUS218-end `-61640704`, STATUS219-start vs STATUS218-endprobe `-60477440`, STATUS219 within-lane end-vs-start `-483328`, STATUS218 within-lane end-vs-start `-446464`.
  STATUS218 snapshot carried was 2026-12-12T13:08:30.343945+02:00 (end 2026-12-12T13:08:30.978403+02:00, endprobe 2026-12-12T13:08:42.165572+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS218 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS219 inventory start:
  `DF_FREE 6330810368`, margin `-1111109632` vs gate `7441920000` at 2026-12-12T13:11:05.628413+02:00
  snapshot (inventory log). `6330810368 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS218 start:
  `6330810368-6392897536=-62087168` free (delta token `-62087168`).
  Second snapshot at inventory end: `6330327040`, margin `-1111592960`
  at 2026-12-12T13:11:06.637713+02:00,
  delta vs start `-483328` (volatile within-lane, concurrent lanes),
  delta vs STATUS218 start `-62570496`. STATUS218 within-lane carried:
  end vs start `-446464`. Third reading endprobe: `6324080640`, margin `-1117839360`
  at 2026-12-12T13:11:55.601545+02:00 (endprobe log, end 2026-12-12T13:11:56.562299+02:00 at `6323482624` margin `-1118437376`),
  delta vs start `-6729728`, delta vs snapshot-end `-6246400`, within-endprobe `-598016` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS219
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS218→219 delta `-62087168` folds no growth claim;
  re-measure live before any build. Margin went from STATUS218 `-1049022464` to `-1111109632` — **watch gate `7441920000` prominently: FAIL at STATUS219 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6330810368+1366644356=7697454724 > 7441920000; start-form 6330810368+1366644356=7697454724 > 7441920000; end-form 6330327040+1366644356=7696971396 > 7441920000; post-crossing margins `255534724` / `255051396`). Endprobe-end form `6323482624+1366644356=7690126980` margin `248206980`; endprobe-start form `6324080640+1366644356=7690724996` margin `248804996`.
- RELEASE269/HANGSYNTH205/PITGATE53/PUSH317 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed between STATUS218 endprobe and STATUS219 snapshot (HEAD unchanged in living-doc blobs),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS219 snapshot
  2026-12-12T13:11:05.628413+02:00 remaining-hours note: LIVE remaining
  `7.26` h to the fd10 20:26 crossing (`7:15` remaining, 26131 s),
  `7.26` h to the pack10 20:26 crossing (`7:15` remaining, 26145 s),
  `8.76` h to the 21:56 crossing (`8:45` remaining, 31546 s)
  today 2026-12-12 (+02:00). STATUS218 carried remaining tokens:
  `7.30` / `8.81` / `7:18` / `8:48` / `26286` / `31701`. At STATUS219 endprobe 2026-12-12T13:11:55.601545+02:00 remaining tokens: `26081` / `26095` / `31496` s, `7.24` / `7.25` / `8.75` h, `7:14` / `8:44`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE269 PRESENT at snapshot / RELEASE268 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE269-AUDIT.md` PRESENT at snapshot (30070 B, 152 lines, script `scripts/test-release269.py` PRESENT 14506 B at snapshot, logs count 0 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE268-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 29955 B carried, script `scripts/test-release268.py` PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE267-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30203 B carried, script `scripts/test-release267.py` PRESENT at snapshot, logs count 5 at inventory snapshot, `tmp/phase-release267` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC53-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12095 B, script PRESENT 6400 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec53` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC51-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12901 B carried, script PRESENT 6676 B carried form, logs count 6 carried form, `tmp/phase-photorec51` ABSENT carried form, absent from HEAD-at-snapshot tree) folds none.
`STOCKSESS56-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 18323 B, script `scripts/test-stocksess56.py` PRESENT at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH205-AUDIT.md` ABSENT at snapshot (audit ABSENT at snapshot, script ABSENT at snapshot, logs count 1 at inventory snapshot, tmp PRESENT at snapshot, absent from HEAD-at-snapshot tree; PRESENT at endprobe 60836 B 221 lines script ABSENT) folds none.
`acpi/HANGSYNTH204-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 56434 B, 213 lines, script PRESENT 14017 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH203-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 97134 B, 228 lines carried form there via STATUS218, script PRESENT 20457 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there via STATUS218) folds none.
`STOCKREADY58-AUDIT.md` PRESENT at snapshot (audit PRESENT 8845 B, 112 lines, script PRESENT 6560 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC52-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12174 B, script PRESENT 6458 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec52` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE53-AUDIT.md` PRESENT at snapshot (audit PRESENT 10016 B, 198 lines, script PRESENT 8267 B at snapshot, logs count 3 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there, `Flash STOP unchanged` there) folds none.
`PITGATE52-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9508 B, 190 lines, script PRESENT 8097 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE51-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9406 B, 189 lines, script PRESENT 8022 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY54-AUDIT.md` PRESENT at snapshot (audit PRESENT 11070 B, 133 lines, script PRESENT 11709 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there) folds none.
`PHONEREADY53-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11586 B, 140 lines, script PRESENT 11778 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH317-AUDIT.md` ABSENT at snapshot (script ABSENT, audit ABSENT at snapshot, logs count 2 at inventory snapshot, tmp PRESENT in-flight at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH316-AUDIT.md` PRESENT at snapshot (audit PRESENT 4577 B, script PRESENT at snapshot, logs count 10, `tmp/phase-push316` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH315-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4165 B, script PRESENT at snapshot, logs count 7, `tmp/phase-push315` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS218-AUDIT.md` PRESENT at snapshot (audit PRESENT 58653 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`7dade916729b866e0e002ee50d21e131d666a44c`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE269 PRESENT at snapshot nor
RELEASE268 PRESENT settled carried at snapshot nor
HANGSYNTH205 ABSENT at snapshot nor HANGSYNTH204 PRESENT settled at snapshot nor PITGATE53 PRESENT at snapshot nor PITGATE52 PRESENT settled at snapshot nor PITGATE51 PRESENT settled at snapshot nor STOCKREADY58 PRESENT at snapshot nor PUSH317 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status219.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `7dade916` + short token `7dade91`
  + full SHA `7dade916729b866e0e002ee50d21e131d666a44c` as found, token form as found `7dade916` + parent-at-snapshot token `7564aa7e` — token form as found `7564aa7e` — + short token `7564aa7` + full SHA
  `7564aa7ec437ca04f751583c3fcf84a77c224c98` + grandparent token `451ba728` — token form as found `451ba728` — + short token `451ba72` (token form as found `451ba728`) + full SHA
  `451ba728982b6820e2fc14e4eb093ed23d8ac89c` + endprobe HEAD token `24345ae1` — token form as found `24345ae1` — + full SHA `24345ae1435fedf1264af37af4244d9eeec4c22a`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, remote snapshot tokens
  (`ls-remote origin HEAD = 7dade916729b866e0e002ee50d21e131d666a44c` == snapshot HEAD `7dade916729b866e0e002ee50d21e131d666a44c`, `0 0`; endprobe `ls-remote origin HEAD = 7dade916729b866e0e002ee50d21e131d666a44c` != HEAD `24345ae1435fedf1264af37af4244d9eeec4c22a`, `1 0`),
  disk tokens `6330810368` / `-1111109632` / `6330327040` / `-1111592960` / `-483328` / `6324080640` / `-1117839360` / `-6729728` / `6323482624` / `-1118437376` /
  `6392897536` / `-1049022464` / `6392451072` / `-1049468928` / `6391287808` / `-1050632192` / `6373842944` / `-1068077056` / `-62087168` / `-61640704` / `-60477440` / `-62570496` /
  `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6330810368` / `7697454724` / `7696971396` / `255534724` / `255051396` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.26` / `8.76` / `7:15` / `8:45` / `26131` / `26145` / `31546` /
  `7.30` / `8.81` / `7:18` / `8:48` / `26286` / `31701` /
  snapshot time `2026-12-12T13:11:05.628413+02:00` / `2026-12-12T13:11:06.637713+02:00` /
  `2026-12-12T13:08:30.343945+02:00` / `2026-12-12T13:08:30.978403+02:00` / `2026-12-12T13:08:42.165572+02:00`), named-source tokens per
  source file (STATUS218, RELEASE269 settled at snapshot, RELEASE268 settled carried, HANGSYNTH204 settled carried,
  PHONEREADY54 at snapshot,
  PITGATE53 at snapshot, PITGATE52 settled carried,
  PHOTOREC53 settled carried, PHOTOREC52 settled carried, PHOTOREC51 settled carried, DEVSESS54 settled carried, PUSH316 at snapshot, PUSH315 in HEAD tree,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release269.py` PRESENT, `scripts/test-release268.py` PRESENT, `scripts/test-hangsynth204.py` PRESENT, `scripts/test-hangsynth203.py` PRESENT, `scripts/test-stockready58.py` PRESENT, `scripts/test-stockready57.py` PRESENT, `scripts/test-devsess54.py` PRESENT, `scripts/test-pitgate53.py` PRESENT, `scripts/test-pitgate52.py` PRESENT, `scripts/test-pitgate51.py` PRESENT, `scripts/test-push316.py` PRESENT, `scripts/test-push315.py` PRESENT, `scripts/test-phoneready54.py` PRESENT, `scripts/test-phoneready53.py` PRESENT, `scripts/test-photorec53.py` PRESENT, `scripts/test-photorec52.py` PRESENT, `scripts/test-photorec51.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH317 snapshot print only, HANGSYNTH205 snapshot print only, PITGATE53 present print only for logs/tmp, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status219/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status219.py` rc0
  `RESULT PASS` (`logs/phase-status219-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status219.py --seed` rc1
  FAIL on flipped token (`logs/phase-status219-seed.log`).
- Cleanup: `tmp/phase-status219/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status219-pass-postclean.log`,
  `logs/phase-status219-cleanup.log`).
