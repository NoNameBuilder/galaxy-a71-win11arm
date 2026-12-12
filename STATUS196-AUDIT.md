# STATUS196-AUDIT — status delta since STATUS195 (report only)

Lane STATUS196. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status196/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status196-*.log`. Harness: `scripts/test-status196.py`.

**DISK-GATE FAIL (prominent)**: live free `7029686272` BELOW gate
`7441920000` by `412233728` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS195 start was `7026036736`
(margin `-415883264` there); STATUS196 start moved within the
volatile band but remains below gate.

Inventory snapshot `logs/phase-status196-inventory.log`, snapshot
2026-12-12T10:53:10.816501+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T10:53:11.378859+02:00. Endprobe
`logs/phase-status196-endprobe.log` at
2026-12-12T10:53:42.985869+02:00 (§Disk). STATUS195 snapshot carried was
2026-12-12T10:49:59.142630+02:00 (end 2026-12-12T10:49:59.953611+02:00,
endprobe 2026-12-12T10:50:04.194508+02:00),
live disk `7026036736` there. Concurrent siblings at freeze:

- HEAD is commit `052739acc5e0033be362b0cd9f55ceedf240a307` (full
  `052739acc5e0033be362b0cd9f55ceedf240a307`, HEADshort-as-found token `052739ac`,
  short token `052739a` — token form as found `052739ac`, plus
  STATUS195 HEAD token `2651c077` (token form as found `2651c077`, plus
  brief-expected PUSH293 start `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07` — token form as found `2651c077`) for PUSH293 —
  HEAD actual full as found governs));
  parent `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short
  token `2651c07` — token form as found `2651c077`). One commit landed
  since STATUS195 freeze: HEAD changed
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b` → `052739acc5e0033be362b0cd9f55ceedf240a307`
  (PUSH292 record landed `052739acc5e0033be362b0cd9f55ceedf240a307` as its push292-record commit via PUSH292; PUSH292 push of `052739acc5e0033be362b0cd9f55ceedf240a307` completed before inventory snapshot, see C3; HEAD subject
  `work: push292 record, status194, release193, health219, assets206, tmpimage194`,
  12 files changed, 2381 insertions(+); parent subject
  `work: push291 record, status193, release192, health218, assets205, tmpimage193`,
  12 files changed, 2346 insertions(+)).
- `STATUS195-AUDIT.md` PRESENT at snapshot worktree (60133 B, 489 lines; script
  `scripts/test-status195.py` PRESENT 17174 B at snapshot worktree, absent from HEAD bundle ls-tree,
  logs count 6,
  `tmp/phase-status195` ABSENT = lane cleaned; absent from HEAD tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7026036736` start / `7025987584` end there.
- `RELEASE228-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script `scripts/test-release228.py` PRESENT 14411 B at snapshot, logs count 0 at inventory snapshot,
  `tmp/phase-release228` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT in-flight at snapshot (successor may land after snapshot, not folded); folds no gate flip.
- `RELEASE227-AUDIT.md` PRESENT settled at snapshot (29531 B, 150 lines; script `scripts/test-release227.py` PRESENT 14404 B at snapshot, logs count 6 at inventory snapshot,
  `tmp/phase-release227` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot; PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there; HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` at snapshot governs via rev-parse; brief-expected PUSH293 start `2651c077c5e64a976ab8f81b47167e13b2d0c94b` is parent token `2651c077`); folds no gate flip.
- `acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 80299 B, 257 lines at inventory snapshot, script `scripts/test-hangsynth180.py` PRESENT 17795 B at snapshot, logs count 6,
  `tmp/phase-hangsynth180` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`READINESS-CHAIN: PASS-L5` there as found at snapshot; was in-flight at STATUS195 snapshot, settled by STATUS196 snapshot); folds no gate flip.
- `PHONEREADY47-AUDIT.md` PRESENT settled at snapshot (11938 B, 142 lines; script `scripts/test-phoneready47.py` PRESENT 11503 B at snapshot, logs count 7,
  `tmp/phase-phoneready47` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`PHOTO-CURRENT` there as found at snapshot; `SPEC-CURRENT` there; HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b` token `2651c077` carried form there; no gate flip); folds no gate flip.
