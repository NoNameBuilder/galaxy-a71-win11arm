# STATUS189-AUDIT — status delta since STATUS188 (report only)

Lane STATUS189. Report only: NO EMULATION/QEMU ever, NO builds, NO img
hashing, NO doc edits. Python harness only (`nice -n 10`, ≤60s; named
audits + live df/listdir/stat). Scratch ONLY `tmp/phase-status189/`
(removed at end, verified absent). Git read-only only. Logs:
`logs/phase-status189-*.log`. Harness: `scripts/test-status189.py`.

**DISK-GATE FAIL (prominent)**: live free `7269679104` BELOW gate
`7441920000` by `172240896` at snapshot start — FAIL, PASS required
before any build (§Disk/C7).

Inventory snapshot `logs/phase-status189-inventory.log`, snapshot
2026-12-12T10:27:47.794979+02:00 is this lane (frozen; values are
that snapshot, not a live claim after it), end
2026-12-12T10:27:48.794898+02:00. Endprobe
`logs/phase-status189-endprobe.log` at
2026-12-12T10:28:01.780837+02:00 (§Disk). STATUS188 snapshot carried was
2026-12-12T10:25:02.286478+02:00 (end 2026-12-12T10:25:03.302495+02:00,
endprobe 2026-12-12T10:25:52.977761+02:00),
live disk `7287611392` there. Concurrent siblings at freeze:

- HEAD is commit `168450908fcc009dd38e9354535186e448ae90c5` (full
  `168450908fcc009dd38e9354535186e448ae90c5`, HEADshort-as-found token `16845090`,
  short token `1684509` — token form as found `16845090`, plus
  STATUS188 HEAD token `cf409d2e` (token form as found `cf409d2e`, plus
  brief-expected PUSH286 start `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`) for PUSH286 —
  HEAD actual full as found governs));
  parent `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short
  token `cf409d2` — token form as found `cf409d2e`). One commit landed
  since STATUS188 freeze: HEAD changed
  `cf409d2e149c0891a872f258aa3ba640863dab27` → `168450908fcc009dd38e9354535186e448ae90c5`
  (PUSH285 record landed `168450908fcc009dd38e9354535186e448ae90c5` as its push285-record commit via PUSH286; PUSH286 push of `168450908fcc009dd38e9354535186e448ae90c5` completed before inventory snapshot, see C3; HEAD subject
  `work: push285 record, status188, release186, health212, assets199, tmpimage187`,
  12 files changed, 2267 insertions(+); parent subject
  `work: push284 record, status187, release185, health211, assets198, tmpimage186`,
  12 files changed, 2278 insertions(+)).
- `STATUS188-AUDIT.md` PRESENT in HEAD tree at snapshot (54442 B, 460 lines; script
  `scripts/test-status188.py` PRESENT 16225 B at snapshot, logs count 6,
  `tmp/phase-status188` ABSENT = lane cleaned; PRESENT in HEAD tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`, blob `0da060a1ddf42870d299912d48b760389ba596e7`) —
  baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7287611392` start / `7287619584` end there.
- `RELEASE216-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script `scripts/test-release216.py` ABSENT at snapshot, logs count 1,
  `tmp/phase-release216` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (PRESENT at endprobe 30602 B = landed after inventory snapshot, successor-lane recheck, not folded; HEAD `168450908fcc009dd38e9354535186e448ae90c5` at snapshot governs via rev-parse; brief-expected start `cf409d2e149c0891a872f258aa3ba640863dab27` was parent token `cf409d2e`; PUSH286 push of `168450908fcc009dd38e9354535186e448ae90c5` completed before inventory snapshot, its audit `PUSH286-AUDIT.md` not yet landed at snapshot, not folded; its push285-record commit `168450908fcc009dd38e9354535186e448ae90c5` is HEAD at snapshot);
  folds no gate flip.
- `RELEASE215-AUDIT.md` PRESENT settled carried at snapshot (29834 B, 150 lines; script `scripts/test-release215.py` PRESENT 14869 B at snapshot, logs count 6,
  `tmp/phase-release215` ABSENT at snapshot = lane cleaned; absent from HEAD tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) —
  snapshot-or-absent PRESENT settled carried at snapshot (PIT 389B rc2 there `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot); folds no gate flip.
- `acpi/HANGSYNTH174-AUDIT.md` PRESENT settled at snapshot (71560 B, 259 lines; script `scripts/test-hangsynth174.py` PRESENT 19747 B at snapshot, logs count 5,
  `tmp/phase-hangsynth174` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`READINESS-CHAIN: PASS-L5` there); folds no gate flip.
- `STOCKREADY47-AUDIT.md` PRESENT settled at snapshot (10054 B, 138 lines; script `scripts/test-stockready47.py` PRESENT 9729 B at snapshot, logs count 6,
  `tmp/phase-stockready47` ABSENT at snapshot = lane cleaned; absent from HEAD tree) —
  snapshot-or-absent PRESENT settled at snapshot (`RUNBOOK-CURRENT` there, `SLOT-ORDER-PROVEN` there); folds no gate flip.
- `PUSH286-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script `scripts/test-push286.py` ABSENT at snapshot, logs count 4,
  `tmp/phase-push286` PRESENT at snapshot = lane in-flight not yet cleaned; absent from HEAD tree) —
  snapshot-or-absent ABSENT at snapshot (script PRESENT at endprobe 11321 B, audit absent at endprobe, successor-lane recheck, not folded; HEAD `168450908fcc009dd38e9354535186e448ae90c5` at snapshot governs via rev-parse; brief-expected start `cf409d2e149c0891a872f258aa3ba640863dab27` was parent token `cf409d2e`; PUSH286 push of `168450908fcc009dd38e9354535186e448ae90c5` completed before inventory snapshot, its audit landed after inventory, not folded; its push285-record commit `168450908fcc009dd38e9354535186e448ae90c5` is HEAD at snapshot);
  folds no gate flip.
