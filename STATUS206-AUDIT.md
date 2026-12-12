# STATUS206-AUDIT — status delta since STATUS205 (report only)

Lane STATUS206. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status206/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status206-*.log`. Harness: `scripts/test-status206.py`.

**DISK-GATE FAIL (prominent)**: live free `6574546944` BELOW gate
`7441920000` by `867373056` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS205 start was `6645444608`
(margin `-796475392` there); STATUS206 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status206-inventory.log`, snapshot
2026-12-12T12:26:52.991313+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:26:54.761250+02:00. Endprobe
`logs/phase-status206-endprobe.log` at
2026-12-12T12:27:00.510088+02:00 (§Disk). STATUS205 snapshot carried was
2026-12-12T12:23:13.503214+02:00 (end 2026-12-12T12:23:14.612010+02:00,
endprobe 2026-12-12T12:23:55.277481+02:00), live disk `6645444608` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `23b1aab30056216d645b9d2b0308b74334e4c622`
  (full `23b1aab30056216d645b9d2b0308b74334e4c622`, HEADshort-as-found token `23b1aab3`,
  short token `23b1aab` — token form as found `23b1aab3`, plus
  STATUS205 HEAD-at-endprobe token `c9a00b1d` (token form as found `c9a00b1d`, plus
  brief-expected PUSH304 start `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`) for PUSH304 —
  HEAD actual full as found governs));
  parent `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short
  token `c9a00b1` — token form as found `c9a00b1d`). HEAD actual at endprobe
  (rev-parse, `logs/phase-status206-endprobe.log`)
  is commit
  `23b1aab30056216d645b9d2b0308b74334e4c622` (full
  `23b1aab30056216d645b9d2b0308b74334e4c622`, HEADshort-as-found token `23b1aab3`,
  short token `23b1aab` — token form as found `23b1aab3`); parent
  `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token
  `c9a00b1` — token form as found `c9a00b1d`). One commit landed since STATUS205 endprobe,
  before this lane inventory snapshot.
  HEAD changed
  `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` -> `23b1aab30056216d645b9d2b0308b74334e4c622`
  (PUSH303 record landed `23b1aab30056216d645b9d2b0308b74334e4c622` as its push303-record commit, committed and pushed before inventory snapshot, remote == HEAD at snapshot and endprobe see C1/C3; HEAD subject at snapshot
  `work: push303 record, status205, release204, health230, assets217, tmpimage205`,
  12 files changed, 2280 insertions(+); HEAD subject at endprobe
  `work: push303 record, status205, release204, health230, assets217, tmpimage205`;
  parent-at-snapshot subject
  `work: push302 record, status204, release203, health229, assets216, tmpimage204`,
  12 files changed, 2410 insertions(+)).
