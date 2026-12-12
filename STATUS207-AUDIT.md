# STATUS207-AUDIT — status delta since STATUS206 (report only)

Lane STATUS207. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status207/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status207-*.log`. Harness: `scripts/test-status207.py`.

**DISK-GATE FAIL (prominent)**: live free `6545960960` BELOW gate
`7441920000` by `895959040` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS206 start was `6574546944`
(margin `-867373056` there); STATUS207 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status207-inventory.log`, snapshot
2026-12-12T12:28:45.618979+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:28:46.199552+02:00. Endprobe
`logs/phase-status207-endprobe.log` at
2026-12-12T12:30:06.072652+02:00 (endprobe log; §Disk). STATUS206 snapshot carried was
2026-12-12T12:26:52.991313+02:00 (end 2026-12-12T12:26:54.761250+02:00,
endprobe 2026-12-12T12:27:00.510088+02:00), live disk `6574546944` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `23b1aab30056216d645b9d2b0308b74334e4c622`
  (full `23b1aab30056216d645b9d2b0308b74334e4c622`, HEADshort-as-found token `23b1aab3`,
  short token `23b1aab` — token form as found `23b1aab3`, plus
  STATUS206 HEAD-at-endprobe token `23b1aab3` (token form as found `23b1aab3`, plus
  brief-expected PUSH305 start `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`) for PUSH305 —
  HEAD actual full as found governs));
  parent `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short
  token `c9a00b1` — token form as found `c9a00b1d`). HEAD actual at endprobe
  (rev-parse, `logs/phase-status207-endprobe.log`)
  is commit
  `b05a20147283bc93b26ea093abdf3135f4655439` (full
  `b05a20147283bc93b26ea093abdf3135f4655439`, HEADshort-as-found token `b05a2014`,
  short token `b05a201` — token form as found `b05a2014`); parent
  `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token
  `23b1aab` — token form as found `23b1aab3`). No commit landed since STATUS206 endprobe
  before this lane inventory snapshot (HEAD unchanged at snapshot). One commit landed
  between snapshot and endprobe (PUSH304 record landed `b05a20147283bc93b26ea093abdf3135f4655439` as its push304-record commit, committed and pushed before endprobe, remote == HEAD at endprobe see C1/C3).
  HEAD changed
  `23b1aab30056216d645b9d2b0308b74334e4c622` -> `b05a20147283bc93b26ea093abdf3135f4655439` between snapshot and endprobe;
  HEAD subject at snapshot
  `work: push303 record, status205, release204, health230, assets217, tmpimage205`,
  12 files changed, 2280 insertions(+); HEAD subject at endprobe
  `work: push304 record, status206, release205, health231, assets218, tmpimage206`, 12 files changed, 2268 insertions(+);
  parent-at-snapshot subject
  `work: push302 record, status204, release203, health229, assets216, tmpimage204`,
  12 files changed, 2410 insertions(+).
- `STATUS206-AUDIT.md` PRESENT settled at snapshot worktree (55204 B, 452 lines; script
  `scripts/test-status206.py` PRESENT 18456 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status206` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6574546944` start / `6548172800` end / `6545723392` endprobe there.
- `RELEASE247-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-release247.py` ABSENT at snapshot worktree, logs count 1,
  `tmp/phase-release247` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (lane in flight at snapshot, successor recheck; folds no gate flip).
- `acpi/HANGSYNTH193-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-hangsynth193.py` ABSENT at snapshot worktree, logs count 1,
  `tmp/phase-hangsynth193` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot, lane in flight (probe log only at snapshot), successor recheck, folds no gate flip.
- `PHONEREADY51-AUDIT.md` PRESENT at snapshot worktree (11301 B, 133 lines; script `scripts/test-phoneready51.py` PRESENT 11524 B at snapshot worktree, logs count 7,
  `tmp/phase-phoneready51` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (`RUNBOOK-CURRENT` there; folds no gate flip).
- `PUSH305-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push305.py` ABSENT at snapshot worktree, logs count 1,
  `tmp/phase-push305` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree; audit PRESENT (worktree audit present; PUSH305 record not landed — endprobe HEAD is push304 record) at endprobe; no record landed yet) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `23b1aab30056216d645b9d2b0308b74334e4c622` is HEAD-at-snapshot token `23b1aab3` at snapshot; HEAD actual governs via rev-parse; PUSH305 lane in flight at snapshot, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS206 claim → current evidence token → verdict)

