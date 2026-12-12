# STATUS210-AUDIT — status delta since STATUS209 (report only)

Lane STATUS210. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status210/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status210-*.log`. Harness: `scripts/test-status210.py`.

**DISK-GATE FAIL (prominent)**: live free `6365528064` BELOW gate
`7441920000` by `1076391936` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS209 start was `6425878528`
(margin `-1016041472` there); STATUS210 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status210-inventory.log`, snapshot
2026-12-12T12:42:03.301922+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:42:05.873801+02:00. Endprobe
`logs/phase-status210-endprobe.log` at
2026-12-12T12:42:12.382503+02:00 (endprobe log; §Disk). STATUS209 snapshot carried was
2026-12-12T12:38:57.889952+02:00 (end 2026-12-12T12:38:58.911617+02:00,
endprobe 2026-12-12T12:39:12.542664+02:00), live disk `6425878528` there.
Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`
  (full `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, HEADshort-as-found token `675777ac`,
  short token `675777a` — token form as found `675777ac`, plus
  STATUS209 HEAD-at-endprobe token `675777ac` (token form as found `675777ac`, plus
  brief-expected PUSH308 start `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`) for PUSH308 —
  HEAD actual full as found governs));
  parent `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short
  token `084b860` — token form as found `084b8602`). No commit landed
  since STATUS209 endprobe before this lane inventory snapshot (HEAD unchanged `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, remote == HEAD at snapshot and at endprobe see C1/C3).
  HEAD changed
  none `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` between STATUS209 endprobe and STATUS210 snapshot;
  HEAD subject at snapshot
  `work: push306 record, status208, release207, health233, assets220, tmpimage208`,
  12 files changed, 2262 insertions(+); HEAD subject at endprobe
  `work: push306 record, status208, release207, health233, assets220, tmpimage208`, 12 files changed, 2262 insertions(+);
  parent-at-snapshot subject
  `work: push305 record, status207, release206, health232, assets219, tmpimage207`,
  12 files changed, 2273 insertions(+).
- `STATUS209-AUDIT.md` PRESENT settled at snapshot worktree (64470 B, 500 lines; script
  `scripts/test-status209.py` PRESENT 20965 B at snapshot worktree,
  logs count 6,
  `tmp/phase-status209` ABSENT = lane cleaned; absent from HEAD-at-snapshot tree) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6425878528` start / `6399717376` end / `6423674880` endprobe there.
- `RELEASE253-AUDIT.md` PRESENT at snapshot worktree (30238 B, 152 lines; script `scripts/test-release253.py` PRESENT 14457 B at snapshot worktree, logs count 0 at snapshot (2 at endprobe, `tmp/phase-release253` PRESENT in-flight at endprobe),
  `tmp/phase-release253` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled audit at freeze, harness logs in-flight after snapshot; folds no gate flip).
- `acpi/HANGSYNTH197-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-hangsynth197.py` ABSENT at snapshot worktree, logs count 0 at snapshot (1 at endprobe, `tmp/phase-hangsynth197` PRESENT in-flight at endprobe),
  `tmp/phase-hangsynth197` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent ABSENT at snapshot (successor recheck; folds no gate flip).
- `STOCKSESS54-AUDIT.md` PRESENT at snapshot worktree (17766 B, 240 lines at snapshot; script `scripts/test-stocksess54.py` PRESENT 11291 B at snapshot worktree, logs count 4 at snapshot (6 at endprobe),
  `tmp/phase-stocksess54` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (settled at freeze; folds no gate flip).
- `PUSH308-AUDIT.md` ABSENT at snapshot worktree (script `scripts/test-push308.py` ABSENT at snapshot worktree, logs count 0 at snapshot,
  `tmp/phase-push308` PRESENT at snapshot (in-flight lane scratch, not folded); absent from HEAD-at-snapshot tree; audit ABSENT, script ABSENT, logs count 0, `tmp/phase-push308` PRESENT at endprobe; PUSH308 record not landed — endprobe HEAD is push306 record) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` is HEAD-at-snapshot token `675777ac` at snapshot; HEAD actual governs via rev-parse; PUSH308 lane in flight at snapshot, successor recheck; folds no gate flip).
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe (C1/C3).

CLAIMS: 13
CHANGED: 1
UNCHANGED: 12

## Delta table (STATUS209 claim → current evidence token → verdict)