- `STATUS205-AUDIT.md` PRESENT settled at snapshot worktree (58186 B, 472 lines; script
  `scripts/test-status205.py` PRESENT 18369 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status205` ABSENT = lane cleaned; PRESENT in HEAD-at-snapshot tree via push303 bundle) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6645444608` start / `6645022720` end / `6633721856` endprobe there.
- `RELEASE245-AUDIT.md` PRESENT at snapshot worktree (30247 B, 153 lines; script `scripts/test-release245.py` PRESENT 14561 B at snapshot worktree, logs count 6,
  `tmp/phase-release245` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (`PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there; folds no gate flip).
- `acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot worktree (68238 B, 226 lines; script `scripts/test-hangsynth192.py` PRESENT 15250 B at snapshot worktree, logs count 5,
  `tmp/phase-hangsynth192` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot, settled (`READINESS-CHAIN: PASS-L5` there as found at snapshot; folds no gate flip).
- `PHOTOREC49-AUDIT.md` PRESENT at snapshot worktree (12506 B, 140 lines; script `scripts/test-photorec49.py` PRESENT 7501 B at snapshot worktree, logs count 6,
  `tmp/phase-photorec49` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (`PHOTO-CURRENT` there, 48 lines there, sha `3ea90e22e6d55bf6548c9183e02132251f44fdc17884ca46a986da09047156cb` there; folds no gate flip).
- `PUSH304-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push304.py` ABSENT at snapshot worktree, logs count 4,
  `tmp/phase-push304` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree; audit still ABSENT at endprobe; no record landed yet) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` is parent-at-snapshot token `c9a00b1d` at snapshot; HEAD actual governs via rev-parse; PUSH304 lane in flight at snapshot, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS205 claim → current evidence token → verdict)

| # | STATUS205 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `c9a00b1`, full `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (HEADshort-as-found token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`); HEAD-at-snapshot `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`); parent-at-endprobe `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (`STATUS205-AUDIT.md` C1) | HEAD at inventory snapshot short `23b1aab`, full `23b1aab30056216d645b9d2b0308b74334e4c622` (token form as found `23b1aab3`, plus brief-expected PUSH304 start token `c9a00b1d` — token form as found `c9a00b1d`); HEAD actual at endprobe short `23b1aab`, full `23b1aab30056216d645b9d2b0308b74334e4c622` (HEADshort-as-found token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`, plus STATUS205 HEAD token `c9a00b1d` — token form as found `c9a00b1d`); parent-at-endprobe `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`), parent-at-snapshot `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`), grandparent `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (token `954e2cfb`, short token `954e2cf` — token form as found `954e2cfb`), ancestor `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (token `31625b10`, short token `31625b1` — token form as found `31625b10`), ancestor `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82` — token form as found `22f5a828`), ancestor `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6` — token form as found `5a9f9a65`), ancestor `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475` — token form as found `78804753`), ancestor `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6` — token form as found `1da7ca69`), ancestor `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0` — token form as found `e28abd0a`), ancestor `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6` — token form as found `1c025a60`), ancestor `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7` — token form as found `83b26d76`), ancestor `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a` — token form as found `052739ac`), ancestor `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07` — token form as found `2651c077`), ancestor `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`), ancestor `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed`, subject `work: push289 record, status191, release190, health216, assets203, tmpimage191`). One commit landed since STATUS205 endprobe (`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` -> `23b1aab30056216d645b9d2b0308b74334e4c622` before snapshot; PUSH303 record landed `23b1aab30056216d645b9d2b0308b74334e4c622`). HEAD-at-snapshot subject (quoted): `work: push303 record, status205, release204, health230, assets217, tmpimage205`, 12 files changed, 2280 insertions(+). HEAD-at-endprobe subject: `work: push303 record, status205, release204, health230, assets217, tmpimage205`. Parent-at-snapshot subject: `work: push302 record, status204, release203, health229, assets216, tmpimage204`, 12 files changed, 2410 insertions(+). Grandparent subject: `work: push301 record, status203, release202, health228, assets215, tmpimage203`, 12 files changed, 2367 insertions(+). `STATUS205-AUDIT.md` PRESENT settled at snapshot worktree PRESENT in HEAD-at-snapshot tree; `RELEASE245-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot settled; `PHOTOREC49-AUDIT.md` PRESENT at snapshot; `PUSH304-AUDIT.md` ABSENT at snapshot (audit still ABSENT at endprobe). Living-doc blobs UNCHANGED at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS205-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-307-g23b1aab`; describe at endprobe `v0.1.0-alpha-307-g23b1aab`; STATUS205 describe at endprobe `v0.1.0-alpha-306-gc9a00b1` carried; `v0.2.0-alpha-absent` (STATUS205 carried) | UNCHANGED |
| C3 | Remote equality at STATUS205 endprobe: `git ls-remote origin HEAD = c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` == local HEAD `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` at STATUS205 endprobe (`STATUS205-AUDIT.md` C3) | Equality holds at STATUS205 carried form and at STATUS206 inventory and endprobe: at inventory `ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622` == local HEAD full SHA `23b1aab30056216d645b9d2b0308b74334e4c622` at snapshot 2026-12-12T12:26:52.991313+02:00 (inventory log), `0 0`; at endprobe local HEAD still `23b1aab30056216d645b9d2b0308b74334e4c622` and remote still `23b1aab30056216d645b9d2b0308b74334e4c622` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS205 precedent (remote/host equality fact unchanged; HEAD and remote both moved once since STATUS205 endprobe, see §Git). Brief-expected start `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` is parent-at-snapshot token `c9a00b1d` and STATUS205 endprobe HEAD; PUSH303 lane landed the push303 record before snapshot — no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS205-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE245 PRESENT at snapshot folds no photo; HANGSYNTH192 PRESENT at snapshot folds no photo; PHOTOREC49 PRESENT at snapshot folds no photo (`PHOTO-CURRENT` there, form only); PUSH304 ABSENT at snapshot folds no photo; PHOTOREC48 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS205-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS205; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS205-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6645444608` margin `-796475392` vs gate `7441920000`, start `6645444608` end `6645022720`, within-lane `-421888`; **DISK-GATE FAIL** there (`STATUS205-AUDIT.md` C7) | STATUS206 live `6574546944` margin `-867373056` at 2026-12-12T12:26:52.991313+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6574546944` BELOW gate `7441920000` by `867373056`** — gate watch remains gate-FAIL, not margin-shrink. STATUS205 `6645444608` / `-796475392` start and `6645022720` / `-796897280` end carried; delta `-70897664` vs STATUS205 start (start-vs-start form). End `6548172800` margin `-893747200`, within-lane `-26374144`. Endprobe `6545723392` margin `-896196608` at 2026-12-12T12:27:00.510088+02:00 (endprobe log; §Disk), delta vs start `-28823552`, delta vs end `-2449408`, still below gate. ASSETS249 carried `6536937472` start / `-904982528` (§Disk). Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS206 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS205-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` identical to STATUS205 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `23b1aab30056216d645b9d2b0308b74334e4c622`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS205 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE245 PRESENT at snapshot folds no flash GO; HANGSYNTH192 PRESENT at snapshot folds no flash GO; PHOTOREC49 PRESENT at snapshot folds no flash GO; PUSH304 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS205-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` (no new bundle for PHONE-READY, §Git); RELEASE245 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH192 PRESENT at snapshot supplies no U-gap reopening; PHOTOREC49 PRESENT at snapshot supplies no U-gap reopening; PUSH304 ABSENT at snapshot supplies no U-gap reopening; PHOTOREC48 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS205-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE245 PRESENT at snapshot supplies none; HANGSYNTH192 PRESENT at snapshot supplies none; PHOTOREC49 PRESENT at snapshot supplies none; PUSH304 ABSENT at snapshot supplies none; PHOTOREC48 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE245-AUDIT.md` sibling snapshot-or-absent in STATUS206 was `RELEASE244-AUDIT.md` PRESENT at snapshot in STATUS205-era (§Git form carried) (`STATUS205-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE245-AUDIT.md` PRESENT at snapshot (30247 B, 153 lines, script `scripts/test-release245.py` PRESENT 14561 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE244-AUDIT.md` PRESENT settled carried at snapshot folds none (30307 B, 153 lines, script PRESENT carried, logs count carried, tmp ABSENT, absent from HEAD-at-snapshot tree). `acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot folds none. `PHOTOREC49-AUDIT.md` PRESENT at snapshot folds none. `PUSH304-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS205-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS205 carried + live readlink this lane). No fetch verdict since STATUS205 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS205-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot (192 PRESENT at snapshot), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE245 PRESENT at snapshot. RELEASE245 PRESENT at snapshot folds no chain flip; HANGSYNTH192 PRESENT at snapshot folds no chain flip; PHOTOREC49 PRESENT at snapshot folds no chain flip; PUSH304 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS205 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS205) stands; RELEASE245 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH192 PRESENT at snapshot
the same `PASS-L5` fact. RELEASE245 PRESENT at snapshot,
HANGSYNTH192 PRESENT at snapshot, PHOTOREC49 PRESENT at snapshot, PUSH304 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS205 snapshot (2026-12-12T12:23:13.503214+02:00, HEAD endprobe `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`):
`STATUS205-AUDIT.md` PRESENT settled at snapshot worktree (58186 B, 472 lines; script PRESENT 18369 B worktree, logs count 6, tmp ABSENT;
PRESENT in HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6645444608` start / `6645022720` end there);
`RELEASE245-AUDIT.md` PRESENT at snapshot (30247 B, 153 lines; script PRESENT 14561 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE244-AUDIT.md` PRESENT settled carried at snapshot (30307 B, 153 lines; script `scripts/test-release244.py` PRESENT carried, logs count carried, `tmp/phase-release244` ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot (audit PRESENT 68238 B, 226 lines, script PRESENT 15250 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`acpi/HANGSYNTH191-AUDIT.md` PRESENT settled carried at snapshot (58997 B, 219 lines; script `scripts/test-hangsynth191.py` PRESENT 13292 B carried, logs count 5 carried, `tmp/phase-hangsynth191` ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PHOTOREC49-AUDIT.md` PRESENT at snapshot worktree (12506 B, 140 lines; script PRESENT 7501 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PHOTOREC48-AUDIT.md` PRESENT settled carried at snapshot (12203 B, 135 lines; script `scripts/test-photorec48.py` PRESENT 7412 B carried, logs count 6 carried, `tmp/phase-photorec48` ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PUSH304-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 4, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit still ABSENT at endprobe; folds no gate flip);
`PUSH303-AUDIT.md` PRESENT in HEAD tree at snapshot (4711 B, 50 lines; script `scripts/test-push303.py` PRESENT 10710 B carried, logs count 8 carried, `tmp/phase-push303` ABSENT; its record landed `23b1aab30056216d645b9d2b0308b74334e4c622`; folds no gate flip).
HEAD moved since STATUS205 endprobe (`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` -> `23b1aab30056216d645b9d2b0308b74334e4c622` before snapshot, PUSH303 record landed `23b1aab30056216d645b9d2b0308b74334e4c622`, C1 CHANGED),
remote value had moved with it at snapshot/endprobe (remote `23b1aab30056216d645b9d2b0308b74334e4c622` == local snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, `0 0` at snapshot and at endprobe; C3 verdict UNCHANGED),
and the disk value moved among STATUS205 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE245 folds none; HANGSYNTH192-snapshot folds none; PHOTOREC49-snapshot folds none; PUSH304-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`); `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1`, subject `work: push302 record, status204, release203, health229, assets216, tmpimage204`); `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (token `954e2cfb`, short token `954e2cf`, subject `work: push301 record, status203, release202, health228, assets215, tmpimage203`); `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (token `31625b10`, short token `31625b1`, subject `work: push300 record, status202, release201, health227, assets214, tmpimage202`); `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82`, subject `work: push299 record, status201, release200, health226, assets213, tmpimage201`); `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6`, subject `work: push298 record, status200, release199, health225, assets212, tmpimage200`); `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475`, subject `work: push297 record, status199, release198, health224, assets211, tmpimage199`); `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6`, subject `work: push296 record, status198, release197, health223, assets210, tmpimage198`); `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0`, subject `work: push295 record, status197, release196, health222, assets209, tmpimage197`); `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6`, subject `work: push294 record, status196, release195, health221, assets208, tmpimage196`); `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7`, subject `work: push293 record, status195, release194, health220, assets207, tmpimage195`); `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a`, subject `work: push292 record, status194, release193, health219, assets206, tmpimage194`); `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07`, subject `work: push291 record, status193, release192, health218, assets205, tmpimage193`); `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`) — token form as found `23b1aab3` for HEAD, `c9a00b1d` for parent.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push303 record, status205, release204, health230, assets217, tmpimage205`.
  Bundle = ASSETS217/HEALTH230/PUSH303/RELEASE204/STATUS205/TMPIMAGE205 audits + scripts (12 files changed, 2280 insertions(+))
  (endprobe `show --stat` at snapshot HEAD; `STATUS206-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push303 record, status205, release204, health230, assets217, tmpimage205`.
  Parent-at-snapshot bundle = ASSETS216/HEALTH229/PUSH302/RELEASE203/STATUS204/TMPIMAGE204 audits + scripts (12 files changed, 2410 insertions(+)) (STATUS205 §Git carried).
  `RELEASE245-AUDIT.md` /
  `acpi/HANGSYNTH192-AUDIT.md` /
  `PHOTOREC49-AUDIT.md` /
  `PUSH304-AUDIT.md` /
  `PUSH303-AUDIT.md` /
  `STATUS205-AUDIT.md` /
  `STATUS206-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle, except PUSH303/STATUS205 ARE in HEAD-at-snapshot tree via snapshot bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS205 headline HEAD was `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`
  — HEAD moved since (C1 CHANGED). PUSH303 audit PRESENT in HEAD tree, its record landed snapshot HEAD — PUSH303 landed snapshot HEAD token `23b1aab3` for `23b1aab30056216d645b9d2b0308b74334e4c622`, token form as found `23b1aab3`, brief-expected full `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` is parent-at-snapshot (PUSH304 start expected); HEAD at inventory snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` token `23b1aab3`, HEAD at endprobe `23b1aab30056216d645b9d2b0308b74334e4c622` token `23b1aab3`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622`
  == local HEAD full SHA `23b1aab30056216d645b9d2b0308b74334e4c622` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `23b1aab30056216d645b9d2b0308b74334e4c622` == remote `23b1aab30056216d645b9d2b0308b74334e4c622` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `c9a00b1d`/`23b1aab3`;
  remote value had moved with HEAD at snapshot).
