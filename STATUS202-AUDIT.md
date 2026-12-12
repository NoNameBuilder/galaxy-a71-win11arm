# STATUS202-AUDIT — status delta since STATUS201 (report only)

Lane STATUS202. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status202/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status202-*.log`. Harness: `scripts/test-status202.py`.

**DISK-GATE FAIL (prominent)**: live free `6450642944` BELOW gate
`7441920000` by `991277056` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS201 start was `6503727104`
(margin `-938192896` there); STATUS202 start moved down within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status202-inventory.log`, snapshot
2026-12-12T12:13:45.017851+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T12:13:45.681036+02:00. Endprobe
`logs/phase-status202-endprobe.log` at
2026-12-12T12:13:55.346943+02:00 and endprobe2
`logs/phase-status202-endprobe2.log` at
2026-12-12T12:13:56.808638+02:00 (§Disk). STATUS201 snapshot carried was
2026-12-12T12:10:51.998525+02:00 (end 2026-12-12T12:10:52.915151+02:00,
endprobe 2026-12-12T12:11:06.153108+02:00, endprobe2
2026-12-12T12:11:06.699130+02:00),
live disk `6503727104` there. Concurrent siblings at freeze:

- HEAD at inventory snapshot was commit `5a9f9a653b970576cb4b732a6039686bdcc1090d`
  (full `5a9f9a653b970576cb4b732a6039686bdcc1090d`, HEADshort-as-found token `5a9f9a65`,
  short token `5a9f9a6` — token form as found `5a9f9a65`, plus
  STATUS201 HEAD-at-endprobe token `5a9f9a65` (token form as found `5a9f9a65`, plus
  brief-expected PUSH300 start `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6` — token form as found `5a9f9a65`) for PUSH300 —
  HEAD actual full as found governs));
  parent `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short
  token `7880475` — token form as found `78804753`). HEAD actual at endprobe/endprobe2
  (rev-parse, `logs/phase-status202-endprobe.log`,
  `logs/phase-status202-endprobe2.log`) is commit
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (full
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, HEADshort-as-found token `22f5a828`,
  short token `22f5a82` — token form as found `22f5a828`); parent
  `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token
  `5a9f9a6` — token form as found `5a9f9a65`). One commit landed since STATUS202 inventory,
  during this lane before endprobe.
  HEAD changed
  `5a9f9a653b970576cb4b732a6039686bdcc1090d` -> `22f5a8287764be60913a0e1199ef5286bfdf9cb9`
  (PUSH299 record landed `22f5a8287764be60913a0e1199ef5286bfdf9cb9` as its push299-record commit during lane, committed and pushed before endprobe, remote == new HEAD at endprobe see C1/C3; HEAD subject at snapshot
  `work: push298 record, status200, release199, health225, assets212, tmpimage200`,
  12 files changed, 2453 insertions(+); HEAD subject at endprobe
  `work: push299 record, status201, release200, health226, assets213, tmpimage201`;
  parent-at-snapshot subject
  `work: push297 record, status199, release198, health224, assets211, tmpimage199`,
  12 files changed, 2511 insertions(+)).