- `PUSH285-AUDIT.md` PRESENT in HEAD tree, its record landed in HEAD (`168450908fcc009dd38e9354535186e448ae90c5`); `PUSH284-AUDIT.md` PRESENT in HEAD tree, its record landed in parent of HEAD (see §Git).
Completions after the snapshot are successor-lane rechecks, not folded.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS188 claim → current evidence token → verdict)

| # | STATUS188 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `cf409d2`, full `cf409d2e149c0891a872f258aa3ba640863dab27` (HEADshort-as-found token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`); parent `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c` — token form as found `a054e7cb`) (`STATUS188-AUDIT.md` C1) | HEAD short `1684509`, full `168450908fcc009dd38e9354535186e448ae90c5` (HEADshort-as-found token `16845090`, short token `1684509` — token form as found `16845090`, plus STATUS188 HEAD token `cf409d2e`, token form as found `cf409d2e`, plus brief-expected PUSH286 start `cf409d2e149c0891a872f258aa3ba640863dab27` token `cf409d2e` — token form as found `cf409d2e`); parent `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2` — token form as found `cf409d2e`), grandparent `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c` — token form as found `a054e7cb`), ancestor `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3` — token form as found `e49d1e39`), ancestor `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183` — token form as found `50521830`), ancestor `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (token `b8ef0e6e`, short token `b8ef0e6` — token form as found `b8ef0e6e`). One commit landed since STATUS188 freeze (HEAD `cf409d2e149c0891a872f258aa3ba640863dab27` → `168450908fcc009dd38e9354535186e448ae90c5`; PUSH285 record landed `168450908fcc009dd38e9354535186e448ae90c5` via PUSH286). HEAD subject (quoted): `work: push285 record, status188, release186, health212, assets199, tmpimage187`, 12 files changed, 2267 insertions(+). Parent subject: `work: push284 record, status187, release185, health211, assets198, tmpimage186`, 12 files changed, 2278 insertions(+). Grandparent subject: `work: push283 record, status186, release184, health210, assets197, tmpimage185`, 12 files changed, 2258 insertions(+). `STATUS188-AUDIT.md` PRESENT in HEAD tree; `RELEASE216-AUDIT.md` ABSENT in-flight at snapshot; `RELEASE215-AUDIT.md` PRESENT settled carried at snapshot; `acpi/HANGSYNTH174-AUDIT.md` PRESENT settled at snapshot; `STOCKREADY47-AUDIT.md` PRESENT settled at snapshot; `PUSH286-AUDIT.md` ABSENT in-flight at snapshot; `PUSH285-AUDIT.md` PRESENT in HEAD tree (PUSH285 landed HEAD token `16845090` — token form as found `16845090`, full as found governs, via PUSH286 commit); `PUSH284-AUDIT.md` PRESENT in HEAD tree (PUSH284 landed parent token `cf409d2e` — token form as found `cf409d2e`, via PUSH285 commit). Living-doc blobs UNCHANGED at HEAD `168450908fcc009dd38e9354535186e448ae90c5`: BISECT `1953befa2a331ecf11a21f11f513eff956205fe3`, TEST-GUIDE `0c4f678d3deea7d79aa92280b68e416903f8e75c`, STOCK-READY `a53d838467c59777db39af1beebf2a6fb5510557`, PHONE-READY `bdc8512f8e3482f7e1c735caa514d038946376c6`, OUTCOME `74611f380e021ed249bc37bda2df85a14659f77d` (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS188-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS188 carried) | UNCHANGED |
| C3 | Remote equality at STATUS188 snapshot: `git ls-remote origin HEAD = cf409d2e149c0891a872f258aa3ba640863dab27` == local HEAD `cf409d2e149c0891a872f258aa3ba640863dab27` at STATUS188 endprobe; `rev-list --left-right --count HEAD...origin/main = 0 0` (`STATUS188-AUDIT.md` C3) | Equality holds at STATUS189 inventory and endprobe: `ls-remote origin HEAD = 168450908fcc009dd38e9354535186e448ae90c5` == local HEAD full SHA `168450908fcc009dd38e9354535186e448ae90c5` at endprobe 2026-12-12T10:28:01.780837+02:00 (endprobe log); `rev-list --left-right --count HEAD...origin/main = 0 0` (local == remote at snapshot and endprobe; HEAD value itself moved token `16845090`, C1; remote value moved with HEAD before inventory snapshot, verdict UNCHANGED per STATUS188 precedent). Brief-expected start `cf409d2e149c0891a872f258aa3ba640863dab27` was parent token `cf409d2e`; PUSH286 commit+push landed 16845090 before inventory snapshot 2026-12-12T10:27:47.794979+02:00, equality already holds there — no transient count folded. Any later push (PUSH286 audit landed after inventory may land a successor commit) is a successor-lane recheck, not folded | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS188-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. RELEASE216 ABSENT in-flight at snapshot folds no photo; RELEASE215 PRESENT settled carried folds no photo; HANGSYNTH174 PRESENT settled at snapshot folds no photo; STOCKREADY47 PRESENT settled at snapshot folds no photo; PUSH286 ABSENT in-flight at snapshot folds no photo; PUSH285 PRESENT in HEAD tree folds no photo; PUSH284 PRESENT in HEAD tree folds no photo; PHOTOREC42 PRESENT settled folds no photo (`PHOTO-CURRENT` there); device gates remain blocked form as found there | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS188-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS29–STATUS188; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS188-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 (harness live, `/home/signalss/a71/UniXNU/out/feeds`) | UNCHANGED |
| C7 | Live disk `7287611392` margin `-154308608` vs gate `7441920000`, start `7287611392` end `7287619584`, within-lane `8192`; **DISK-GATE FAIL** there (`STATUS188-AUDIT.md` C7) | STATUS189 live `7269679104` margin `-172240896` at 2026-12-12T10:27:47.794979+02:00 snapshot (inventory log; §Disk). **DISK-GATE FAIL: live free `7269679104` BELOW gate `7441920000` by `172240896`** — gate watch remains gate-FAIL, not margin-shrink. STATUS188 `7287611392` / `-154308608` start and `7287619584` / `-154300416` end carried; delta `-17932288` vs STATUS188 start and `-17940480` vs STATUS188 end (start-vs-end form). End `7269523456` margin `-172396544`, within-lane `-155648`. Endprobe `7268790272` margin `-173129728` at 2026-12-12T10:28:01.780837+02:00 (endprobe log; §Disk), delta vs start `-888832`, delta vs end `-733184`, still below gate. Volatile dip/rebound band (see §Disk); no growth claim folded; **watch gate `7441920000` prominently — FAIL at STATUS189 snapshot/start, end and endprobe, PASS required before any build**. Trio crossings TODAY note §Disk, no deletion this lane | CHANGED |
| C8 | Flash gates GATED; `TEST-GUIDE.md` blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit (`STATUS188-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED for all living docs: blobs at HEAD `168450908fcc009dd38e9354535186e448ae90c5` identical to STATUS188 (BISECT `1953befa…`, TEST-GUIDE `0c4f678d…`, STOCK-READY `a53d8384…`, PHONE-READY `bdc8512f…`, OUTCOME `74611f38…`, §Git); TEST-GUIDE worktree tokens PRESENT — `APPLICABLE-4096` count 1, `BOOT_bytes=67108864` count 1, `8388608` count 3, stale `stock AP is absent` count 1 in TEST-GUIDE (STATUS188 carried counts, harness live); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. 67108864 size-GO ≠ flash GO STOP. RELEASE216 ABSENT in-flight at snapshot folds no flash GO; RELEASE215 PRESENT settled carried folds no flash GO (PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there); HANGSYNTH174 PRESENT settled at snapshot folds no flash GO; STOCKREADY47 PRESENT settled at snapshot folds no flash GO; PUSH286 ABSENT in-flight at snapshot folds no flash GO; PUSH285 PRESENT in HEAD tree folds no flash GO; PUSH284 PRESENT in HEAD tree folds no flash GO | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS188-AUDIT.md` C9) | No contradicting evidence re phone-step U-gaps in named sources read: PHONE-READY@HEAD blob still `bdc8512f8e3482f7e1c735caa514d038946376c6` GUIDE44 form at HEAD `168450908fcc009dd38e9354535186e448ae90c5` (no new bundle for PHONE-READY, §Git); RELEASE216 ABSENT in-flight at snapshot supplies no U-gap reopening; RELEASE215 PRESENT settled carried supplies no U-gap reopening; HANGSYNTH174 PRESENT settled at snapshot supplies no U-gap reopening; STOCKREADY47 PRESENT settled at snapshot supplies no U-gap reopening; PUSH286 ABSENT in-flight at snapshot supplies no U-gap reopening; PUSH285 PRESENT in HEAD tree supplies no U-gap reopening; PHOTOREC42 PRESENT settled supplies no U-gap reopening (`PHOTO-CURRENT` there as found) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS188-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE216 ABSENT in-flight at snapshot supplies none; RELEASE215 PRESENT settled carried supplies none; HANGSYNTH174 PRESENT settled at snapshot supplies none; STOCKREADY47 PRESENT settled at snapshot supplies none; PUSH286 ABSENT in-flight at snapshot supplies none; PUSH285 PRESENT in HEAD tree supplies none; PUSH284 PRESENT in HEAD tree supplies none; PHOTOREC42 PRESENT settled supplies none; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE216-AUDIT.md` sibling snapshot-or-absent in STATUS188 was `RELEASE214-AUDIT.md` PRESENT settled at snapshot in STATUS188 (§Git form carried) (`STATUS188-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE215-AUDIT.md` PRESENT settled carried at snapshot (29834 B, 150 lines, script `scripts/test-release215.py` PRESENT 14869 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree), `PASS: 0 BLOCKED: 7`, `CHANGED: 0` there, `READINESS-CHAIN: PRESENT-L1-L5` there, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. `RELEASE216-AUDIT.md` ABSENT in-flight at snapshot folds none (PRESENT at endprobe 30602 B, not folded). `HANGSYNTH174-AUDIT.md` PRESENT settled at snapshot folds none. `STOCKREADY47-AUDIT.md` PRESENT settled at snapshot folds none. `PUSH286-AUDIT.md` ABSENT in-flight at snapshot folds none. Tag still `v0.1.0-alpha` only (`v0.2.0-alpha-absent`) | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS188-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS188 carried + live readlink this lane). No fetch verdict since STATUS188 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH151 lineage (`STATUS188-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at harness live, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried and `acpi/HANGSYNTH174-AUDIT.md` PRESENT settled at snapshot, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE215 PRESENT settled carried at snapshot. RELEASE216 ABSENT in-flight at snapshot folds no chain flip; HANGSYNTH174 PRESENT settled at snapshot folds no chain flip; STOCKREADY47 PRESENT settled at snapshot folds no chain flip; PUSH286 ABSENT in-flight at snapshot folds no chain flip; PUSH285 PRESENT in HEAD tree folds no chain flip. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS188 (`CHAIN-STATE-CHANGED: 0`). L5 PASS-BUILD
(STATUS188) stands; RELEASE215 PRESENT settled carried at snapshot release form
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS; HANGSYNTH174 PRESENT settled at snapshot
the same `PASS-L5` fact. RELEASE216 ABSENT in-flight at snapshot,
RELEASE215 PRESENT settled carried at snapshot, HANGSYNTH174 PRESENT settled at snapshot, STOCKREADY47 PRESENT settled at snapshot, PUSH286 ABSENT in-flight at snapshot, PUSH285 PRESENT in HEAD tree and
PUSH284 PRESENT in HEAD tree fold no chain flip.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains
superseded.