- `PUSH293-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script `scripts/test-push293.py` ABSENT at snapshot, logs count 3 at inventory snapshot,
  `tmp/phase-push293` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT in-flight at snapshot (brief-expected start `2651c077c5e64a976ab8f81b47167e13b2d0c94b` is parent token `2651c077` at snapshot; HEAD actual `052739acc5e0033be362b0cd9f55ceedf240a307` governs via rev-parse; PUSH293 may land/settle after snapshot, successor-lane recheck, not folded); folds no gate flip.
- `PUSH292-AUDIT.md` PRESENT in HEAD tree, its record landed in HEAD (`052739acc5e0033be362b0cd9f55ceedf240a307`, blob `4406a6f28c11611f77460739b5f35384531a8c7f`); `PUSH291-AUDIT.md` PRESENT in HEAD tree, its record landed in parent of HEAD (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS195 claim → current evidence token → verdict)

| # | STATUS195 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `2651c07`, full `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (HEADshort-as-found token `2651c077`, short token `2651c07` — token form as found `2651c077`); parent `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`) (`STATUS195-AUDIT.md` C1) | HEAD short `052739a`, full `052739acc5e0033be362b0cd9f55ceedf240a307` (HEADshort-as-found token `052739ac`, short token `052739a` — token form as found `052739ac`, plus STATUS195 HEAD token `2651c077`, token form as found `2651c077`, plus brief-expected PUSH293 start `2651c077c5e64a976ab8f81b47167e13b2d0c94b` token `2651c077` — token form as found `2651c077`); parent `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07` — token form as found `2651c077`), grandparent `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`), ancestor `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed` — token form as found `c4c2eedf`), ancestor `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602` — token form as found `efb36023`), ancestor `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5` — token form as found `90108f5a`), ancestor `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91` — token form as found `02b8b911`), ancestor `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509` — token form as found `16845090`), ancestor `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`), ancestor `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c` — token form as found `a054e7cb`), ancestor `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3` — token form as found `e49d1e39`), ancestor `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183` — token form as found `50521830`). One commit landed since STATUS195 freeze (HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b` → `052739acc5e0033be362b0cd9f55ceedf240a307`; PUSH292 record landed `052739acc5e0033be362b0cd9f55ceedf240a307` via PUSH292). HEAD subject (quoted): `work: push292 record, status194, release193, health219, assets206, tmpimage194`, 12 files changed, 2381 insertions(+). Parent subject: `work: push291 record, status193, release192, health218, assets205, tmpimage193`, 12 files changed, 2346 insertions(+). Grandparent subject: `work: push290 record, status192, release191, health217, assets204, tmpimage192`, 12 files changed, 2337 insertions(+). `STATUS195-AUDIT.md` PRESENT at snapshot worktree absent HEAD tree; `RELEASE228-AUDIT.md` ABSENT in-flight at snapshot; `RELEASE227-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot; `PHONEREADY47-AUDIT.md` PRESENT settled at snapshot; `PUSH293-AUDIT.md` ABSENT in-flight at snapshot; `PUSH292-AUDIT.md` PRESENT in HEAD tree (PUSH292 landed HEAD token `052739ac` — token form as found `052739ac`, full as found governs, via PUSH292 commit); `PUSH291-AUDIT.md` PRESENT in HEAD tree (PUSH291 landed parent token `2651c077` — token form as found `2651c077`, via PUSH291 commit). Living-doc blobs UNCHANGED at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS195-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS195 carried) | UNCHANGED |
| C3 | Remote equality at STATUS195 snapshot: `git ls-remote origin HEAD = 2651c077c5e64a976ab8f81b47167e13b2d0c94b` == local HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b` at STATUS195 endprobe; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS195-AUDIT.md` C3) | Equality holds at STATUS196 inventory and endprobe: `ls-remote origin HEAD = 052739acc5e0033be362b0cd9f55ceedf240a307` == local HEAD full SHA `052739acc5e0033be362b0cd9f55ceedf240a307` at endprobe 2026-12-12T10:53:42.985869+02:00 (endprobe log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot and endprobe; HEAD value itself moved token `052739ac`, C1; remote value moved with HEAD before inventory snapshot, verdict UNCHANGED per STATUS195 precedent). Brief-expected start `2651c077c5e64a976ab8f81b47167e13b2d0c94b` is parent at snapshot token `2651c077`; PUSH292 commit+push landed 052739ac before inventory snapshot 2026-12-12T10:53:10.816501+02:00, equality already holds there — no transient count folded. Any later push (PUSH293 in-flight at snapshot, a successor commit may land PUSH292 record already landed / PUSH293 record) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS195-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE228 ABSENT in-flight at snapshot folds no photo; RELEASE227 PRESENT settled at snapshot folds no photo; HANGSYNTH180 PRESENT settled at snapshot folds no photo; PHONEREADY47 PRESENT settled at snapshot folds no photo; PUSH293 ABSENT in-flight at snapshot folds no photo; PUSH292 PRESENT in HEAD tree folds no photo; PHOTOREC45 PRESENT settled carries folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS195-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS195; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS195-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7026036736` margin `-415883264` vs gate `7441920000`, start `7026036736` end `7025987584`, within-lane `-49152`; **DISK-GATE FAIL** there (`STATUS195-AUDIT.md` C7) | STATUS196 live `7029686272` margin `-412233728` at 2026-12-12T10:53:10.816501+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `7029686272` BELOW gate `7441920000` by `412233728`** — gate watch remains gate-FAIL, not margin-shrink. STATUS195 `7026036736` / `-415883264` start and `7025987584` / `-415934416` end carried; delta `3649536` vs STATUS195 start and `3698688` vs STATUS195 end (start-vs-end form). End `7029465088` margin `-412454912`, within-lane `-221184`. Endprobe `7021953024` margin `-419966976` at 2026-12-12T10:53:42.985869+02:00 (endprobe log; §Disk), delta vs start `-7733248`, delta vs end `-7512064`, still below gate. ASSETS249 carried `6536937472` start / `-904982528` (§Disk). Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS196 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS195-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` identical to STATUS195 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS195 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE228 ABSENT in-flight at snapshot folds no flash GO; RELEASE227 PRESENT settled at snapshot folds no flash GO; HANGSYNTH180 PRESENT settled at snapshot folds no flash GO; PHONEREADY47 PRESENT settled at snapshot folds no flash GO; PUSH293 ABSENT in-flight at snapshot folds no flash GO; PUSH292 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS195-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` (no new bundle for PHONE-READY, §Git); RELEASE228 ABSENT in-flight at snapshot supplies no U-gap reopening; RELEASE227 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH180 PRESENT settled at snapshot supplies no U-gap reopening; PHONEREADY47 PRESENT settled at snapshot supplies no U-gap reopening; PUSH293 ABSENT in-flight at snapshot supplies no U-gap reopening; PUSH292 PRESENT in HEAD tree supplies no U-gap reopening; PHOTOREC45 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS195-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE228 ABSENT in-flight at snapshot supplies none; RELEASE227 PRESENT settled at snapshot supplies none; HANGSYNTH180 PRESENT settled at snapshot supplies none; PHONEREADY47 PRESENT settled at snapshot supplies none; PUSH293 ABSENT in-flight at snapshot supplies none; PUSH292 PRESENT in HEAD tree supplies none; PHOTOREC45 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE226-AUDIT.md` sibling snapshot-or-absent in STATUS195 was `RELEASE226-AUDIT.md` PRESENT settled at snapshot in STATUS195 (§Git form carried) (`STATUS195-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE227-AUDIT.md` PRESENT settled at snapshot (29531 B, 150 lines, script `scripts/test-release227.py` PRESENT 14404 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE226-AUDIT.md` PRESENT settled carried at snapshot folds none (29679 B, 151 lines, script PRESENT 14420 B, absent from HEAD tree). `RELEASE228-AUDIT.md` ABSENT in-flight at snapshot folds none. `acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot folds none. `PHONEREADY47-AUDIT.md` PRESENT settled at snapshot folds none. `PUSH293-AUDIT.md` ABSENT in-flight at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS195-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS195 carried + live readlink this lane). No fetch verdict since STATUS195 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS195-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot (179 PRESENT settled carried), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE227 PRESENT settled at snapshot. RELEASE228 ABSENT in-flight at snapshot folds no chain flip; RELEASE227 PRESENT settled at snapshot folds no chain flip; HANGSYNTH180 PRESENT settled at snapshot folds no chain flip; PHONEREADY47 PRESENT settled at snapshot folds no chain flip; PUSH293 ABSENT in-flight at snapshot folds no chain flip; PUSH292 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS195 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS195) stands; RELEASE227 PRESENT settled at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH180 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE228 ABSENT in-flight at snapshot,
RELEASE227 PRESENT settled at snapshot,
HANGSYNTH180 PRESENT settled at snapshot, PHONEREADY47 PRESENT settled at snapshot, PUSH293 ABSENT in-flight at snapshot, PUSH292 PRESENT in HEAD tree and
PUSH291 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS195 snapshot (2026-12-12T10:49:59.142630+02:00, HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b`):
`STATUS195-AUDIT.md` PRESENT at snapshot worktree (60133 B, 489 lines; script PRESENT 17174 B worktree absent HEAD, logs count 6, tmp ABSENT;
absent HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7026036736` start / `7025987584` end there);
`RELEASE228-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script PRESENT 14411 B, logs count 0, tmp PRESENT;
absent from HEAD tree; folds no gate flip);
`RELEASE227-AUDIT.md` PRESENT settled at snapshot (29531 B, 150 lines; script PRESENT 14404 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE226-AUDIT.md` PRESENT settled carried at snapshot (29679 B, 151 lines; script PRESENT 14420 B;
absent from HEAD tree; PIT 389B rc2 there `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 80299 B, 257 lines, script PRESENT 17795 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`acpi/HANGSYNTH179-AUDIT.md` PRESENT settled carried at snapshot (69387 B, 240 lines; script PRESENT 15514 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PHONEREADY47-AUDIT.md` PRESENT settled at snapshot (11938 B, 142 lines; script PRESENT 11503 B, logs count 7, tmp ABSENT;
absent from HEAD tree; `PHOTO-CURRENT` there; folds no gate flip);
`STOCKSESS48-AUDIT.md` PRESENT settled at snapshot (15033 B, 194 lines; script PRESENT 11961 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `SLOT-ORDER-PROVEN` there; folds no gate flip);
`PHOTOREC45-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 12482 B, 140 lines, script PRESENT 7494 B, logs count 6, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`PHOTOREC44-AUDIT.md` PRESENT settled carried at snapshot (12935 B, 149 lines; script PRESENT 7767 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `PHOTO-CURRENT` there; folds no gate flip);
`PITGATE43-AUDIT.md` PRESENT settled carried at snapshot (9241 B, 185 lines; script PRESENT 7935 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PUSH293-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT, logs count 3, tmp PRESENT;
absent from HEAD tree; folds no gate flip);
`PUSH292-AUDIT.md` PRESENT in HEAD tree at snapshot (4777 B, 50 lines; script PRESENT 10791 B, PRESENT in HEAD tree, blob `4406a6f28c11611f77460739b5f35384531a8c7f`; folds no gate flip);
`PUSH291-AUDIT.md` PRESENT in HEAD tree at snapshot (4389 B, 50 lines; script PRESENT 10642 B, PRESENT in HEAD tree, blob `6da1d167db4809a1a996e28258897b59684c6bd4`; folds no gate flip);
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (46357 B, 481 lines; script PRESENT 30466 B, logs count 10, tmp ABSENT;
absent from HEAD tree; disk `6536937472` start there; folds no gate flip).
HEAD moved since STATUS195 snapshot (`2651c077c5e64a976ab8f81b47167e13b2d0c94b` → `052739acc5e0033be362b0cd9f55ceedf240a307`, PUSH292 record landed `052739acc5e0033be362b0cd9f55ceedf240a307` via PUSH292, C1 CHANGED),
remote value moved with HEAD before inventory snapshot (remote `052739acc5e0033be362b0cd9f55ceedf240a307` == local `052739acc5e0033be362b0cd9f55ceedf240a307`, `0 0` at inventory and endprobe, C3 verdict UNCHANGED),
and the disk value moved among STATUS195 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE228-in-flight folds none; RELEASE227-settled folds none; HANGSYNTH180-settled folds none; PHONEREADY47-settled folds none; PUSH293-in-flight folds none; PUSH292-in-HEAD folds none; PITGATE43-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `052739acc5e0033be362b0cd9f55ceedf240a307` (token `052739ac`, short token `052739a`, subject `work: push292 record, status194, release193, health219, assets206, tmpimage194`); `2651c077c5e64a976ab8f81b47167e13b2d0c94b` (token `2651c077`, short token `2651c07`, subject `work: push291 record, status193, release192, health218, assets205, tmpimage193`); `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`); `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed`, subject `work: push289 record, status191, release190, health216, assets203, tmpimage191`); `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602`, subject `work: push288 record, status191, release189, health215, assets202, tmpimage190`); `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5`, subject `work: push287 record, status190, release188, health214, assets201, tmpimage189`); `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91`, subject `work: push286 record, status189, release187, health213, assets200, tmpimage188`); `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509`, subject `work: push285 record, status188, release186, health212, assets199, tmpimage187`); `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2`, subject `work: push284 record, status187, release185, health211, assets198, tmpimage186`); `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c`, subject `work: push283 record, status186, release184, health210, assets197, tmpimage185`); `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3`, subject `work: push282 record, status185, release183, health209, assets196, tmpimage184`); `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183`, subject carried in STATUS195 chain).
  HEAD subject (quoted verbatim from `git log`):
  `work: push292 record, status194, release193, health219, assets206, tmpimage194`.
  Bundle = ASSETS206/HEALTH219/PUSH292/RELEASE193/STATUS194/TMPIMAGE194 audits + scripts (12 files changed, 2381 insertions(+))
  (inventory `show --stat`; `scripts/test-status195.py` not in HEAD bundle ls-tree, PRESENT worktree only; `STATUS195-AUDIT.md` absent HEAD tree at snapshot).
  Parent bundle = ASSETS205/HEALTH218/PUSH291/RELEASE192/STATUS193/TMPIMAGE193 audits + scripts (12 files changed, 2346 insertions(+)) (inventory log). Grandparent bundle (12 files changed, 2337 insertions(+)) per inventory chain.
  `RELEASE228-AUDIT.md` /
  `RELEASE227-AUDIT.md` /
  `acpi/HANGSYNTH180-AUDIT.md` /
  `PHONEREADY47-AUDIT.md` /
  `STOCKSESS48-AUDIT.md` /
  `PHOTOREC45-AUDIT.md` /
  `PHOTOREC44-AUDIT.md` /
  `PUSH293-AUDIT.md` /
  `PUSH292-AUDIT.md` /
  `PUSH291-AUDIT.md` /
  `STATUS195-AUDIT.md` /
  `STATUS196-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD bundle except PUSH292/PUSH291/STATUS194/STATUS193/STATUS191/STATUS190/STATUS189 which ARE in HEAD tree via bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS195 headline HEAD was `2651c077c5e64a976ab8f81b47167e13b2d0c94b`
  — HEAD moved since (C1 CHANGED). PUSH292 audit PRESENT in HEAD tree, its record landed in HEAD — PUSH292 landed HEAD token `052739ac` for `052739acc5e0033be362b0cd9f55ceedf240a307`, token form as found `052739ac`, brief-expected full `2651c077c5e64a976ab8f81b47167e13b2d0c94b` is parent (PUSH293 start expected); HEAD at snapshot `052739acc5e0033be362b0cd9f55ceedf240a307` token `052739ac`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: `ls-remote origin HEAD = 052739acc5e0033be362b0cd9f55ceedf240a307`
  == local HEAD full SHA `052739acc5e0033be362b0cd9f55ceedf240a307` (inventory and endprobe logs;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `052739ac`;
  remote value moved with HEAD before inventory snapshot).
- STATUS195 sibling snapshot-or-absent PRESENT at snapshot worktree:
  `STATUS195-AUDIT.md` PRESENT at snapshot (60133 B, 489 lines; script `scripts/test-status195.py` PRESENT 17174 B at snapshot worktree absent HEAD bundle ls-tree;
  `logs/phase-status195-*` count 6 at snapshot;
  `tmp/phase-status195` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7026036736` start there. Folds no gate flip.
- RELEASE228 sibling snapshot-or-absent ABSENT in-flight at snapshot:
  `RELEASE228-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-release228.py` PRESENT 14411 B at snapshot;
  `logs/phase-release228-*` count 0 at snapshot;
  `tmp/phase-release228` PRESENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — successor may land/settle after snapshot. Folds no gate flip.
- RELEASE227 sibling snapshot-or-absent PRESENT settled at snapshot:
  `RELEASE227-AUDIT.md` PRESENT at snapshot (29531 B, 150 lines; script `scripts/test-release227.py` PRESENT 14404 B at snapshot;
  `logs/phase-release227-*` count 6 at snapshot;
  `tmp/phase-release227` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE226 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE226-AUDIT.md` PRESENT at snapshot (29679 B, 151 lines; script `scripts/test-release226.py` PRESENT 14420 B at snapshot;
  `tmp/phase-release226` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot. Folds no gate flip.
- HANGSYNTH180 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH180-AUDIT.md` PRESENT at inventory snapshot (80299 B, 257 lines; script `scripts/test-hangsynth180.py` PRESENT 17795 B at snapshot;
  `logs/phase-hangsynth180-*` count 6 at snapshot;
  `tmp/phase-hangsynth180` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `READINESS-CHAIN: PASS-L5` there as found, settled at snapshot. Folds no gate flip.
- HANGSYNTH179 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH179-AUDIT.md` PRESENT at snapshot (69387 B, 240 lines; script `scripts/test-hangsynth179.py` PRESENT 15514 B at snapshot;
  `logs/phase-hangsynth179-*` count 6 at snapshot;
  `tmp/phase-hangsynth179` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHONEREADY47 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PHONEREADY47-AUDIT.md` PRESENT at snapshot (11938 B, 142 lines; script `scripts/test-phoneready47.py` PRESENT 11503 B at snapshot;
  `logs/phase-phoneready47-*` count 7 at snapshot;
  `tmp/phase-phoneready47` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `PHOTO-CURRENT` there as found, `SPEC-CURRENT` there as found. Folds no gate flip.
- STOCKSESS48 sibling snapshot-or-absent PRESENT settled at snapshot:
  `STOCKSESS48-AUDIT.md` PRESENT at snapshot (15033 B, 194 lines; script `scripts/test-stocksess48.py` PRESENT 11961 B at snapshot;
  `logs/phase-stocksess48-*` count 6 at snapshot;
  `tmp/phase-stocksess48` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `SLOT-ORDER-PROVEN` there as found, HEAD token `2651c077` carried form there as found. Folds no gate flip.
- PHOTOREC45 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PHOTOREC45-AUDIT.md` PRESENT at snapshot (12482 B, 140 lines; script `scripts/test-photorec45.py` PRESENT 7494 B at snapshot;
  `logs/phase-photorec45-*` count 6 at snapshot;
  `tmp/phase-photorec45` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PHOTOREC44 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PHOTOREC44-AUDIT.md` PRESENT at snapshot (12935 B, 149 lines; script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot;
  `logs/phase-photorec44-*` count 6 at snapshot;
  `tmp/phase-photorec44` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PITGATE43 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PITGATE43-AUDIT.md` PRESENT at snapshot (9241 B, 185 lines; script `scripts/test-pitgate43.py` PRESENT 7935 B at snapshot;
  `logs/phase-pitgate43-*` count 6 at snapshot;
  `tmp/phase-pitgate43` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- PUSH293 sibling snapshot-or-absent ABSENT in-flight at snapshot:
  `PUSH293-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push293.py` ABSENT at snapshot;
  `logs/phase-push293-*` count 3 at snapshot;
  `tmp/phase-push293` PRESENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — HEAD actual governs via rev-parse, successor may land after snapshot. Folds no gate flip.
- PUSH292 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in HEAD:
  `PUSH292-AUDIT.md` PRESENT at snapshot (4777 B, 50 lines; script `scripts/test-push292.py` PRESENT 10791 B at snapshot;
  `tmp/phase-push292` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`, blob `4406a6f28c11611f77460739b5f35384531a8c7f`) — PUSH292 landed HEAD token `052739ac` (its record commit is `052739acc5e0033be362b0cd9f55ceedf240a307`, subject quoted C1). Supplies no gate flip.
- PUSH291 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in parent of HEAD:
  `PUSH291-AUDIT.md` PRESENT in HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`, blob `6da1d167db4809a1a996e28258897b59684c6bd4`) — PUSH291 landed parent token `2651c077` (its record commit is `2651c077c5e64a976ab8f81b47167e13b2d0c94b`, subject quoted C1). Supplies no gate flip.
- ASSETS249 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `ASSETS249-AUDIT.md` PRESENT at snapshot (46357 B, 481 lines; script `scripts/test-assets249.py` PRESENT 30466 B at snapshot;
  `logs/phase-assets249-*` count 10 at snapshot;
  `tmp/phase-assets249` ABSENT at snapshot; absent from HEAD
  tree at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`) — disk `6536937472` start / `6483742720` end / `6479499264` endprobe there, gate FAIL there. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS195). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS195). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `052739acc5e0033be362b0cd9f55ceedf240a307` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS195 HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS195 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS195. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS195 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS45/DEVSESS44 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `052739ac` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE228 ABSENT in-flight at snapshot folds no photo; RELEASE227 PRESENT settled at snapshot folds no photo; HANGSYNTH180 PRESENT settled at snapshot folds no photo; PHONEREADY47 PRESENT settled at snapshot folds no photo; PUSH293 ABSENT in-flight at snapshot folds no photo; PUSH292 PRESENT in HEAD tree folds no photo; PHOTOREC45 PRESENT settled carries folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE228-in-flight/RELEASE227-settled/HANGSYNTH180-settled/PHONEREADY47-settled/PUSH293-in-flight/PUSH292-in-HEAD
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
   At HEAD, `TEST-GUIDE.md:528` still reads `APPLICABLE-4096` and
   `BOOT_bytes=67108864` is PRESENT at HEAD (blob `0c4f678d…`, §Git/C8)
   — a committed guide fold, still not a device dump. No PIT/BOOT token
   invented this lane. RELEASE227 PIT 389B rc2 there folds no dump; HANGSYNTH180 PRESENT settled at snapshot folds no dump; PHONEREADY47 PRESENT settled at snapshot folds no dump; PITGATE43 PRESENT settled carried folds no dump (`Flash STOP unchanged` there); PUSH293 ABSENT in-flight at snapshot folds no dump.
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
   RELEASE228 ABSENT in-flight at snapshot folds no supply change; RELEASE227 PRESENT settled at snapshot folds no supply change; HANGSYNTH180 PRESENT settled at snapshot folds no supply change; PHONEREADY47 PRESENT settled at snapshot folds no supply change; PUSH293 ABSENT in-flight at snapshot folds no supply change; PUSH292 PRESENT in HEAD tree folds no supply change.
   Those folds are committed @HEAD / in parent chain blobs unchanged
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
   `7441920000` at snapshot start, end and endprobe (C7/§Disk, `DISK-GATE FAIL`):
   start `7029686272` margin `-412233728`, end `7029465088` margin
   `-412454912`, endprobe `7021953024` margin `-419966976`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS195 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS196 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS195 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS195 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot: `READINESS-CHAIN: PASS-L5`; RELEASE227 PRESENT settled at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS195,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH180 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH179 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE227 PRESENT settled at snapshot, carried). RELEASE228 ABSENT in-flight at snapshot, RELEASE227 PRESENT settled at snapshot, HANGSYNTH180 PRESENT settled at snapshot, PHONEREADY47 PRESENT settled at snapshot, PUSH293 ABSENT in-flight at snapshot, PUSH292 PRESENT in HEAD tree and PUSH291 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS195 live `7026036736`, margin `-415883264`;
  STATUS195 end `7025987584`, margin `-415934416`;
  STATUS195 endprobe `7025397760`, margin `-416522240`;
  STATUS194 live `7048273920`, margin `-393646080`;
  STATUS194 end `7048069120`, margin `-393850880`;
  STATUS194 endprobe `7047237632`, margin `-394682368`;
  STATUS193 live `6159405056`, margin `-1282514944`;
  STATUS193 end `6159339520`, margin `-1282580480`;
  STATUS192 live `7240089600`, margin `-201830400`;
  ASSETS249 live `6536937472`, margin `-904982528`;
  ASSETS249 end `6483742720`, margin `-958177280`;
  ASSETS249 endprobe `6479499264`, margin `-962420736`;
  gate `7441920000`.
  delta STATUS196-start vs STATUS195-start `3649536`, STATUS196-start vs STATUS195-end `3698688`, STATUS196-start vs STATUS195-endprobe `4288512`, STATUS196 within-lane end-vs-start `-221184`, STATUS195 within-lane end-vs-start `-49152`.
  STATUS195 snapshot carried was 2026-12-12T10:49:59.142630+02:00 (end 2026-12-12T10:49:59.953611+02:00, endprobe 2026-12-12T10:50:04.194508+02:00; STATUS195 post-crossing margin carried `950761092` start-form).
  STATUS194 snapshot carried was 2026-12-12T10:44:52.228930+02:00 (end 2026-12-12T10:44:53.358219+02:00, endprobe 2026-12-12T10:45:01.061536+02:00).
  STATUS193 snapshot carried was 2026-12-12T10:41:51.504002+02:00.
  ASSETS249 snapshot carried was 2026-12-12T10:39:29.182896+02:00 (end 2026-12-12T10:39:43.848707+02:00, endprobe 2026-12-12T10:39:45.173924+02:00).
  PUSH291 lane `tmp/phase-push291` ABSENT = lane cleaned (carried token).
  (older carried values via STATUS195 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS196 inventory start:
  `DF_FREE 7029686272`, margin `-412233728` vs gate `7441920000` at 2026-12-12T10:53:10.816501+02:00
  snapshot (inventory log). `7029686272 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS195 start:
  `7029686272-7026036736=3649536` free (delta token `3649536`).
  Second snapshot at inventory end: `7029465088`, margin `-412454912`
  at 2026-12-12T10:53:11.378859+02:00,
  delta vs start `-221184` (volatile within-lane, concurrent lanes),
  delta vs STATUS195 start `3428352`, delta vs STATUS195 end `3477504`, delta vs STATUS195 endprobe `4067328`. STATUS195 within-lane carried:
  end vs start `-49152`. Third reading endprobe: `7021953024`, margin `-419966976`
  at 2026-12-12T10:53:42.985869+02:00 (endprobe log),
  delta vs start `-7733248`, delta vs end `-7512064`, delta vs STATUS195 start `-4083712`, delta vs STATUS195 end `-4034560`, delta vs STATUS195 endprobe `-3444736` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS196
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS195→196 delta `3649536` folds no growth claim;
  re-measure live before any build. Margin went from STATUS195 `-415883264` to `-412233728` — **watch gate `7441920000` prominently: FAIL at STATUS196 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (7021953024+1366644356=8388597380 > 7441920000; start-form 7029686272+1366644356=8396330628 > 7441920000; end-form 7029465088+1366644356=8396109444 > 7441920000; post-crossing margins `954410628` / `954189444` / `946677380`).
- RELEASE228-in-flight/RELEASE227-settled/HANGSYNTH180-settled/PHONEREADY47-settled/PUSH293-in-flight/PUSH292-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `2651c077c5e64a976ab8f81b47167e13b2d0c94b` → `052739acc5e0033be362b0cd9f55ceedf240a307`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS196 snapshot
  2026-12-12T10:53:10.816501+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T10:53:10.816501+02:00): LIVE remaining
  `9.56` h to the fd10 20:26 crossing (`9:33` remaining, 34406 s),
  `9.56` h to the pack10 20:26 crossing (`9:33` remaining, 34420 s),
  `11.06` h to the 21:56 crossing (`11:03` remaining, 39821 s)
  today 2026-12-12 (+02:00) — brief-rounded `9.6` / `11.1` h. STATUS195 carried remaining tokens:
  `9.61` / `11.11` / `9:36` / `11:06` / `34597` / `34611` / `40012`. STATUS194 carried remaining tokens:
  `9.70` / `11.20` / `9:41` / `11:11` / `34903` / `34917` / `40318`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE227 PRESENT settled at snapshot / RELEASE226 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE227-AUDIT.md` PRESENT settled at snapshot (29531 B, 150 lines, script `scripts/test-release227.py` PRESENT 14404 B at snapshot, logs count 6 at inventory snapshot, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE226-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 29679 B, script PRESENT 14420 B at snapshot, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`RELEASE228-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script PRESENT 14411 B at snapshot, logs count 0, tmp PRESENT at snapshot, absent from HEAD tree) folds none.
`STOCKSESS48-AUDIT.md` PRESENT settled at snapshot (`SLOT-ORDER-PROVEN` there) folds none.
`acpi/HANGSYNTH180-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 80299 B, script PRESENT 17795 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH179-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 69387 B, script PRESENT 15514 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHONEREADY47-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 11938 B, script PRESENT 11503 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC45-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 12482 B, script `scripts/test-photorec45.py` PRESENT 7494 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC44-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12935 B, script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE43-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 9241 B, script PRESENT 7935 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH293-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 3, tmp PRESENT, absent from HEAD tree) folds none.
`PUSH292-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4777 B, script PRESENT at snapshot, PRESENT in HEAD tree, blob `4406a6f28c11611f77460739b5f35384531a8c7f`) folds none.
`STATUS195-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 60133 B, script PRESENT 17174 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script PRESENT 30466 B at snapshot, logs count 10, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`052739acc5e0033be362b0cd9f55ceedf240a307`, subject quoted C1, moved once since STATUS195) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE227 PRESENT settled at snapshot nor
RELEASE226 PRESENT settled carried at snapshot nor
RELEASE228 ABSENT in-flight at snapshot nor
HANGSYNTH180 PRESENT settled at snapshot nor HANGSYNTH179 PRESENT settled carried at snapshot nor STOCKSESS48 PRESENT settled at snapshot nor PHONEREADY47 PRESENT settled at snapshot nor PHOTOREC45 PRESENT settled at snapshot nor PHOTOREC44 PRESENT settled carried at snapshot nor PITGATE43 PRESENT settled carried at snapshot nor PUSH293 ABSENT in-flight at snapshot nor PUSH292 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status196.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `052739ac` + short token `052739a`
  + full SHA `052739acc5e0033be362b0cd9f55ceedf240a307` as found, token form as found `052739ac` + parent token `2651c077` — token form as found `2651c077` — + short token `2651c07` (token form as found `2651c077`) + full SHA
  `2651c077c5e64a976ab8f81b47167e13b2d0c94b`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 052739acc5e0033be362b0cd9f55ceedf240a307` == HEAD `052739acc5e0033be362b0cd9f55ceedf240a307`, `0 0`, equality verdict unchanged),
  disk tokens `7029686272` / `-412233728` / `7029465088` / `-412454912` / `7021953024` / `-419966976` / `-221184` / `-7733248` / `-7512064` / `3649536` / `3698688` / `4288512` / `3428352` / `3477504` / `4067328` / `-4083712` / `-4034560` / `-3444736` / `7026036736` / `-415883264` / `7025987584` / `-415934416` / `7025397760` / `-416522240` / `-49152` / `7048273920` / `-393646080` / `6536937472` / `-904982528` / `6483742720` / `-958177280` / `6479499264` / `-962420736` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7029686272` / `8396330628` / `8396109444` / `8388597380` / `954410628` / `954189444` / `946677380` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `9.56` / `11.06` / `9:33` / `11:03` / `34406` / `34420` / `39821` / `9.6` / `11.1` / `9.61` / `11.11` / `9:36` / `11:06` / `34597` / `34611` / `40012` / `9.70` / `11.20` / `9:41` / `11:11` / `34903` / `34917` / `40318`,
  snapshot time `2026-12-12T10:53:10.816501+02:00` / `2026-12-12T10:53:11.378859+02:00` / `2026-12-12T10:53:42.985869+02:00` / `2026-12-12T10:49:59.142630+02:00` / `2026-12-12T10:49:59.953611+02:00` / `2026-12-12T10:50:04.194508+02:00`), named-source tokens per
  source file (STATUS195, RELEASE227 settled, RELEASE226 settled carried, HANGSYNTH180 settled, HANGSYNTH179 settled carried, PHONEREADY47 settled, STOCKSESS48 settled, PHOTOREC45 settled, PHOTOREC44 settled carried, PITGATE43 settled carried, PUSH292 in-HEAD, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1, `RUNBOOK-CURRENT` carried form, `scripts/test-push291.py` PRESENT) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE227 settled asserted via named-source tokens, HANGSYNTH180 settled asserted via named-source tokens, PHONEREADY47 settled asserted via named-source tokens, STOCKSESS48 settled asserted via named-source tokens, PHOTOREC45 settled asserted via named-source tokens, PUSH292 in-HEAD asserted via named-source tokens, RELEASE228 in-flight print only, PUSH293 in-flight print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status196/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status196.py` rc0
  `RESULT PASS` (`logs/phase-status196-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status196.py --seed` rc1
  FAIL on flipped token (`logs/phase-status196-seed.log`).
- Cleanup: `tmp/phase-status196/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status196-pass-postclean.log`,
  `logs/phase-status196-cleanup.log`).