| # | STATUS206 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `23b1aab`, full `23b1aab30056216d645b9d2b0308b74334e4c622` (HEADshort-as-found token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`); HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`); parent-at-endprobe `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (`STATUS206-AUDIT.md` C1) | HEAD at inventory snapshot short `23b1aab`, full `23b1aab30056216d645b9d2b0308b74334e4c622` (token form as found `23b1aab3`, plus brief-expected PUSH305 start token `23b1aab3` — token form as found `23b1aab3`); HEAD actual at endprobe short `b05a201`, full `b05a20147283bc93b26ea093abdf3135f4655439` (HEADshort-as-found token `b05a2014`, short token `b05a201` — token form as found `b05a2014`, plus STATUS206 HEAD token `23b1aab3` — token form as found `23b1aab3`); parent-at-endprobe `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`), parent-at-snapshot `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`), grandparent `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (token `954e2cfb`, short token `954e2cf` — token form as found `954e2cfb`), ancestor `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (token `31625b10`, short token `31625b1` — token form as found `31625b10`), ancestor `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82` — token form as found `22f5a828`), ancestor `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6` — token form as found `5a9f9a65`), ancestor `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475` — token form as found `78804753`), ancestor `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6` — token form as found `1da7ca69`), ancestor `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0` — token form as found `e28abd0a`), ancestor `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6` — token form as found `1c025a60`), ancestor `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7` — token form as found `83b26d76`), ancestor `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a` — token form as found `052739ac`), ancestor `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07` — token form as found `2651c077`), ancestor `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`), ancestor `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed`, subject `work: push289 record, status191, release190, health216, assets203, tmpimage191`). No commit landed since STATUS206 endprobe before snapshot (HEAD unchanged `23b1aab30056216d645b9d2b0308b74334e4c622`); one commit landed between snapshot and endprobe (`23b1aab30056216d645b9d2b0308b74334e4c622` -> `b05a20147283bc93b26ea093abdf3135f4655439`; PUSH304 record landed `b05a20147283bc93b26ea093abdf3135f4655439`); HEAD-at-snapshot subject (quoted): `work: push303 record, status205, release204, health230, assets217, tmpimage205`, 12 files changed, 2280 insertions(+). HEAD-at-endprobe subject: `work: push304 record, status206, release205, health231, assets218, tmpimage206`, 12 files changed, 2268 insertions(+). Parent-at-snapshot subject: `work: push302 record, status204, release203, health229, assets216, tmpimage204`, 12 files changed, 2410 insertions(+). Grandparent subject: `work: push301 record, status203, release202, health228, assets215, tmpimage203`, 12 files changed, 2367 insertions(+). `STATUS206-AUDIT.md` PRESENT settled at snapshot worktree; `RELEASE247-AUDIT.md` ABSENT at snapshot; `acpi/HANGSYNTH193-AUDIT.md` ABSENT at snapshot; `PHONEREADY51-AUDIT.md` PRESENT at snapshot; `PUSH305-AUDIT.md` ABSENT at snapshot (audit PRESENT (worktree audit present; PUSH305 record not landed — endprobe HEAD is push304 record) at endprobe). Living-doc blobs UNCHANGED at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS206-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-307-g23b1aab`; describe at endprobe `v0.1.0-alpha-308-gb05a201`; STATUS206 describe at endprobe `v0.1.0-alpha-307-g23b1aab` carried; `v0.2.0-alpha-absent` (STATUS206 carried) | UNCHANGED |
| C3 | Remote equality at STATUS206 endprobe: `git ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622` == local HEAD `23b1aab30056216d645b9d2b0308b74334e4c622` at STATUS206 endprobe (`STATUS206-AUDIT.md` C3) | Equality holds at STATUS206 carried form and at STATUS207 inventory and endprobe: at inventory `ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622` == local HEAD full SHA `23b1aab30056216d645b9d2b0308b74334e4c622` at snapshot 2026-12-12T12:28:45.618979+02:00 (inventory log), `0 0`; at endprobe local HEAD still `b05a20147283bc93b26ea093abdf3135f4655439` and remote still `b05a20147283bc93b26ea093abdf3135f4655439` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS206 precedent (remote/host equality fact unchanged; HEAD and remote both moved once between snapshot and endprobe, see §Git). Brief-expected start `23b1aab30056216d645b9d2b0308b74334e4c622` is HEAD-at-snapshot token `23b1aab3` and STATUS206 endprobe HEAD; PUSH305 lane in flight at snapshot — no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS206-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE247 ABSENT at snapshot folds no photo; HANGSYNTH193 ABSENT at snapshot folds no photo; PHONEREADY51 PRESENT at snapshot folds no photo (`PHOTO-CURRENT` there, form only); PUSH305 ABSENT at snapshot folds no photo; PHOTOREC49 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS206-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS206; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS206-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6574546944` margin `-867373056` vs gate `7441920000`, start `6574546944` end `6548172800`, within-lane `-26374144`; **DISK-GATE FAIL** there (`STATUS206-AUDIT.md` C7) | STATUS207 live `6545960960` margin `-895959040` at 2026-12-12T12:28:45.618979+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6545960960` BELOW gate `7441920000` by `895959040`** — gate watch remains gate-FAIL, not margin-shrink. STATUS206 `6574546944` / `-867373056` start and `6548172800` / `-893747200` end carried; delta `-28585984` vs STATUS206 start (start-vs-start form). End `6545829888` margin `-896090112`, within-lane `-131072`. Endprobe `6522650624` margin `-919269376` at 2026-12-12T12:30:06.072652+02:00 (endprobe log; §Disk), delta vs start `-23310336`, delta vs end `-23179264`, still below gate. ASSETS249 carried `6536937472` start / `-904982528` (§Disk). Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS207 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS206-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` identical to STATUS206 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `b05a20147283bc93b26ea093abdf3135f4655439`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS206 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE247 ABSENT at snapshot folds no flash GO; HANGSYNTH193 ABSENT at snapshot folds no flash GO; PHONEREADY51 PRESENT at snapshot folds no flash GO; PUSH305 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS206-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` (no new bundle for PHONE-READY, §Git); RELEASE247 ABSENT at snapshot supplies no U-gap reopening; HANGSYNTH193 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY51 PRESENT at snapshot supplies no U-gap reopening; PUSH305 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY50 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS206-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE247 ABSENT at snapshot supplies none; HANGSYNTH193 ABSENT at snapshot supplies none; PHONEREADY51 PRESENT at snapshot supplies none; PUSH305 ABSENT at snapshot supplies none; PHONEREADY50 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE245-AUDIT.md` sibling snapshot-or-absent in STATUS206 was `RELEASE245-AUDIT.md` PRESENT at snapshot in STATUS206-era (§Git form carried) (`STATUS206-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE246-AUDIT.md` PRESENT settled carried at snapshot (30010 B, 153 lines, script `scripts/test-release246.py` PRESENT 14582 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE247-AUDIT.md` ABSENT at snapshot folds none (lane in flight). `acpi/HANGSYNTH193-AUDIT.md` ABSENT at snapshot folds none. `acpi/HANGSYNTH192-AUDIT.md` PRESENT settled carried at snapshot folds none. `PHONEREADY51-AUDIT.md` PRESENT at snapshot folds none. `PUSH305-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS206-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS206 carried + live readlink this lane). No fetch verdict since STATUS206 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS206-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH192-AUDIT.md` PRESENT settled carried at snapshot (192 PRESENT settled carried at snapshot), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE246 PRESENT settled carried at snapshot. RELEASE247 ABSENT at snapshot folds no chain flip; HANGSYNTH193 ABSENT at snapshot folds no chain flip; PHONEREADY51 PRESENT at snapshot folds no chain flip; PUSH305 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS206 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS206) stands; RELEASE246 PRESENT settled carried at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH192 PRESENT settled carried at snapshot
the same `PASS-L5` fact. RELEASE247 ABSENT at snapshot,
HANGSYNTH193 ABSENT at snapshot, PHONEREADY51 PRESENT at snapshot, PUSH305 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS206 snapshot (2026-12-12T12:26:52.991313+02:00, HEAD endprobe `23b1aab30056216d645b9d2b0308b74334e4c622`):
`STATUS206-AUDIT.md` PRESENT settled at snapshot worktree (55204 B, 452 lines; script PRESENT 18456 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6574546944` start / `6548172800` end there);
`RELEASE247-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 1, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`RELEASE246-AUDIT.md` PRESENT settled carried at snapshot (30010 B, 153 lines; script `scripts/test-release246.py` PRESENT 14582 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH193-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH192-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 68238 B, 226 lines, script PRESENT 15250 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PHONEREADY51-AUDIT.md` PRESENT at snapshot worktree (11301 B, 133 lines; script PRESENT 11524 B, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PHONEREADY50-AUDIT.md` PRESENT settled carried at snapshot (10892 B, 128 lines; script `scripts/test-phoneready50.py` PRESENT 10823 B carried, logs count 7 carried, `tmp/phase-phoneready50` ABSENT;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PUSH305-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 1, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit PRESENT (worktree audit present; PUSH305 record not landed — endprobe HEAD is push304 record) at endprobe; folds no gate flip);
`PUSH304-AUDIT.md` PRESENT at snapshot worktree (4626 B, 50 lines; script `scripts/test-push304.py` PRESENT 10628 B, logs count 8, tmp ABSENT; absent from HEAD-at-snapshot tree; folds no gate flip).
HEAD unchanged at snapshot since STATUS206 endprobe (`23b1aab30056216d645b9d2b0308b74334e4c622` at STATUS207 snapshot), then one commit landed between snapshot and endprobe (`23b1aab30056216d645b9d2b0308b74334e4c622` -> `b05a20147283bc93b26ea093abdf3135f4655439`, PUSH304 record landed `b05a20147283bc93b26ea093abdf3135f4655439` as its push304-record commit before endprobe; C1 CHANGED),
remote value moved with it at endprobe (remote at snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` == local snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, `0 0` at snapshot; remote at endprobe `b05a20147283bc93b26ea093abdf3135f4655439` == local endprobe HEAD, `0 0`; C3 verdict UNCHANGED),
and HEAD and disk values moved among STATUS206 claims (§Delta C1/C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE247-absent folds none; RELEASE246-settled folds none; HANGSYNTH193-absent folds none; HANGSYNTH192-settled folds none; PHONEREADY51-snapshot folds none; PUSH305-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`); `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1`, subject `work: push302 record, status204, release203, health229, assets216, tmpimage204`); `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (token `954e2cfb`, short token `954e2cf`, subject `work: push301 record, status203, release202, health228, assets215, tmpimage203`); `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (token `31625b10`, short token `31625b1`, subject `work: push300 record, status202, release201, health227, assets214, tmpimage202`); `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82`, subject `work: push299 record, status201, release200, health226, assets213, tmpimage201`); `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6`, subject `work: push298 record, status200, release199, health225, assets212, tmpimage200`); `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475`, subject `work: push297 record, status199, release198, health224, assets211, tmpimage199`); `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6`, subject `work: push296 record, status198, release197, health223, assets210, tmpimage198`); `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0`, subject `work: push295 record, status197, release196, health222, assets209, tmpimage197`); `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6`, subject `work: push294 record, status196, release195, health221, assets208, tmpimage196`); `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7`, subject `work: push293 record, status195, release194, health220, assets207, tmpimage195`); `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a`, subject `work: push292 record, status194, release193, health219, assets206, tmpimage194`); `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07`, subject `work: push291 record, status193, release192, health218, assets205, tmpimage193`); `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`) — token form as found `23b1aab3` for HEAD, `c9a00b1d` for parent.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push303 record, status205, release204, health230, assets217, tmpimage205`.
  Bundle = ASSETS217/HEALTH230/PUSH303/RELEASE204/STATUS205/TMPIMAGE205 audits + scripts (12 files changed, 2280 insertions(+))
  (endprobe `show --stat` at snapshot HEAD; `STATUS206-AUDIT.md` absent HEAD-at-snapshot tree; `STATUS207-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push304 record, status206, release205, health231, assets218, tmpimage206` (12 files changed, 2268 insertions(+); PUSH304 record landed `b05a20147283bc93b26ea093abdf3135f4655439` between snapshot and endprobe, token `b05a2014`, short token `b05a201` — token form as found `b05a2014`).
  Parent-at-snapshot bundle = ASSETS216/HEALTH229/PUSH302/RELEASE203/STATUS204/TMPIMAGE204 audits + scripts (12 files changed, 2410 insertions(+)) (STATUS206 §Git carried).
  `RELEASE247-AUDIT.md` /
  `acpi/HANGSYNTH193-AUDIT.md` /
  `PHONEREADY51-AUDIT.md` /
  `PUSH305-AUDIT.md` /
  `PUSH304-AUDIT.md` /
  `STATUS206-AUDIT.md` /
  `STATUS207-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS206 headline HEAD was `23b1aab30056216d645b9d2b0308b74334e4c622`
  — HEAD moved since at endprobe (C1 CHANGED; PUSH304 record landed `b05a20147283bc93b26ea093abdf3135f4655439` between snapshot and endprobe). Brief-expected full `23b1aab30056216d645b9d2b0308b74334e4c622` is HEAD-at-snapshot (PUSH305 start expected); HEAD at inventory snapshot `23b1aab30056216d645b9d2b0308b74334e4c622` token `23b1aab3`, HEAD at endprobe `b05a20147283bc93b26ea093abdf3135f4655439` token `b05a2014`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622`
  == local HEAD full SHA `23b1aab30056216d645b9d2b0308b74334e4c622` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `b05a20147283bc93b26ea093abdf3135f4655439` == remote `b05a20147283bc93b26ea093abdf3135f4655439` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `23b1aab3`;
  remote value had moved with HEAD between snapshot and endprobe).
- STATUS206 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS206-AUDIT.md` PRESENT at snapshot (55204 B, 452 lines; script `scripts/test-status206.py` PRESENT 18456 B at snapshot worktree;
  `logs/phase-status206-*` count 6 at snapshot;
  `tmp/phase-status206` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6574546944` start there. Folds no gate flip.
- RELEASE247 sibling snapshot-or-absent ABSENT at snapshot:
  `RELEASE247-AUDIT.md` ABSENT at snapshot (script `scripts/test-release247.py` ABSENT at snapshot;
  `logs/phase-release247-*` count 1 at snapshot;
  `tmp/phase-release247` PRESENT at snapshot (in-flight); absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — lane in flight at snapshot, successor recheck. Folds no gate flip.
- RELEASE246 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE246-AUDIT.md` PRESENT settled carried at snapshot (30010 B, 153 lines; script `scripts/test-release246.py` PRESENT 14582 B at snapshot;
  `logs/phase-release246-*` count 5 at snapshot;
  `tmp/phase-release246` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH193 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH193-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-hangsynth193.py` ABSENT at snapshot;
  `logs/phase-hangsynth193-*` count 1 at snapshot;
  `tmp/phase-hangsynth193` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — probe log only at snapshot, successor recheck. Folds no gate flip.
- HANGSYNTH192 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH192-AUDIT.md` PRESENT settled carried at snapshot (68238 B, 226 lines; script `scripts/test-hangsynth192.py` PRESENT 15250 B at snapshot;
  `logs/phase-hangsynth192-*` count 5 at snapshot;
  `tmp/phase-hangsynth192` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHONEREADY51 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY51-AUDIT.md` PRESENT at inventory snapshot (11301 B, 133 lines; script `scripts/test-phoneready51.py` PRESENT 11524 B at snapshot;
  `logs/phase-phoneready51-*` count 7 at snapshot;
  `tmp/phase-phoneready51` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PUSH305 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH305-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push305.py` ABSENT at snapshot;
  `logs/phase-push305-*` count 1 at snapshot;
  `tmp/phase-push305` PRESENT at snapshot (in-flight); absent from HEAD-at-snapshot
  tree at HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`; audit PRESENT (worktree audit present; PUSH305 record not landed — endprobe HEAD is push304 record) at endprobe) — HEAD actual governs via rev-parse (`23b1aab30056216d645b9d2b0308b74334e4c622` token `23b1aab3` at snapshot; PUSH305 lane in flight at snapshot, successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS206). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS206). Worktree checked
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
  STATUS206 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `23b1aab30056216d645b9d2b0308b74334e4c622`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS206 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS206. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS206 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `23b1aab3` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE247 ABSENT at snapshot folds no photo; HANGSYNTH193 ABSENT at snapshot folds no photo; PHONEREADY51 PRESENT at snapshot folds no photo; PUSH305 ABSENT at snapshot folds no photo; PHOTOREC49 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE247/HANGSYNTH193/PHONEREADY51/PUSH305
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
   invented this lane. RELEASE246 PIT 389B rc2 there folds no dump; HANGSYNTH193 ABSENT at snapshot folds no dump; PHONEREADY51 PRESENT at snapshot folds no dump; PUSH305 ABSENT at snapshot folds no dump.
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
   RELEASE247 ABSENT at snapshot folds no supply change; HANGSYNTH193 ABSENT at snapshot folds no supply change; PHONEREADY51 PRESENT at snapshot folds no supply change; PUSH305 ABSENT at snapshot folds no supply change.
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
   start `6545960960` margin `-895959040`, end `6545829888` margin
   `-896090112`, endprobe `6522650624` margin `-919269376`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS206 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS207 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS206 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS206 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH192-AUDIT.md` PRESENT settled carried at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE246 PRESENT settled carried at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS206,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH192 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE246 PRESENT settled carried at snapshot, carried). RELEASE247 ABSENT at snapshot, HANGSYNTH193 ABSENT at snapshot, PHONEREADY51 PRESENT at snapshot, PUSH305 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS206 live `6574546944`, margin `-867373056`;
  STATUS206 end `6548172800`, margin `-893747200`;
  STATUS206 endprobe `6545723392`, margin `-896196608`;
  STATUS205 live `6645444608`, margin `-796475392`;
  STATUS205 end `6645022720`, margin `-796897280`;
  STATUS205 endprobe `6633721856`, margin `-808198144`;
  STATUS204 live `6706421760`, margin `-735498240`;
  STATUS203 live `6750117888`, margin `-691802112`;
  STATUS202 live `6450642944`, margin `-991277056`;
  STATUS201 live `6503727104`, margin `-938192896`;
  ASSETS249 live `6536937472`, margin `-904982528`;
  TMPIMAGE280 live `6716620800`, margin `-725259200`;
  gate `7441920000`.
  delta STATUS207-start vs STATUS206-start `-28585984`, STATUS207-end vs STATUS206-start `-28717056`, STATUS207-end vs STATUS206-end `-2342912`, STATUS207-end vs STATUS206-endprobe `106496`, STATUS207 within-lane end-vs-start `-131072`, STATUS206 within-lane end-vs-start `-26374144`.
  STATUS206 snapshot carried was 2026-12-12T12:26:52.991313+02:00 (end 2026-12-12T12:26:54.761250+02:00, endprobe 2026-12-12T12:27:00.510088+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS206 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS207 inventory start:
  `DF_FREE 6545960960`, margin `-895959040` vs gate `7441920000` at 2026-12-12T12:28:45.618979+02:00
  snapshot (inventory log). `6545960960 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS206 start:
  `6545960960-6574546944=-28585984` free (delta token `-28585984`).
  Second snapshot at inventory end: `6545829888`, margin `-896090112`
  at 2026-12-12T12:28:46.199552+02:00,
  delta vs start `-131072` (volatile within-lane, concurrent lanes),
  delta vs STATUS206 start `-28717056`, delta vs STATUS206 end `-2342912`, delta vs STATUS206 endprobe `106496`. STATUS206 within-lane carried:
  end vs start `-26374144`. Third reading endprobe: `6522650624`, margin `-919269376`
  at 2026-12-12T12:30:06.072652+02:00 (endprobe log),
  delta vs start `-23310336`, delta vs end `-23179264`, delta vs STATUS206 start `-51896320`, delta vs STATUS206 endprobe `-23072768` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS207
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS206→207 delta `-28585984` folds no growth claim;
  re-measure live before any build. Margin went from STATUS206 `-867373056` to `-895959040` — **watch gate `7441920000` prominently: FAIL at STATUS207 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6545960960+1366644356=7912605316 > 7441920000; start-form 6545960960+1366644356=7912605316 > 7441920000; end-form 6545829888+1366644356=7912474244 > 7441920000; endprobe-form 6522650624+1366644356=7889294980 > 7441920000; post-crossing margins `470685316` / `470554244` / `447374980`).
- RELEASE247/HANGSYNTH193/PHONEREADY51/PUSH305 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed since STATUS206 endprobe before snapshot; one commit landed between snapshot and endprobe (push304 record),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS207 snapshot
  2026-12-12T12:28:45.618979+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T12:28:45.618979+02:00): LIVE remaining
  `7.96` h to the fd10 20:26 crossing (`7:57` remaining, 28671 s),
  `7.97` h to the pack10 20:26 crossing (`7:58` remaining, 28685 s),
  `9.47` h to the 21:56 crossing (`9:28` remaining, 34086 s)
  today 2026-12-12 (+02:00) — brief-rounded `8.00` / `9.50` h carried form (STATUS206). STATUS206 carried remaining tokens:
  `8.00` / `9.50` / `7:59` / `9:29` / `28784` / `28798` / `34199` / `8.06` / `9.56` / `8:03` / `9:33` / `29002` / `29016` / `34417` / `8.13` / `9.63` / `8.11` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE246 PRESENT settled carried at snapshot / RELEASE245 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE246-AUDIT.md` PRESENT settled carried at snapshot (30010 B, 153 lines, script `scripts/test-release246.py` PRESENT 14582 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE245-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30247 B, script `scripts/test-release245.py` PRESENT 14561 B at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE247-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1 at inventory snapshot, tmp PRESENT in-flight at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH193-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there) folds none.
`acpi/HANGSYNTH192-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 68238 B, script PRESENT 15250 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` there) folds none.
`PHONEREADY51-AUDIT.md` PRESENT at snapshot (audit PRESENT 11301 B, 133 lines, script `scripts/test-phoneready51.py` PRESENT 11524 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY50-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10892 B, 128 lines, script `scripts/test-phoneready50.py` PRESENT 10823 B carried at snapshot, logs count 7 carried, `tmp/phase-phoneready50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH191-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 58997 B, script PRESENT carried at snapshot, logs count 5 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC49-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12506 B, script PRESENT 7501 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC48-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12203 B, script PRESENT carried at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH305-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1 at inventory snapshot, tmp PRESENT in-flight at snapshot, absent from HEAD-at-snapshot tree; audit PRESENT (worktree audit present; PUSH305 record not landed — endprobe HEAD is push304 record) at endprobe) folds none.
`PUSH304-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 4626 B, script PRESENT 10628 B at snapshot, logs count 8 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS206-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 55204 B, script PRESENT 18456 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script `scripts/test-assets249.py` PRESENT 30466 B carried at snapshot, logs count 10 carried, `tmp/phase-assets249` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`TMPIMAGE280-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 21241 B, 328 lines, script `scripts/test-tmpimage280.py` PRESENT 4339 B carried at snapshot, logs count 6 carried, `tmp/phase-tmpimage280` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`23b1aab30056216d645b9d2b0308b74334e4c622`, subject quoted C1) nor HEAD-at-endprobe (`b05a20147283bc93b26ea093abdf3135f4655439`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE247 ABSENT at snapshot nor
RELEASE246 PRESENT settled carried at snapshot nor
HANGSYNTH193 ABSENT at snapshot nor PHONEREADY51 PRESENT at snapshot nor PUSH305 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status207.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `23b1aab3` + short token `23b1aab`
  + full SHA `23b1aab30056216d645b9d2b0308b74334e4c622` as found, token form as found `23b1aab3` + HEAD-at-endprobe token `b05a2014` — token form as found `b05a2014` — + short token `b05a201` + full SHA
  `b05a20147283bc93b26ea093abdf3135f4655439` + parent token `c9a00b1d` — token form as found `c9a00b1d` — + short token `c9a00b1` (token form as found `c9a00b1d`) + full SHA
  `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = 23b1aab30056216d645b9d2b0308b74334e4c622` == snapshot HEAD `23b1aab30056216d645b9d2b0308b74334e4c622`, `0 0`; endprobe `b05a20147283bc93b26ea093abdf3135f4655439` == remote, equality verdict unchanged),
  disk tokens `6545960960` / `-895959040` / `6545829888` / `-896090112` / `6522650624` / `-919269376` / `-28585984` / `-28717056` / `-2342912` / `106496` / `-131072` /
  `6574546944` / `-867373056` / `6548172800` / `-893747200` / `6545723392` / `-896196608` /
  `6645444608` / `-796475392` / `6645022720` / `-796897280` / `6633721856` / `-808198144` /
  `6706421760` / `-735498240` /
  `6750117888` / `-691802112` / `6450642944` / `-991277056` / `6503727104` / `-938192896` /
  `6536937472` / `-904982528` / `6716620800` / `-725259200` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6545960960` / `7912605316` / `7912474244` / `7889294980` / `470685316` / `470554244` / `447374980` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.96` / `7.97` / `9.47` / `7:57` / `7:58` / `9:28` / `28671` / `28685` / `34086` / `8.00` / `9.50` / `7:59` / `9:29` / `28784` / `28798` / `34199` / `8.06` / `9.56` / `8:03` / `9:33` / `29002` / `29016` / `34417` / `8.13` / `9.63` / `8.11` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`,
  snapshot time `2026-12-12T12:28:45.618979+02:00` / `2026-12-12T12:28:46.199552+02:00` / 2026-12-12T12:30:06.072652+02:00 /
  `2026-12-12T12:26:52.991313+02:00` / `2026-12-12T12:26:54.761250+02:00` / `2026-12-12T12:27:00.510088+02:00`), named-source tokens per
  source file (STATUS206, RELEASE246 settled carried, RELEASE245 settled carried, HANGSYNTH192 settled carried,
  HANGSYNTH191 settled carried, PHONEREADY51 at snapshot, PHONEREADY50 settled carried,
  PHOTOREC49 settled carried, PHOTOREC48 settled carried,
  PUSH304 at snapshot,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release246.py` PRESENT, `scripts/test-hangsynth192.py` PRESENT, `scripts/test-phoneready51.py` PRESENT, `scripts/test-push304.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH305 present audit print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status207/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status207.py` rc0
  `RESULT PASS` (`logs/phase-status207-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status207.py --seed` rc1
  FAIL on flipped token (`logs/phase-status207-seed.log`).
- Cleanup: `tmp/phase-status207/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status207-pass-postclean.log`,
  `logs/phase-status207-cleanup.log`).