- STATUS205 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS205-AUDIT.md` PRESENT at snapshot (58186 B, 472 lines; script `scripts/test-status205.py` PRESENT 18369 B at snapshot worktree;
  `logs/phase-status205-*` count 6 at snapshot;
  `tmp/phase-status205` ABSENT at snapshot; PRESENT in HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6645444608` start there. Folds no gate flip.
- RELEASE245 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE245-AUDIT.md` PRESENT at snapshot (30247 B, 153 lines; script `scripts/test-release245.py` PRESENT 14561 B at snapshot;
  `logs/phase-release245-*` count 6 at snapshot;
  `tmp/phase-release245` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH192 sibling snapshot-or-absent PRESENT at snapshot:
  `acpi/HANGSYNTH192-AUDIT.md` PRESENT at inventory snapshot (68238 B, 226 lines; script `scripts/test-hangsynth192.py` PRESENT 15250 B at snapshot;
  `logs/phase-hangsynth192-*` count 5 at snapshot;
  `tmp/phase-hangsynth192` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHOTOREC49 sibling snapshot-or-absent PRESENT at snapshot:
  `PHOTOREC49-AUDIT.md` PRESENT at inventory snapshot (12506 B, 140 lines; script `scripts/test-photorec49.py` PRESENT 7501 B at snapshot;
  `logs/phase-photorec49-*` count 6 at snapshot;
  `tmp/phase-photorec49` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — `PHOTO-CURRENT` there as found, 48 lines there. Folds no gate flip.
- PUSH304 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH304-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push304.py` ABSENT at snapshot;
  `logs/phase-push304-*` count 4 at snapshot;
  `tmp/phase-push304` PRESENT at snapshot (in-flight); absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`; audit still ABSENT at endprobe) — HEAD actual governs via rev-parse (`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` token `c9a00b1d` parent, `23b1aab30056216d645b9d2b0308b74334e4c622` token `23b1aab3` at snapshot; PUSH304 lane in flight at snapshot, successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS205). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS205). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS205 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS205 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS205. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS205 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `23b1aab3` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE245 PRESENT at snapshot folds no photo; HANGSYNTH192 PRESENT at snapshot folds no photo; PHOTOREC49 PRESENT at snapshot folds no photo; PUSH304 ABSENT at snapshot folds no photo; PHOTOREC48 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE245/HANGSYNTH192/PHOTOREC49/PUSH304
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
   invented this lane. RELEASE245 PIT 389B rc2 there folds no dump; HANGSYNTH192 PRESENT at snapshot folds no dump; PHOTOREC49 PRESENT at snapshot folds no dump; PUSH304 ABSENT at snapshot folds no dump.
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
   RELEASE245 PRESENT at snapshot folds no supply change; HANGSYNTH192 PRESENT at snapshot folds no supply change; PHOTOREC49 PRESENT at snapshot folds no supply change; PUSH304 ABSENT at snapshot folds no supply change.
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
   start `6574546944` margin `-867373056`, end `6548172800` margin
   `-893747200`, endprobe `6545723392` margin `-896196608`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS205 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS206 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS205 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS205 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE245 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS205,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH192 PRESENT at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE245 PRESENT at snapshot, carried). RELEASE245 PRESENT at snapshot, HANGSYNTH192 PRESENT at snapshot, PHOTOREC49 PRESENT at snapshot, PUSH304 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS205 live `6645444608`, margin `-796475392`;
  STATUS205 end `6645022720`, margin `-796897280`;
  STATUS205 endprobe `6633721856`, margin `-808198144`;
  STATUS204 live `6706421760`, margin `-735498240`;
  STATUS204 end `6706421760`, margin `-735498240`;
  STATUS204 endprobe `6700703744`, margin `-741216256`;
  STATUS203 live `6750117888`, margin `-691802112`;
  STATUS202 live `6450642944`, margin `-991277056`;
  STATUS201 live `6503727104`, margin `-938192896`;
  ASSETS249 live `6536937472`, margin `-904982528`;
  TMPIMAGE280 live `6716620800`, margin `-725259200`;
  gate `7441920000`.
  delta STATUS206-start vs STATUS205-start `-70897664`, STATUS206-end vs STATUS205-start `-97271808`, STATUS206-end vs STATUS205-end `-96849920`, STATUS206-end vs STATUS205-endprobe `-85549056`, STATUS206 within-lane end-vs-start `-26374144`, STATUS205 within-lane end-vs-start `-421888`.
  STATUS205 snapshot carried was 2026-12-12T12:23:13.503214+02:00 (end 2026-12-12T12:23:14.612010+02:00, endprobe 2026-12-12T12:23:55.277481+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS205 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS206 inventory start:
  `DF_FREE 6574546944`, margin `-867373056` vs gate `7441920000` at 2026-12-12T12:26:52.991313+02:00
  snapshot (inventory log). `6574546944 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS205 start:
  `6574546944-6645444608=-70897664` free (delta token `-70897664`).
  Second snapshot at inventory end: `6548172800`, margin `-893747200`
  at 2026-12-12T12:26:54.761250+02:00,
  delta vs start `-26374144` (volatile within-lane, concurrent lanes),
  delta vs STATUS205 start `-97271808`, delta vs STATUS205 end `-96849920`, delta vs STATUS205 endprobe `-85549056`. STATUS205 within-lane carried:
  end vs start `-421888`. Third reading endprobe: `6545723392`, margin `-896196608`
  at 2026-12-12T12:27:00.510088+02:00 (endprobe log),
  delta vs start `-28823552`, delta vs end `-2449408`, delta vs STATUS205 start `-99721216`, delta vs STATUS205 endprobe `-87998464` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS206
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS205→206 delta `-70897664` folds no growth claim;
  re-measure live before any build. Margin went from STATUS205 `-796475392` to `-867373056` — **watch gate `7441920000` prominently: FAIL at STATUS206 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6574546944+1366644356=7941191300 > 7441920000; start-form 6574546944+1366644356=7941191300 > 7441920000; end-form 6548172800+1366644356=7914817156 > 7441920000; endprobe-form 6545723392+1366644356=7912367748 > 7441920000; post-crossing margins `499271300` / `472897156` / `470447748`).
