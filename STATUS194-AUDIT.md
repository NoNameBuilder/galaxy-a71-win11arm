# STATUS194-AUDIT — status delta since STATUS193 (report only)

Lane STATUS194. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status194/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status194-*.log`. Harness: `scripts/test-status194.py`.

**DISK-GATE FAIL (prominent)**: live free `7048273920` BELOW gate
`7441920000` by `393646080` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). STATUS193 start was `6159405056`
(margin `-1282514944` there); STATUS194 start rebounded within
the volatile band but remains below gate.

Inventory snapshot `logs/phase-status194-inventory.log`, snapshot
2026-12-12T10:44:52.228930+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T10:44:53.358219+02:00. Endprobe
`logs/phase-status194-endprobe.log` at
2026-12-12T10:45:01.061536+02:00 (§Disk). STATUS193 snapshot carried was
2026-12-12T10:41:51.504002+02:00 (end 2026-12-12T10:41:52.205710+02:00,
endprobe 2026-12-12T10:41:59.084619+02:00),
live disk `6159405056` there. Concurrent siblings at freeze:

- HEAD is commit `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (full
  `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, HEADshort-as-found token `1e2bc1ae`,
  short token `1e2bc1a` — token form as found `1e2bc1ae`, plus
  STATUS193 HEAD token `c4c2eedf` (token form as found `c4c2eedf`, plus
  brief-expected PUSH291 start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`) for PUSH291 —
  HEAD actual full as found governs));
  parent `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short
  token `c4c2eed` — token form as found `c4c2eedf`). One commit landed
  since STATUS193 freeze: HEAD changed
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` → `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  (PUSH290 record landed `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` as its push290-record commit via PUSH291; PUSH291 push of `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` completed before inventory snapshot, see C3; HEAD subject
  `work: push290 record, status192, release191, health217, assets204, tmpimage192`,
  12 files changed, 2337 insertions(+); parent subject
  `work: push289 record, status191, release190, health216, assets203, tmpimage191`,
  12 files changed, 2339 insertions(+)).
- `STATUS193-AUDIT.md` PRESENT at snapshot worktree (59005 B, 487 lines; script
  `scripts/test-status193.py` PRESENT 17038 B at snapshot worktree, absent from HEAD bundle ls-tree,
  logs count 6,
  `tmp/phase-status193` ABSENT = lane cleaned; absent from HEAD tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6159405056` start / `6159339520` end there.
- `RELEASE224-AUDIT.md` PRESENT settled at snapshot (29609 B, 150 lines; script `scripts/test-release224.py` PRESENT 14375 B at snapshot, logs count 2 at inventory snapshot (5 at endprobe),
  `tmp/phase-release224` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot; PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there; HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` at snapshot governs via rev-parse; brief-expected PUSH291 start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` is HEAD token `1e2bc1ae`; PUSH291 push of `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` completed before inventory snapshot, its commit `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` arrived via PUSH291 commit);
  folds no gate flip.
- `acpi/HANGSYNTH180-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-hangsynth180.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-hangsynth180` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (`READINESS-CHAIN: PASS-L5` carried form HANGSYNTH179/178 lineage only; HANGSYNTH180 may land after snapshot, successor-lane recheck, not folded); folds no gate flip. `tmp/phase-hangsynth180` ABSENT.
- `STOCKSESS48-AUDIT.md` PRESENT settled at snapshot (15033 B, 194 lines; script `scripts/test-stocksess48.py` PRESENT 11961 B at snapshot, logs count 6,
  `tmp/phase-stocksess48` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`SLOT-ORDER-PROVEN` there as found at snapshot; HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` token `1e2bc1ae` there; no gate flip); folds no gate flip.
- `PUSH291-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script `scripts/test-push291.py` PRESENT 10642 B at snapshot, logs count 2 at inventory snapshot,
  `tmp/phase-push291` PRESENT at snapshot and at endprobe = lane in-flight not yet cleaned; absent from HEAD tree; audit PRESENT in-flight at endprobe, 4389 B, 50 lines, logs count 3 at endprobe) —
  snapshot-or-absent ABSENT in-flight at snapshot (brief-expected start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` is HEAD token `1e2bc1ae` at snapshot; PUSH291 push of that commit completed before inventory snapshot; PUSH291/PUSH292 may land after snapshot, successor-lane recheck, not folded); folds no gate flip.
- `PUSH292-AUDIT.md` ABSENT at snapshot (audit ABSENT, script `scripts/test-push292.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-push292` ABSENT at snapshot; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (successor may land after snapshot, not folded); folds no gate flip.
- `PUSH290-AUDIT.md` PRESENT in HEAD tree, its record landed in HEAD (`1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob `164a9f1bf9bc0e9a28a6716861b3c332cae7de00`); `PUSH289-AUDIT.md` PRESENT in HEAD tree, its record landed in parent of HEAD (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS193 claim → current evidence token → verdict)