| # | STATUS209 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `675777a`, full `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (HEADshort-as-found token `675777ac`, short token `675777a` — token form as found `675777ac`); HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a` — token form as found `675777ac`); parent-at-endprobe `084b8602c93b7afb3c05d294901737e15c15b150` (`STATUS209-AUDIT.md` C1) | HEAD at inventory snapshot short `675777a`, full `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token form as found `675777ac`, plus brief-expected PUSH308 start token `675777ac` — token form as found `675777ac`); HEAD actual at endprobe short `675777a`, full `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (HEADshort-as-found token `675777ac`, short token `675777a` — token form as found `675777ac`, plus STATUS209 HEAD token `675777ac` — token form as found `675777ac`); parent-at-endprobe `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860` — token form as found `084b8602`), parent-at-snapshot `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860` — token form as found `084b8602`), grandparent `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201` — token form as found `b05a2014`), ancestor `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab` — token form as found `23b1aab3`), ancestor `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1` — token form as found `c9a00b1d`), ancestor `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (token `954e2cfb`, short token `954e2cf` — token form as found `954e2cfb`), ancestor `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (token `31625b10`, short token `31625b1` — token form as found `31625b10`), ancestor `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82` — token form as found `22f5a828`), ancestor `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6` — token form as found `5a9f9a65`), ancestor `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475` — token form as found `78804753`), ancestor `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6` — token form as found `1da7ca69`), ancestor `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0` — token form as found `e28abd0a`), ancestor `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6` — token form as found `1c025a60`), ancestor `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7` — token form as found `83b26d76`), ancestor `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a` — token form as found `052739ac`), ancestor `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07` — token form as found `2651c077`), ancestor `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`). No commit landed since STATUS209 endprobe before snapshot (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` unchanged; PUSH308 record not landed); no commit landed between snapshot and endprobe (HEAD unchanged `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`). HEAD-at-snapshot subject (quoted): `work: push306 record, status208, release207, health233, assets220, tmpimage208`, 12 files changed, 2262 insertions(+). HEAD-at-endprobe subject: `work: push306 record, status208, release207, health233, assets220, tmpimage208`, 12 files changed, 2262 insertions(+). Parent-at-snapshot subject: `work: push305 record, status207, release206, health232, assets219, tmpimage207`, 12 files changed, 2273 insertions(+). Grandparent subject: `work: push304 record, status206, release205, health231, assets218, tmpimage206`, 12 files changed, 2268 insertions(+). `STATUS209-AUDIT.md` PRESENT settled at snapshot worktree; `RELEASE253-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH197-AUDIT.md` ABSENT at snapshot; `STOCKSESS54-AUDIT.md` PRESENT at snapshot; `PUSH308-AUDIT.md` ABSENT at snapshot. Living-doc blobs UNCHANGED at HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | UNCHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS209-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-310-g675777a`; describe at endprobe `v0.1.0-alpha-310-g675777a`; STATUS209 describe at endprobe `v0.1.0-alpha-310-g675777a` carried; `v0.2.0-alpha-absent` (STATUS209 carried) | UNCHANGED |
| C3 | Remote equality at STATUS209 endprobe: `git ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == local HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` at STATUS209 endprobe (`STATUS209-AUDIT.md` C3) | Equality holds at STATUS209 carried form and at STATUS210 inventory and endprobe: at inventory `ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == local HEAD full SHA `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` at snapshot 2026-12-12T12:42:03.301922+02:00 (inventory log), `0 0`; at endprobe local HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` and remote `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == local HEAD, revlist `0 0` — equality verdict UNCHANGED per STATUS209 precedent (remote/host equality fact unchanged; HEAD and remote both unchanged between STATUS209 endprobe and STATUS210 snapshot, see §Git). Brief-expected start `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` is HEAD-at-snapshot token `675777ac` and STATUS209 endprobe HEAD; PUSH308 lane in flight at snapshot — no transient count folded. Any later push is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS209-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE253 PRESENT at snapshot folds no photo; HANGSYNTH197 ABSENT at snapshot folds no photo; STOCKSESS54 PRESENT at snapshot folds no photo; PUSH308 ABSENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there) | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS209-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS209; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS209-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6425878528` margin `-1016041472` vs gate `7441920000`, start `6425878528` end `6399717376`, within-lane `-26161152`; **DISK-GATE FAIL** there (`STATUS209-AUDIT.md` C7) | STATUS210 live `6365528064` margin `-1076391936` at 2026-12-12T12:42:03.301922+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6365528064` BELOW gate `7441920000` by `1076391936`** — gate watch remains gate-FAIL, not margin-shrink. STATUS209 `6425878528` / `-1016041472` start and `6399717376` / `-1042202624` end carried; delta `-60350464` vs STATUS209 start (start-vs-start form). End `6389518336` margin `-1052401664`, within-lane `23990272`. Endprobe `6390050816` margin `-1051869184` at 2026-12-12T12:42:12.382503+02:00 (endprobe log; §Disk), delta vs start `24522752`, delta vs end `532480`, still below gate. ASSETS249 carried `6536937472` start / `-904982528` (§Disk). Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS210 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS209-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` identical to STATUS209 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS209 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE253 PRESENT at snapshot folds no flash GO; HANGSYNTH197 ABSENT at snapshot folds no flash GO; STOCKSESS54 PRESENT at snapshot folds no flash GO; PUSH308 ABSENT at snapshot folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS209-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (no new bundle for PHONE-READY, §Git); RELEASE253 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH197 ABSENT at snapshot supplies no U-gap reopening; STOCKSESS54 PRESENT at snapshot supplies no U-gap reopening; PUSH308 ABSENT at snapshot supplies no U-gap reopening; PHONEREADY52 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS209-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE253 PRESENT at snapshot supplies none; HANGSYNTH197 ABSENT at snapshot supplies none; STOCKSESS54 PRESENT at snapshot supplies none; PUSH308 ABSENT at snapshot supplies none; PHONEREADY52 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE251-AUDIT.md` sibling snapshot-or-absent in STATUS209 was `RELEASE251-AUDIT.md` PRESENT at snapshot in STATUS209-era (§Git form carried) (`STATUS209-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE252-AUDIT.md` PRESENT settled carried at snapshot (29901 B, 152 lines, script `scripts/test-release252.py` PRESENT 14406 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE253-AUDIT.md` PRESENT at snapshot folds none (settled at freeze). `acpi/HANGSYNTH197-AUDIT.md` ABSENT at snapshot folds none. `acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (94108 B, 256 lines) folds none. `STOCKSESS54-AUDIT.md` PRESENT at snapshot folds none. `PITGATE49-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY52-AUDIT.md` PRESENT at snapshot folds none. `PUSH308-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS209-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS209 carried + live readlink this lane). No fetch verdict since STATUS209 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS209-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (196 PRESENT settled at snapshot), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE252 PRESENT settled carried at snapshot. RELEASE253 PRESENT at snapshot folds no chain flip; HANGSYNTH197 ABSENT at snapshot folds no chain flip; STOCKSESS54 PRESENT at snapshot folds no chain flip; PITGATE49 PRESENT settled at snapshot folds no chain flip; PUSH308 ABSENT at snapshot folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS209 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS209) stands; RELEASE252 PRESENT settled carried at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH196 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE253 PRESENT at snapshot,
HANGSYNTH197 ABSENT at snapshot, STOCKSESS54 PRESENT at snapshot, PITGATE49 PRESENT settled at snapshot, PUSH308 ABSENT at snapshot
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS209 snapshot (2026-12-12T12:38:57.889952+02:00, HEAD endprobe `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`):
`STATUS209-AUDIT.md` PRESENT settled at snapshot worktree (64470 B, 500 lines; script PRESENT 20965 B worktree, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6425878528` start / `6399717376` end there);
`RELEASE253-AUDIT.md` PRESENT at snapshot (30238 B, 152 lines; script PRESENT 14457 B at snapshot, logs count 0 at snapshot (2 at endprobe), tmp ABSENT at snapshot (PRESENT in-flight at endprobe);
absent from HEAD-at-snapshot tree; folds no gate flip);
`RELEASE252-AUDIT.md` PRESENT settled carried at snapshot (29901 B, 152 lines; script `scripts/test-release252.py` PRESENT 14406 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH197-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0 at snapshot (1 at endprobe), tmp ABSENT at snapshot (PRESENT in-flight at endprobe);
absent from HEAD-at-snapshot tree; folds no gate flip);
`acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 94108 B, 256 lines, script PRESENT 17982 B at snapshot, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKSESS54-AUDIT.md` PRESENT at snapshot (audit PRESENT 17766 B, 240 lines at snapshot, script PRESENT 11291 B at snapshot, logs count 4 at snapshot (6 at endprobe), tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`STOCKREADY55-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 7834 B, 103 lines, script `scripts/test-stockready55.py` PRESENT 6375 B at snapshot, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; folds no gate flip);
`STOCKREADY54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11456 B, 164 lines, script PRESENT 11795 B at snapshot, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE49-AUDIT.md` PRESENT settled at snapshot (9621 B, 193 lines; script PRESENT 8059 B, logs count 6, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PHONEREADY52-AUDIT.md` PRESENT at snapshot worktree (11837 B, 140 lines; script PRESENT 11637 B, logs count 7, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot (12692 B, 143 lines; script `scripts/test-photorec50.py` PRESENT 7564 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PHOTO-CURRENT` there; folds no gate flip);
`PUSH308-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0 at snapshot, tmp PRESENT in-flight at snapshot;
absent from HEAD-at-snapshot tree; audit ABSENT (script ABSENT worktree, logs count 0 at endprobe; PUSH308 record not landed — endprobe HEAD is push306 record) at endprobe; folds no gate flip);
`PUSH307-AUDIT.md` PRESENT settled at snapshot worktree (4533 B carried-form superseded by live 4614 B, 50 lines; script `scripts/test-push307.py` PRESENT 10620 B, logs count 8, tmp ABSENT; absent from HEAD-at-snapshot tree; folds no gate flip).
HEAD unchanged since STATUS209 endprobe before snapshot (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` -> `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` at STATUS210 snapshot; PUSH308 record not landed),
no commit landed between snapshot and endprobe (HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` at both),
remote value unchanged before snapshot (remote at snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == local snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, `0 0` at snapshot; remote at endprobe `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == local endprobe HEAD, `0 0`; C3 verdict UNCHANGED),
and disk values moved among STATUS209 claims (§Delta C7, `CHANGED: 1`,
`UNCHANGED: 12`). No gate verdict folded by any sibling (RELEASE253-snapshot folds none; RELEASE252-settled folds none; HANGSYNTH197-absent folds none; HANGSYNTH196-settled folds none; STOCKSESS54-snapshot folds none; PITGATE49-settled folds none; PHONEREADY52-snapshot folds none; PUSH308-absent folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (token `675777ac`, short token `675777a`, subject `work: push306 record, status208, release207, health233, assets220, tmpimage208`); `084b8602c93b7afb3c05d294901737e15c15b150` (token `084b8602`, short token `084b860`, subject `work: push305 record, status207, release206, health232, assets219, tmpimage207`); `b05a20147283bc93b26ea093abdf3135f4655439` (token `b05a2014`, short token `b05a201`, subject `work: push304 record, status206, release205, health231, assets218, tmpimage206`); `23b1aab30056216d645b9d2b0308b74334e4c622` (token `23b1aab3`, short token `23b1aab`, subject `work: push303 record, status205, release204, health230, assets217, tmpimage205`); `c9a00b1d7519dcf8d36727ae2cb5142fb4e3bdea` (token `c9a00b1d`, short token `c9a00b1`, subject `work: push302 record, status204, release203, health229, assets216, tmpimage204`); `954e2cfba64019f82c70ec0ead31e60fdf25ffc0` (token `954e2cfb`, short token `954e2cf`, subject `work: push301 record, status203, release202, health228, assets215, tmpimage203`); `31625b10a5c3c1c4945df1c90d28f764ba30c9ce` (token `31625b10`, short token `31625b1`, subject `work: push300 record, status202, release201, health227, assets214, tmpimage202`); `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82`, subject `work: push299 record, status201, release200, health226, assets213, tmpimage201`); `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6`, subject `work: push298 record, status200, release199, health225, assets212, tmpimage200`); `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475`, subject `work: push297 record, status199, release198, health224, assets211, tmpimage199`); `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6`, subject `work: push296 record, status198, release197, health223, assets210, tmpimage198`); `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0`, subject `work: push295 record, status197, release196, health222, assets209, tmpimage197`); `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6`, subject `work: push294 record, status196, release195, health221, assets208, tmpimage196`); `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7`, subject `work: push293 record, status195, release194, health220, assets207, tmpimage195`); `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a`, subject `work: push292 record, status194, release193, health219, assets206, tmpimage194`); `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07`, subject `work: push291 record, status193, release192, health218, assets205, tmpimage193`); `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`) — token form as found `675777ac` for HEAD-at-snapshot, `675777ac` for HEAD-at-endprobe (STATUS209), `b05a2014` for grandparent-at-snapshot.
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push306 record, status208, release207, health233, assets220, tmpimage208`.
  Bundle = ASSETS220/HEALTH233/PUSH306/RELEASE207/STATUS208/TMPIMAGE208 audits + scripts (12 files changed, 2262 insertions(+))
  (endprobe `show --stat` at snapshot HEAD; `STATUS208-AUDIT.md` PRESENT HEAD-at-snapshot tree; `STATUS210-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push306 record, status208, release207, health233, assets220, tmpimage208` (12 files changed, 2262 insertions(+); PUSH308 record not landed `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` before snapshot, token `675777ac`, short token `675777a` — token form as found `675777ac`).
  Bundle at endprobe = ASSETS220/HEALTH233/PUSH306/RELEASE207/STATUS208/TMPIMAGE208 audits + scripts (12 files changed, 2262 insertions(+)).
  Parent-at-snapshot bundle = ASSETS219/HEALTH232/PUSH305/RELEASE206/STATUS207/TMPIMAGE207 audits + scripts (12 files changed, 2273 insertions(+)) (STATUS209 §Git carried; ancestor bundles carried: 12 files changed, 2280 insertions(+) push303 bundle, 12 files changed, 2410 insertions(+) push302 bundle).
  `RELEASE253-AUDIT.md` /
  `acpi/HANGSYNTH197-AUDIT.md` /
  `STOCKSESS54-AUDIT.md` /
  `PUSH308-AUDIT.md` /
  `PUSH307-AUDIT.md` /
  `STATUS209-AUDIT.md` /
  `STATUS210-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle (STATUS208/PUSH306 PRESENT in HEAD tree as settled worktree files from the push306-record commit, not bundle-folded claims here).
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS209 headline HEAD was `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`
  — HEAD unchanged since at snapshot (C1 UNCHANGED; PUSH308 record not landed `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` before snapshot). Brief-expected full `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` is HEAD-at-snapshot (PUSH308 start expected); HEAD at inventory snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` token `675777ac`, HEAD at endprobe `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` token `675777ac`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: at inventory `ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd`
  == local HEAD full SHA `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == remote `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` revlist `0 0` (endprobe log, equality, not transient; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `675777ac`;
  remote value unchanged with HEAD since STATUS209 endprobe).