- RELEASE245/HANGSYNTH192/PHOTOREC49/PUSH304 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed since STATUS205 endprobe (`c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` -> `23b1aab30056216d645b9d2b0308b74334e4c622` before snapshot),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS206 snapshot
  2026-12-12T12:26:52.991313+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T12:26:52.991313+02:00): LIVE remaining
  `8.00` h to the fd10 20:26 crossing (`7:59` remaining, 28784 s),
  `8.00` h to the pack10 20:26 crossing (`7:59` remaining, 28798 s),
  `9.50` h to the 21:56 crossing (`9:29` remaining, 34199 s)
  today 2026-12-12 (+02:00) — brief-rounded `8.06` / `9.56` h carried form (TMPIMAGE282). STATUS205 carried remaining tokens:
  `8.06` / `9.56` / `8:03` / `9:33` / `29002` / `29016` / `34417` / `8.13` / `9.63` / `8.11` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`. STATUS204 carried remaining tokens:
  `8.11` / `8.12` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE245 PRESENT at snapshot / RELEASE244 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE245-AUDIT.md` PRESENT at snapshot (30247 B, 153 lines, script `scripts/test-release245.py` PRESENT 14561 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE244-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30307 B, script `scripts/test-release244.py` PRESENT carried at snapshot, logs count carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH192-AUDIT.md` PRESENT at snapshot (audit PRESENT 68238 B, script PRESENT 15250 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` there) folds none.