- `STATUS201-AUDIT.md` PRESENT settled at snapshot worktree (60023 B, 471 lines; script
  `scripts/test-status201.py` PRESENT 16672 B at snapshot worktree, absent from HEAD-at-snapshot bundle ls-tree,
  logs count 7,
  `tmp/phase-status201` ABSENT = lane cleaned; absent from HEAD tree at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d`; PRESENT in HEAD-at-endprobe tree via push299 bundle) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6503727104` start / `6503718912` end there.
- `RELEASE238-AUDIT.md` PRESENT at snapshot worktree (30060 B, 153 lines; script `scripts/test-release238.py` PRESENT 14700 B at snapshot worktree, logs count 5,
  `tmp/phase-release238` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (`PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there; folds no gate flip).
- `acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot worktree (57206 B, 230 lines; script `scripts/test-hangsynth187.py` PRESENT 12716 B at snapshot, logs count 6,
  `tmp/phase-hangsynth187` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT settled at snapshot (`READINESS-CHAIN: PASS-L5` there as found at snapshot; folds no gate flip).
- `STOCKREADY52-AUDIT.md` PRESENT at snapshot worktree (11370 B, 161 lines; script `scripts/test-stockready52.py` PRESENT 10365 B at snapshot worktree, logs count 6 at inventory snapshot,
  `tmp/phase-stockready52` ABSENT at snapshot; absent from HEAD-at-snapshot tree) —
  snapshot-or-absent PRESENT at snapshot (`RUNBOOK-CURRENT` there as found at snapshot; folds no gate flip).
- `PUSH300-AUDIT.md` ABSENT at snapshot (audit ABSENT at inventory snapshot, script `scripts/test-push300.py` ABSENT at snapshot, logs count 3 at inventory snapshot,
  `tmp/phase-push300` PRESENT at snapshot; absent from HEAD-at-snapshot tree; audit still ABSENT at endprobe/endprobe2, script PRESENT at post-endprobe recheck) —
  snapshot-or-absent ABSENT at snapshot (brief-expected start `5a9f9a653b970576cb4b732a6039686bdcc1090d` is snapshot HEAD token `5a9f9a65` at snapshot; HEAD actual governs via rev-parse; PUSH300 lane landed the push299-record HEAD `22f5a8287764be60913a0e1199ef5286bfdf9cb9` before endprobe, see C1/C3); folds no gate flip.
- `PUSH299-AUDIT.md` PRESENT at snapshot worktree (4650 B, 50 lines; script `scripts/test-push299.py` PRESENT 10600 B at snapshot, logs count 8,
  `tmp/phase-push299` ABSENT at snapshot; absent from HEAD-at-snapshot tree at snapshot HEAD; PRESENT in HEAD-at-endprobe tree via push299 bundle) —
  snapshot-or-absent PRESENT at snapshot, its record landed endprobe HEAD (see C1); folds no gate flip.
Completions after the snapshot are successor-lane rechecks, not folded,
except HEAD/remote values observed at endprobe/endprobe2 (C1/C3).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS201 claim → current evidence token → verdict)

| # | STATUS201 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD-at-endprobe short `5a9f9a6`, full `5a9f9a653b970576cb4b732a6039686bdcc1090d` (HEADshort-as-found token `5a9f9a65`, short token `5a9f9a6` — token form as found `5a9f9a65`); HEAD-at-snapshot `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475` — token form as found `78804753`); parent-at-endprobe `78804753edcc5090b748c4ad85ee2f88d1893a62` (`STATUS201-AUDIT.md` C1) | HEAD at inventory snapshot short `5a9f9a6`, full `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token form as found `5a9f9a65`, plus brief-expected PUSH300 start token `5a9f9a65` — token form as found `5a9f9a65`); HEAD actual at endprobe/endprobe2 short `22f5a82`, full `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (HEADshort-as-found token `22f5a828`, short token `22f5a82` — token form as found `22f5a828`, plus STATUS201 HEAD token `5a9f9a65` — token form as found `5a9f9a65`); parent-at-endprobe `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6` — token form as found `5a9f9a65`), parent-at-snapshot `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475` — token form as found `78804753`), grandparent `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6` — token form as found `1da7ca69`), ancestor `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0` — token form as found `e28abd0a`), ancestor `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6` — token form as found `1c025a60`), ancestor `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7` — token form as found `83b26d76`), ancestor `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a` — token form as found `052739ac`), ancestor `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07` — token form as found `2651c077`), ancestor `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`), ancestor `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed` — token form as found `c4c2eedf`), ancestor `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602` — token form as found `efb36023`), ancestor `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5` — token form as found `90108f5a`), ancestor `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91` — token form as found `02b8b911`), ancestor `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509` — token form as found `16845090`), ancestor `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`). One commit landed since STATUS202 inventory (during this lane before endprobe `5a9f9a653b970576cb4b732a6039686bdcc1090d` -> `22f5a8287764be60913a0e1199ef5286bfdf9cb9`; PUSH299 record landed `22f5a8287764be60913a0e1199ef5286bfdf9cb9`). HEAD-at-snapshot subject (quoted): `work: push298 record, status200, release199, health225, assets212, tmpimage200`, 12 files changed, 2453 insertions(+). HEAD-at-endprobe subject: `work: push299 record, status201, release200, health226, assets213, tmpimage201`. Parent-at-snapshot subject: `work: push297 record, status199, release198, health224, assets211, tmpimage199`, 12 files changed, 2511 insertions(+). Grandparent subject: `work: push296 record, status198, release197, health223, assets210, tmpimage198`, 12 files changed, 2713 insertions(+). `STATUS201-AUDIT.md` PRESENT settled at snapshot worktree absent HEAD-at-snapshot tree; `RELEASE238-AUDIT.md` PRESENT at snapshot; `acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot; `STOCKREADY52-AUDIT.md` PRESENT at snapshot worktree; `PUSH300-AUDIT.md` ABSENT at snapshot (audit still ABSENT at endprobe2); `PUSH299-AUDIT.md` PRESENT at snapshot worktree (PUSH299 landed endprobe HEAD token `22f5a828` — token form as found `22f5a828`, full as found governs). Living-doc blobs UNCHANGED at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS201-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); describe at snapshot `v0.1.0-alpha-302-g5a9f9a6`; describe at endprobe `v0.1.0-alpha-303-g22f5a82`; `v0.2.0-alpha-absent` (STATUS201 carried) | UNCHANGED |
| C3 | Remote equality at STATUS201 endprobe2: `git ls-remote origin HEAD = 78804753edcc5090b748c4ad85ee2f88d1893a62` == local HEAD `78804753edcc5090b748c4ad85ee2f88d1893a62` at STATUS201 inventory; local HEAD at STATUS201 endprobe2 `5a9f9a653b970576cb4b732a6039686bdcc1090d` ahead of remote `78804753edcc5090b748c4ad85ee2f88d1893a62`, `rev-list --left-right --count HEAD...origin/main = 1 0` there (transient) (`STATUS201-AUDIT.md` C3) | Equality holds at STATUS201 carried form and at STATUS202 inventory and endprobe: at inventory `ls-remote origin HEAD = 5a9f9a653b970576cb4b732a6039686bdcc1090d` == local HEAD full SHA `5a9f9a653b970576cb4b732a6039686bdcc1090d` at snapshot 2026-12-12T12:13:45.017851+02:00 (inventory log), `0 0`; at endprobe local HEAD had moved to `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (PUSH299 record landed during lane) and remote had already moved with it `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == local HEAD, revlist `0 0`; at endprobe2 2026-12-12T12:13:56.808638+02:00 (endprobe2 log) local HEAD still `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == remote `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, revlist `0 0` — equality verdict UNCHANGED per STATUS201 precedent (remote/host equality fact unchanged; HEAD and remote both moved once this lane before endprobe, see §Git). Brief-expected start `5a9f9a653b970576cb4b732a6039686bdcc1090d` is snapshot HEAD at snapshot token `5a9f9a65` and parent at endprobe; PUSH300 lane landed the push299 record before endprobe — no transient count folded. Any later push (a successor commit may land PUSH300 record and push `22f5a828` record) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS201-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE238 PRESENT at snapshot folds no photo; HANGSYNTH187 PRESENT settled at snapshot folds no photo; STOCKREADY52 PRESENT at snapshot worktree folds no photo (`RUNBOOK-CURRENT` there); PUSH300 ABSENT at snapshot folds no photo; PUSH299 PRESENT at snapshot worktree folds no photo; PHOTOREC46 PRESENT settled carried folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS201-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS201; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS201-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6503727104` margin `-938192896` vs gate `7441920000`, start `6503727104` end `6503718912`, within-lane `-8192`; **DISK-GATE FAIL** there (`STATUS201-AUDIT.md` C7) | STATUS202 live `6450642944` margin `-991277056` at 2026-12-12T12:13:45.017851+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6450642944` BELOW gate `7441920000` by `991277056`** — gate watch remains gate-FAIL, not margin-shrink. STATUS201 `6503727104` / `-938192896` start and `6503718912` / `-938201088` end carried; delta `-53084160` vs STATUS201 start (start-vs-end form). End `6450638848` margin `-991281152`, within-lane `-4096`. Endprobe `6434578432` margin `-1007341568` at 2026-12-12T12:13:55.346943+02:00 (endprobe log; §Disk), delta vs start `-16064512`, delta vs end `-16060416`, still below gate. Endprobe2 `6447140864` margin `-994779136` at 2026-12-12T12:13:56.808638+02:00 (endprobe2 log; §Disk), delta vs start `-3502080`, delta vs end `-3497984`, delta vs endprobe `12562432`, still below gate. ASSETS249 carried `6536937472` start / `-904982528` (§Disk). Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS202 snapshot/start, end, endprobe and endprobe2, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS201-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d` identical to STATUS201 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git), and same living-doc blobs at HEAD-at-endprobe `22f5a8287764be60913a0e1199ef5286bfdf9cb9`; TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS201 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE238 PRESENT at snapshot folds no flash GO; HANGSYNTH187 PRESENT settled at snapshot folds no flash GO; STOCKREADY52 PRESENT at snapshot worktree folds no flash GO; PUSH300 ABSENT at snapshot folds no flash GO; PUSH299 PRESENT at snapshot worktree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS201-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d` (no new bundle for PHONE-READY, §Git); RELEASE238 PRESENT at snapshot supplies no U-gap reopening; HANGSYNTH187 PRESENT settled at snapshot supplies no U-gap reopening; STOCKREADY52 PRESENT at snapshot worktree supplies no U-gap reopening; PUSH300 ABSENT at snapshot supplies no U-gap reopening; PUSH299 PRESENT at snapshot worktree supplies no U-gap reopening; PHOTOREC46 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS201-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE238 PRESENT at snapshot supplies none; HANGSYNTH187 PRESENT settled at snapshot supplies none; STOCKREADY52 PRESENT at snapshot worktree supplies none; PUSH300 ABSENT at snapshot supplies none; PUSH299 PRESENT at snapshot worktree supplies none; PHOTOREC46 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE237-AUDIT.md` sibling snapshot-or-absent in STATUS201 was `RELEASE236-AUDIT.md` PRESENT at snapshot in STATUS201 (§Git form carried) (`STATUS201-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE238-AUDIT.md` PRESENT at snapshot (30060 B, 153 lines, script `scripts/test-release238.py` PRESENT 14700 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE237-AUDIT.md` PRESENT settled carried at snapshot folds none (29863 B, 153 lines, script PRESENT, absent from HEAD-at-snapshot tree). `acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot folds none. `STOCKREADY52-AUDIT.md` PRESENT at snapshot worktree folds none. `PUSH300-AUDIT.md` ABSENT at snapshot folds none. `PUSH299-AUDIT.md` PRESENT at snapshot worktree folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS201-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS201 carried + live readlink this lane). No fetch verdict since STATUS201 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS201-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot (187 PRESENT settled at snapshot), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE238 PRESENT at snapshot. RELEASE238 PRESENT at snapshot folds no chain flip; HANGSYNTH187 PRESENT settled at snapshot folds no chain flip; STOCKREADY52 PRESENT at snapshot worktree folds no chain flip; PUSH300 ABSENT at snapshot folds no chain flip; PUSH299 PRESENT at snapshot worktree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS201 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS201) stands; RELEASE238 PRESENT at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH187 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE238 PRESENT at snapshot,
HANGSYNTH187 PRESENT settled at snapshot, STOCKREADY52 PRESENT at snapshot worktree, PUSH300 ABSENT at snapshot, PUSH299 PRESENT at snapshot worktree
fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS201 snapshot (2026-12-12T12:10:51.998525+02:00, HEAD endprobe2 `5a9f9a653b970576cb4b732a6039686bdcc1090d`):
`STATUS201-AUDIT.md` PRESENT settled at snapshot worktree (60023 B, 471 lines; script PRESENT 16672 B worktree absent HEAD-at-snapshot, logs count 7, tmp ABSENT;
absent HEAD-at-snapshot tree at snapshot HEAD; PRESENT in HEAD-at-endprobe tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6503727104` start / `6503718912` end there);
`RELEASE238-AUDIT.md` PRESENT at snapshot (30060 B, 153 lines; script PRESENT 14700 B, logs count 5, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE237-AUDIT.md` PRESENT settled carried at snapshot (29863 B, 153 lines; script PRESENT carried, logs count 6 carried, tmp ABSENT;
absent from HEAD-at-snapshot tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 57206 B, 230 lines, script PRESENT 12716 B, logs count 6, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`acpi/HANGSYNTH186-AUDIT.md` PRESENT settled carried at snapshot (68940 B, 259 lines; script PRESENT carried, logs count 6 carried, tmp ABSENT;
absent from HEAD-at-snapshot tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKREADY52-AUDIT.md` PRESENT at snapshot worktree (11370 B, 161 lines; script PRESENT 10365 B, logs count 6 at inventory snapshot, tmp ABSENT at snapshot;
absent from HEAD-at-snapshot tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`STOCKREADY51-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11025 B, 155 lines, script PRESENT carried, logs count carried, tmp ABSENT carried;
absent from HEAD-at-snapshot tree; folds no gate flip);
`PITGATE45-AUDIT.md` PRESENT settled carried (9941 B, 198 lines; script PRESENT carried, tmp ABSENT carried; `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PUSH300-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at inventory snapshot, logs count 3 at inventory snapshot, tmp PRESENT;
absent from HEAD-at-snapshot tree; audit still ABSENT at endprobe2; folds no gate flip);
`PUSH299-AUDIT.md` PRESENT at snapshot worktree (4650 B, 50 lines; script PRESENT 10600 B, logs count 8, tmp ABSENT;
absent from HEAD-at-snapshot tree at snapshot, its record landed in endprobe HEAD `22f5a8287764be60913a0e1199ef5286bfdf9cb9`; folds no gate flip);
`PUSH298-AUDIT.md` PRESENT in HEAD tree at snapshot (4514 B, 50 lines; script PRESENT carried, PRESENT in HEAD tree; folds no gate flip);
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (46357 B, 481 lines; script PRESENT 30466 B carried, logs count 10 carried, tmp ABSENT carried;
absent from HEAD-at-snapshot tree; disk `6536937472` start there; folds no gate flip).
HEAD moved since STATUS201 endprobe2 (`5a9f9a653b970576cb4b732a6039686bdcc1090d` -> `22f5a8287764be60913a0e1199ef5286bfdf9cb9` during lane before endprobe, PUSH299 record landed `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, C1 CHANGED),
remote value had moved with it at endprobe/endprobe2 (remote `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == local endprobe `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, `0 0` at inventory (`5a9f9a65` form) and at endprobe/endprobe2 (`22f5a828` form); C3 verdict UNCHANGED),
and the disk value moved among STATUS201 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE238 folds none; HANGSYNTH187-settled folds none; STOCKREADY52-worktree folds none; PUSH300-absent folds none; PUSH299-worktree folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `22f5a8287764be60913a0e1199ef5286bfdf9cb9` (token `22f5a828`, short token `22f5a82`, subject `work: push299 record, status201, release200, health226, assets213, tmpimage201`); `5a9f9a653b970576cb4b732a6039686bdcc1090d` (token `5a9f9a65`, short token `5a9f9a6`, subject `work: push298 record, status200, release199, health225, assets212, tmpimage200`); `78804753edcc5090b748c4ad85ee2f88d1893a62` (token `78804753`, short token `7880475`, subject `work: push297 record, status199, release198, health224, assets211, tmpimage199`); `1da7ca692e6807399931b205906b8fea4625cb73` (token `1da7ca69`, short token `1da7ca6`, subject `work: push296 record, status198, release197, health223, assets210, tmpimage198`); `e28abd0a2b9e58a7cf0b262728c19a219999fe2e` (token `e28abd0a`, short token `e28abd0`, subject `work: push295 record, status197, release196, health222, assets209, tmpimage197`); `1c025a60d27608f4427fccb4072dd4f9fe483401` (token `1c025a60`, short token `1c025a6`, subject `work: push294 record, status196, release195, health221, assets208, tmpimage196`); `83b26d76eb5294a1666d985582b7bcd3c1f9f8b2` (token `83b26d76`, short token `83b26d7`, subject `work: push293 record, status195, release194, health220, assets207, tmpimage195`); `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a`, subject `work: push292 record, status194, release193, health219, assets206, tmpimage194`); `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07`, subject `work: push291 record, status193, release192, health218, assets205, tmpimage193`); `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`); `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed`, subject `work: push289 record, status191, release190, health216, assets203, tmpimage191`); `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602`, subject `work: push288 record, status191, release189, health215, assets202, tmpimage190`); `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5`, subject `work: push287 record, status190, release188, health214, assets201, tmpimage189`); `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91`, subject `work: push286 record, status189, release187, health213, assets200, tmpimage188`); `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509`, subject `work: push285 record, status188, release186, health212, assets199, tmpimage187`); `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2`, subject `work: push284 record, status187, release185, health211, assets198, tmpimage186`).
  HEAD-at-snapshot subject (quoted verbatim from `git log`):
  `work: push298 record, status200, release199, health225, assets212, tmpimage200`.
  Bundle = ASSETS212/HEALTH225/PUSH298/RELEASE199/STATUS200/TMPIMAGE200 audits + scripts (12 files changed, 2453 insertions(+))
  (inventory `show --stat` at snapshot HEAD; `STATUS201-AUDIT.md` absent HEAD-at-snapshot tree).
  HEAD-at-endprobe subject:
  `work: push299 record, status201, release200, health226, assets213, tmpimage201`.
  Parent-at-snapshot bundle = ASSETS211/HEALTH224/PUSH297/RELEASE198/STATUS199/TMPIMAGE199 audits + scripts (12 files changed, 2511 insertions(+)) (inventory log).
  `RELEASE238-AUDIT.md` /
  `acpi/HANGSYNTH187-AUDIT.md` /
  `STOCKREADY52-AUDIT.md` /
  `PUSH300-AUDIT.md` /
  `PUSH299-AUDIT.md` /
  `PUSH298-AUDIT.md` /
  `STATUS201-AUDIT.md` /
  `STATUS202-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD-at-snapshot bundle; PUSH298/STATUS200 ARE in HEAD-at-snapshot tree via snapshot bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD-at-snapshot, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD-at-snapshot `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD-at-snapshot `1953befa…`, C1).
  STATUS201 headline HEAD was `5a9f9a653b970576cb4b732a6039686bdcc1090d`
  — HEAD moved since (C1 CHANGED). PUSH299 audit PRESENT at snapshot worktree, its record landed endprobe HEAD — PUSH299 landed endprobe HEAD token `22f5a828` for `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, token form as found `22f5a828`, brief-expected full `5a9f9a653b970576cb4b732a6039686bdcc1090d` is snapshot HEAD (PUSH300 start expected); HEAD at inventory snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d` token `5a9f9a65`, HEAD at endprobe/endprobe2 `22f5a8287764be60913a0e1199ef5286bfdf9cb9` token `22f5a828`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory, endprobe and endprobe2: at inventory `ls-remote origin HEAD = 5a9f9a653b970576cb4b732a6039686bdcc1090d`
  == local HEAD full SHA `5a9f9a653b970576cb4b732a6039686bdcc1090d` (inventory log,
  `rev-list HEAD...origin/main` = `0 0`); at endprobe local HEAD `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == remote `22f5a8287764be60913a0e1199ef5286bfdf9cb9` revlist `0 0` (endprobe log, equality, not transient); at endprobe2 local HEAD still `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == remote `22f5a8287764be60913a0e1199ef5286bfdf9cb9` revlist `0 0` (endprobe2 log, equality; §Delta C3 UNCHANGED equality verdict at actual HEAD tokens `5a9f9a65`/`22f5a828`;
  remote value had moved with HEAD at endprobe2).
- STATUS201 sibling snapshot-or-absent PRESENT settled at snapshot worktree:
  `STATUS201-AUDIT.md` PRESENT at snapshot (60023 B, 471 lines; script `scripts/test-status201.py` PRESENT 16672 B at snapshot worktree absent HEAD-at-snapshot bundle ls-tree;
  `logs/phase-status201-*` count 7 at snapshot;
  `tmp/phase-status201` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`; PRESENT in HEAD-at-endprobe tree) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6503727104` start there. Folds no gate flip.
- RELEASE238 sibling snapshot-or-absent PRESENT at snapshot:
  `RELEASE238-AUDIT.md` PRESENT at snapshot (30060 B, 153 lines; script `scripts/test-release238.py` PRESENT 14700 B at snapshot;
  `logs/phase-release238-*` count 5 at snapshot;
  `tmp/phase-release238` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH187 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH187-AUDIT.md` PRESENT at inventory snapshot (57206 B, 230 lines; script `scripts/test-hangsynth187.py` PRESENT 12716 B at snapshot;
  `logs/phase-hangsynth187-*` count 6 at snapshot;
  `tmp/phase-hangsynth187` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH186 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH186-AUDIT.md` PRESENT at snapshot (68940 B, 259 lines; script PRESENT carried at snapshot;
  `logs/phase-hangsynth186-*` count 6 at snapshot;
  `tmp/phase-hangsynth186` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- STOCKREADY52 sibling snapshot-or-absent PRESENT at snapshot worktree:
  `STOCKREADY52-AUDIT.md` PRESENT at snapshot (11370 B, 161 lines; script `scripts/test-stockready52.py` PRESENT 10365 B at snapshot;
  `logs/phase-stockready52-*` count 6 at inventory snapshot;
  `tmp/phase-stockready52` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- STOCKREADY51 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `STOCKREADY51-AUDIT.md` PRESENT at snapshot (11025 B, 155 lines; script PRESENT carried at snapshot;
  `logs/phase-stockready51-*` count carried at snapshot;
  `tmp/phase-stockready51` ABSENT carried at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — `RUNBOOK-CURRENT` there as found. Folds no gate flip.
- PHOTOREC47 sibling snapshot-or-absent PRESENT at snapshot worktree:
  `PHOTOREC47-AUDIT.md` PRESENT at snapshot (12540 B, 141 lines; script `scripts/test-photorec47.py` PRESENT carried at snapshot;
  `logs/phase-photorec47-*` count 6 at snapshot;
  `tmp/phase-photorec47` ABSENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PUSH300 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH300-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push300.py` ABSENT at snapshot;
  `logs/phase-push300-*` count 3 at inventory snapshot;
  `tmp/phase-push300` PRESENT at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`; audit still ABSENT at endprobe2, script PRESENT at post-endprobe recheck) — HEAD actual governs via rev-parse (`5a9f9a653b970576cb4b732a6039686bdcc1090d` token `5a9f9a65` at snapshot, `22f5a8287764be60913a0e1199ef5286bfdf9cb9` token `22f5a828` at endprobe; PUSH300 lane committed+pushed the push299 record). Folds no gate flip.
- PUSH299 sibling snapshot-or-absent PRESENT at snapshot worktree, its record landed in endprobe HEAD:
  `PUSH299-AUDIT.md` PRESENT at snapshot worktree (4650 B, 50 lines; script PRESENT 10600 B, logs count 8, tmp ABSENT;
  absent from HEAD-at-snapshot tree; PRESENT in HEAD-at-endprobe tree) — PUSH299 landed endprobe HEAD token `22f5a828` (its record commit is `22f5a8287764be60913a0e1199ef5286bfdf9cb9`, subject quoted C1). Supplies no gate flip.
- ASSETS249 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `ASSETS249-AUDIT.md` PRESENT at snapshot (46357 B, 481 lines; script `scripts/test-assets249.py` PRESENT 30466 B carried at snapshot;
  `logs/phase-assets249-*` count 10 carried at snapshot;
  `tmp/phase-assets249` ABSENT carried at snapshot; absent from HEAD-at-snapshot
  tree at HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`) — disk `6536937472` start / `6483742720` end / `6479499264` endprobe there, gate FAIL there. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md` at snapshot)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS201). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md` at snapshot)
  — YES @HEAD GUIDE44 form (same blob as STATUS201). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md` at snapshot). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d`.
  `git ls-tree HEAD TEST-GUIDE.md` at snapshot
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS201 HEAD-at-endprobe). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD-at-snapshot `5a9f9a653b970576cb4b732a6039686bdcc1090d`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md` at snapshot), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS201 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS201. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS201 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS48/DEVSESS49 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `5a9f9a65` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE238 PRESENT at snapshot folds no photo; HANGSYNTH187 PRESENT settled at snapshot folds no photo; STOCKREADY52 PRESENT at snapshot worktree folds no photo; PUSH300 ABSENT at snapshot folds no photo; PUSH299 PRESENT at snapshot worktree folds no photo; PHOTOREC46 PRESENT settled carried folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE238/HANGSYNTH187-settled/STOCKREADY52-worktree/PUSH300-absent/PUSH299-worktree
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
   invented this lane. RELEASE238 PIT 389B rc2 there folds no dump; HANGSYNTH187 PRESENT settled at snapshot folds no dump; STOCKREADY52 PRESENT at snapshot worktree folds no dump; PUSH300 ABSENT at snapshot folds no dump; PITGATE45 PRESENT settled carried folds no dump (`Flash STOP unchanged` there).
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
   RELEASE238 PRESENT at snapshot folds no supply change; HANGSYNTH187 PRESENT settled at snapshot folds no supply change; STOCKREADY52 PRESENT at snapshot worktree folds no supply change; PUSH300 ABSENT at snapshot folds no supply change; PUSH299 PRESENT at snapshot worktree folds no supply change.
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
   `7441920000` at snapshot start, end, endprobe and endprobe2 (C7/§Disk, `DISK-GATE FAIL`):
   start `6450642944` margin `-991277056`, end `6450638848` margin
   `-991281152`, endprobe `6434578432` margin `-1007341568`, endprobe2
   `6447140864` margin `-994779136`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS201 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS202 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS201 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS201 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE238 PRESENT at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS201,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH187 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH186 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE238 PRESENT at snapshot, carried). RELEASE238 PRESENT at snapshot, HANGSYNTH187 PRESENT settled at snapshot, STOCKREADY52 PRESENT at snapshot worktree, PUSH300 ABSENT at snapshot, PUSH299 PRESENT at snapshot worktree
fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS201 live `6503727104`, margin `-938192896`;
  STATUS201 end `6503718912`, margin `-938201088`;
  STATUS201 endprobe `6485250048`, margin `-956669952`;
  STATUS201 endprobe2 `6497648640`, margin `-944271360`;
  STATUS200 live `6550003712`, margin `-891916288`;
  ASSETS249 live `6536937472`, margin `-904982528`;
  gate `7441920000`.
  delta STATUS202-start vs STATUS201-start `-53084160`, STATUS202-end vs STATUS201-start `-53088256`, STATUS202-end vs STATUS201-end `-53080064`, STATUS202 within-lane end-vs-start `-4096`, STATUS201 within-lane end-vs-start `-8192`.
  STATUS201 snapshot carried was 2026-12-12T12:10:51.998525+02:00 (end 2026-12-12T12:10:52.915151+02:00, endprobe 2026-12-12T12:11:06.153108+02:00, endprobe2 2026-12-12T12:11:06.699130+02:00; STATUS199 post-crossing margin carried `912529028` start-form).
  (older carried values via STATUS201 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS202 inventory start:
  `DF_FREE 6450642944`, margin `-991277056` vs gate `7441920000` at 2026-12-12T12:13:45.017851+02:00
  snapshot (inventory log). `6450642944 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS201 start:
  `6450642944-6503727104=-53084160` free (delta token `-53084160`).
  Second snapshot at inventory end: `6450638848`, margin `-991281152`
  at 2026-12-12T12:13:45.681036+02:00,
  delta vs start `-4096` (volatile within-lane, concurrent lanes),
  delta vs STATUS201 start `-53088256`, delta vs STATUS201 end `-53080064`. STATUS201 within-lane carried:
  end vs start `-8192`. Third reading endprobe: `6434578432`, margin `-1007341568`
  at 2026-12-12T12:13:55.346943+02:00 (endprobe log),
  delta vs start `-16064512`, delta vs end `-16060416`, delta vs STATUS201 start `-69148672` — still FAIL, same volatile band. Fourth reading endprobe2: `6447140864`, margin `-994779136`
  at 2026-12-12T12:13:56.808638+02:00 (endprobe2 log),
  delta vs start `-3502080`, delta vs end `-3497984`, delta vs endprobe `12562432`, delta vs STATUS201 start `-56586240` — still FAIL.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS202
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS201→202 delta `-53084160` folds no growth claim;
  re-measure live before any build. Margin went from STATUS201 `-938192896` to `-991277056` — **watch gate `7441920000` prominently: FAIL at STATUS202 snapshot (start, end, endprobe and endprobe2 all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6450642944+1366644356=7817287300 > 7441920000; start-form 6450642944+1366644356=7817287300 > 7441920000; end-form 6450638848+1366644356=7817283204 > 7441920000; endprobe-form 6434578432+1366644356=7801222788 > 7441920000; endprobe2-form 6447140864+1366644356=7813785220 > 7441920000; post-crossing margins `375367300` / `375363204` / `359302788` / `371865220`).
- RELEASE238/HANGSYNTH187-settled/STOCKREADY52-worktree/PUSH300-absent siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed since STATUS202 inventory (`5a9f9a653b970576cb4b732a6039686bdcc1090d` -> `22f5a8287764be60913a0e1199ef5286bfdf9cb9` during lane before endprobe),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS202 snapshot
  2026-12-12T12:13:45.017851+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T12:13:45.017851+02:00): LIVE remaining
  `8.21` h to the fd10 20:26 crossing (`8:12` remaining, 29571 s),
  `8.22` h to the pack10 20:26 crossing (`8:13` remaining, 29585 s),
  `9.72` h to the 21:56 crossing (`9:43` remaining, 34986 s)
  today 2026-12-12 (+02:00) — brief-rounded `8.25` / `9.76` h carried form (TMPIMAGE276). STATUS201 carried remaining tokens:
  `8.26` / `8.27` / `9.77` / `8:15` / `9:45` / `29744` / `29758` / `35159` / `8.3` / `9.8`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE238 PRESENT at snapshot / RELEASE237 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE238-AUDIT.md` PRESENT at snapshot (30060 B, 153 lines, script `scripts/test-release238.py` PRESENT 14700 B at snapshot, logs count 5 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE237-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 29863 B, script PRESENT carried at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH187-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 57206 B, script PRESENT 12716 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`acpi/HANGSYNTH186-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 68940 B, script PRESENT carried at snapshot, logs count 6 carried, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STOCKREADY52-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 11370 B, script PRESENT 10365 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`STOCKREADY51-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 11025 B, script PRESENT carried at snapshot, logs count carried, tmp ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC47-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 12540 B, script PRESENT carried at snapshot, logs count 6 at snapshot, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`PHOTOREC46-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12891 B, script PRESENT carried at snapshot, logs count carried, tmp ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`PITGATE45-AUDIT.md` PRESENT settled carried (audit PRESENT 9941 B, script PRESENT carried, tmp ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
`PUSH300-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at inventory snapshot, logs count 3 at inventory snapshot, tmp PRESENT, absent from HEAD-at-snapshot tree; audit still ABSENT at endprobe2) folds none.
`PUSH299-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 4650 B, script PRESENT 10600 B at snapshot, logs count 8, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree, its record landed in endprobe HEAD) folds none.
`STATUS201-AUDIT.md` PRESENT settled at snapshot worktree (audit PRESENT 60023 B, script PRESENT 16672 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD-at-snapshot tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script PRESENT 30466 B carried at snapshot, logs count 10 carried, tmp ABSENT carried, absent from HEAD-at-snapshot tree) folds none.
Neither HEAD-at-snapshot (`5a9f9a653b970576cb4b732a6039686bdcc1090d`, subject quoted C1) nor HEAD-at-endprobe (`22f5a8287764be60913a0e1199ef5286bfdf9cb9`, subject quoted C1) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE238 PRESENT at snapshot nor
RELEASE237 PRESENT settled carried at snapshot nor
HANGSYNTH187 PRESENT settled at snapshot nor STOCKREADY52 PRESENT at snapshot worktree nor PUSH300 ABSENT at snapshot nor PUSH299 PRESENT at snapshot worktree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status202.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD-at-snapshot token `5a9f9a65` + short token `5a9f9a6`
  + full SHA `5a9f9a653b970576cb4b732a6039686bdcc1090d` as found, token form as found `5a9f9a65` + HEAD-at-endprobe token `22f5a828` — token form as found `22f5a828` — + short token `22f5a82` + full SHA
  `22f5a8287764be60913a0e1199ef5286bfdf9cb9` + parent token `78804753` — token form as found `78804753` — + short token `7880475` (token form as found `78804753`) + full SHA
  `78804753edcc5090b748c4ad85ee2f88d1893a62`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot tokens
  (`ls-remote origin HEAD = 5a9f9a653b970576cb4b732a6039686bdcc1090d` == snapshot HEAD `5a9f9a653b970576cb4b732a6039686bdcc1090d`, `0 0`; endprobe `22f5a8287764be60913a0e1199ef5286bfdf9cb9` == remote, equality verdict unchanged),
  disk tokens `6450642944` / `-991277056` / `6450638848` / `-991281152` / `6434578432` / `-1007341568` / `6447140864` / `-994779136` / `-4096` / `-16064512` / `-16060416` / `-3502080` / `-3497984` / `12562432` / `-53084160` / `-53088256` / `-53080064` / `-69148672` / `-56586240` / `6503727104` / `-938192896` / `6503718912` / `-938201088` / `6485250048` / `-956669952` / `6497648640` / `-944271360` / `-8192` / `6536937472` / `-904982528` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6450642944` / `7817287300` / `7817283204` / `7801222788` / `7813785220` / `375367300` / `375363204` / `359302788` / `371865220` / `912529028` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `8.21` / `8.22` / `9.72` / `8:12` / `8:13` / `9:43` / `29571` / `29585` / `34986` / `8.25` / `9.76` / `8.26` / `8.27` / `9.77` / `8:15` / `9:45` / `29744` / `29758` / `35159`,
  snapshot time `2026-12-12T12:13:45.017851+02:00` / `2026-12-12T12:13:45.681036+02:00` / `2026-12-12T12:13:55.346943+02:00` / `2026-12-12T12:13:56.808638+02:00` / `2026-12-12T12:10:51.998525+02:00` / `2026-12-12T12:10:52.915151+02:00` / `2026-12-12T12:11:06.153108+02:00` / `2026-12-12T12:11:06.699130+02:00`), named-source tokens per
  source file (STATUS201, RELEASE238, RELEASE237 settled carried, HANGSYNTH187 settled, HANGSYNTH186 settled carried, STOCKREADY52 worktree, STOCKREADY51 settled carried, PHOTOREC47 worktree, PHOTOREC46 settled carried, DEVSESS48 settled carried, PITGATE45 settled carried, PUSH299 worktree, PUSH298 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-release237.py` PRESENT, `scripts/test-hangsynth186.py` PRESENT, `scripts/test-photorec46.py` PRESENT, `scripts/test-push298.py` PRESENT, `scripts/test-devsess48.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (PUSH300 absent audit print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status202/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status202.py` rc0
  `RESULT PASS` (`logs/phase-status202-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status202.py --seed` rc1
  FAIL on flipped token (`logs/phase-status202-seed.log`).
- Cleanup: `tmp/phase-status202/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status202-pass-postclean.log`,
  `logs/phase-status202-cleanup.log`).