Sibling delta since STATUS188 snapshot (2026-12-12T10:25:02.286478+02:00, HEAD `cf409d2e149c0891a872f258aa3ba640863dab27`):
`STATUS188-AUDIT.md` PRESENT in HEAD tree at snapshot (54442 B, 460 lines; script PRESENT 16225 B, logs count 6, tmp ABSENT;
PRESENT in HEAD tree, blob `0da060a1ddf42870d299912d48b760389ba596e7`; `CLAIMS: 13`, `CHANGED: 2` there, disk `7287611392` start / `7287619584` end there);
`RELEASE216-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT, logs count 1, tmp PRESENT;
absent from HEAD tree; PRESENT at endprobe 30602 B, not folded; folds no gate flip);
`RELEASE215-AUDIT.md` PRESENT settled carried at snapshot (29834 B, 150 lines; script PRESENT 14869 B, logs count 6, tmp ABSENT;
absent from HEAD tree; PIT 389B rc2 there `PASS: 0 BLOCKED: 7` there; folds no gate flip);
`acpi/HANGSYNTH174-AUDIT.md` PRESENT settled at snapshot (71560 B, 259 lines; script PRESENT 19747 B, logs count 5, tmp ABSENT;
absent from HEAD tree; `READINESS-CHAIN: PASS-L5` there; folds no gate flip);
`STOCKREADY47-AUDIT.md` PRESENT settled at snapshot (10054 B, 138 lines; script PRESENT 9729 B, logs count 6, tmp ABSENT;
absent from HEAD tree; `RUNBOOK-CURRENT` there; folds no gate flip);
`PUSH286-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT, logs count 4, tmp PRESENT;
absent from HEAD tree; script PRESENT at endprobe 11321 B, not folded; folds no gate flip);
`PUSH285-AUDIT.md` PRESENT in HEAD tree at snapshot (4605 B, 50 lines; script PRESENT 10667 B, tmp ABSENT at snapshot;
PRESENT in HEAD tree, blob `37eed8c6c15eebf44eccf26a0aaaee6512d882ef`; folds no gate flip);
`PHOTOREC42-AUDIT.md` PRESENT settled carried at snapshot (12491 B, 139 lines; script PRESENT 7495 B;
absent from HEAD tree; folds no gate flip);
`PITGATE41-AUDIT.md` PRESENT settled carried at snapshot (9312 B, 186 lines; script PRESENT 7998 B;
absent from HEAD tree; `BOOT-SIZE-NOT-FOUND` there; folds no gate flip).
HEAD moved since STATUS188 snapshot (`cf409d2e149c0891a872f258aa3ba640863dab27` → `168450908fcc009dd38e9354535186e448ae90c5`, PUSH285 record landed `168450908fcc009dd38e9354535186e448ae90c5` via PUSH286, C1 CHANGED),
remote value moved with HEAD before inventory snapshot (remote `168450908fcc009dd38e9354535186e448ae90c5` == local `168450908fcc009dd38e9354535186e448ae90c5`, `0 0` at inventory and endprobe, C3 verdict UNCHANGED),
and the disk value moved among STATUS188 claims (§Delta C7, `CHANGED: 2`,
`UNCHANGED: 11`). No gate verdict folded by any sibling (RELEASE216-absent-in-flight folds none; RELEASE215-settled folds none; HANGSYNTH174-settled folds none; STOCKREADY47-settled folds none; PUSH286-absent-in-flight folds none; PUSH285-in-HEAD folds none; PHOTOREC42-settled folds none; PITGATE41-settled folds none;
CP/CSC files still missing (source found)).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD chain (each: full, token, short token, subject): `168450908fcc009dd38e9354535186e448ae90c5` (token `16845090`, short token `1684509`, subject `work: push285 record, status188, release186, health212, assets199, tmpimage187`); `cf409d2e149c0891a872f258aa3ba640863dab27` (token `cf409d2e`, short token `cf409d2`, subject `work: push284 record, status187, release185, health211, assets198, tmpimage186`); `a054e7cbd894af1e6326720647ec171a6dc00c55` (token `a054e7cb`, short token `a054e7c`, subject `work: push283 record, status186, release184, health210, assets197, tmpimage185`); `e49d1e39c00f724de7ab3d487144a3ec11a6e409` (token `e49d1e39`, short token `e49d1e3`, subject `work: push282 record, status185, release183, health209, assets196, tmpimage184`); `5052183091236757247c70d546acdd4816f83e7a` (token `50521830`, short token `5052183`, subject `work: push281 record, status184, release182, health208, assets195, tmpimage183`); `b8ef0e6e9037d529bbc87f6e7a4b429ca9ea0c4a` (token `b8ef0e6e`, short token `b8ef0e6`, subject `work: push280 record, status183, release181, health207, assets194, tmpimage182`).
  HEAD subject (quoted verbatim from `git log`):
  `work: push285 record, status188, release186, health212, assets199, tmpimage187`.
  Bundle = ASSETS199/HEALTH212/PUSH285/RELEASE186/STATUS188/TMPIMAGE187 audits + scripts (12 files changed, 2267 insertions(+))
  (inventory `show --stat`). Parent bundle = ASSETS198/HEALTH211/PUSH284/RELEASE185/STATUS187/TMPIMAGE186 audits + scripts (12 files changed, 2278 insertions(+)) (inventory log). Grandparent bundle (12 files changed, 2258 insertions(+)) per inventory chain.
  `RELEASE216-AUDIT.md` /
  `acpi/HANGSYNTH174-AUDIT.md` /
  `STOCKREADY47-AUDIT.md` /
  `PUSH286-AUDIT.md` /
  `PUSH285-AUDIT.md` /
  `PUSH284-AUDIT.md` /
  `PUSH283-AUDIT.md` /
  `PUSH282-AUDIT.md` /
  `PUSH281-AUDIT.md` /
  `PUSH280-AUDIT.md` /
  `PUSH279-AUDIT.md` /
  `STATUS188-AUDIT.md` /
  `STATUS189-AUDIT.md` /
  named nowhere as audit files in the subject are NOT in the HEAD bundle except PUSH285/PUSH284/PUSH283/PUSH282/PUSH281/PUSH280/PUSH279/STATUS188/STATUS187 which ARE in HEAD tree via bundle files.
  TEST-GUIDE not in any new bundle (blob unchanged @HEAD, C8).
  STOCK-READY not in any new bundle (blob unchanged @HEAD `a53d8384…`, C1).
  PHONE-READY not in any new bundle (blob unchanged @HEAD `bdc8512f…`, C9).
  BISECT-PROTOCOL not in any new bundle (blob unchanged @HEAD `1953befa…`, C1).
  STATUS188 headline HEAD was `cf409d2e149c0891a872f258aa3ba640863dab27`
  — HEAD moved since (C1 CHANGED). PUSH285 audit PRESENT in HEAD tree, its record landed in HEAD — PUSH285 landed HEAD token `16845090` for `168450908fcc009dd38e9354535186e448ae90c5`, token form as found `16845090`, brief-expected full `cf409d2e149c0891a872f258aa3ba640863dab27` was parent (PUSH286 start expected); HEAD at snapshot `168450908fcc009dd38e9354535186e448ae90c5` token `16845090`.
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote at inventory and endprobe: `ls-remote origin HEAD = 168450908fcc009dd38e9354535186e448ae90c5`
  == local HEAD full SHA `168450908fcc009dd38e9354535186e448ae90c5` (inventory and endprobe logs;
  `rev-list HEAD...origin/main` = `0 0`; §Delta C3 UNCHANGED equality verdict at actual HEAD token `16845090`;
  remote value moved with HEAD before inventory snapshot).