`PHONEREADY50-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10892 B, 128 lines, script `scripts/test-phoneready50.py` PRESENT 10823 B carried at snapshot, logs count 7 carried, `tmp/phase-phoneready50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH191-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 58997 B, script PRESENT carried at snapshot, logs count 5 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC49-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 12506 B, script PRESENT 7501 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC48-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12203 B, script PRESENT carried at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH304-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 4 at inventory snapshot, tmp PRESENT in-flight at snapshot, absent from HEAD-at-snapshot tree; audit still ABSENT at endprobe) folds none.
`PUSH303-AUDIT.md` PRESENT in HEAD-at-snapshot tree (audit PRESENT 4711 B, script PRESENT 10710 B carried at snapshot, logs count 8 carried, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree; its record landed `23b1aab30056216d645b9d2b0308b74334e4c622`) folds none.
`STATUS205-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 58186 B, script PRESENT 18369 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script `scripts/test-assets249.py` PRESENT 30466 B carried at snapshot, logs count 10 carried, `tmp/phase-assets249` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`TMPIMAGE280-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 21241 B, 328 lines, script `scripts/test-tmpimage280.py` PRESENT 4339 B carried at snapshot, logs count 6 carried, `tmp/phase-tmpimage280` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`23b1aab30056216d645b9d2b0308b74334e4c622`, subject quoted C1) nor HEAD-at-endprobe (`23b1aab30056216d645b9d2b0308b74334e4c622`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE245 PRESENT at snapshot nor
RELEASE244 PRESENT settled carried at snapshot nor
HANGSYNTH192 PRESENT at snapshot nor PHOTOREC49 PRESENT at snapshot nor PUSH304 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status206.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `23b1aab3` + short token `23b1aab`
  + full SHA `23b1aab30056216d645b9d2b0308b74334e4c622` as found, token form as found `23b1aab3` + HEAD-at-endprobe token `23b1aab3` — token form as found `23b1aab3` — + short token `23b1aab` + full SHA
  `23b1aab30056216d645b9d2b0308b74334e4c622` + parent token `c9a00b1d` — token form as found `c9a00b1d` — + short token `c9a00b1` (token form as found `c9a00b1d`) + full SHA
  `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622` == snapshot HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`, `0 0`; endprobe `23b1aab30056216d645b9d2b0308b74334e4c622` == remote, equality verdict unchanged),
  disk tokens `6574546944` / `-867373056` / `6548172800` / `-893747200` / `6545723392` / `-896196608` / `-70897664` / `-97271808` / `-96849920` / `-85549056` / `-99721216` / `-87998464` / `-26374144` / `-28823552` / `-2449408` /
  `6645444608` / `-796475392` / `6645022720` / `-796897280` / `6633721856` / `-808198144` /
  `6706421760` / `-735498240` / `6700703744` / `-741216256` /
  `6750117888` / `-691802112` / `6450642944` / `-991277056` / `6503727104` / `-938192896` /
  `6536937472` / `-904982528` / `6716620800` / `-725259200` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6574546944` / `7941191300` / `7914817156` / `7912367748` / `499271300` / `472897156` / `470447748` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `8.00` / `9.50` / `7:59` / `9:29` / `28784` / `28798` / `34199` / `8.06` / `9.56` / `8:03` / `9:33` / `29002` / `29016` / `34417` / `8.13` / `9.63` / `8.11` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`,
  snapshot time `2026-12-12T12:26:52.991313+02:00` / `2026-12-12T12:26:54.761250+02:00` / `2026-12-12T12:27:00.510088+02:00` /
  `2026-12-12T12:23:13.503214+02:00` / `2026-12-12T12:23:14.612010+02:00` / `2026-12-12T12:23:55.277481+02:00`), named-source tokens per
  source file (STATUS205, RELEASE245, RELEASE244 settled carried, HANGSYNTH192 at snapshot,
  HANGSYNTH191 settled carried, PHOTOREC49 at snapshot, PHOTOREC48 settled carried,
  PHONEREADY50 settled carried, PUSH303 in HEAD,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release245.py` PRESENT, `scripts/test-hangsynth192.py` PRESENT, `scripts/test-photorec49.py` PRESENT, `scripts/test-hangsynth191.py` PRESENT, `scripts/test-phoneready50.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH304 present audit print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status206/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status206.py` rc0
  `RESULT PASS` (`logs/phase-status206-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status206.py --seed` rc1
  FAIL on flipped token (`logs/phase-status206-seed.log`).
- Cleanup: `tmp/phase-status206/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status206-pass-postclean.log`,
  `logs/phase-status206-cleanup.log`).
