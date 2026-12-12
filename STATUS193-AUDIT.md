# STATUS193-AUDIT — status delta since STATUS192 (report only)

Lane STATUS193. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status193/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status193-*.log`. Harness: `scripts/test-status193.py`.

**DISK-GATE FAIL (prominent)**: live free `6159405056` BELOW gate
`7441920000` by `1282514944` at snapshot start — FAIL, PASS required
before any build (§Disk/C7). ASSETS249 DF dropped to ~6.48GB
(`6536937472` start / `6483742720` end / `6479499264` endprobe there);
STATUS193 start is lower still.

Inventory snapshot `logs/phase-status193-inventory.log`, snapshot
2026-12-12T10:41:51.504002+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T10:41:52.205710+02:00. Endprobe
`logs/phase-status193-endprobe.log` at
2026-12-12T10:41:59.084619+02:00 (§Disk). STATUS192 snapshot carried was
2026-12-12T10:37:53.312306+02:00 (end 2026-12-12T10:37:53.981861+02:00,
endprobe 2026-12-12T10:38:09.686903+02:00),
live disk `7240089600` there. Concurrent siblings at freeze:

- HEAD is commit `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (full
  `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, HEADshort-as-found token `c4c2eedf`,
  short token `c4c2eed` — token form as found `c4c2eedf`, plus
  STATUS192 HEAD token `efb36023` (token form as found `efb36023`, plus
  brief-expected PUSH290 start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed` — token form as found `c4c2eedf`) for PUSH290 —
  HEAD actual full as found governs));
  parent `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short
  token `efb3602` — token form as found `efb36023`). One commit landed
  since STATUS192 freeze: HEAD changed
  `efb36023bb45727d245b83479d39736c3a5250cd` → `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`
  (PUSH289 record landed `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` as its push289-record commit via PUSH290; PUSH290 push of `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` completed before inventory snapshot, see C3; HEAD subject
  `work: push289 record, status191, release190, health216, assets203, tmpimage191`,
  12 files changed, 2339 insertions(+); parent subject
  `work: push288 record, status191, release189, health215, assets202, tmpimage190`,
  10 files changed, 1695 insertions(+)).
- `STATUS192-AUDIT.md` PRESENT at snapshot worktree (58058 B, 486 lines; script
  `scripts/test-status192.py` PRESENT 17479 B at snapshot worktree, absent from HEAD bundle ls-tree,
  logs count 6,
  `tmp/phase-status192` ABSENT = lane cleaned; absent from HEAD tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7240089600` start / `7240081408` end there.
- `RELEASE222-AUDIT.md` PRESENT settled at snapshot (29640 B, 150 lines; script `scripts/test-release222.py` PRESENT 14348 B at snapshot, logs count 5,
  `tmp/phase-release222` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot; PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there; HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` at snapshot governs via rev-parse; brief-expected PUSH290 start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD token `c4c2eedf`; PUSH290 push of `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` completed before inventory snapshot, its audit `PUSH290-AUDIT.md` PRESENT settled at snapshot, not folded beyond snapshot-or-absent; its push289-record commit `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` arrived via PUSH290 commit);
  folds no gate flip.
- `acpi/HANGSYNTH178-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 70750 B, 228 lines at inventory snapshot, script `scripts/test-hangsynth178.py` PRESENT 15353 B at snapshot, logs count 7,
  `tmp/phase-hangsynth178` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`READINESS-CHAIN: PASS-L5` there as found at inventory snapshot); folds no gate flip.
- `PHOTOREC44-AUDIT.md` PRESENT settled at snapshot (12935 B, 149 lines; script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot, logs count 6,
  `tmp/phase-photorec44` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`PHOTO-CURRENT` there as found at snapshot; HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` token `c4c2eedf` there; no photo landed); folds no gate flip.
- `PUSH290-AUDIT.md` PRESENT settled at snapshot (4365 B, 50 lines; script `scripts/test-push290.py` PRESENT 10553 B at snapshot, logs count 5,
  `tmp/phase-push290` ABSENT at snapshot = lane cleaned; absent from HEAD tree, its commit is HEAD) —
  snapshot-or-absent PRESENT settled at snapshot (brief-expected start `efb36023bb45727d245b83479d39736c3a5250cd` is parent token `efb36023` at snapshot; its commit `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD at snapshot token `c4c2eedf`; PUSH290 push completed before inventory snapshot); folds no gate flip.