- STATUS188 sibling snapshot-or-absent PRESENT in HEAD tree:
  `STATUS188-AUDIT.md` PRESENT at snapshot (54442 B, 460 lines; script `scripts/test-status188.py` PRESENT 16225 B at snapshot;
  `logs/phase-status188-*` count 6 at snapshot;
  `tmp/phase-status188` ABSENT at snapshot; PRESENT in HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`, blob `0da060a1ddf42870d299912d48b760389ba596e7`) — baseline, `CLAIMS: 13`, `CHANGED: 2` there, disk `7287611392` start there. Folds no gate flip.
- RELEASE216 sibling snapshot-or-absent ABSENT in-flight at snapshot:
  `RELEASE216-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-release216.py` ABSENT at snapshot;
  `logs/phase-release216-*` count 1 at snapshot;
  `tmp/phase-release216` PRESENT at snapshot; absent from HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) — PRESENT at endprobe 30602 B (landed after inventory snapshot, successor-lane recheck, not folded). HEAD actual governs via rev-parse, brief-expected start `cf409d2e149c0891a872f258aa3ba640863dab27` was parent token `cf409d2e`, PUSH285 commit `168450908fcc009dd38e9354535186e448ae90c5` is HEAD at snapshot, PUSH286 push of HEAD completed before inventory snapshot, RELEASE216 audit landed after inventory. Folds no gate flip.
- RELEASE215 sibling snapshot-or-absent PRESENT settled carried at snapshot:
  `RELEASE215-AUDIT.md` PRESENT at snapshot (29834 B, 150 lines; script `scripts/test-release215.py` PRESENT 14869 B at snapshot;
  `logs/phase-release215-*` count 6 at snapshot;
  `tmp/phase-release215` ABSENT at snapshot; absent from HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `READINESS-CHAIN: PRESENT-L1-L5` there as found at snapshot, PIT 389B rc2 `BOOT-SIZE-NOT-FOUND` there. Folds no gate flip.
- HANGSYNTH174 sibling snapshot-or-absent PRESENT settled at snapshot:
  `acpi/HANGSYNTH174-AUDIT.md` PRESENT at snapshot (71560 B, 259 lines; script `scripts/test-hangsynth174.py` PRESENT 19747 B at snapshot;
  `logs/phase-hangsynth174-*` count 5 at snapshot;
  `tmp/phase-hangsynth174` ABSENT at snapshot; absent from HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) — `READINESS-CHAIN: PASS-L5` there as found. Folds no gate flip.
- STOCKREADY47 sibling snapshot-or-absent PRESENT settled at snapshot:
  `STOCKREADY47-AUDIT.md` PRESENT at snapshot (10054 B, 138 lines; script `scripts/test-stockready47.py` PRESENT 9729 B at snapshot;
  `logs/phase-stockready47-*` count 6 at snapshot;
  `tmp/phase-stockready47` ABSENT at snapshot; absent from HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) — `RUNBOOK-CURRENT` there, `SLOT-ORDER-PROVEN` there as found. Folds no gate flip.
- PUSH286 sibling snapshot-or-absent ABSENT in-flight at snapshot:
  `PUSH286-AUDIT.md` ABSENT at snapshot (audit ABSENT; script `scripts/test-push286.py` ABSENT at snapshot;
  `logs/phase-push286-*` count 4 at snapshot;
  `tmp/phase-push286` PRESENT at snapshot; absent from HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) — script PRESENT at endprobe 11321 B (landed after inventory snapshot, successor-lane recheck, not folded). HEAD actual governs via rev-parse, brief-expected start `cf409d2e149c0891a872f258aa3ba640863dab27` was parent token `cf409d2e`, PUSH285 commit `168450908fcc009dd38e9354535186e448ae90c5` is HEAD at snapshot, PUSH286 push of HEAD completed before inventory snapshot, PUSH286 audit landed after inventory. Folds no gate flip.
- PUSH285 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in HEAD:
  `PUSH285-AUDIT.md` PRESENT at snapshot (4605 B, 50 lines; script `scripts/test-push285.py` PRESENT 10667 B at snapshot;
  `tmp/phase-push285` absent from HEAD context;
  PRESENT in HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`, blob `37eed8c6c15eebf44eccf26a0aaaee6512d882ef`) — PUSH285 landed HEAD token `16845090` (its record commit is `168450908fcc009dd38e9354535186e448ae90c5`, subject quoted C1). Supplies no gate flip.
