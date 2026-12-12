# STATUS190-AUDIT — status delta since STATUS189 (report only)

Lane STATUS190. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status190/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status190-*.log`. Harness: `scripts/test-status190.py`.

**DISK-GATE FAIL (prominent)**: live free `7263412224` BELOW gate
`7441920000` by `178507776` at snapshot start — FAIL, PASS required
before any build (§Disk/C7).

Inventory snapshot `logs/phase-status190-inventory.log`, snapshot
2026-12-12T10:30:53.843593+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T10:30:54.744604+02:00. Endprobe
`logs/phase-status190-endprobe.log` at
2026-12-12T10:31:05.064074+02:00 (§Disk). STATUS189 snapshot carried was
2026-12-12T10:27:47.794979+02:00 (end 2026-12-12T10:27:48.794898+02:00,
endprobe 2026-12-12T10:28:01.780837+02:00),
live disk `7269679104` there. Concurrent siblings at freeze:

- HEAD is commit `02b8b911b30f575552769d24127ce2cc0b00c618` (full
  `02b8b911b30f575552769d24127ce2cc0b00c618`, HEADshort-as-found token `02b8b911`,
  short token `02b8b91` — token form as found `02b8b911`, plus
  STATUS189 HEAD token `16845090` (token form as found `16845090`, plus
  brief-expected PUSH287 start `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509` — token form as found `16845090`) for PUSH287 —
  HEAD actual full as found governs));
  parent `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short
  token `1684509` — token form as found `16845090`). One commit landed
  since STATUS189 freeze: HEAD changed
  `168450908fcc009dd38e9354535186e448ae90c5` → `02b8b911b30f575552769d24127ce2cc0b00c618`
  (PUSH286 record landed `02b8b911b30f575552769d24127ce2cc0b00c618` as its push286-record commit via PUSH287; PUSH287 push of `02b8b911b30f575552769d24127ce2cc0b00c618` completed before inventory snapshot, see C3; HEAD subject
  `work: push286 record, status189, release187, health213, assets200, tmpimage188`,
  12 files changed, 2284 insertions(+); parent subject
  `work: push285 record, status188, release186, health212, assets199, tmpimage187`,
  12 files changed, 2267 insertions(+)).
- `STATUS189-AUDIT.md` PRESENT in HEAD tree at snapshot (53534 B, 447 lines; script
  `scripts/test-status189.py` PRESENT 16405 B at snapshot, logs count 6,
  `tmp/phase-status189` ABSENT = lane cleaned; PRESENT in HEAD tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, blob `55fe09b289c4509e8c153aea17a51a8f94e710b5`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7269679104` start / `7269523456` end there.
- `RELEASE217-AUDIT.md` PRESENT in-flight at snapshot (29829 B, 150 lines; script `scripts/test-release217.py` PRESENT 15027 B at snapshot, logs count 1,
  `tmp/phase-release217` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT in-flight at snapshot (`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot; PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there; HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` at snapshot governs via rev-parse; brief-expected start `168450908fcc009dd38e9354535186e448ae90c5` was parent token `16845090`; PUSH287 push of `02b8b911b30f575552769d24127ce2cc0b00c618` completed before inventory snapshot, its audit `PUSH287-AUDIT.md` PRESENT settled at snapshot, not folded beyond snapshot-or-absent; its push286-record commit `02b8b911b30f575552769d24127ce2cc0b00c618` is HEAD at snapshot);
  folds no gate flip.
- `acpi/HANGSYNTH175-AUDIT.md` PRESENT settled at snapshot (79086 B, 271 lines; script `scripts/test-hangsynth175.py` PRESENT 20871 B at snapshot, logs count 5,
  `tmp/phase-hangsynth175` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`READINESS-CHAIN: PASS-L5` there); folds no gate flip.
- `DEVSESS45-AUDIT.md` PRESENT in-flight at snapshot (19504 B, 153 lines; script `scripts/test-devsess45.py` PRESENT 6775 B at snapshot, logs count 1,
  `tmp/phase-devsess45` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT in-flight at snapshot (`SPEC-CURRENT` there, `PHOTO-CURRENT` there as found at snapshot; settled at endprobe logs count 6 tmp ABSENT, successor-lane recheck, not folded; HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` at snapshot governs via rev-parse); folds no gate flip.