- STATUS209 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS209-AUDIT.md` PRESENT at snapshot (64470 B, 500 lines; script `scripts/test-status209.py` PRESENT 20965 B at snapshot worktree;
  `logs/phase-status209-*` count 6 at snapshot;
  `tmp/phase-status209` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6425878528` start there. Folds no gate flip.
- RELEASE253 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE253-AUDIT.md` PRESENT at snapshot (30238 B, 152 lines; script `scripts/test-release253.py` PRESENT 14457 B at snapshot;
  `logs/phase-release253-*` count 0 at snapshot (2 at endprobe);
  `tmp/phase-release253` ABSENT at snapshot (PRESENT in-flight at endprobe); absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — settled audit at freeze, successor recheck. Folds no gate flip.
- RELEASE252 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE252-AUDIT.md` PRESENT settled carried at snapshot (29901 B, 152 lines; script `scripts/test-release252.py` PRESENT 14406 B at snapshot;
  `logs/phase-release252-*` count 6 at snapshot;
  `tmp/phase-release252` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH197 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH197-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-hangsynth197.py` ABSENT at snapshot;
  `logs/phase-hangsynth197-*` count 0 at snapshot (1 at endprobe);
  `tmp/phase-hangsynth197` ABSENT at snapshot (PRESENT in-flight at endprobe); absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — successor recheck. Folds no gate flip.
- HANGSYNTH196 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (94108 B, 256 lines; script `scripts/test-hangsynth196.py` PRESENT 17982 B at snapshot;
  `logs/phase-hangsynth196-*` count 5 at snapshot;
  `tmp/phase-hangsynth196` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH195 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH195-AUDIT.md` PRESENT settled carried at snapshot (84644 B, 248 lines; script `scripts/test-hangsynth195.py` PRESENT 15725 B at snapshot;
  `logs/phase-hangsynth195-*` count 5 at snapshot;
  `tmp/phase-hangsynth195` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- STOCKSESS54 sibling snapshot-or-absent PRESENT at snapshot:
  `STOCKSESS54-AUDIT.md` PRESENT at inventory snapshot (17766 B, 240 lines at snapshot; script `scripts/test-stocksess54.py` PRESENT 11291 B at snapshot;
  `logs/phase-stocksess54-*` count 4 at snapshot (6 at endprobe);
  `tmp/phase-stocksess54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`; audit PRESENT (17766 B, 240 lines) at endprobe) — settled at freeze, successor recheck. Folds no gate flip.
- STOCKREADY55 sibling snapshot-or-absent PRESENT settled at snapshot:
  `STOCKREADY55-AUDIT.md` PRESENT settled at snapshot (7834 B, 103 lines; script `scripts/test-stockready55.py` PRESENT 6375 B at snapshot;
  `logs/phase-stockready55-*` count 6 at snapshot;
  `tmp/phase-stockready55` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — folds no gate flip.
- STOCKREADY54 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `STOCKREADY54-AUDIT.md` PRESENT settled carried at snapshot (11456 B, 164 lines; script `scripts/test-stockready54.py` PRESENT 11795 B at snapshot;
  `logs/phase-stockready54-*` count 6 at snapshot;
  `tmp/phase-stockready54` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — folds no gate flip.
- PITGATE49 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PITGATE49-AUDIT.md` PRESENT settled at snapshot (9621 B, 193 lines; script `scripts/test-pitgate49.py` PRESENT 8059 B at snapshot;
  `logs/phase-pitgate49-*` count 6 at snapshot;
  `tmp/phase-pitgate49` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — `BOOT-SIZE-NOT-FOUND` there as found. Folds no gate flip, no dump.
- PHONEREADY52 sibling snapshot-or-absent PRESENT at snapshot:
  `PHONEREADY52-AUDIT.md` PRESENT at inventory snapshot (11837 B, 140 lines; script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot;
  `logs/phase-phoneready52-*` count 7 at snapshot;
  `tmp/phase-phoneready52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PUSH308 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH308-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push308.py` ABSENT at snapshot;
  `logs/phase-push308-*` count 0 at snapshot;
  `tmp/phase-push308` PRESENT at snapshot (in-flight); absent from HEAD-at-snapshot
  tree at HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`; audit ABSENT (script ABSENT, logs count 0, `tmp/phase-push308` PRESENT) at endprobe; PUSH308 record not landed — endprobe HEAD is push306 record) — HEAD actual governs via rev-parse (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd` token `675777ac` at snapshot; PUSH308 lane in flight at snapshot, successor recheck). Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS209). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS209). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS209 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS209 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS209. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS209 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS50 lane, no photo landed. `PHOTO-CURRENT` form
   (token form as found `675777ac` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE253 PRESENT at snapshot folds no photo; HANGSYNTH197 ABSENT at snapshot folds no photo; STOCKSESS54 PRESENT at snapshot folds no photo; PUSH308 ABSENT at snapshot folds no photo; PHOTOREC50 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE253/HANGSYNTH197/STOCKSESS54/PUSH308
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
   invented this lane. RELEASE252 PIT 389B rc2 there folds no dump; PITGATE49 PIT token absent there folds no dump; HANGSYNTH196 PRESENT settled at snapshot folds no dump; PHONEREADY52 PRESENT at snapshot folds no dump; PUSH308 ABSENT at snapshot folds no dump; RELEASE253 PRESENT at snapshot folds no dump.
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
   RELEASE253 PRESENT at snapshot folds no supply change; HANGSYNTH197 ABSENT at snapshot folds no supply change; STOCKSESS54 PRESENT at snapshot folds no supply change; PUSH308 ABSENT at snapshot folds no supply change.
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
   start `6365528064` margin `-1076391936`, end `6389518336` margin
   `-1052401664`, endprobe `6390050816` margin `-1051869184`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS209 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS210 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS209 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS209 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE252 PRESENT settled carried at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS209,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH196 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE252 PRESENT settled carried at snapshot, carried). RELEASE253 PRESENT at snapshot, HANGSYNTH197 ABSENT at snapshot, STOCKSESS54 PRESENT at snapshot, PITGATE49 PRESENT settled at snapshot, PUSH308 ABSENT at snapshot
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS209 live `6425878528`, margin `-1016041472`;
  STATUS209 end `6399717376`, margin `-1042202624`;
  STATUS209 endprobe `6423674880`, margin `-1018245120`;
  STATUS208 live `6492712960`, margin `-949207040`;
  STATUS208 end `6492712960`, margin `-949207040`;
  STATUS208 endprobe `6472187904`, margin `-969732096`;
  STATUS207 live `6545960960`, margin `-895959040`;
  STATUS207 end `6545829888`, margin `-896090112`;
  STATUS207 endprobe `6522650624`, margin `-919269376`;
  STATUS206 live `6574546944`, margin `-867373056`;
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
  delta STATUS210-start vs STATUS209-start `-60350464`, STATUS210-end vs STATUS209-start `-36360192`, STATUS210-end vs STATUS209-end `-10199040`, STATUS210-end vs STATUS209-endprobe `-34156544`, STATUS210 within-lane end-vs-start `23990272`, STATUS209 within-lane end-vs-start `-26161152`, STATUS210-endprobe vs STATUS210-start `24522752`, STATUS210-endprobe vs STATUS210-end `532480`, STATUS210-endprobe vs STATUS209-start `-35827712`, STATUS210-endprobe vs STATUS209-endprobe `-33624064`.
  STATUS209 snapshot carried was 2026-12-12T12:38:57.889952+02:00 (end 2026-12-12T12:38:58.911617+02:00, endprobe 2026-12-12T12:39:12.542664+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS209 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS210 inventory start:
  `DF_FREE 6365528064`, margin `-1076391936` vs gate `7441920000` at 2026-12-12T12:42:03.301922+02:00
  snapshot (inventory log). `6365528064 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS209 start:
  `6365528064-6425878528=-60350464` free (delta token `-60350464`).
  Second snapshot at inventory end: `6389518336`, margin `-1052401664`
  at 2026-12-12T12:42:05.873801+02:00,
  delta vs start `23990272` (volatile within-lane, concurrent lanes),
  delta vs STATUS209 start `-36360192`, delta vs STATUS209 end `-10199040`, delta vs STATUS209 endprobe `-34156544`. STATUS209 within-lane carried:
  end vs start `-26161152`. Third reading endprobe: `6390050816`, margin `-1051869184`
  at 2026-12-12T12:42:12.382503+02:00 (endprobe log),
  delta vs start `24522752`, delta vs end `532480`, delta vs STATUS209 start `-35827712`, delta vs STATUS209 endprobe `-33624064` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS210
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS209→210 delta `-60350464` folds no growth claim;
  re-measure live before any build. Margin went from STATUS209 `-1016041472` to `-1076391936` — **watch gate `7441920000` prominently: FAIL at STATUS210 snapshot (start, end, endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6365528064+1366644356=7732172420 > 7441920000; start-form 6365528064+1366644356=7732172420 > 7441920000; end-form 6389518336+1366644356=7756162692 > 7441920000; endprobe-form 6390050816+1366644356=7756695172 > 7441920000; post-crossing margins `290252420` / `314242692` / `314775172`).
- RELEASE253/HANGSYNTH197/STOCKSESS54/PUSH308 siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  No commit landed since STATUS209 endprobe before snapshot (HEAD unchanged),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS210 snapshot
  2026-12-12T12:42:03.301922+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T12:42:05.873801+02:00): LIVE remaining
  `7.74` h to the fd10 20:26 crossing (`7:44` remaining, 27871 s),
  `7.75` h to the pack10 20:26 crossing (`7:44` remaining, 27885 s),
  `9.25` h to the 21:56 crossing (`9:14` remaining, 33286 s)
  today 2026-12-12 (+02:00) — brief-rounded `7.79` / `9.30` h carried form (STATUS209 trio tokens `7.79` / `7.80` / `9.30` / `7:47` / `9:17` / `28058` / `28072` / `33473`). STATUS209 carried remaining tokens:
  `7.79` / `7.80` / `9.30` / `7:47` / `9:17` / `28058` / `28072` / `33473` / `7.840` / `9.340` / `7.836` / `7.84` / `9.34` / `7.89` / `9.39` / `7:53` / `9:23` / `28399` / `28413` / `33814` / `7.932` / `9.436` / `7.936` / `7.93` / `9.44` / `7.96` / `7.97` / `9.47` / `7:57` / `7:58` / `9:28` / `28671` / `28685` / `34086` / `8.00` / `9.50` / `7:59` / `9:29` / `28784` / `28798` / `34199` / `8.06` / `9.56` / `8:03` / `9:33` / `29002` / `29016` / `34417` / `8.13` / `9.63` / `8.11` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`. At STATUS210 start remaining tokens: fd10 `27873` s, pack10 `27887` s, drivers2 `33288` s. At endprobe 2026-12-12T12:42:12.382503+02:00 remaining tokens: `27864` / `27878` / `33279` s, `7.74` / `9.24` h, `7:44` / `9:14`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE252 PRESENT settled carried at snapshot / RELEASE253 PRESENT at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE252-AUDIT.md` PRESENT settled carried at snapshot (29901 B, 152 lines, script `scripts/test-release252.py` PRESENT 14406 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE251-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 29863 B carried, script `scripts/test-release251.py` PRESENT at snapshot, logs count carried, tmp at snapshot, absent from HEAD-at-snapshot tree) folds none.
`RELEASE253-AUDIT.md` PRESENT at snapshot (audit PRESENT 30238 B, 152 lines, script PRESENT 14457 B at snapshot, logs count 0 at inventory snapshot (2 at endprobe), tmp ABSENT at snapshot (PRESENT in-flight at endprobe), absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH197-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0 at inventory snapshot (1 at endprobe), tmp ABSENT at snapshot (PRESENT in-flight at endprobe), absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH196-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 94108 B, 256 lines, script PRESENT 17982 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there) folds none.
`acpi/HANGSYNTH195-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 84644 B, 248 lines, script PRESENT 15725 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `Flash STOP unchanged` carried form there) folds none.
`STOCKSESS54-AUDIT.md` PRESENT at snapshot (audit PRESENT 17766 B, 240 lines, script PRESENT 11291 B at snapshot, logs count 4 at inventory snapshot (6 at endprobe), tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree; `SPEC-CURRENT` there, `STALE: 0` there) folds none.
`STOCKREADY55-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 7834 B, 103 lines, script PRESENT 6375 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STOCKREADY54-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11456 B, 164 lines, script PRESENT 11795 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PITGATE49-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 9621 B, 193 lines, script `scripts/test-pitgate49.py` PRESENT 8059 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY52-AUDIT.md` PRESENT at snapshot (audit PRESENT 11837 B, 140 lines, script `scripts/test-phoneready52.py` PRESENT 11637 B at snapshot, logs count 7 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY51-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11301 B, 133 lines, script `scripts/test-phoneready51.py` PRESENT 11524 B carried at snapshot, logs count 7 carried, `tmp/phase-phoneready51` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHONEREADY50-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 10892 B, 128 lines, script `scripts/test-phoneready50.py` PRESENT 10823 B carried at snapshot, logs count 7 carried, `tmp/phase-phoneready50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH193-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 73072 B, 232 lines, script `scripts/test-hangsynth193.py` PRESENT 13165 B carried at snapshot, logs count 5 carried, `tmp/phase-hangsynth193` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH191-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 58997 B, script PRESENT carried at snapshot, logs count 5 carried, `tmp/phase-hangsynth191` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC50-AUDIT.md` PRESENT settled carried at snapshot worktree (audit PRESENT 12692 B, script PRESENT 7564 B at snapshot, logs count 6 at inventory snapshot, `tmp/phase-photorec50` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC49-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12506 B, script PRESENT 7501 B at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC48-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12203 B, script PRESENT carried at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH308-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0 at inventory snapshot, tmp PRESENT in-flight at snapshot, absent from HEAD-at-snapshot tree; audit ABSENT (script ABSENT, logs count 0, tmp PRESENT) at endprobe) folds none.
`PUSH307-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 4614 B, 50 lines, script PRESENT 10620 B at snapshot, logs count 8 carried, `tmp/phase-push307` ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PUSH306-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 4533 B, script PRESENT 10592 B at snapshot, logs count 8 carried, `tmp/phase-push306` ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`STATUS209-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 64470 B, 500 lines, script PRESENT 20965 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STATUS208-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 59010 B, script PRESENT 19552 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD-at-snapshot tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script `scripts/test-assets249.py` PRESENT 30466 B carried at snapshot, logs count 10 carried, `tmp/phase-assets249` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`TMPIMAGE288-AUDIT.md` PRESENT at snapshot (audit PRESENT 20969 B, 326 lines, script `scripts/test-tmpimage288.py` PRESENT 4314 B carried at snapshot, logs count 6 carried, `tmp/phase-tmpimage288` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`TMPIMAGE285-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 21075 B, 325 lines, script `scripts/test-tmpimage285.py` PRESENT 4220 B carried at snapshot, logs count 6 carried, `tmp/phase-tmpimage285` ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, subject quoted C1) nor HEAD-at-endprobe (`675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE253 PRESENT at snapshot nor
RELEASE252 PRESENT settled carried at snapshot nor
HANGSYNTH197 ABSENT at snapshot nor HANGSYNTH196 PRESENT settled at snapshot nor PITGATE49 PRESENT settled at snapshot nor PHONEREADY52 PRESENT at snapshot nor PUSH308 ABSENT at snapshot nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status210.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `675777ac` + short token `675777a`
  + full SHA `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` as found, token form as found `675777ac` + HEAD-at-endprobe token `675777ac` — token form as found `675777ac` — + short token `675777a` + full SHA
  `675777aca4a5e95bbbb20a860ea43317ce3c2fcd` + parent-at-snapshot token `084b8602` — token form as found `084b8602` — + short token `084b860` (token form as found `084b8602`) + full SHA
  `084b8602c93b7afb3c05d294901737e15c15b150`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 1` / `UNCHANGED: 12`, remote snapshot tokens
  (`ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == snapshot HEAD `675777aca4a5e95bbbb20a860ea43317ce3c2fcd`, `0 0`; endprobe `ls-remote origin HEAD = 675777aca4a5e95bbbb20a860ea43317ce3c2fcd` == remote, equality verdict unchanged),
  disk tokens `6365528064` / `-1076391936` / `6390050816` / `-1051869184` / `24522752` / `-60350464` / `-36360192` / `-10199040` / `-34156544` / `532480` /
  `6425878528` / `-1016041472` / `6399717376` / `-1042202624` / `6423674880` / `-1018245120` / `-35827712` / `-33624064` / `6389518336` / `-1052401664` / `23990272` /
  `6492712960` / `-949207040` / `6472187904` / `-969732096` / `-20525056` /
  `6545960960` / `-895959040` / `6545829888` / `-896090112` / `6522650624` / `-919269376` / `-131072` /
  `6574546944` / `-867373056` / `6548172800` / `-893747200` / `6545723392` / `-896196608` /
  `6645444608` / `-796475392` / `6645022720` / `-796897280` / `6633721856` / `-808198144` /
  `6706421760` / `-735498240` /
  `6750117888` / `-691802112` / `6450642944` / `-991277056` / `6503727104` / `-938192896` /
  `6536937472` / `-904982528` / `6716620800` / `-725259200` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6365528064` / `7732172420` / `7756162692` / `7756695172` / `290252420` / `314242692` / `314775172` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `7.74` / `7.75` / `9.25` / `7:44` / `9:14` / `27871` / `27885` / `33286` / `27873` / `27887` / `33288` / `27864` / `27878` / `33279` / `9.24` /
  `7.79` / `7.80` / `9.30` / `7:47` / `9:17` / `28058` / `28072` / `33473` / `7.840` / `9.340` / `7.836` / `7.84` / `9.34` / `7.89` / `9.39` / `7:53` / `9:23` / `28399` / `28413` / `33814` / `7.932` / `9.436` / `7.936` / `7.93` / `9.44` / `7.96` / `7.97` / `9.47` / `7:57` / `7:58` / `9:28` / `28671` / `28685` / `34086` / `8.00` / `9.50` / `7:59` / `9:29` / `28784` / `28798` / `34199` / `8.06` / `9.56` / `8:03` / `9:33` / `29002` / `29016` / `34417` / `8.13` / `9.63` / `8.11` / `9.62` / `8:06` / `9:36` / `29203` / `29217` / `34618`,
  snapshot time `2026-12-12T12:42:03.301922+02:00` / `2026-12-12T12:42:05.873801+02:00` / `2026-12-12T12:42:12.382503+02:00` /
  `2026-12-12T12:38:57.889952+02:00` / `2026-12-12T12:38:58.911617+02:00` / `2026-12-12T12:39:12.542664+02:00`), named-source tokens per
  source file (STATUS209, RELEASE252 settled carried, RELEASE253 at snapshot,
  HANGSYNTH196 settled at snapshot, HANGSYNTH195 settled carried,
  HANGSYNTH193 settled carried, PITGATE49 settled at snapshot, PHONEREADY52 at snapshot, PHONEREADY51 settled carried,
  PHOTOREC50 settled carried, PHOTOREC49 settled carried, PHOTOREC48 settled carried,
  PUSH307 settled, STOCKSESS54 at snapshot,
  STOCK-READY, PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release252.py` PRESENT, `scripts/test-release253.py` PRESENT, `scripts/test-hangsynth196.py` PRESENT, `scripts/test-hangsynth195.py` PRESENT, `scripts/test-phoneready52.py` PRESENT, `scripts/test-push307.py` PRESENT, `scripts/test-stocksess54.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH308 present print only, HANGSYNTH197 present print only, STOCKSESS54 present print only, RELEASE253 present print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status210/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status210.py` rc0
  `RESULT PASS` (`logs/phase-status210-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status210.py --seed` rc1
  FAIL on flipped token (`logs/phase-status210-seed.log`).
- Cleanup: `tmp/phase-status210/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status210-pass-postclean.log`,
  `logs/phase-status210-cleanup.log`).