- PUSH284 sibling snapshot-or-absent PRESENT in HEAD tree, its record landed in parent of HEAD:
  `PUSH284-AUDIT.md` PRESENT in HEAD
  tree at HEAD `168450908fcc009dd38e9354535186e448ae90c5`) — PUSH284 landed parent token `cf409d2e` (its record commit is `cf409d2e149c0891a872f258aa3ba640863dab27`, subject quoted C1). Supplies no gate flip.
- OUTCOME@HEAD (GUIDE46 tokens check, snapshot-or-absent):
  PRESENT at HEAD `168450908fcc009dd38e9354535186e448ae90c5`, blob
  `74611f380e021ed249bc37bda2df85a14659f77d` (`git ls-tree HEAD OUTCOME-AUDIT.md`)
  — YES @HEAD GUIDE46 form (`OUTCOME-CURRENT`, same blob as STATUS188). Worktree checked
  live by harness (189 lines, `DECISION-ROWS: 27`, `67108864` 0).
  OUTCOME@HEAD YES folds no flash/release verdict.
- PHONE-READY@HEAD (GUIDE44 tokens check, snapshot-or-absent):
  PRESENT at HEAD `168450908fcc009dd38e9354535186e448ae90c5`, blob
  `bdc8512f8e3482f7e1c735caa514d038946376c6` (`git ls-tree HEAD PHONE-READY.md`)
  — YES @HEAD GUIDE44 form (same blob as STATUS188). Worktree checked
  live by harness (52 lines).
  PHONE-READY@HEAD YES folds no flash/release verdict.