- `PUSH291-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script `scripts/test-push291.py` ABSENT at snapshot, logs count 0,
  `tmp/phase-push291` PRESENT at endprobe = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT in-flight at snapshot (brief-expected start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD token `c4c2eedf` at snapshot; PUSH291 may land after snapshot, successor-lane recheck, not folded); folds no gate flip.
- `PUSH289-AUDIT.md` PRESENT in HEAD tree, its record landed in HEAD (`c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, blob `c1e4b2866d70ee48a71952cf18376cffee6376ec`); `PUSH288-AUDIT.md` PRESENT in HEAD tree, its record landed in parent of HEAD (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS192 claim → current evidence token → verdict)

| # | STATUS192 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `efb3602`, full `efb36023bb45727d245b83479d39736c3a5250cd` (HEADshort-as-found token `efb36023`, short token `efb3602` — token form as found `efb36023`); parent `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5` — token form as found `90108f5a`) (`STATUS192-AUDIT.md` C1) | HEAD short `c4c2eed`, full `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (HEADshort-as-found token `c4c2eedf`, short token `c4c2eed` — token form as found `c4c2eedf`, plus STATUS192 HEAD token `efb36023`, token form as found `efb36023`, plus brief-expected PUSH290 start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` token `c4c2eedf` — token form as found `c4c2eedf`); parent `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602` — token form as found `efb36023`), grandparent `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5` — token form as found `90108f5a`), ancestor `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91` — token form as found `02b8b911`), ancestor `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509` — token form as found `16845090`), ancestor `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`), ancestor `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c` — token form as found `a054e7cb`), ancestor `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3` — token form as found `e49d1e39`), ancestor `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183` — token form as found `50521830`). One commit landed since STATUS192 freeze (HEAD `efb36023bb45727d245b83479d39736c3a5250cd` → `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`; PUSH289 record landed `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` via PUSH290). HEAD subject (quoted): `work: push289 record, status191, release190, health216, assets203, tmpimage191`, 12 files changed, 2339 insertions(+). Parent subject: `work: push288 record, status191, release189, health215, assets202, tmpimage190`, 10 files changed, 1695 insertions(+). Grandparent subject: `work: push287 record, status190, release188, health214, assets201, tmpimage189`, 11 files changed, 2132 insertions(+). `STATUS192-AUDIT.md` PRESENT at snapshot worktree absent HEAD tree; `RELEASE222-AUDIT.md` PRESENT settled at snapshot; `acpi/HANGSYNTH178-AUDIT.md` PRESENT settled at snapshot; `PHOTOREC44-AUDIT.md` PRESENT settled at snapshot; `PUSH290-AUDIT.md` PRESENT settled at snapshot; `PUSH291-AUDIT.md` ABSENT in-flight at snapshot; `PUSH289-AUDIT.md` PRESENT in HEAD tree (PUSH289 landed HEAD token `c4c2eedf` — token form as found `c4c2eedf`, full as found governs, via PUSH290 commit); `PUSH288-AUDIT.md` PRESENT in HEAD tree (PUSH288 landed parent token `efb36023` — token form as found `efb36023`, via PUSH289 commit). Living-doc blobs UNCHANGED at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS192-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS192 carried) | UNCHANGED |
| C3 | Remote equality at STATUS192 snapshot: `git ls-remote origin HEAD = efb36023bb45727d245b83479d39736c3a5250cd` == local HEAD `efb36023bb45727d245b83479d39736c3a5250cd` at STATUS192 endprobe; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS192-AUDIT.md` C3) | Equality holds at STATUS193 inventory and endprobe: `ls-remote origin HEAD = c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` == local HEAD full SHA `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` at endprobe 2026-12-12T10:41:59.084619+02:00 (endprobe log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot and endprobe; HEAD value itself moved token `c4c2eedf`, C1; remote value moved with HEAD before inventory snapshot, verdict UNCHANGED per STATUS192 precedent). Brief-expected start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD at snapshot token `c4c2eedf`; PUSH290 commit+push landed c4c2eedf before inventory snapshot 2026-12-12T10:41:51.504002+02:00, equality already holds there — no transient count folded. Any later push (PUSH291 audit in-flight at snapshot, a successor commit may land PUSH290 record) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS192-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE222 PRESENT settled at snapshot folds no photo; HANGSYNTH178 PRESENT settled at snapshot folds no photo; PHOTOREC44 PRESENT settled at snapshot folds no photo (`PHOTO-CURRENT` there); PUSH290 PRESENT settled at snapshot folds no photo; PUSH291 ABSENT in-flight at snapshot folds no photo; PUSH289 PRESENT in HEAD tree folds no photo; PHOTOREC43 PRESENT settled folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS192-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS192; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS192-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7240089600` margin `-201830400` vs gate `7441920000`, start `7240089600` end `7240081408`, within-lane `-8192`; **DISK-GATE FAIL** there (`STATUS192-AUDIT.md` C7) | STATUS193 live `6159405056` margin `-1282514944` at 2026-12-12T10:41:51.504002+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `6159405056` BELOW gate `7441920000` by `1282514944`** — gate watch remains gate-FAIL, not margin-shrink. STATUS192 `7240089600` / `-201830400` start and `7240081408` / `-201838592` end carried; delta `-1080684544` vs STATUS192 start and `-1080676352` vs STATUS192 end (start-vs-end form). End `6159339520` margin `-1282580480`, within-lane `-65536`. Endprobe `6158860288` margin `-1283059712` at 2026-12-12T10:41:59.084619+02:00 (endprobe log; §Disk), delta vs start `-544768`, delta vs end `-479232`, still below gate. ASSETS249 carried `6536937472` start / `-904982528`, `6483742720` end / `-958177280`, `6479499264` endprobe / `-962420736`; STATUS193 start vs ASSETS249 start `-377532416`, vs ASSETS249 end `-324337664`, vs ASSETS249 endprobe `-320094208`. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS193 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS192-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` identical to STATUS192 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS192 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE222 PRESENT settled at snapshot folds no flash GO; HANGSYNTH178 PRESENT settled at snapshot folds no flash GO; PHOTOREC44 PRESENT settled at snapshot folds no flash GO; PUSH290 PRESENT settled at snapshot folds no flash GO; PUSH291 ABSENT in-flight at snapshot folds no flash GO; PUSH289 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS192-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (no new bundle for PHONE-READY, §Git); RELEASE222 PRESENT settled at snapshot supplies no U-gap reopening; HANGSYNTH178 PRESENT settled at snapshot supplies no U-gap reopening; PHOTOREC44 PRESENT settled at snapshot supplies no U-gap reopening; PUSH290 PRESENT settled at snapshot supplies no U-gap reopening; PUSH291 ABSENT in-flight at snapshot supplies no U-gap reopening; PUSH289 PRESENT in HEAD tree supplies no U-gap reopening; PHOTOREC43 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS192-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE222 PRESENT settled at snapshot supplies none; HANGSYNTH178 PRESENT settled at snapshot supplies none; PHOTOREC44 PRESENT settled at snapshot supplies none; PUSH290 PRESENT settled at snapshot supplies none; PUSH291 ABSENT in-flight at snapshot supplies none; PUSH289 PRESENT in HEAD tree supplies none; PHOTOREC43 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE221-AUDIT.md` sibling snapshot-or-absent in STATUS192 was `RELEASE221-AUDIT.md` PRESENT settled at snapshot in STATUS192 (§Git form carried) (`STATUS192-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE222-AUDIT.md` PRESENT settled at snapshot (29640 B, 150 lines, script `scripts/test-release222.py` PRESENT 14348 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE221-AUDIT.md` PRESENT settled carried at snapshot folds none (29653 B, 150 lines, script PRESENT, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree). `acpi/HANGSYNTH178-AUDIT.md` PRESENT settled at snapshot folds none. `PHOTOREC44-AUDIT.md` PRESENT settled at snapshot folds none. `PUSH290-AUDIT.md` PRESENT settled at snapshot folds none. `PUSH291-AUDIT.md` ABSENT in-flight at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS192-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS192 carried + live readlink this lane). No fetch verdict since STATUS192 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS192-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH178-AUDIT.md` PRESENT settled at snapshot (177 PRESENT settled carried), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE222 PRESENT settled at snapshot. RELEASE222 PRESENT settled at snapshot folds no chain flip; HANGSYNTH178 PRESENT settled at snapshot folds no chain flip; PHOTOREC44 PRESENT settled at snapshot folds no chain flip; PUSH290 PRESENT settled at snapshot folds no chain flip; PUSH291 ABSENT in-flight at snapshot folds no chain flip; PUSH289 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS192 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS192) stands; RELEASE222 PRESENT settled at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH178 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE222 PRESENT settled at snapshot,
HANGSYNTH178 PRESENT settled at snapshot, PHOTOREC44 PRESENT settled at snapshot, PUSH290 PRESENT settled at snapshot, PUSH291 ABSENT in-flight at snapshot, PUSH289 PRESENT in HEAD tree and
PUSH288 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS192 snapshot (2026-12-12T10:37:53.312306+02:00, HEAD `efb36023bb45727d245b83479d39736c3a5250cd`):
`STATUS192-AUDIT.md` PRESENT at snapshot worktree (58058 B, 486 lines; script PRESENT 17479 B worktree absent HEAD, logs count 6, tmp ABSENT;
absent HEAD tree; `CLAIMS: 13`, `CHANGED: 2` there, disk `7240089600` start / `7240081408` end there);
`RELEASE222-AUDIT.md` PRESENT settled at snapshot (29640 B, 150 lines; script PRESENT 14348 B, logs count 5, tmp ABSENT;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE221-AUDIT.md` PRESENT settled carried at snapshot (29653 B, 150 lines; script PRESENT, logs count 6, tmp ABSENT;
absent from HEAD tree; PIT 389B rc2 there `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`acpi/HANGSYNTH178-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 70750 B, 228 lines, script PRESENT 15353 B, logs count 7, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there at inventory snapshot; folds no gate flip);
`acpi/HANGSYNTH177-AUDIT.md` PRESENT settled carried at snapshot (58602 B, 212 lines; script PRESENT 13589 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`PHOTOREC44-AUDIT.md` PRESENT settled at snapshot (12935 B, 149 lines; script PRESENT 7767 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `PHOTO-CURRENT` there; folds no gate flip);
`PHOTOREC43-AUDIT.md` PRESENT settled carried at snapshot (12687 B, 142 lines; script PRESENT, folds no gate flip);
`PITGATE43-AUDIT.md` PRESENT settled carried at snapshot (9241 B, 185 lines; script PRESENT 7935 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there; folds no gate flip);
`PUSH290-AUDIT.md` PRESENT settled at snapshot (4365 B, 50 lines; script PRESENT 10553 B, logs count 5, tmp ABSENT;
absent from HEAD tree, its commit is HEAD; folds no gate flip);
`PUSH291-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT, logs count 0, tmp PRESENT at endprobe;
absent from HEAD tree; brief-expected start is HEAD; folds no gate flip);
`PUSH289-AUDIT.md` PRESENT in HEAD tree at snapshot (4213 B, 48 lines; script PRESENT, PRESENT in HEAD tree, blob `c1e4b2866d70ee48a71952cf18376cffee6376ec`; folds no gate flip);
`PUSH288-AUDIT.md` PRESENT in HEAD tree at snapshot (4435 B, 49 lines; script PRESENT, PRESENT in HEAD tree, blob `64a3f6bb3488aabe17a65ede97dee20dfbb6fc82`; folds no gate flip);
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (46357 B, 481 lines; script PRESENT 30466 B, logs count 10, tmp ABSENT;
absent from HEAD tree; disk `6536937472` start there; folds no gate flip).
HEAD moved since STATUS192 snapshot (`efb36023bb45727d245b83479d39736c3a5250cd` → `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, PUSH289 record landed `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` via PUSH290, C1 CHANGED),
remote value moved with HEAD before inventory snapshot (remote `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` == local `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, `0 0` at inventory and endprobe, C3 verdict UNCHANGED),
and the disk value moved among STATUS192 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE222-settled folds none; HANGSYNTH178-settled folds none; PHOTOREC44-settled folds none; PUSH290-settled folds none; PUSH291-in-flight folds none; PUSH289-in-HEAD folds none; PITGATE43-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (token `c4c2eedf`, short token `c4c2eed`, subject `work: push289 record, status191, release190, health216, assets203, tmpimage191`); `efb36023bb45727d245b83479d39736c3a5250cd` (token `efb36023`, short token `efb3602`, subject `work: push288 record, status191, release189, health215, assets202, tmpimage190`); `90108f5aabf8acbd276bb27956e3c9510a58f085` (token `90108f5a`, short token `90108f5`, subject `work: push287 record, status190, release188, health214, assets201, tmpimage189`); `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91`, subject `work: push286 record, status189, release187, health213, assets200, tmpimage188`); `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509`, subject `work: push285 record, status188, release186, health212, assets199, tmpimage187`); `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2`, subject `work: push284 record, status187, release185, health211, assets198, tmpimage186`); `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c`, subject `work: push283 record, status186, release184, health210, assets197, tmpimage185`); `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3`, subject `work: push282 record, status185, release183, health209, assets196, tmpimage184`); `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183`, subject carried in STATUS192 chain).
  HEAD subject (quoted verbatim from `git log`):
  `work: push289 record, status191, release190, health216, assets203, tmpimage191`.
  Bundle = ASSETS203/HEALTH216/PUSH289/RELEASE190/STATUS191/TMPIMAGE191 audits + scripts (12 files changed, 2339 insertions(+))
  (inventory `show --stat`; `scripts/test-status192.py` not in HEAD bundle ls-tree, PRESENT worktree only; `STATUS192-AUDIT.md` absent HEAD tree at snapshot).
  Parent bundle = ASSETS202/HEALTH215/PUSH288/RELEASE189/TMPIMAGE190 audits + scripts (10 files changed, 1695 insertions(+)) (inventory log). Grandparent bundle (11 files changed, 2132 insertions(+)) per inventory chain.
  `RELEASE222-AUDIT.md` /
  `acpi/HANGSYNTH178-AUDIT.md` /
  `PHOTOREC44-AUDIT.md` /
  `PUSH290-AUDIT.md` /
  `PUSH291-AUDIT.md` /
  `PUSH289-AUDIT.md` /
  `PUSH288-AUDIT.md` /
  `PUSH287-AUDIT.md` /
  `PUSH286-AUDIT.md` /
  `PUSH285-AUDIT.md` /
  `PUSH283-AUDIT.md` /
  `PUSH282-AUDIT.md` /
  `PUSH281-AUDIT.md` /
  `PUSH280-AUDIT.md` /
  `STATUS192-AUDIT.md` /
  `STATUS193-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD bundle except PUSH289/PUSH288/PUSH287/PUSH286/PUSH285/PUSH283/PUSH282/PUSH281/PUSH280/STATUS191/STATUS190/STATUS189 which ARE in HEAD tree via bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS192 headline HEAD was `efb36023bb45727d245b83479d39736c3a5250cd`
  — HEAD moved since (C1 CHANGED). PUSH289 audit PRESENT in HEAD tree, its record landed in HEAD — PUSH289 landed HEAD token `c4c2eedf` for `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, token form as found `c4c2eedf`, brief-expected full `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD (PUSH291 start expected); HEAD at snapshot `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` token `c4c2eedf`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: `ls-remote origin HEAD = c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`
  == local HEAD full SHA `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` (inventory and endprobe logs;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `c4c2eedf`;
  remote value moved with HEAD before inventory snapshot).
- STATUS192 sibling snapshot-or-absent PRESENT at snapshot worktree:
  `STATUS192-AUDIT.md` PRESENT at snapshot (58058 B, 486 lines; script `scripts/test-status192.py` PRESENT 17479 B at snapshot worktree absent HEAD bundle ls-tree;
  `logs/phase-status192-*` count 6 at snapshot;
  `tmp/phase-status192` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7240089600` start there. Folds no gate flip.