| # | STATUS193 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `c4c2eed`, full `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (HEADshort-as-found token `c4c2eedf`, short token `c4c2eed` — token form as found `c4c2eedf`); parent `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602` — token form as found `efb36023`) (`STATUS193-AUDIT.md` C1) | HEAD short `1e2bc1a`, full `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (HEADshort-as-found token `1e2bc1ae`, short token `1e2bc1a` — token form as found `1e2bc1ae`, plus STATUS193 HEAD token `c4c2eedf`, token form as found `c4c2eedf`, plus brief-expected PUSH291 start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` token `1e2bc1ae` — token form as found `1e2bc1ae`); parent `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed` — token form as found `c4c2eedf`), grandparent `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602` — token form as found `efb36023`), ancestor `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5` — token form as found `90108f5a`), ancestor `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91` — token form as found `02b8b911`), ancestor `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509` — token form as found `16845090`), ancestor `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`), ancestor `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c` — token form as found `a054e7cb`), ancestor `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3` — token form as found `e49d1e39`), ancestor `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183` — token form as found `50521830`). One commit landed since STATUS193 freeze (HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` → `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`; PUSH290 record landed `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` via PUSH291). HEAD subject (quoted): `work: push290 record, status192, release191, health217, assets204, tmpimage192`, 12 files changed, 2337 insertions(+). Parent subject: `work: push289 record, status191, release190, health216, assets203, tmpimage191`, 12 files changed, 2339 insertions(+). Grandparent subject: `work: push288 record, status191, release189, health215, assets202, tmpimage190`, 10 files changed, 1695 insertions(+). `STATUS193-AUDIT.md` PRESENT at snapshot worktree absent HEAD tree; `RELEASE224-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH180-AUDIT.md` ABSENT at snapshot; `STOCKSESS48-AUDIT.md` PRESENT settled at snapshot; `PUSH291-AUDIT.md` ABSENT in-flight at snapshot; `PUSH292-AUDIT.md` ABSENT at snapshot; `PUSH290-AUDIT.md` PRESENT in HEAD tree (PUSH290 landed HEAD token `1e2bc1ae` — token form as found `1e2bc1ae`, full as found governs, via PUSH291 commit); `PUSH289-AUDIT.md` PRESENT in HEAD tree (PUSH289 landed parent token `c4c2eedf` — token form as found `c4c2eedf`, via PUSH290 commit). Living-doc blobs UNCHANGED at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS193-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS193 carried) | UNCHANGED |
| C3 | Remote equality at STATUS193 snapshot: `git ls-remote origin HEAD = c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` == local HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` at STATUS193 endprobe; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS193-AUDIT.md` C3) | Equality holds at STATUS194 inventory and endprobe: `ls-remote origin HEAD = 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` == local HEAD full SHA `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` at endprobe 2026-12-12T10:45:01.061536+02:00 (endprobe log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot and endprobe; HEAD value itself moved token `1e2bc1ae`, C1; remote value moved with HEAD before inventory snapshot, verdict UNCHANGED per STATUS193 precedent). Brief-expected start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` is HEAD at snapshot token `1e2bc1ae`; PUSH291 commit+push landed 1e2bc1ae before inventory snapshot 2026-12-12T10:44:52.228930+02:00, equality already holds there — no transient count folded. Any later push (PUSH291 audit in-flight at snapshot, PUSH292 absent at snapshot, a successor commit may land PUSH291 record) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS193-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE224 PRESENT settled at snapshot folds no photo; HANGSYNTH180 ABSENT at snapshot folds no photo; STOCKSESS48 PRESENT settled at snapshot folds no photo; PUSH291 ABSENT in-flight at snapshot folds no photo; PUSH292 ABSENT at snapshot folds no photo; PUSH290 PRESENT in HEAD tree folds no photo; PHOTOREC44 PRESENT settled carries folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS193-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS193; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS193-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `6159405056` margin `-1282514944` vs gate `7441920000`, start `6159405056` end `6159339520`, within-lane `-65536`; **DISK-GATE FAIL** there (`STATUS193-AUDIT.md` C7) | STATUS194 live `7048273920` margin `-393646080` at 2026-12-12T10:44:52.228930+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `7048273920` BELOW gate `7441920000` by `393646080`** — gate watch remains gate-FAIL, not margin-shrink. STATUS193 `6159405056` / `-1282514944` start and `6159339520` / `-1282580480` end carried; delta `888868864` vs STATUS193 start and `888934400` vs STATUS193 end (start-vs-end form). End `7048069120` margin `-393850880`, within-lane `-204800`. Endprobe `7047237632` margin `-394682368` at 2026-12-12T10:45:01.061536+02:00 (endprobe log; §Disk), delta vs start `-1036288`, delta vs end `-831488`, still below gate. ASSETS249 carried `6536937472` start / `-904982528`, `6483742720` end / `-958177280`, `6479499264` endprobe / `-962420736`; STATUS194 start vs ASSETS249 carried tokens in §Disk. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS194 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS193-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` identical to STATUS193 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS193 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE224 PRESENT settled at snapshot folds no flash GO; HANGSYNTH180 ABSENT at snapshot folds no flash GO; STOCKSESS48 PRESENT settled at snapshot folds no flash GO; PUSH291 ABSENT in-flight at snapshot folds no flash GO; PUSH292 ABSENT at snapshot folds no flash GO; PUSH290 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS193-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (no new bundle for PHONE-READY, §Git); RELEASE224 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH180 ABSENT at snapshot supplies no U-gap reopening; STOCKSESS48 PRESENT settled at snapshot supplies no U-gap reopening; PUSH291 ABSENT in-flight at snapshot supplies no U-gap reopening; PUSH292 ABSENT at snapshot supplies no U-gap reopening; PUSH290 PRESENT in HEAD tree supplies no U-gap reopening; PHOTOREC44 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS193-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE224 PRESENT settled at snapshot supplies none; HANGSYNTH180 ABSENT at snapshot supplies none; STOCKSESS48 PRESENT settled at snapshot supplies none; PUSH291 ABSENT in-flight at snapshot supplies none; PUSH292 ABSENT at snapshot supplies none; PUSH290 PRESENT in HEAD tree supplies none; PHOTOREC44 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE222-AUDIT.md` sibling snapshot-or-absent in STATUS193 was `RELEASE222-AUDIT.md` PRESENT settled at snapshot in STATUS193 (§Git form carried) (`STATUS193-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE224-AUDIT.md` PRESENT settled at snapshot (29609 B, 150 lines, script `scripts/test-release224.py` PRESENT 14375 B at snapshot, logs count 2 at inventory snapshot (5 at endprobe), tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE223-AUDIT.md` PRESENT settled carried at snapshot folds none (29296 B, 150 lines, script PRESENT 14355 B, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree). `acpi/HANGSYNTH180-AUDIT.md` ABSENT at snapshot folds none. `STOCKSESS48-AUDIT.md` PRESENT settled at snapshot folds none. `PUSH291-AUDIT.md` ABSENT in-flight at snapshot folds none. `PUSH292-AUDIT.md` ABSENT at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS193-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS193 carried + live readlink this lane). No fetch verdict since STATUS193 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS193-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH179-AUDIT.md` PRESENT settled carried at snapshot (178 PRESENT settled carried), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE224 PRESENT settled at snapshot. RELEASE224 PRESENT settled at snapshot folds no chain flip; HANGSYNTH180 ABSENT at snapshot folds no chain flip; STOCKSESS48 PRESENT settled at snapshot folds no chain flip; PUSH291 ABSENT in-flight at snapshot folds no chain flip; PUSH292 ABSENT at snapshot folds no chain flip; PUSH290 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS193 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS193) stands; RELEASE224 PRESENT settled at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH179 PRESENT settled carried at snapshot
the same `PASS-L5` fact. RELEASE224 PRESENT settled at snapshot,
HANGSYNTH180 ABSENT at snapshot, STOCKSESS48 PRESENT settled at snapshot, PUSH291 ABSENT in-flight at snapshot, PUSH292 ABSENT at snapshot, PUSH290 PRESENT in HEAD tree and
PUSH289 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS193 snapshot (2026-12-12T10:41:51.504002+02:00, HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`):
`STATUS193-AUDIT.md` PRESENT at snapshot worktree (59005 B, 487 lines; script PRESENT 17038 B worktree absent HEAD, logs count 6, tmp ABSENT;
absent HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `6159405056` start / `6159339520` end there);
`RELEASE224-AUDIT.md` PRESENT settled at snapshot (29609 B, 150 lines; script PRESENT 14375 B, logs count 2 at inventory snapshot (5 at endprobe), tmp ABSENT;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE223-AUDIT.md` PRESENT settled carried at snapshot (29296 B, 150 lines; script PRESENT 14355 B, logs count 5, tmp ABSENT;
absent from HEAD tree; PIT 389B rc2 there `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`acpi/HANGSYNTH180-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`acpi/HANGSYNTH179-AUDIT.md` PRESENT settled carried at snapshot (69387 B, 240 lines; script PRESENT 15514 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`acpi/HANGSYNTH178-AUDIT.md` PRESENT settled carried at snapshot (70750 B, 228 lines; script PRESENT 15353 B, logs count 7, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKSESS48-AUDIT.md` PRESENT settled at snapshot (15033 B, 194 lines; script PRESENT 11961 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `SLOT-ORDER-PROVEN` there; folds no gate flip);
`PHOTOREC44-AUDIT.md` PRESENT settled carried at snapshot (12935 B, 149 lines; script PRESENT 7767 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `PHOTO-CURRENT` there; folds no gate flip);
`PITGATE43-AUDIT.md` PRESENT settled carried at snapshot (9241 B, 185 lines; script PRESENT 7935 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PUSH291-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script PRESENT 10642 B, logs count 2 at inventory snapshot, tmp PRESENT;
absent from HEAD tree; brief-expected start is HEAD; audit PRESENT in-flight at endprobe 4389 B logs count 3 tmp PRESENT; folds no gate flip);
`PUSH292-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT, logs count 0, tmp ABSENT;
absent from HEAD tree; folds no gate flip);
`PUSH290-AUDIT.md` PRESENT in HEAD tree at snapshot (4365 B, 50 lines; script PRESENT 10553 B, PRESENT in HEAD tree, blob `164a9f1bf9bc0e9a28a6716861b3c332cae7de00`; folds no gate flip);
`PUSH289-AUDIT.md` PRESENT in HEAD tree at snapshot (4213 B, 48 lines; script PRESENT, PRESENT in HEAD tree, blob `c1e4b2866d70ee48a71952cf18376cffee6376ec`; folds no gate flip);
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (46357 B, 481 lines; script PRESENT 30466 B, logs count 10, tmp ABSENT;
absent from HEAD tree; disk `6536937472` start there; folds no gate flip).
HEAD moved since STATUS193 snapshot (`c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` → `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, PUSH290 record landed `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` via PUSH291, C1 CHANGED),
remote value moved with HEAD before inventory snapshot (remote `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` == local `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, `0 0` at inventory and endprobe, C3 verdict UNCHANGED),
and the disk value moved among STATUS193 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE224-settled folds none; HANGSYNTH180-absent folds none; STOCKSESS48-settled folds none; PUSH291-in-flight folds none; PUSH292-absent folds none; PUSH290-in-HEAD folds none; PITGATE43-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (token `1e2bc1ae`, short token `1e2bc1a`, subject `work: push290 record, status192, release191, health217, assets204, tmpimage192`); `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed`, subject `work: push289 record, status191, release190, health216, assets203, tmpimage191`); `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602`, subject `work: push288 record, status191, release189, health215, assets202, tmpimage190`); `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5`, subject `work: push287 record, status190, release188, health214, assets201, tmpimage189`); `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91`, subject `work: push286 record, status189, release187, health213, assets200, tmpimage188`); `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509`, subject `work: push285 record, status188, release186, health212, assets199, tmpimage187`); `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2`, subject `work: push284 record, status187, release185, health211, assets198, tmpimage186`); `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c`, subject `work: push283 record, status186, release184, health210, assets197, tmpimage185`); `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3`, subject `work: push282 record, status185, release183, health209, assets196, tmpimage184`); `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183`, subject carried in STATUS193 chain).
  HEAD subject (quoted verbatim from `git log`):
  `work: push290 record, status192, release191, health217, assets204, tmpimage192`.
  Bundle = ASSETS204/HEALTH217/PUSH290/RELEASE191/STATUS192/TMPIMAGE192 audits + scripts (12 files changed, 2337 insertions(+))
  (inventory `show --stat`; `scripts/test-status193.py` not in HEAD bundle ls-tree, PRESENT worktree only; `STATUS193-AUDIT.md` absent HEAD tree at snapshot).
  Parent bundle = ASSETS203/HEALTH216/PUSH289/RELEASE190/STATUS191/TMPIMAGE191 audits + scripts (12 files changed, 2339 insertions(+)) (inventory log). Grandparent bundle (10 files changed, 1695 insertions(+)) per inventory chain.
  `RELEASE224-AUDIT.md` /
  `acpi/HANGSYNTH180-AUDIT.md` /
  `STOCKSESS48-AUDIT.md` /
  `PHOTOREC44-AUDIT.md` /
  `PUSH291-AUDIT.md` /
  `PUSH292-AUDIT.md` /
  `PUSH290-AUDIT.md` /
  `PUSH289-AUDIT.md` /
  `PUSH288-AUDIT.md` /
  `PUSH287-AUDIT.md` /
  `PUSH286-AUDIT.md` /
  `PUSH285-AUDIT.md` /
  `PUSH283-AUDIT.md` /
  `PUSH282-AUDIT.md` /
  `PUSH281-AUDIT.md` /
  `PUSH280-AUDIT.md` /
  `STATUS193-AUDIT.md` /
  `STATUS194-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD bundle except PUSH290/PUSH289/PUSH288/PUSH287/PUSH286/PUSH285/PUSH283/PUSH282/PUSH281/PUSH280/STATUS192/STATUS191/STATUS190/STATUS189 which ARE in HEAD tree via bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS193 headline HEAD was `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`
  — HEAD moved since (C1 CHANGED). PUSH290 audit PRESENT in HEAD tree, its record landed in HEAD — PUSH290 landed HEAD token `1e2bc1ae` for `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, token form as found `1e2bc1ae`, brief-expected full `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` is HEAD (PUSH291 start expected); HEAD at snapshot `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` token `1e2bc1ae`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: `ls-remote origin HEAD = 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`
  == local HEAD full SHA `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` (inventory and endprobe logs;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `1e2bc1ae`;
  remote value moved with HEAD before inventory snapshot).
- STATUS193 sibling snapshot-or-absent PRESENT at snapshot worktree:
  `STATUS193-AUDIT.md` PRESENT at snapshot (59005 B, 487 lines; script `scripts/test-status193.py` PRESENT 17038 B at snapshot worktree absent HEAD bundle ls-tree;
  `logs/phase-status193-*` count 6 at snapshot;
  `tmp/phase-status193` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `6159405056` start there. Folds no gate flip.
- RELEASE224 sibling snapshot-or-absent PRESENT settled at snapshot:
  `RELEASE224-AUDIT.md` PRESENT at snapshot (29609 B, 150 lines; script `scripts/test-release224.py` PRESENT 14375 B at snapshot;
  `logs/phase-release224-*` count 2 at inventory snapshot (5 at endprobe);
  `tmp/phase-release224` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE223 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE223-AUDIT.md` PRESENT at snapshot (29296 B, 150 lines; script `scripts/test-release223.py` PRESENT 14355 B at snapshot;
  `logs/phase-release223-*` count 5 at snapshot;
  `tmp/phase-release223` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot. Folds no gate flip.
- HANGSYNTH180 sibling snapshot-or-absent ABSENT at snapshot:
  `acpi/HANGSYNTH180-AUDIT.md` ABSENT at snapshot (script `scripts/test-hangsynth180.py` ABSENT at snapshot;
  `logs/phase-hangsynth180-*` count 0 at snapshot;
  `tmp/phase-hangsynth180` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `READINESS-CHAIN: PASS-L5` carried lineage (HANGSYNTH179 PRESENT settled carried) only. Folds no gate flip.
- HANGSYNTH179 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH179-AUDIT.md` PRESENT at snapshot (69387 B, 240 lines; script `scripts/test-hangsynth179.py` PRESENT 15514 B at snapshot;
  `logs/phase-hangsynth179-*` count 6 at snapshot;
  `tmp/phase-hangsynth179` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- HANGSYNTH178 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH178-AUDIT.md` PRESENT at snapshot (70750 B, 228 lines; script `scripts/test-hangsynth178.py` PRESENT 15353 B at snapshot;
  `logs/phase-hangsynth178-*` count 7 at snapshot;
  `tmp/phase-hangsynth178` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `READINESS-CHAIN: PASS-L5` there as found at inventory snapshot. Folds no gate flip.
- STOCKSESS48 sibling snapshot-or-absent PRESENT settled at snapshot:
  `STOCKSESS48-AUDIT.md` PRESENT at snapshot (15033 B, 194 lines; script `scripts/test-stocksess48.py` PRESENT 11961 B at snapshot;
  `logs/phase-stocksess48-*` count 6 at snapshot;
  `tmp/phase-stocksess48` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `SLOT-ORDER-PROVEN` there as found, HEAD token `1e2bc1ae` there as found. Folds no gate flip.
- PHOTOREC44 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PHOTOREC44-AUDIT.md` PRESENT at snapshot (12935 B, 149 lines; script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot;
  `logs/phase-photorec44-*` count 6 at snapshot;
  `tmp/phase-photorec44` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PITGATE43 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PITGATE43-AUDIT.md` PRESENT at snapshot (9241 B, 185 lines; script `scripts/test-pitgate43.py` PRESENT 7935 B at snapshot;
  `logs/phase-pitgate43-*` count 6 at snapshot;
  `tmp/phase-pitgate43` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- PUSH291 sibling snapshot-or-absent ABSENT in-flight at snapshot:
  `PUSH291-AUDIT.md` ABSENT at inventory snapshot (script `scripts/test-push291.py` PRESENT 10642 B at snapshot;
  `logs/phase-push291-*` count 2 at inventory snapshot (3 at endprobe);
  `tmp/phase-push291` PRESENT at snapshot and at endprobe; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`; audit PRESENT in-flight at endprobe 4389 B, 50 lines) — HEAD actual governs via rev-parse, brief-expected start `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` is HEAD token `1e2bc1ae` at snapshot, PUSH291/PUSH292 may land after snapshot. Folds no gate flip.
- PUSH292 sibling snapshot-or-absent ABSENT at snapshot:
  `PUSH292-AUDIT.md` ABSENT at snapshot (script `scripts/test-push292.py` ABSENT at snapshot;
  `logs/phase-push292-*` count 0 at snapshot;
  `tmp/phase-push292` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — HEAD actual governs via rev-parse, successor may land after snapshot. Folds no gate flip.
- PUSH290 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in HEAD:
  `PUSH290-AUDIT.md` PRESENT at snapshot (4365 B, 50 lines; script `scripts/test-push290.py` PRESENT 10553 B at snapshot;
  `tmp/phase-push290` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob `164a9f1bf9bc0e9a28a6716861b3c332cae7de00`) — PUSH290 landed HEAD token `1e2bc1ae` (its record commit is `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, subject quoted C1). Supplies no gate flip.
- PUSH289 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in parent of HEAD:
  `PUSH289-AUDIT.md` PRESENT in HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob `c1e4b2866d70ee48a71952cf18376cffee6376ec`) — PUSH289 landed parent token `c4c2eedf` (its record commit is `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, subject quoted C1). Supplies no gate flip.
- PUSH288 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in grandparent of HEAD:
  `PUSH288-AUDIT.md` PRESENT in HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob `64a3f6bb3488aabe17a65ede97dee20dfbb6fc82`) — PUSH288 landed grandparent token `efb36023` (its record commit is `efb36023bb45727d245b83479d39736c3a5250cd`, subject quoted C1). Supplies no gate flip.
- ASSETS249 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `ASSETS249-AUDIT.md` PRESENT at snapshot (46357 B, 481 lines; script `scripts/test-assets249.py` PRESENT 30466 B at snapshot;
  `logs/phase-assets249-*` count 10 at snapshot;
  `tmp/phase-assets249` ABSENT at snapshot; absent from HEAD
  tree at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`) — disk `6536937472` start / `6483742720` end / `6479499264` endprobe there, gate FAIL there. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS193). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS193). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- STATUS192 carried (token form as found `c4c2eedf` for ancestor `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` in chain above; token form as found `efb36023` for ancestor `efb36023bb45727d245b83479d39736c3a5250cd` in chain above):
  `STATUS192-AUDIT.md` PRESENT in HEAD tree (script `scripts/test-status192.py` PRESENT at snapshot; `tmp/phase-status192` ABSENT) folds no gate flip.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS193 HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS193 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS193. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS193 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS45/DEVSESS44 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `1e2bc1ae` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE224 PRESENT settled at snapshot folds no photo; HANGSYNTH180 ABSENT at snapshot folds no photo; STOCKSESS48 PRESENT settled at snapshot folds no photo; PUSH291 ABSENT in-flight at snapshot folds no photo; PUSH292 ABSENT at snapshot folds no photo; PUSH290 PRESENT in HEAD tree folds no photo; PHOTOREC44 PRESENT settled carries folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE224-settled/HANGSYNTH180-absent/STOCKSESS48-settled/PUSH291-in-flight/PUSH292-absent/PUSH290-in-HEAD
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
   invented this lane. RELEASE224 PIT 389B rc2 there folds no dump; HANGSYNTH180 ABSENT at snapshot folds no dump; STOCKSESS48 PRESENT settled at snapshot folds no dump; PITGATE43 PRESENT settled carried folds no dump (`Flash STOP unchanged` there); PUSH291 ABSENT in-flight at snapshot folds no dump.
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
   RELEASE224 PRESENT settled at snapshot folds no supply change; HANGSYNTH180 ABSENT at snapshot folds no supply change; STOCKSESS48 PRESENT settled at snapshot folds no supply change; PUSH291 ABSENT in-flight at snapshot folds no supply change; PUSH292 ABSENT at snapshot folds no supply change; PUSH290 PRESENT in HEAD tree folds no supply change.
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
   start `7048273920` margin `-393646080`, end `7048069120` margin
   `-393850880`, endprobe `7047237632` margin `-394682368`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS193 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS194 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS193 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS193 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE224 PRESENT settled at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS193,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH179 PRESENT settled carried at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE224 PRESENT settled at snapshot, carried). RELEASE224 PRESENT settled at snapshot, HANGSYNTH180 ABSENT at snapshot, STOCKSESS48 PRESENT settled at snapshot, PUSH291 ABSENT in-flight at snapshot, PUSH292 ABSENT at snapshot, PUSH290 PRESENT in HEAD tree and PUSH289 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS193 live `6159405056`, margin `-1282514944`;
  STATUS193 end `6159339520`, margin `-1282580480`;
  STATUS193 endprobe `6158860288`, margin `-1283059712`;
  STATUS192 live `7240089600`, margin `-201830400`;
  STATUS192 end `7240081408`, margin `-201838592`;
  STATUS192 endprobe `7240232960`, margin `-201687040`;
  ASSETS249 live `6536937472`, margin `-904982528`;
  ASSETS249 end `6483742720`, margin `-958177280`;
  ASSETS249 endprobe `6479499264`, margin `-962420736`;
  STATUS191 live `7254343680`, margin `-187576320`;
  STATUS190 live `7263412224`, margin `-178507776`;
  gate `7441920000`.
  delta STATUS194-start vs STATUS193-start `888868864`, STATUS194-start vs STATUS193-end `888934400`, STATUS194-start vs STATUS193-endprobe `889413632`, STATUS194 within-lane end-vs-start `-204800`, STATUS193 within-lane end-vs-start `-65536`.
  STATUS194-start vs STATUS192-start `-191815680`, vs STATUS192-end `-191807488`, vs STATUS192-endprobe `-191959040`.
  STATUS193 snapshot carried was 2026-12-12T10:41:51.504002+02:00 (end 2026-12-12T10:41:52.205710+02:00, endprobe 2026-12-12T10:41:59.084619+02:00).
  STATUS192 snapshot carried was 2026-12-12T10:37:53.312306+02:00 (end 2026-12-12T10:37:53.981861+02:00, endprobe 2026-12-12T10:38:09.686903+02:00).
  ASSETS249 snapshot carried was 2026-12-12T10:39:29.182896+02:00 (end 2026-12-12T10:39:43.848707+02:00, endprobe 2026-12-12T10:39:45.173924+02:00).
  (older carried values via STATUS193 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS194 inventory start:
  `DF_FREE 7048273920`, margin `-393646080` vs gate `7441920000` at 2026-12-12T10:44:52.228930+02:00
  snapshot (inventory log). `7048273920 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS193 start:
  `7048273920-6159405056=888868864` free (delta token `888868864`).
  Second snapshot at inventory end: `7048069120`, margin `-393850880`
  at 2026-12-12T10:44:53.358219+02:00,
  delta vs start `-204800` (volatile within-lane, concurrent lanes),
  delta vs STATUS193 start `888664064`, delta vs STATUS193 end `888729600`, delta vs STATUS193 endprobe `889208832`. STATUS193 within-lane carried:
  end vs start `-65536`. Third reading endprobe: `7047237632`, margin `-394682368`
  at 2026-12-12T10:45:01.061536+02:00 (endprobe log),
  delta vs start `-1036288`, delta vs end `-831488`, delta vs STATUS193 start `887832576`, delta vs STATUS193 end `887898112`, delta vs STATUS193 endprobe `888377344` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS194
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS193→194 delta `888868864` folds no growth claim;
  re-measure live before any build. Margin went from STATUS193 `-1282514944` to `-393646080` — **watch gate `7441920000` prominently: FAIL at STATUS194 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (7047237632+1366644356=8413881988 > 7441920000; start-form 7048273920+1366644356=8414918276 > 7441920000; end-form 7048069120+1366644356=8414713476 > 7441920000; post-crossing margins `972998276` / `972793476` / `971961988`).
- RELEASE224-settled/HANGSYNTH180-absent/STOCKSESS48-settled/PUSH291-in-flight/PUSH292-absent/PUSH290-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` → `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS194 snapshot
  2026-12-12T10:44:52.228930+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T10:44:52.228930+02:00): LIVE remaining
  `9.70` h to the fd10 20:26 crossing (`9:41` remaining, 34903 s),
  `9.70` h to the pack10 20:26 crossing (`9:41` remaining, 34917 s),
  `11.20` h to the 21:56 crossing (`11:11` remaining, 40318 s)
  today 2026-12-12 (+02:00) — brief-rounded `9.7` / `11.2` h. STATUS193 carried remaining tokens:
  `9.75` / `11.25` / `9:44` / `11:14` / `35084` / `35098` / `40499`. STATUS192 carried remaining tokens:
  `9.81` / `9.82` / `11.32` / `9:48` / `11:18` / `35323` / `35337` / `40738`. ASSETS249 carried snapshot times above. STATUS191 carried remaining tokens:
  `9.86` / `9.87` / `11.37` / `9:51` / `11:21` / `35501` / `35515` / `40916`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE224 PRESENT settled at snapshot / RELEASE223 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE224-AUDIT.md` PRESENT settled at snapshot (29609 B, 150 lines, script `scripts/test-release224.py` PRESENT 14375 B at snapshot, logs count 2 at inventory snapshot (5 at endprobe), tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE223-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 29296 B, script PRESENT 14355 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY47-AUDIT.md` PRESENT settled carried at snapshot (`RUNBOOK-CURRENT` there, `SLOT-ORDER-PROVEN` there) folds none.
`STOCKSESS48-AUDIT.md` PRESENT settled at snapshot (`SLOT-ORDER-PROVEN` there) folds none.
`acpi/HANGSYNTH180-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH179-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 69387 B, script PRESENT 15514 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH178-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 70750 B, script PRESENT 15353 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC44-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12935 B, script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE43-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 9241 B, script PRESENT 7935 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH291-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT at inventory snapshot, script PRESENT at snapshot, logs count 2 at inventory snapshot, tmp PRESENT, absent from HEAD tree) folds none.
`PUSH292-AUDIT.md` ABSENT at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp ABSENT, absent from HEAD tree) folds none.
`PUSH290-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4365 B, script PRESENT at snapshot, PRESENT in HEAD tree, blob `164a9f1bf9bc0e9a28a6716861b3c332cae7de00`) folds none.
`STATUS193-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 59005 B, script PRESENT 17038 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script PRESENT 30466 B at snapshot, logs count 10, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, subject quoted C1, moved once since STATUS193) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE224 PRESENT settled at snapshot nor
RELEASE223 PRESENT settled carried at snapshot nor
HANGSYNTH180 ABSENT at snapshot nor HANGSYNTH179 PRESENT settled carried at snapshot nor STOCKSESS48 PRESENT settled at snapshot nor PHOTOREC44 PRESENT settled carried at snapshot nor PITGATE43 PRESENT settled carried at snapshot nor PUSH291 ABSENT in-flight at snapshot nor PUSH292 ABSENT at snapshot nor PUSH290 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status194.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `1e2bc1ae` + short token `1e2bc1a`
  + full SHA `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` as found, token form as found `1e2bc1ae` + parent token `c4c2eedf` — token form as found `c4c2eedf` — + short token `c4c2eed` (token form as found `c4c2eedf`) + full SHA
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5` == HEAD `1e2bc1ae1bb9bf6dfad044cb6d41c9b751b39ca5`, `0 0`, equality verdict unchanged),
  disk tokens `7048273920` / `-393646080` / `7048069120` / `-393850880` / `7047237632` / `-394682368` / `-204800` / `-1036288` / `-831488` / `888868864` / `888934400` / `889413632` / `888664064` / `888729600` / `889208832` / `887832576` / `887898112` / `888377344` / `-191815680` / `-191807488` / `-191959040` / `6159405056` / `-1282514944` / `6159339520` / `-1282580480` / `6158860288` / `-1283059712` / `-65536` / `7240089600` / `-201830400` / `7240081408` / `-201838592` / `7240232960` / `-201687040` / `-8192` / `6536937472` / `-904982528` / `6483742720` / `-958177280` / `6479499264` / `-962420736` / `7254343680` / `-187576320` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7048273920` / `8414918276` / `8414713476` / `8413881988` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `9.70` / `11.20` / `9:41` / `11:11` / `34903` / `34917` / `40318` / `9.7` / `11.2` / `9.75` / `11.25` / `9:44` / `11:14` / `35084` / `35098` / `40499` / `9.81` / `9.82` / `11.32` / `9:48` / `11:18` / `35323` / `35337` / `40738` / `9.86` / `9.87` / `11.37` / `9:51` / `11:21` / `35501` / `35515` / `40916`,
  snapshot time `2026-12-12T10:44:52.228930+02:00` / `2026-12-12T10:44:53.358219+02:00` / `2026-12-12T10:45:01.061536+02:00` / `2026-12-12T10:41:51.504002+02:00` / `2026-12-12T10:41:52.205710+02:00` / `2026-12-12T10:41:59.084619+02:00` / `2026-12-12T10:37:53.312306+02:00` / `2026-12-12T10:37:53.981861+02:00` / `2026-12-12T10:38:09.686903+02:00` / `2026-12-12T10:39:29.182896+02:00`), named-source tokens per
  source file (STATUS193, RELEASE224 settled, RELEASE223 settled carried, HANGSYNTH179 settled carried, HANGSYNTH178 settled carried, STOCKSESS48 settled, PHOTOREC44 settled carried, PITGATE43 settled carried, PUSH290 in-HEAD, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE224 settled asserted via named-source tokens, HANGSYNTH179 settled carried asserted via named-source tokens, STOCKSESS48 settled asserted via named-source tokens, PHOTOREC44 settled carried asserted via named-source tokens, PUSH290 in-HEAD asserted via named-source tokens, HANGSYNTH180 absent print only, PUSH291 in-flight print only, PUSH292 absent print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status194/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status194.py` rc0
  `RESULT PASS` (`logs/phase-status194-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status194.py --seed` rc1
  FAIL on flipped token (`logs/phase-status194-seed.log`).
- Cleanup: `tmp/phase-status194/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status194-pass-postclean.log`,
  `logs/phase-status194-cleanup.log`).