- BISECT@HEAD (GUIDE45 tokens check, snapshot-or-absent): YES at
  HEAD `168450908fcc009dd38e9354535186e448ae90c5` — blob `1953befa2a331ecf11a21f11f513eff956205fe3`
  (`git ls-tree HEAD BISECT-PROTOCOL.md`). BOOT gate `:63` preserved
  verbatim. Worktree checked live by harness (543 lines).
  BISECT@HEAD YES folds no flash/release verdict.
- STATUS187 carried (token form as found `a054e7cb` for ancestor `a054e7cbd894af1e6326720647ec171a6dc00c55` in chain above; token form as found `48c0dff1` for ancestor `48c0dff12bbf47398384741b8a6b48fd0dbf271b` in chain above):
  `STATUS187-AUDIT.md` PRESENT settled (script `scripts/test-status187.py` PRESENT at snapshot; `tmp/phase-status187` ABSENT) folds no gate flip.
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `168450908fcc009dd38e9354535186e448ae90c5`.
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS188 HEAD `cf409d2e149c0891a872f258aa3ba640863dab27`). Worktree tokens checked live by harness.
  Gate verdict itself remains GATED/STOP.
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `168450908fcc009dd38e9354535186e448ae90c5`, blob `a53d838467c59777db39af1beebf2a6fb5510557`
  (`git ls-tree HEAD STOCK-READY.md`), `SLOT-ORDER-PROVEN` count 1 at
  HEAD (STATUS188 carried counts, blob unchanged §Git) — YES @HEAD,
  blob unchanged since STATUS188. Worktree checked live by harness.
  STOCK-READY@HEAD YES folds no flash/release verdict.

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS188 § rule carried). Remaining
blockers, all user/device-gated (photo/PIT-device; CP/CSC missing (source found); disk gate watch FAIL):

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4; token `no photo received/transcribed`). The
   discriminators need a verbatim whole-screen photo no host audit can
   supply (`MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, `PHOTO-INTAKE.md` fields) — spec ready (`SPEC-CURRENT`) in
   DEVSESS43/DEVSESS42 lanes, no photo landed. `PHOTO-CURRENT` form
   (token form as found `16845090` short-token form carried above). PHOTO form re-validations
   there are form only (48 lines, 0 stale tokens);
   RELEASE216 ABSENT in-flight at snapshot folds no photo; RELEASE215 PRESENT settled carried folds no photo; HANGSYNTH174 PRESENT settled at snapshot folds no photo; STOCKREADY47 PRESENT settled at snapshot folds no photo; PUSH286 ABSENT in-flight at snapshot folds no photo; PUSH285 PRESENT in HEAD tree folds no photo; PUSH284 PRESENT in HEAD tree folds no photo; PHOTOREC42 PRESENT settled folds no photo.
   Photo/PIT-device blockers unchanged by RELEASE216-absent-in-flight/RELEASE215-settled/HANGSYNTH174-settled/STOCKREADY47-settled/PUSH286-absent-in-flight/PUSH285/PUSH284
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
   invented this lane. RELEASE215 PIT 389B rc2 there folds no dump; HANGSYNTH174 PRESENT settled at snapshot folds no dump; STOCKREADY47 PRESENT settled at snapshot folds no dump; PUSH286 ABSENT in-flight at snapshot folds no dump.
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
   RELEASE216 ABSENT in-flight at snapshot folds no supply change; RELEASE215 PRESENT settled carried folds no supply change; HANGSYNTH174 PRESENT settled at snapshot folds no supply change; STOCKREADY47 PRESENT settled at snapshot folds no supply change; PUSH286 ABSENT in-flight at snapshot folds no supply change; PUSH285 PRESENT in HEAD tree folds no supply change; PUSH284 PRESENT in HEAD tree folds no supply change.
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
   start `7269679104` margin `-172240896`, end `7269523456` margin
   `-172396544`, endprobe `7268790272` margin `-173129728`.
   Re-measure live before any build; PASS
   (free ≥ `7441920000`) required. No deletion this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS188 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS189 live tokens
agree on L1-L4 and L5. No fetch, no build this lane. L5 PASS rests on
the landed FD12BUILD audit tokens quoted below, not on img presence
alone; `out/` img names are listdir names only (no img hashing).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at harness: islink=True, readlink=mu_basecore-89034cbb, feeds count 2. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at harness: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (STATUS188 carried live token; harness re-asserts live) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (STATUS188 carried live sizes, harness re-asserts live): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at harness: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH151-AUDIT.md` PRESENT settled carried: `READINESS-CHAIN: PASS-L5`; RELEASE215 PRESENT settled carried at snapshot release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS`. No flip |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS188,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH151 PRESENT settled carried, unchanged fact) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH174 PRESENT settled at snapshot, unchanged fact) + `READINESS-CHAIN: PRESENT-L1-L5`
release form (RELEASE215 PRESENT settled carried at snapshot, carried). RELEASE216 ABSENT in-flight at snapshot, RELEASE215 PRESENT settled carried at snapshot, HANGSYNTH174 PRESENT settled at snapshot, STOCKREADY47 PRESENT settled at snapshot, PUSH286 ABSENT in-flight at snapshot, PUSH285 PRESENT in HEAD tree and PUSH284 PRESENT in HEAD tree fold no chain flip. Superseded label
`READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS188 live `7287611392`, margin `-154308608`;
  STATUS188 end `7287619584`, margin `-154300416`;
  STATUS188 endprobe `7278080000`, margin `-163840000`;
  STATUS187 live `7298789376`, margin `-143130624`;
  gate `7441920000`.
  delta STATUS189-start vs STATUS188-start `-17932288`, STATUS189-start vs STATUS188-end `-17940480`, STATUS189-start vs STATUS188-endprobe `-8400896`, STATUS189 within-lane end-vs-start `-155648`, STATUS188 within-lane end-vs-start `8192`.
  STATUS188 snapshot carried was 2026-12-12T10:25:02.286478+02:00 (end 2026-12-12T10:25:03.302495+02:00, endprobe 2026-12-12T10:25:52.977761+02:00).
  STATUS187 snapshot carried was 2026-12-12T10:19:58.670607+02:00 (end 2026-12-12T10:19:59.660761+02:00, endprobe 2026-12-12T10:20:58.435954+02:00).
  (older carried values via STATUS188 §Disk, not re-counted here.)
- **DISK-GATE FAIL (prominent)**: Live at STATUS189 inventory start:
  `DF_FREE 7269679104`, margin `-172240896` vs gate `7441920000` at 2026-12-12T10:27:47.794979+02:00
  snapshot (inventory log). `7269679104 < 7441920000` — **FAIL, below gate**.
  Trend vs STATUS188 start:
  `7269679104-7287611392=-17932288` free (delta token `-17932288`).
  Second snapshot at inventory end: `7269523456`, margin `-172396544`
  at 2026-12-12T10:27:48.794898+02:00,
  delta vs start `-155648` (volatile within-lane, concurrent lanes),
  delta vs STATUS188 start `-18087936`, delta vs STATUS188 end `-18096128`, delta vs STATUS188 endprobe `-8556544`. STATUS188 within-lane carried:
  end vs start `8192`. Third reading endprobe: `7268790272`, margin `-173129728`
  at 2026-12-12T10:28:01.780837+02:00 (endprobe log),
  delta vs start `-888832`, delta vs end `-733184`, delta vs STATUS188 start `-18821120`, delta vs STATUS188 end `-18829312`, delta vs STATUS188 endprobe `-9289728` — still FAIL, same volatile band.
  Volatile
  dip/rebound band carried:
  dip `8111595520`, rebound `8804466688` — volatile across concurrent
  lanes; snapshot value frozen above, not re-asserted live; no STATUS189
  consumption claimed, no gate verdict rested on a single reading.
  The STATUS188→189 delta `-17932288` folds no growth claim;
  re-measure live before any build. Margin went from STATUS188 `-154308608` to `-172240896` — **watch gate `7441920000` prominently: FAIL at STATUS189 snapshot (start, end and endprobe all below gate), PASS required before any build**. Trio crossings TODAY note below, no deletion this lane; reclaim 1366644356B post-crossing would restore gate (7268790272+1366644356=8635434628 > 7441920000; start-form 7269679104+1366644356=8636323460 > 7441920000; end-form 7269523456+1366644356=8636167812 > 7441920000).
- RELEASE216-absent-in-flight/RELEASE215-settled/HANGSYNTH174-settled/STOCKREADY47-settled/PUSH286-absent-in-flight/PUSH285-in-HEAD siblings (disk note there): volatile band at
  their snapshots, same band;
  build-capacity note only, no gate effect.
  One commit landed in window (HEAD `cf409d2e149c0891a872f258aa3ba640863dab27` → `168450908fcc009dd38e9354535186e448ae90c5`),
  bundle unchanged living-doc blobs (C1), no bundle img.
- Trio crossings TODAY (no deletion this lane): fd10 crossing
  `2026-12-12T20:26:37+02:00`, pack10 crossing
  `2026-12-12T20:26:51+02:00`, drivers2 crossing
  `2026-12-12T21:56:52+02:00` (HANGSYNTH94/HANGSYNTH93 `DISK-RECLAIM-TOKEN`
  carried; conditional total 1366644356 B after guards G1-G6;
  `HOLD-now reclaimable 0 B`). At STATUS189 snapshot
  2026-12-12T10:27:47.794979+02:00 remaining-hours note (measured at
  snapshot inventory trio line): LIVE remaining
  `9.98` h to the fd10 20:26 crossing (`9:58` remaining, 35929 s),
  `9.98` h to the pack10 20:26 crossing (`9:59` remaining, 35943 s),
  `11.48` h to the 21:56 crossing (`11:29` remaining, 41344 s)
  today 2026-12-12 (+02:00). STATUS188 carried remaining tokens:
  `10.03` / `10.03` / `11.53` / `10:01` / `10:01` / `11:31` / `36094` / `36108` / `41509`. STATUS187 carried remaining tokens:
  `10.11` / `10.11` / `11.61` / `10:06` / `10:06` / `11:36` / `36398` / `36412` / `41813`. No file deleted by this lane; reclaim would free 1366644356 B post-crossing; recheck after crossing is a successor-lane task.

## Release gates (RELEASE215 PRESENT settled carried at snapshot / RELEASE216 ABSENT in-flight at snapshot)

`PASS: 0 BLOCKED: 7` token-checked in `RELEASE215-AUDIT.md` PRESENT settled carried at snapshot (29834 B, 150 lines, script `scripts/test-release215.py` PRESENT 14869 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree;
gate as found there at snapshot, no gate flip, PIT 389B rc2 there).
`RELEASE216-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 1, tmp PRESENT at snapshot, absent from HEAD tree; PRESENT at endprobe 30602 B, not folded) folds none.
`acpi/HANGSYNTH174-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 71560 B, script PRESENT 19747 B at snapshot, logs count 5, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`STOCKREADY47-AUDIT.md` PRESENT settled at snapshot (audit PRESENT 10054 B, script PRESENT 9729 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PHOTOREC42-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 12491 B, script `scripts/test-photorec42.py` PRESENT 7495 B at snapshot, logs count 6, tmp ABSENT at snapshot, absent from HEAD tree) folds none.
`PITGATE41-AUDIT.md` PRESENT settled carried at snapshot (audit PRESENT 9312 B, script `scripts/test-pitgate41.py` PRESENT 7998 B at snapshot, absent from HEAD tree, `Flash STOP unchanged` there) folds none.
`PUSH286-AUDIT.md` ABSENT in-flight at snapshot (audit ABSENT, script ABSENT at snapshot, logs count 4, tmp PRESENT at snapshot, absent from HEAD tree; script PRESENT at endprobe 11321 B, not folded) folds none.
`PUSH285-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 4605 B, script PRESENT 10667 B at snapshot, PRESENT in HEAD tree, blob `37eed8c6c15eebf44eccf26a0aaaee6512d882ef`) folds none.
`PUSH284-AUDIT.md` PRESENT in HEAD tree at snapshot folds none.
`STATUS188-AUDIT.md` PRESENT in HEAD tree at snapshot (audit PRESENT 54442 B, script PRESENT 16225 B at snapshot, logs count 6, tmp ABSENT at snapshot, PRESENT in HEAD tree, blob `0da060a1ddf42870d299912d48b760389ba596e7`) folds none.
Neither HEAD (`168450908fcc009dd38e9354535186e448ae90c5`, subject quoted C1, moved once since STATUS188) nor
`APPLICABLE-4096` at HEAD (web ≠ dump) nor RELEASE215 PRESENT settled carried at snapshot nor
RELEASE216 ABSENT in-flight at snapshot nor
HANGSYNTH174 PRESENT settled at snapshot nor STOCKREADY47 PRESENT settled at snapshot nor PUSH286 ABSENT in-flight at snapshot nor
PUSH285 PRESENT in HEAD tree nor
would refine anything toward PASS
in any case (PASS still needs a landed device PIT dump + photo
gates; spec ≠ dump, size-GO ≠ flash-GO, slot-order words ≠ dump,
CP/CSC files still missing on disk (source found), PIT-device absent). FD12BUILD
`BUILD PASS` closes build-chain L5 only; it is not a release-gate
PASS (C11). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status189.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEADshort-as-found token `16845090` + short token `1684509`
  + full SHA `168450908fcc009dd38e9354535186e448ae90c5` as found, token form as found `16845090` + parent token `cf409d2e` — token form as found `cf409d2e` — + short token `cf409d2` (token form as found `cf409d2e`) + full SHA
  `cf409d2e149c0891a872f258aa3ba640863dab27`,
  `SLOT-ORDER-PROVEN` token (seed flip) + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, `8388608` tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, remote snapshot token
  (`ls-remote origin HEAD = 168450908fcc009dd38e9354535186e448ae90c5` == HEAD `168450908fcc009dd38e9354535186e448ae90c5`, `0 0`, equality verdict unchanged),
  disk tokens `7269679104` / `-172240896` / `7269523456` / `-172396544` / `7268790272` / `-173129728` / `-17932288` / `-155648` / `-888832` / `-733184` / `-18087936` / `-18096128` / `-8556544` / `-18821120` / `-18829312` / `-9289728` / `-17940480` / `-8400896` / `7287611392` / `-154308608` / `7287619584` / `-154300416` / `7278080000` / `-163840000` / `8192` / `7298789376` / `-143130624` / `7441920000` / `DISK-GATE FAIL` / `8111595520` / `8804466688` / `DF_FREE 7269679104` / `8635434628` / `8636323460` / `8636167812`,
  trio crossing tokens `2026-12-12T20:26:37+02:00` /
  `2026-12-12T20:26:51+02:00` / `2026-12-12T21:56:52+02:00` /
  `1366644356` / `9.98` / `11.48` / `9:58` / `9:59` / `11:29` / `35929` / `35943` / `41344` / `10.03` / `11.53` / `10:01` / `11:31` / `36094` / `36108` / `41509` / `10.11` / `11.61` / `10:06` / `11:36` / `36398` / `36412` / `41813`,
  snapshot time `2026-12-12T10:27:47.794979+02:00` / `2026-12-12T10:27:48.794898+02:00` / `2026-12-12T10:28:01.780837+02:00` / `2026-12-12T10:25:02.286478+02:00`), named-source tokens per
  source file (STATUS188, RELEASE215 settled carried, RELEASE216 endprobe not asserted, HANGSYNTH174 settled, STOCKREADY47 settled, PUSH285 in-HEAD, PHOTOREC42 settled, STOCK-READY,
  PHONE-READY, BISECT-PROTOCOL, TEST-GUIDE gate,
  OUTCOME-AUDIT GUIDE46 fold, FD12BUILD, PIT-AUDIT, WEBSTOCK1, WEBSTOCK2,
  STOCKZIP1) and the
  ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Sibling audits are snapshot-only in harness live print for volatile HEAD/remote/in-flight lanes (RELEASE216, HANGSYNTH174 snapshot, STOCKREADY47, PUSH286, HEAD, remote), not asserted live beyond named-source stable tokens.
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
- Seed `--seed`: copies this audit to `tmp/phase-status189/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Pass: `nice -n 10 python3 scripts/test-status189.py` rc0
  `RESULT PASS` (`logs/phase-status189-harness.log`).
- Seed: `nice -n 10 python3 scripts/test-status189.py --seed` rc1
  FAIL on flipped token (`logs/phase-status189-seed.log`).
- Cleanup: `tmp/phase-status189/` removed, verified absent; post-cleanup
  rerun rc0 PASS (`logs/phase-status189-pass-postclean.log`,
  `logs/phase-status189-cleanup.log`).