- RELEASE222 sibling snapshot-or-absent PRESENT settled at snapshot:
  `RELEASE222-AUDIT.md` PRESENT at snapshot (29640 B, 150 lines; script `scripts/test-release222.py` PRESENT 14348 B at snapshot;
  `logs/phase-release222-*` count 5 at snapshot;
  `tmp/phase-release222` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE221 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE221-AUDIT.md` PRESENT at snapshot (29653 B, 150 lines; script `scripts/test-release221.py` PRESENT at snapshot;
  `logs/phase-release221-*` count 6 at snapshot;
  `tmp/phase-release221` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot. Folds no gate flip.
- HANGSYNTH178 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH178-AUDIT.md` PRESENT at snapshot (70750 B, 228 lines; script `scripts/test-hangsynth178.py` PRESENT 15353 B at snapshot;
  `logs/phase-hangsynth178-*` count 7 at snapshot;
  `tmp/phase-hangsynth178` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `READINESS-CHAIN: PASS-L5` there as found at inventory snapshot. Folds no gate flip.
- HANGSYNTH177 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `acpi/HANGSYNTH177-AUDIT.md` PRESENT at snapshot (58602 B, 212 lines; script `scripts/test-hangsynth177.py` PRESENT 13589 B at snapshot;
  `logs/phase-hangsynth177-*` count 6 at snapshot;
  `tmp/phase-hangsynth177` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- PHOTOREC44 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PHOTOREC44-AUDIT.md` PRESENT at snapshot (12935 B, 149 lines; script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot;
  `logs/phase-photorec44-*` count 6 at snapshot;
  `tmp/phase-photorec44` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `PHOTO-CURRENT` there as found, HEAD token `c4c2eedf` there as found. Folds no gate flip.
- PHOTOREC43 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PHOTOREC43-AUDIT.md` PRESENT at snapshot (12687 B, 142 lines; script PRESENT at snapshot;
  absent from HEAD tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `PHOTO-CURRENT` there as found. Folds no gate flip.
- PITGATE43 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `PITGATE43-AUDIT.md` PRESENT at snapshot (9241 B, 185 lines; script `scripts/test-pitgate43.py` PRESENT 7935 B at snapshot;
  `logs/phase-pitgate43-*` count 6 at snapshot;
  `tmp/phase-pitgate43` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — `Flash STOP unchanged` there, `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- PUSH290 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PUSH290-AUDIT.md` PRESENT at snapshot (4365 B, 50 lines; script `scripts/test-push290.py` PRESENT 10553 B at snapshot;
  `logs/phase-push290-*` count 5 at snapshot;
  `tmp/phase-push290` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, its commit is HEAD) — HEAD actual governs via rev-parse, brief-expected start `efb36023bb45727d245b83479d39736c3a5250cd` is parent token `efb36023` at snapshot, PUSH290 push completed before inventory snapshot, its commit `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD token `c4c2eedf`. Folds no gate flip.
- PUSH291 sibling snapshot-or-absent ABSENT in-flight at snapshot:
  `PUSH291-AUDIT.md` ABSENT at snapshot (script `scripts/test-push291.py` ABSENT at snapshot;
  `logs/phase-push291-*` count 0 at snapshot;
  `tmp/phase-push291` PRESENT at endprobe; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — HEAD actual governs via rev-parse, brief-expected start `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` is HEAD token `c4c2eedf` at snapshot, PUSH291 may land after snapshot. Folds no gate flip.
- PUSH289 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in HEAD:
  `PUSH289-AUDIT.md` PRESENT at snapshot (4213 B, 48 lines; script `scripts/test-push289.py` PRESENT at snapshot;
  PRESENT in HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, blob `c1e4b2866d70ee48a71952cf18376cffee6376ec`) — PUSH289 landed HEAD token `c4c2eedf` (its record commit is `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, subject quoted C1). Supplies no gate flip.
- PUSH288 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in parent of HEAD:
  `PUSH288-AUDIT.md` PRESENT in HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, blob `64a3f6bb3488aabe17a65ede97dee20dfbb6fc82`) — PUSH288 landed parent token `efb36023` (its record commit is `efb36023bb45727d245b83479d39736c3a5250cd`, subject quoted C1). Supplies no gate flip.
- ASSETS249 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `ASSETS249-AUDIT.md` PRESENT at snapshot (46357 B, 481 lines; script `scripts/test-assets249.py` PRESENT 30466 B at snapshot;
  `logs/phase-assets249-*` count 10 at snapshot;
  `tmp/phase-assets249` ABSENT at snapshot; absent from HEAD
  tree at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`) — disk `6536937472` start / `6483742720` end / `6479499264` endprobe there, gate FAIL there. Folds no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS192). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS192). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- STATUS191 carried (token form as found `90108f5a` for ancestor `90108f5aabf8acbd276bb27956e3c9510a58f085` in chain above; token form as found `02b8b911` for ancestor `02b8b911b30f575552769d24127ce2cc0b00c618` in chain above):
  `STATUS191-AUDIT.md` PRESENT in HEAD tree (script `scripts/test-status191.py` PRESENT at snapshot; `tmp/phase-status191` ABSENT) folds no gate flip.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS192 HEAD `efb36023bb45727d245b83479d39736c3a5250cd`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS192 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS192. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS192 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS45/DEVSESS44 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `c4c2eedf` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE222 PRESENT settled at snapshot folds no photo; HANGSYNTH178 PRESENT settled at snapshot folds no photo; PHOTOREC44 PRESENT settled at snapshot folds no photo; PUSH290 PRESENT settled at snapshot folds no photo; PUSH291 ABSENT in-flight at snapshot folds no photo; PUSH289 PRESENT in HEAD tree folds no photo; PHOTOREC43 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE222-settled/HANGSYNTH178-settled/PHOTOREC44-settled/PUSH290-settled/PUSH291-in-flight/PUSH289-in-HEAD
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
   invented this lane. RELEASE222 PIT 389B rc2 there folds no dump; HANGSYNTH178 PRESENT settled at snapshot folds no dump; PHOTOREC44 PRESENT settled at snapshot folds no dump; PITGATE43 PRESENT settled carried folds no dump (`Flash STOP unchanged` there); PUSH290 PRESENT settled at snapshot folds no dump.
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
   RELEASE222 PRESENT settled at snapshot folds no supply change; HANGSYNTH178 PRESENT settled at snapshot folds no supply change; PHOTOREC44 PRESENT settled at snapshot folds no supply change; PUSH290 PRESENT settled at snapshot folds no supply change; PUSH291 ABSENT in-flight at snapshot folds no supply change; PUSH289 PRESENT in HEAD tree folds no supply change.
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
   start `6159405056` margin `-1282514944`, end `6159339520` margin
   `-1282580480`, endprobe `6158860288` margin `-1283059712`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS192 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS193 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS192 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS192 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE222 PRESENT settled at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS192,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH178 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE222 PRESENT settled at snapshot, carried). RELEASE222 PRESENT settled at snapshot, HANGSYNTH178 PRESENT settled at snapshot, PHOTOREC44 PRESENT settled at snapshot, PUSH290 PRESENT settled at snapshot, PUSH291 ABSENT in-flight at snapshot, PUSH289 PRESENT in HEAD tree and PUSH288 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS192 live `7240089600`, margin `-201830400`;
  STATUS192 end `7240081408`, margin `-201838592`;
  STATUS192 endprobe `7240232960`, margin `-201687040`;
  ASSETS249 live `6536937472`, margin `-904982528`;
  ASSETS249 end `6483742720`, margin `-958177280`;
  ASSETS249 endprobe `6479499264`, margin `-962420736`;
  STATUS191 live `7254343680`, margin `-187576320`;
  STATUS190 live `7263412224`, margin `-178507776`;
  gate `7441920000`.
  delta STATUS193-start vs STATUS192-start `-1080684544`, STATUS193-start vs STATUS192-end `-1080676352`, STATUS193-start vs STATUS192-endprobe `-1080827904`, STATUS193 within-lane end-vs-start `-65536`, STATUS192 within-lane end-vs-start `-8192`.
  STATUS192 snapshot carried was 2026-12-12T10:37:53.312306+02:00 (end 2026-12-12T10:37:53.981861+02:00, endprobe 2026-12-12T10:38:09.686903+02:00).
  ASSETS249 snapshot carried was 2026-12-12T10:39:29.182896+02:00 (end 2026-12-12T10:39:43.848707+02:00, endprobe 2026-12-12T10:39:45.173924+02:00).
  STATUS191 snapshot carried was 2026-12-12T10:34:55.061206+02:00 (end 2026-12-12T10:34:55.685316+02:00, endprobe 2026-12-12T10:35:04.301682+02:00).
  (older carried values via STATUS192 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS193 inventory start:
  `DF_FREE 6159405056`, margin `-1282514944` vs gate `7441920000` at 2026-12-12T10:41:51.504002+02:00
  snapshot (inventory log). `6159405056 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS192 start:
  `6159405056-7240089600=-1080684544` free (delta token `-1080684544`).
  Second snapshot at inventory end: `6159339520`, margin `-1282580480`
  at 2026-12-12T10:41:52.205710+02:00,
  delta vs start `-65536` (volatile within-lane, concurrent lanes),
  delta vs STATUS192 start `-1080750080`, delta vs STATUS192 end `-1080741888`, delta vs STATUS192 endprobe `-1080893440`. STATUS192 within-lane carried:
  end vs start `-8192`. Third reading endprobe: `6158860288`, margin `-1283059712`
  at 2026-12-12T10:41:59.084619+02:00 (endprobe log),
  delta vs start `-544768`, delta vs end `-479232`, delta vs STATUS192 start `-1081229312`, delta vs STATUS192 end `-1081221120`, delta vs STATUS192 endprobe `-1081372672` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS193
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS192→193 delta `-1080684544` folds no growth claim;
  re-measure live before any build. Margin went from STATUS192 `-201830400` to `-1282514944` — **watch gate `7441920000` prominently: FAIL at STATUS193 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (6158860288+1366644356=7525504644 > 7441920000; start-form 6159405056+1366644356=7526049412 > 7441920000; end-form 6159339520+1366644356=7525983876 > 7441920000).
- RELEASE222-settled/HANGSYNTH178-settled/PHOTOREC44-settled/PUSH290-settled/PUSH291-in-flight/PUSH289-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `efb36023bb45727d245b83479d39736c3a5250cd` → `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS193 snapshot
  2026-12-12T10:41:51.504002+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T10:41:51.504002+02:00): LIVE remaining
  `9.75` h to the fd10 20:26 crossing (`9:44` remaining, 35084 s),
  `9.75` h to the pack10 20:26 crossing (`9:44` remaining, 35098 s),
  `11.25` h to the 21:56 crossing (`11:14` remaining, 40499 s)
  today 2026-12-12 (+02:00) — brief-rounded `9.8` / `11.3` h. STATUS192 carried remaining tokens:
  `9.81` / `9.82` / `11.32` / `9:48` / `11:18` / `35323` / `35337` / `40738`. ASSETS249 carried snapshot times above. STATUS191 carried remaining tokens:
  `9.86` / `9.87` / `11.37` / `9:51` / `11:21` / `35501` / `35515` / `40916`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE222 PRESENT settled at snapshot / RELEASE221 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE222-AUDIT.md` PRESENT settled at snapshot (29640 B, 150 lines, script `scripts/test-release222.py` PRESENT 14348 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE221-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 29653 B, script PRESENT at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY47-AUDIT.md` PRESENT settled carried at snapshot (`RUNBOOK-CURRENT` there, `SLOT-ORDER-PROVEN` there) folds none.
`acpi/HANGSYNTH178-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 70750 B, script PRESENT 15353 B at snapshot, logs count 7, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH177-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 58602 B, script PRESENT 13589 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC44-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 12935 B, script `scripts/test-photorec44.py` PRESENT 7767 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE43-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 9241 B, script PRESENT 7935 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH290-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 4365 B, script PRESENT 10553 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH291-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 0, tmp PRESENT at endprobe, absent from HEAD tree) folds none.
`PUSH289-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4213 B, script PRESENT at snapshot, PRESENT in HEAD tree, blob `c1e4b2866d70ee48a71952cf18376cffee6376ec`) folds none.
`PUSH288-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4435 B, script PRESENT at snapshot, PRESENT in HEAD tree, blob `64a3f6bb3488aabe17a65ede97dee20dfbb6fc82`) folds none.
`STATUS192-AUDIT.md` PRESENT at snapshot worktree (audit PRESENT 58058 B, script PRESENT 17479 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`ASSETS249-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 46357 B, script PRESENT 30466 B at snapshot, logs count 10, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
Neither HEAD (`c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, subject quoted C1, moved once since STATUS192) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE222 PRESENT settled at snapshot nor
RELEASE221 PRESENT settled carried at snapshot nor
HANGSYNTH178 PRESENT settled at snapshot nor PHOTOREC44 PRESENT settled at snapshot nor PITGATE43 PRESENT settled carried at snapshot nor PUSH290 PRESENT settled at snapshot nor PUSH291 ABSENT in-flight at snapshot nor PUSH289 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status193.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `c4c2eedf` + short token `c4c2eed`
  + full SHA `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` as found, token form as found `c4c2eedf` + parent token `efb36023` — token form as found `efb36023` — + short token `efb3602` (token form as found `efb36023`) + full SHA
  `efb36023bb45727d245b83479d39736c3a5250cd`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c` == HEAD `c4c2eedf77eee9a0f4e3c2be7be2394e85ef0c9c`, `0 0`, equality verdict unchanged),
  disk tokens `6159405056` / `-1282514944` / `6159339520` / `-1282580480` / `6158860288` / `-1283059712` / `-65536` / `-544768` / `-479232` / `-1080684544` / `-1080676352` / `-1080827904` / `-1080750080` / `-1080741888` / `-1080893440` / `-1081229312` / `-1081221120` / `-1081372672` / `-377532416` / `-324337664` / `-320094208` / `7240089600` / `-201830400` / `7240081408` / `-201838592` / `7240232960` / `-201687040` / `-8192` / `6536937472` / `-904982528` / `6483742720` / `-958177280` / `6479499264` / `-962420736` / `7254343680` / `-187576320` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 6159405056` / `7526049412` / `7525983876` / `7525504644` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `9.75` / `11.25` / `9:44` / `11:14` / `35084` / `35098` / `40499` / `9.8` / `11.3` / `9.81` / `9.82` / `11.32` / `9:48` / `11:18` / `35323` / `35337` / `40738` / `9.86` / `9.87` / `11.37` / `9:51` / `11:21` / `35501` / `35515` / `40916`,
  snapshot time `2026-12-12T10:41:51.504002+02:00` / `2026-12-12T10:41:52.205710+02:00` / `2026-12-12T10:41:59.084619+02:00` / `2026-12-12T10:37:53.312306+02:00` / `2026-12-12T10:37:53.981861+02:00` / `2026-12-12T10:38:09.686903+02:00` / `2026-12-12T10:39:29.182896+02:00`), named-source tokens per
  source file (STATUS192, RELEASE222 settled, RELEASE221 settled carried, HANGSYNTH178 settled, PHOTOREC44 settled, PITGATE43 settled carried, PUSH290 settled, PUSH289 in-HEAD, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE222 settled asserted via named-source tokens, HANGSYNTH178 settled asserted via named-source tokens, PHOTOREC44 settled asserted via named-source tokens, PUSH290 settled asserted via named-source tokens, PUSH291 in-flight print only, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status193/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status193.py` rc0
  `RESULT PASS` (`logs/phase-status193-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status193.py --seed` rc1
  FAIL on flipped token (`logs/phase-status193-seed.log`).
- Cleanup: `tmp/phase-status193/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status193-pass-postclean.log`,
  `logs/phase-status193-cleanup.log`).