- `PUSH287-AUDIT.md` PRESENT settled at snapshot (4596 B, 50 lines; script `scripts/test-push287.py` PRESENT 10662 B at snapshot, logs count 8,
  `tmp/phase-push287` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (its push286-record commit `02b8b911b30f575552769d24127ce2cc0b00c618` is HEAD at snapshot; HEAD actual governs via rev-parse; brief-expected start `168450908fcc009dd38e9354535186e448ae90c5` was parent token `16845090`); folds no gate flip.
- `PUSH286-AUDIT.md` PRESENT in HEAD tree, its record landed in HEAD (`02b8b911b30f575552769d24127ce2cc0b00c618`); `PUSH285-AUDIT.md` PRESENT in HEAD tree, its record landed in parent of HEAD (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS189 claim → current evidence token → verdict)

| # | STATUS189 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `1684509`, full `168450908fcc009dd38e9354535186e448ae90c5` (HEADshort-as-found token `16845090`, short token `1684509` — token form as found `16845090`); parent `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`) (`STATUS189-AUDIT.md` C1) | HEAD short `02b8b91`, full `02b8b911b30f575552769d24127ce2cc0b00c618` (HEADshort-as-found token `02b8b911`, short token `02b8b91` — token form as found `02b8b911`, plus STATUS189 HEAD token `16845090`, token form as found `16845090`, plus brief-expected PUSH287 start `168450908fcc009dd38e9354535186e448ae90c5` token `16845090` — token form as found `16845090`); parent `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509` — token form as found `16845090`), grandparent `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`), ancestor `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c` — token form as found `a054e7cb`), ancestor `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3` — token form as found `e49d1e39`), ancestor `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183` — token form as found `50521830`), ancestor `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (token `b8ef0e6e`, short token `b8ef0e6` — token form as found `b8ef0e6e`). One commit landed since STATUS189 freeze (HEAD `168450908fcc009dd38e9354535186e448ae90c5` → `02b8b911b30f575552769d24127ce2cc0b00c618`; PUSH286 record landed `02b8b911b30f575552769d24127ce2cc0b00c618` via PUSH287). HEAD subject (quoted): `work: push286 record, status189, release187, health213, assets200, tmpimage188`, 12 files changed, 2284 insertions(+). Parent subject: `work: push285 record, status188, release186, health212, assets199, tmpimage187`, 12 files changed, 2267 insertions(+). Grandparent subject: `work: push284 record, status187, release185, health211, assets198, tmpimage186`, 12 files changed, 2278 insertions(+). `STATUS189-AUDIT.md` PRESENT in HEAD tree; `RELEASE217-AUDIT.md` PRESENT in-flight at snapshot; `acpi/HANGSYNTH175-AUDIT.md` PRESENT settled at snapshot; `DEVSESS45-AUDIT.md` PRESENT in-flight at snapshot; `PUSH287-AUDIT.md` PRESENT settled at snapshot; `PUSH286-AUDIT.md` PRESENT in HEAD tree (PUSH286 landed HEAD token `02b8b911` — token form as found `02b8b911`, full as found governs, via PUSH287 commit); `PUSH285-AUDIT.md` PRESENT in HEAD tree (PUSH285 landed parent token `16845090` — token form as found `16845090`, via PUSH286 commit). Living-doc blobs UNCHANGED at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS189-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS189 carried) | UNCHANGED |
| C3 | Remote equality at STATUS189 snapshot: `git ls-remote origin HEAD = 168450908fcc009dd38e9354535186e448ae90c5` == local HEAD `168450908fcc009dd38e9354535186e448ae90c5` at STATUS189 endprobe; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS189-AUDIT.md` C3) | Equality holds at STATUS190 inventory and endprobe: `ls-remote origin HEAD = 02b8b911b30f575552769d24127ce2cc0b00c618` == local HEAD full SHA `02b8b911b30f575552769d24127ce2cc0b00c618` at endprobe 2026-12-12T10:31:05.064074+02:00 (endprobe log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot and endprobe; HEAD value itself moved token `02b8b911`, C1; remote value moved with HEAD before inventory snapshot, verdict UNCHANGED per STATUS189 precedent). Brief-expected start `168450908fcc009dd38e9354535186e448ae90c5` was parent token `16845090`; PUSH287 commit+push landed 02b8b911 before inventory snapshot 2026-12-12T10:30:53.843593+02:00, equality already holds there — no transient count folded. Any later push (PUSH287 audit settled at snapshot, a successor commit may land PUSH287 record) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS189-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE217 PRESENT in-flight at snapshot folds no photo; HANGSYNTH175 PRESENT settled at snapshot folds no photo; DEVSESS45 PRESENT in-flight at snapshot folds no photo (`SPEC-CURRENT`, `PHOTO-CURRENT` form only there); PUSH287 PRESENT settled at snapshot folds no photo; PUSH286 PRESENT in HEAD tree folds no photo; PUSH285 PRESENT in HEAD tree folds no photo; PHOTOREC42 PRESENT settled folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS189-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS189; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS189-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7269679104` margin `-172240896` vs gate `7441920000`, start `7269679104` end `7269523456`, within-lane `-155648`; **DISK-GATE FAIL** there (`STATUS189-AUDIT.md` C7) | STATUS190 live `7263412224` margin `-178507776` at 2026-12-12T10:30:53.843593+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `7263412224` BELOW gate `7441920000` by `178507776`** — gate watch remains gate-FAIL, not margin-shrink. STATUS189 `7269679104` / `-172240896` start and `7269523456` / `-172396544` end carried; delta `-6266880` vs STATUS189 start and `-6111232` vs STATUS189 end (start-vs-end form). End `7263158272` margin `-178761728`, within-lane `-253952`. Endprobe `7262523392` margin `-179396608` at 2026-12-12T10:31:05.064074+02:00 (endprobe log; §Disk), delta vs start `-888832`, delta vs end `-634880`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS190 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS189-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` identical to STATUS189 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS189 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE217 PRESENT in-flight at snapshot folds no flash GO; HANGSYNTH175 PRESENT settled at snapshot folds no flash GO; DEVSESS45 PRESENT in-flight at snapshot folds no flash GO; PUSH287 PRESENT settled at snapshot folds no flash GO; PUSH286 PRESENT in HEAD tree folds no flash GO; PUSH285 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS189-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` (no new bundle for PHONE-READY, §Git); RELEASE217 PRESENT in-flight at snapshot supplies no U-gap reopening; HANGSYNTH175 PRESENT settled at snapshot supplies no U-gap reopening; DEVSESS45 PRESENT in-flight at snapshot supplies no U-gap reopening; PUSH287 PRESENT settled at snapshot supplies no U-gap reopening; PUSH286 PRESENT in HEAD tree supplies no U-gap reopening; PHOTOREC42 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS189-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE217 PRESENT in-flight at snapshot supplies none; HANGSYNTH175 PRESENT settled at snapshot supplies none; DEVSESS45 PRESENT in-flight at snapshot supplies none; PUSH287 PRESENT settled at snapshot supplies none; PUSH286 PRESENT in HEAD tree supplies none; PUSH285 PRESENT in HEAD tree supplies none; PHOTOREC42 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE216-AUDIT.md` sibling snapshot-or-absent in STATUS189 was `RELEASE215-AUDIT.md` PRESENT settled at snapshot in STATUS189 (§Git form carried) (`STATUS189-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE217-AUDIT.md` PRESENT in-flight at snapshot (29829 B, 150 lines, script `scripts/test-release217.py` PRESENT 15027 B at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE216-AUDIT.md` PRESENT settled carried at snapshot folds none (30602 B, 150 lines, script PRESENT 15113 B, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree). `HANGSYNTH175-AUDIT.md` PRESENT settled at snapshot folds none. `DEVSESS45-AUDIT.md` PRESENT in-flight at snapshot folds none. `PUSH287-AUDIT.md` PRESENT settled at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS189-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS189 carried + live readlink this lane). No fetch verdict since STATUS189 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS189-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH175-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE217 PRESENT in-flight at snapshot. RELEASE217 PRESENT in-flight at snapshot folds no chain flip; HANGSYNTH175 PRESENT settled at snapshot folds no chain flip; DEVSESS45 PRESENT in-flight at snapshot folds no chain flip; PUSH287 PRESENT settled at snapshot folds no chain flip; PUSH286 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS189 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS189) stands; RELEASE217 PRESENT in-flight at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH175 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE217 PRESENT in-flight at snapshot,
HANGSYNTH175 PRESENT settled at snapshot, DEVSESS45 PRESENT in-flight at snapshot, PUSH287 PRESENT settled at snapshot, PUSH286 PRESENT in HEAD tree and
PUSH285 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS189 snapshot (2026-12-12T10:27:47.794979+02:00, HEAD `168450908fcc009dd38e9354535186e448ae90c5`):
`STATUS189-AUDIT.md` PRESENT in HEAD tree at snapshot (53534 B, 447 lines; script PRESENT 16405 B, logs count 6, tmp ABSENT;
PRESENT in HEAD tree, blob `55fe09b289c4509e8c153aea17a51a8f94e710b5`; `CLAIMS: 13`, `CHANGED: 2` there, disk `7269679104` start / `7269523456` end there);
`RELEASE217-AUDIT.md` PRESENT in-flight at snapshot (29829 B, 150 lines; script PRESENT 15027 B, logs count 1, tmp PRESENT;
absent from HEAD tree; `PASS: 0 BLOCKED: 7` there, `CHANGED: 0` there; folds no gate flip);
`RELEASE216-AUDIT.md` PRESENT settled carried at snapshot (30602 B, 150 lines; script PRESENT 15113 B, logs count 6, tmp ABSENT;
absent from HEAD tree; PIT 389B rc2 there `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`acpi/HANGSYNTH175-AUDIT.md` PRESENT settled at snapshot (79086 B, 271 lines; script PRESENT 20871 B, logs count 5, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`DEVSESS45-AUDIT.md` PRESENT in-flight at snapshot (19504 B, 153 lines; script PRESENT 6775 B, logs count 1, tmp PRESENT;
absent from HEAD tree; `SPEC-CURRENT` there; settled at endprobe, not folded; folds no gate flip);
`PUSH287-AUDIT.md` PRESENT settled at snapshot (4596 B, 50 lines; script PRESENT 10662 B, logs count 8, tmp ABSENT;
absent from HEAD tree; its push286-record commit is HEAD; folds no gate flip);
`PUSH286-AUDIT.md` PRESENT in HEAD tree at snapshot (5091 B, 50 lines; script PRESENT 11321 B, tmp ABSENT at snapshot;
PRESENT in HEAD tree, blob `d01dda82150bb9132084c11e2bb60d3725d2d277`; folds no gate flip);
`PHOTOREC42-AUDIT.md` PRESENT settled carried at snapshot (12491 B, 139 lines; script PRESENT 7495 B;
absent from HEAD tree; folds no gate flip);
`PITGATE41-AUDIT.md` PRESENT settled carried at snapshot (9312 B, 186 lines; script PRESENT 7998 B;
absent from HEAD tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip).
HEAD moved since STATUS189 snapshot (`168450908fcc009dd38e9354535186e448ae90c5` → `02b8b911b30f575552769d24127ce2cc0b00c618`, PUSH286 record landed `02b8b911b30f575552769d24127ce2cc0b00c618` via PUSH287, C1 CHANGED),
remote value moved with HEAD before inventory snapshot (remote `02b8b911b30f575552769d24127ce2cc0b00c618` == local `02b8b911b30f575552769d24127ce2cc0b00c618`, `0 0` at inventory and endprobe, C3 verdict UNCHANGED),
and the disk value moved among STATUS189 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE217-in-flight folds none; HANGSYNTH175-settled folds none; DEVSESS45-in-flight folds none; PUSH287-settled folds none; PUSH286-in-HEAD folds none; PHOTOREC42-settled folds none; PITGATE41-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `02b8b911b30f575552769d24127ce2cc0b00c618` (token `02b8b911`, short token `02b8b91`, subject `work: push286 record, status189, release187, health213, assets200, tmpimage188`); `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509`, subject `work: push285 record, status188, release186, health212, assets199, tmpimage187`); `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2`, subject `work: push284 record, status187, release185, health211, assets198, tmpimage186`); `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c`, subject `work: push283 record, status186, release184, health210, assets197, tmpimage185`); `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3`, subject `work: push282 record, status185, release183, health209, assets196, tmpimage184`); `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183`, subject `work: push281 record, status184, release182, health208, assets195, tmpimage183`); `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (token `b8ef0e6e`, short token `b8ef0e6`, subject `work: push280 record, status183, release181, health207, assets194, tmpimage182`).
  HEAD subject (quoted verbatim from `git log`):
  `work: push286 record, status189, release187, health213, assets200, tmpimage188`.
  Bundle = ASSETS200/HEALTH213/PUSH286/RELEASE187/STATUS189/TMPIMAGE188 audits + scripts (12 files changed, 2284 insertions(+))
  (inventory `show --stat`). Parent bundle = ASSETS199/HEALTH212/PUSH285/RELEASE186/STATUS188/TMPIMAGE187 audits + scripts (12 files changed, 2267 insertions(+)) (inventory log). Grandparent bundle (12 files changed, 2278 insertions(+)) per inventory chain.
  `RELEASE217-AUDIT.md` /
  `acpi/HANGSYNTH175-AUDIT.md` /
  `DEVSESS45-AUDIT.md` /
  `PUSH287-AUDIT.md` /
  `PUSH286-AUDIT.md` /
  `PUSH285-AUDIT.md` /
  `PUSH283-AUDIT.md` /
  `PUSH282-AUDIT.md` /
  `PUSH281-AUDIT.md` /
  `PUSH280-AUDIT.md` /
  `STATUS189-AUDIT.md` /
  `STATUS190-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD bundle except PUSH286/PUSH285/PUSH283/PUSH282/PUSH281/PUSH280/STATUS189/STATUS188 which ARE in HEAD tree via bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS189 headline HEAD was `168450908fcc009dd38e9354535186e448ae90c5`
  — HEAD moved since (C1 CHANGED). PUSH286 audit PRESENT in HEAD tree, its record landed in HEAD — PUSH286 landed HEAD token `02b8b911` for `02b8b911b30f575552769d24127ce2cc0b00c618`, token form as found `02b8b911`, brief-expected full `168450908fcc009dd38e9354535186e448ae90c5` was parent (PUSH287 start expected); HEAD at snapshot `02b8b911b30f575552769d24127ce2cc0b00c618` token `02b8b911`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: `ls-remote origin HEAD = 02b8b911b30f575552769d24127ce2cc0b00c618`
  == local HEAD full SHA `02b8b911b30f575552769d24127ce2cc0b00c618` (inventory and endprobe logs;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `02b8b911`;
  remote value moved with HEAD before inventory snapshot).
- STATUS189 sibling snapshot-or-absent PRESENT in HEAD tree:
  `STATUS189-AUDIT.md` PRESENT at snapshot (53534 B, 447 lines; script `scripts/test-status189.py` PRESENT 16405 B at snapshot;
  `logs/phase-status189-*` count 6 at snapshot;
  `tmp/phase-status189` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, blob `55fe09b289c4509e8c153aea17a51a8f94e710b5`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7269679104` start there. Folds no gate flip.
- RELEASE217 sibling snapshot-or-absent PRESENT in-flight at snapshot:
  `RELEASE217-AUDIT.md` PRESENT at snapshot (29829 B, 150 lines; script `scripts/test-release217.py` PRESENT 15027 B at snapshot;
  `logs/phase-release217-*` count 1 at snapshot;
  `tmp/phase-release217` PRESENT at snapshot; absent from HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- RELEASE216 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE216-AUDIT.md` PRESENT at snapshot (30602 B, 150 lines; script `scripts/test-release216.py` PRESENT 15113 B at snapshot;
  `logs/phase-release216-*` count 6 at snapshot;
  `tmp/phase-release216` ABSENT at snapshot; absent from HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot. Folds no gate flip.
- HANGSYNTH175 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH175-AUDIT.md` PRESENT at snapshot (79086 B, 271 lines; script `scripts/test-hangsynth175.py` PRESENT 20871 B at snapshot;
  `logs/phase-hangsynth175-*` count 5 at snapshot;
  `tmp/phase-hangsynth175` ABSENT at snapshot; absent from HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- DEVSESS45 sibling snapshot-or-absent PRESENT in-flight at snapshot:
  `DEVSESS45-AUDIT.md` PRESENT at snapshot (19504 B, 153 lines; script `scripts/test-devsess45.py` PRESENT 6775 B at snapshot;
  `logs/phase-devsess45-*` count 1 at snapshot;
  `tmp/phase-devsess45` PRESENT at snapshot; absent from HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`) — `SPEC-CURRENT` there, `PHOTO-CURRENT` there as found at snapshot; settled at endprobe (logs count 6, tmp ABSENT), successor-lane recheck, not folded. Folds no gate flip.
- PUSH287 sibling snapshot-or-absent PRESENT settled at snapshot:
  `PUSH287-AUDIT.md` PRESENT at snapshot (4596 B, 50 lines; script `scripts/test-push287.py` PRESENT 10662 B at snapshot;
  `logs/phase-push287-*` count 8 at snapshot;
  `tmp/phase-push287` ABSENT at snapshot; absent from HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`) — HEAD actual governs via rev-parse, brief-expected start `168450908fcc009dd38e9354535186e448ae90c5` was parent token `16845090`, PUSH286 commit `02b8b911b30f575552769d24127ce2cc0b00c618` is HEAD at snapshot, PUSH287 push of HEAD completed before inventory snapshot. Folds no gate flip.
- PUSH286 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in HEAD:
  `PUSH286-AUDIT.md` PRESENT at snapshot (5091 B, 50 lines; script `scripts/test-push286.py` PRESENT 11321 B at snapshot;
  `tmp/phase-push286` absent from HEAD context;
  PRESENT in HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, blob `d01dda82150bb9132084c11e2bb60d3725d2d277`) — PUSH286 landed HEAD token `02b8b911` (its record commit is `02b8b911b30f575552769d24127ce2cc0b00c618`, subject quoted C1). Supplies no gate flip.
- PUSH285 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in parent of HEAD:
  `PUSH285-AUDIT.md` PRESENT in HEAD
  tree at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`) — PUSH285 landed parent token `16845090` (its record commit is `168450908fcc009dd38e9354535186e448ae90c5`, subject quoted C1). Supplies no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS189). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS189). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `02b8b911b30f575552769d24127ce2cc0b00c618` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- STATUS188 carried (token form as found `cf409d2e` for ancestor `cf409d2e149c0891a872f258aa3ba640863dab27` in chain above; token form as found `a054e7cb` for ancestor `a054e7cbd894af1e6326720647ec171a6dc00c55` in chain above):
  `STATUS188-AUDIT.md` PRESENT settled (script `scripts/test-status188.py` PRESENT at snapshot; `tmp/phase-status188` ABSENT) folds no gate flip.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS189 HEAD `168450908fcc009dd38e9354535186e448ae90c5`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS189 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS189. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS189 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS45/DEVSESS44 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `02b8b911` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE217 PRESENT in-flight at snapshot folds no photo; HANGSYNTH175 PRESENT settled at snapshot folds no photo; DEVSESS45 PRESENT in-flight at snapshot folds no photo; PUSH287 PRESENT settled at snapshot folds no photo; PUSH286 PRESENT in HEAD tree folds no photo; PUSH285 PRESENT in HEAD tree folds no photo; PHOTOREC42 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE217-in-flight/HANGSYNTH175-settled/DEVSESS45-in-flight/PUSH287-settled/PUSH286/PUSH285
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
   invented this lane. RELEASE217 PIT 389B rc2 there folds no dump; HANGSYNTH175 PRESENT settled at snapshot folds no dump; DEVSESS45 PRESENT in-flight at snapshot folds no dump; PUSH287 PRESENT settled at snapshot folds no dump.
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
   RELEASE217 PRESENT in-flight at snapshot folds no supply change; HANGSYNTH175 PRESENT settled at snapshot folds no supply change; DEVSESS45 PRESENT in-flight at snapshot folds no supply change; PUSH287 PRESENT settled at snapshot folds no supply change; PUSH286 PRESENT in HEAD tree folds no supply change; PUSH285 PRESENT in HEAD tree folds no supply change.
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
   start `7263412224` margin `-178507776`, end `7263158272` margin
   `-178761728`, endprobe `7262523392` margin `-179396608`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS189 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS190 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS189 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS189 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE217 PRESENT in-flight at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS189,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH175 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE217 PRESENT in-flight at snapshot, carried). RELEASE217 PRESENT in-flight at snapshot, HANGSYNTH175 PRESENT settled at snapshot, DEVSESS45 PRESENT in-flight at snapshot, PUSH287 PRESENT settled at snapshot, PUSH286 PRESENT in HEAD tree and PUSH285 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS189 live `7269679104`, margin `-172240896`;
  STATUS189 end `7269523456`, margin `-172396544`;
  STATUS189 endprobe `7268790272`, margin `-173129728`;
  STATUS188 live `7287611392`, margin `-154308608`;
  STATUS188 end `7287619584`, margin `-154300416`;
  STATUS188 endprobe `7278080000`, margin `-163840000`;
  STATUS187 live `7298789376`, margin `-143130624`;
  gate `7441920000`.
  delta STATUS190-start vs STATUS189-start `-6266880`, STATUS190-start vs STATUS189-end `-6111232`, STATUS190-start vs STATUS189-endprobe `-5378048`, STATUS190 within-lane end-vs-start `-253952`, STATUS189 within-lane end-vs-start `-155648`.
  STATUS189 snapshot carried was 2026-12-12T10:27:47.794979+02:00 (end 2026-12-12T10:27:48.794898+02:00, endprobe 2026-12-12T10:28:01.780837+02:00).
  STATUS188 snapshot carried was 2026-12-12T10:25:02.286478+02:00 (end 2026-12-12T10:25:03.302495+02:00, endprobe 2026-12-12T10:25:52.977761+02:00).
  (older carried values via STATUS189 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS190 inventory start:
  `DF_FREE 7263412224`, margin `-178507776` vs gate `7441920000` at 2026-12-12T10:30:53.843593+02:00
  snapshot (inventory log). `7263412224 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS189 start:
  `7263412224-7269679104=-6266880` free (delta token `-6266880`).
  Second snapshot at inventory end: `7263158272`, margin `-178761728`
  at 2026-12-12T10:30:54.744604+02:00,
  delta vs start `-253952` (volatile within-lane, concurrent lanes),
  delta vs STATUS189 start `-6520832`, delta vs STATUS189 end `-6365184`, delta vs STATUS189 endprobe `-5632000`. STATUS189 within-lane carried:
  end vs start `-155648`. Third reading endprobe: `7262523392`, margin `-179396608`
  at 2026-12-12T10:31:05.064074+02:00 (endprobe log),
  delta vs start `-888832`, delta vs end `-634880`, delta vs STATUS189 start `-7155712`, delta vs STATUS189 end `-7000064`, delta vs STATUS189 endprobe `-6266880` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS190
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS189→190 delta `-6266880` folds no growth claim;
  re-measure live before any build. Margin went from STATUS189 `-172240896` to `-178507776` — **watch gate `7441920000` prominently: FAIL at STATUS190 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (7262523392+1366644356=8629167748 > 7441920000; start-form 7263412224+1366644356=8630056580 > 7441920000; end-form 7263158272+1366644356=8629802628 > 7441920000).
- RELEASE217-in-flight/HANGSYNTH175-settled/DEVSESS45-in-flight/PUSH287-settled/PUSH286-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `168450908fcc009dd38e9354535186e448ae90c5` → `02b8b911b30f575552769d24127ce2cc0b00c618`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS190 snapshot
  2026-12-12T10:30:53.843593+02:00 remaining-hours note (measured at
  snapshot inventory trio line 2026-12-12T10:30:54.744397+02:00): LIVE remaining
  `9.93` h to the fd10 20:26 crossing (`9:55` remaining, 35742 s),
  `9.93` h to the pack10 20:26 crossing (`9:55` remaining, 35756 s),
  `11.43` h to the 21:56 crossing (`11:25` remaining, 41157 s)
  today 2026-12-12 (+02:00). STATUS189 carried remaining tokens:
  `9.98` / `11.48` / `9:58` / `9:59` / `11:29` / `35929` / `35943` / `41344`. STATUS188 carried remaining tokens:
  `10.03` / `10.03` / `11.53` / `10:01` / `10:01` / `11:31` / `36094` / `36108` / `41509`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE217 PRESENT in-flight at snapshot / RELEASE216 PRESENT settled carried at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE217-AUDIT.md` PRESENT in-flight at snapshot (29829 B, 150 lines, script `scripts/test-release217.py` PRESENT 15027 B at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE216-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 30602 B, script PRESENT 15113 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`acpi/HANGSYNTH175-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 79086 B, script PRESENT 20871 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`DEVSESS45-AUDIT.md` PRESENT in-flight at snapshot (audit PRESENT 19504 B, script PRESENT 6775 B at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree; settled at endprobe, not folded) folds none.
`PHOTOREC42-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12491 B, script `scripts/test-photorec42.py` PRESENT 7495 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE41-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 9312 B, script `scripts/test-pitgate41.py` PRESENT 7998 B at snapshot, absent from HEAD tree, `Flash STOP unchanged` there) folds none.
`PUSH287-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 4596 B, script PRESENT 10662 B at snapshot, logs count 8, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PUSH286-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 5091 B, script PRESENT 11321 B at snapshot, PRESENT in HEAD tree, blob `d01dda82150bb9132084c11e2bb60d3725d2d277`) folds none.
`PUSH285-AUDIT.md` PRESENT in HEAD tree at snapshot folds none.
`STATUS189-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 53534 B, script PRESENT 16405 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD tree, blob `55fe09b289c4509e8c153aea17a51a8f94e710b5`) folds none.
Neither HEAD (`02b8b911b30f575552769d24127ce2cc0b00c618`, subject quoted C1, moved once since STATUS189) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE217 PRESENT in-flight at snapshot nor
RELEASE216 PRESENT settled carried at snapshot nor
HANGSYNTH175 PRESENT settled at snapshot nor DEVSESS45 PRESENT in-flight at snapshot nor PUSH287 PRESENT settled at snapshot nor
PUSH286 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status190.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `02b8b911` + short token `02b8b91`
  + full SHA `02b8b911b30f575552769d24127ce2cc0b00c618` as found, token form as found `02b8b911` + parent token `16845090` — token form as found `16845090` — + short token `1684509` (token form as found `16845090`) + full SHA
  `168450908fcc009dd38e9354535186e448ae90c5`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 02b8b911b30f575552769d24127ce2cc0b00c618` == HEAD `02b8b911b30f575552769d24127ce2cc0b00c618`, `0 0`, equality verdict unchanged),
  disk tokens `7263412224` / `-178507776` / `7263158272` / `-178761728` / `7262523392` / `-179396608` / `-6266880` / `-253952` / `-888832` / `-634880` / `-6520832` / `-6365184` / `-5632000` / `-7155712` / `-7000064` / `-6111232` / `-5378048` / `7269679104` / `-172240896` / `7269523456` / `-172396544` / `7268790272` / `-173129728` / `-155648` / `-17932288` / `7287611392` / `-154308608` / `7287619584` / `-154300416` / `7278080000` / `-163840000` / `8192` / `7298789376` / `-143130624` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7263412224` / `8630056580` / `8629802628` / `8629167748` / `1366644356`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `9.93` / `11.43` / `9:55` / `11:25` / `35742` / `35756` / `41157` / `9.98` / `11.48` / `9:58` / `9:59` / `11:29` / `35929` / `35943` / `41344` / `10.03` / `11.53` / `10:01` / `11:31` / `36094` / `36108` / `41509`,
  snapshot time `2026-12-12T10:30:53.843593+02:00` / `2026-12-12T10:30:54.744604+02:00` / `2026-12-12T10:31:05.064074+02:00` / `2026-12-12T10:30:54.744397+02:00` / `2026-12-12T10:27:47.794979+02:00` / `2026-12-12T10:27:48.794898+02:00` / `2026-12-12T10:28:01.780837+02:00` / `2026-12-12T10:25:02.286478+02:00`), named-source tokens per
  source file (STATUS189, RELEASE217 in-flight, RELEASE216 settled carried, HANGSYNTH175 settled, DEVSESS45 in-flight, PUSH287 settled, PUSH286 in-HEAD, PHOTOREC42 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE217, HANGSYNTH175 snapshot, DEVSESS45, PUSH287, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status190/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status190.py` rc0
  `RESULT PASS` (`logs/phase-status190-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status190.py --seed` rc1
  FAIL on flipped token (`logs/phase-status190-seed.log`).
- Cleanup: `tmp/phase-status190/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status190-pass-postclean.log`,
  `logs/phase-status190-cleanup.log`).
