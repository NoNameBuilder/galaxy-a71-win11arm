# STATUS29-AUDIT — status delta since STATUS28 (report only)

Lane STATUS29. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status29/` (seed
copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `show HEAD:STOCK-READY.md` / `ls-tree` /
`status --porcelain -- <path>`) only.
Logs: `logs/phase-status29-*.log`. Harness: `scripts/test-status29.py`.

Inventory snapshot `logs/phase-status29-inventory.log`, snapshot
2026-12-12T02:26:50+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `049529e` (§Git, PUSH107 bundle `phase-push107-*` logs landed
+pushed since STATUS28 HEAD `cfaed56c`, via intermediate `9fec3005`
PUSH106 commit);
`STATUS28-AUDIT.md` PRESENT at snapshot (35132 B, mtime 02:24:15 —
`CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`, disk `8831356928`,
HEAD `cfaed56c`);
`DEVSESS1-AUDIT.md` PRESENT at snapshot (14658 B, mtime 02:25:29 —
§§0-6 device-session spec, spec ready, execution gated user+device,
§Device-gate items 1-2; script PRESENT 3929 B, logs count 5,
`tmp/phase-devsess1` absent);
`STOCKZIP1-AUDIT.md` ABSENT at snapshot (audit absent, script absent;
`logs/phase-stockzip1-*` count 3 probe logs, `tmp/phase-stockzip1`
present in-flight);
`RELEASE23-AUDIT.md` ABSENT at snapshot (audit absent, script absent,
`logs/phase-release23-*` count 0, `tmp/phase-release23` present
in-flight at freeze) — snapshot-or-absent, no RELEASE23 verdict folded;
`PUSH107-AUDIT.md` ABSENT at snapshot (audit file absent in-flight
deliverable; `scripts/test-push107.py` PRESENT 9180 B, mtime 02:26:16,
`logs/phase-push107-*` count 6 — step0/pre/commit/push/harness/seed,
`tmp/phase-push107` present in-flight; its commit `049529e` with
STEP0/start HEAD `9fec3005` landed and pushed, §Git);
`PUSH106-AUDIT.md` PRESENT at snapshot (6421 B — its commit
`9fec3005707ef52f2b2e74ff91ef5d7262f15b67` landed at `9fec3005`, and
the PUSH106 audit file itself is committed at HEAD `049529e` via
PUSH107 bundle, §Git);
`GUIDE41-AUDIT.md` PRESENT (3525 B) — STOCK-READY fold now committed:
`STOCK-READY@HEAD` YES at snapshot (`STOCK-READY.md` blob
`60e559315bb38c9684d2e0e8a717f781e1b59ab4`, 42 lines, L40 carries
`SLOT-ORDER-PROVEN`, worktree clean for STOCK-READY.md — was
modified-uncommitted at STATUS28 freeze, §Git/Device-gate item 3);
`RELEASE22-AUDIT.md` PRESENT at snapshot (30882 B, mtime 02:23:22 —
now committed at HEAD `049529e` via PUSH107, was present-uncommitted
at STATUS28; `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`,
`BLOCKER-REFINED: 1`);
`acpi/HANGSYNTH24-AUDIT.md` PRESENT (34020 B — now committed at HEAD
`049529e` via PUSH107, `READINESS-CHAIN: PASS-L5`).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS28 claim → current evidence token → verdict)

| # | STATUS28 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `cfaed56`, full `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, parent `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`; one commit (PUSH105) since STATUS27 (STATUS28 `STATUS28-AUDIT.md` C1) | HEAD short `049529e`, full `049529e9523938a8b7847abbaa2f2c5e4d8ab500`; parent `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` (token `9fec3005`, PUSH106 commit), its parent `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (STATUS28 HEAD); subject `work: guide41 stock slot map, release22 webstock, hangsynth24, health40/41 clean, push106 record` (inventory log HEAD_LOG / SHOW_STAT). Two commits landed since STATUS28 snapshot: `9fec3005` PUSH106 bundle, 12 files changed, 2398 insertions(+), and `049529e` PUSH107 bundle (STEP0 start HEAD `9fec3005`), 13 files changed, 3034 insertions(+), 1 deletion(-) (§Git). The `049529e` bundle includes `STOCK-READY.md` 1-line fold — GUIDE41 fold committed, `STOCK-READY@HEAD` YES (was modified-uncommitted `M STOCK-READY.md` at STATUS28 freeze) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS28-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log + `rev-list -n 1` this lane); `v0.2.0-alpha-absent` (STATUS28 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS28-AUDIT.md` C3) | `git ls-remote origin HEAD = 049529e9523938a8b7847abbaa2f2c5e4d8ab500 HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH106 `cfaed56c..9fec3005` and PUSH107 `9fec3005..049529e` pushes) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS28-AUDIT.md` C4) | Still outstanding in named sources read: no photo/device evidence in any named source. DEVSESS1 §§0-6 specs the photo step (whole-screen photo + `PHOTO-INTAKE.md` form, §5) — spec ready, execution gated user+device, not done. RELEASE22 device gates remain `BLOCKED-SNAPSHOT`; HANGSYNTH24 DEVICE-GATE STOP pending print-pit+photo; PUSH106/PUSH107 folds contain no photo | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS28-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS28; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS28-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8831356928` margin `+1389436928` vs gate `7441920000`, delta `-32411648` vs STATUS27 (`STATUS28-AUDIT.md` C7) | STATUS29 live `8842424320` margin `+1400504320` at 2026-12-12T02:26:50 snapshot (inventory log; §Disk). STATUS28 `8831356928` / `1389436928` carried; delta `+11067392` vs STATUS28. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `cfaed56c`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit; TEST-GUIDE worktree clean (`STATUS28-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at new HEAD `049529e` (PUSH106/PUSH107 bundles do not touch TEST-GUIDE), lines 522-530 at HEAD identical to STATUS28 snapshot (inventory log TG_HEAD: 522 `BOOT_bytes = parsed_int × F`, 527 WEBPIT3, 528 `APPLICABLE-4096`, 529 `BOOT_bytes=67108864`, 530 STOP pending dump); `FACTOR-CONFLICT` count 0 at HEAD, `8388608` / `67108864` tokens at HEAD, `APPLICABLE-4096` PRESENT at HEAD, `BOOT_bytes=67108864` PRESENT at HEAD. Worktree sub-state UNCHANGED for TEST-GUIDE: `git status --porcelain -- TEST-GUIDE.md` empty at snapshot, worktree lines 522-530 = HEAD (line count 661). TEST-GUIDE@HEAD applicable YES — unchanged blob + tokens (STATUS28: YES at `cfaed56c`). `STOCK-READY@HEAD` YES now (C1 bundle) folds no flash verdict. PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS28-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE41/RELEASE22/STATUS28/WEBPIT3/HANGSYNTH24/DEVSESS1 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS28-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE22 `PASS: 0 BLOCKED: 7` with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) is a release-gate verdict, not a FLASHDRY G1–G3 closure; RELEASE23 ABSENT at snapshot folds nothing; DEVSESS1 device-session spec is not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE22-AUDIT.md` PRESENT at STATUS28 snapshot, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` G7 slot-order refinement (`STATUS28-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE22-AUDIT.md` PRESENT at snapshot (30882 B, mtime 02:23:22 — now committed at HEAD `049529e` via PUSH107), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (RELEASE22 form: G7 WEBSTOCK1 `SLOT-ORDER-PROVEN` slot-order sub-evidence landed under unchanged verdict; still the latest landed release verdict), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); `RELEASE23-AUDIT.md` ABSENT at snapshot (no new release verdict); tag still `v0.1.0-alpha` only. RELEASE22 own gate `CHANGED: 0` — verdict UNCHANGED here, refinement token only. PUSH106/PUSH107/GUIDE41/HANGSYNTH24/DEVSESS1 folds fold no gate verdict. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS28-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS28 carried + live readlink this lane). No fetch verdict since STATUS28 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24 (`STATUS28-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24 PRESENT (HANGSYNTH24 now committed at HEAD `049529e`), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE21/RELEASE22 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS28. L5 PASS-BUILD
(STATUS28) stands; HANGSYNTH24 `READINESS-CHAIN: PASS-L5` now committed
at HEAD (was present-uncommitted/in-flight at STATUS28 freeze),
RELEASE22 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS28 snapshot (02:23:15, HEAD `cfaed56c`):
`PUSH105-AUDIT.md` PRESENT committed at HEAD `049529e` via
intermediate `9fec3005` PUSH106 bundle (§Git);
`WEBSTOCK1-AUDIT.md` PRESENT committed at `9fec3005` via PUSH106;
`STATUS27-AUDIT.md` PRESENT committed at HEAD `049529e` via PUSH107;
`GUIDE41-AUDIT.md` PRESENT committed at HEAD `049529e` via PUSH107
(STOCK-READY.md L40 fold now @HEAD, 42 lines, `SLOT-ORDER-PROVEN`
wording, worktree clean — was modified-uncommitted at STATUS28);
`RELEASE22-AUDIT.md` PRESENT committed at HEAD `049529e` via PUSH107
(`PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1`);
`acpi/HANGSYNTH24-AUDIT.md` PRESENT committed at HEAD `049529e` via
PUSH107 (`READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`);
`DEVSESS1-AUDIT.md` PRESENT (14658 B — new lane since STATUS28;
§§0-6 device-session spec ready, execution gated user+device;
script PRESENT 3929 B, logs count 5, tmp absent);
`PUSH106-AUDIT.md` PRESENT (6421 B — its commit `9fec3005` landed;
audit file itself committed at HEAD via PUSH107);
`PUSH107-AUDIT.md` ABSENT at snapshot (9100-scale script PRESENT
9180 B in-flight, logs count 6, tmp present in-flight; its 13-file
commit `049529e` from start HEAD `9fec3005` landed and pushed, §Git);
`STOCKZIP1-AUDIT.md` ABSENT at snapshot (audit absent, script absent;
probe logs count 3, tmp present in-flight — no STOCKZIP1 verdict folded);
`RELEASE23-AUDIT.md` ABSENT at snapshot (audit absent, script absent,
logs count 0, tmp present in-flight at freeze — no release verdict folded).
HEAD and disk flipped among STATUS28 claims (§Delta C1+C7, `CHANGED: 2`).
No gate verdict folded by any sibling (RELEASE22 gate `CHANGED: 0`).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `049529e`; HEAD full
  `049529e9523938a8b7847abbaa2f2c5e4d8ab500` (inventory log), parent
  `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` (token `9fec3005`,
  PUSH106 commit), whose parent is
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (token `cfaed56c`,
  STATUS28 HEAD / PUSH105 bundle commit), whose parent is
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (token `47a4417d`,
  PUSH104 bundle commit).
  HEAD subject at freeze:
  `work: guide41 stock slot map, release22 webstock, hangsynth24, health40/41 clean, push106 record`.
  STATUS28 headline HEAD was `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
  — HEAD moved twice since (PUSH106 `9fec3005` + PUSH107 `049529e`, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `049529e9523938a8b7847abbaa2f2c5e4d8ab500`
  (inventory log).
- PUSH107 sibling: `PUSH107-AUDIT.md` ABSENT at snapshot (audit file
  absent in-flight deliverable — snapshot-or-absent stated;
  `scripts/test-push107.py` PRESENT 9180 B, mtime 02:26:16;
  `logs/phase-push107-*` count 6 — step0/pre/commit/push/
  harness/seed, `tmp/phase-push107` present in-flight) — its 13-file
  bundle commit `049529e9523938a8b7847abbaa2f2c5e4d8ab500` landed and
  pushed (`git show --stat HEAD` at freeze = GUIDE41/HEALTH40/
  PUSH106/RELEASE22/STATUS27/STOCK-READY/HANGSYNTH24 audits + their
  test scripts, 13 files changed, 3034 insertions(+), 1 deletion(-);
  PUSH107 logs: `phase-push107-pre.log` HEADpre `9fec3005` (lane start
  HEAD), `phase-push107-commit.log` `[main 049529e]`, 
  `phase-push107-push.log` push `9fec3005..049529e main -> main`,
  remote verify == HEAD, inventory log). TEST-GUIDE not in this bundle
  (blob unchanged, C8). STATUS28/DEVSESS1/STOCKZIP1/RELEASE23 not in
  PUSH107 tree per its STEP0 exclusions (its script header lists
  STATUS28, DEVSESS1 etc as excluded untracked lanes at STEP0).
  The move is folded here as C1 CHANGED only — no gate verdict
  folded by this bundle. A landing after 2026-12-12T02:26:50 is a
  successor-lane recheck, not folded here.
- PUSH106 sibling: `PUSH106-AUDIT.md` PRESENT at snapshot (6421 B —
  its 12-file commit `9fec3005707ef52f2b2e74ff91ef5d7262f15b67` landed
  and pushed, parent `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`,
  subject `work: webstock1 slot-order proven, status26/27, health38 clean, assets15/16, push105 record`,
  12 files changed, 2398 insertions(+); audit file itself now committed
  at HEAD `049529e` via PUSH107 bundle;
  `scripts/test-push106.py` PRESENT, logs count 8,
  `tmp/phase-push106` absent).
- PUSH105 sibling: `PUSH105-AUDIT.md` PRESENT — audit file itself now
  committed at `9fec3005` via PUSH106 bundle; its commit `cfaed56c`
  is STATUS28 HEAD (grandparent).
- STOCKZIP1 sibling: `STOCKZIP1-AUDIT.md` ABSENT at snapshot
  (snapshot-or-absent stated; `scripts/test-stockzip1.py` ABSENT;
  `logs/phase-stockzip1-*` count 3 probe logs — probe-ap/probe-bl/
  probe-ap-fast; `tmp/phase-stockzip1` present in-flight) — probe
  evidence only at freeze, no STOCKZIP1 audit verdict exists to fold.
  Probe logs record AP/BL zip census tokens (AP zip size 5853721210,
  inner AP tar 7367731322 B, `boot.img.lz4` entry) already carried in
  STOCK-READY wording; this lane folds no STOCKZIP1 verdict.
- RELEASE23 sibling: `RELEASE23-AUDIT.md` ABSENT at snapshot
  (snapshot-or-absent stated; `scripts/test-release23.py` ABSENT;
  `logs/phase-release23-*` count 0; `tmp/phase-release23` present
  in-flight at freeze) — no RELEASE23 verdict folded; RELEASE22
  remains the latest landed release verdict (C11).
- DEVSESS1 sibling: `DEVSESS1-AUDIT.md` PRESENT at snapshot (14658 B,
  mtime 02:25:29 — new lane since STATUS28; `scripts/test-devsess1.py`
  PRESENT 3929 B; `logs/phase-devsess1-*` count 5;
  `tmp/phase-devsess1` absent) — §§0-6 spec ready: §0 preconditions
  (SM-A715F, battery ≥50%, unlocked, Download Mode, `heimdall detect`
  positive, sha verify), §1 capture (`heimdall print-pit > tmp/phase-flash-pit.txt`,
  gate G2 rc0 + `--- Entry #`), §2 parse/gate (`python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`,
  `BOOT_bytes = parsed_int × F`, `F = 4096` `APPLICABLE-4096`), §3
  GO/STOP per candidate vs MEASURED `BOOT_bytes` (bisect 1517568 B
  first), §4 flash order (`heimdall flash --BOOT out/Mu-a71-boot-bisect.img`,
  one img per session step), §5 boot+photo (`no reboot command`,
  whole-screen photo + `PHOTO-INTAKE.md` discriminators
  `MemoryBaseAddress=` / `Exception at` SEC-vs-DXE), §6 abort branches
  (all STOP). Execution gated user+device — spec ready is not a dump,
  not a photo, not a flash GO (§Device-gate).
- GUIDE41 sibling: `GUIDE41-AUDIT.md` PRESENT (3525 B, mtime 02:23:00) —
  STOCK-READY fold now @HEAD YES: `STOCK-READY.md` 42 lines (cap ≤42,
  L40 replaced in place 1→1, committed in `049529e` as `STOCK-READY.md | 2 +-`),
  blob `60e559315bb38c9684d2e0e8a717f781e1b59ab4` at HEAD,
  `SLOT-ORDER-PROVEN` count 1 / `WEBSTOCK1` count 1 in STOCK-READY.md
  at HEAD and in worktree (inventory log), L40_after verbatim in
  GUIDE41 audit: Odin fact (Windows only, SLOT-ORDER-PROVEN assignment
  map, WEBSTOCK1), slot map BL→BL/AP→AP/CP→CP/CSC-or-HOME_CSC→CSC,
  CSC erases / HOME_CSC keeps data, no temporal order; both ≤BOOT gates
  preserved (L10/L37, GUIDE41 anchor quote);
  `git status --porcelain -- STOCK-READY.md` empty at snapshot (fold in
  HEAD `049529e` — contrast STATUS28: `M STOCK-READY.md` uncommitted).
  Fold state only — this lane edits no doc; TEST-GUIDE blob unchanged
  (C8, blob `0c4f678d…` still), so both-guides form carried from
  RELEASE22 remains unmet for TEST-GUIDE/BISECT-PROTOCOL.
- GUIDE40 sibling: `GUIDE40-AUDIT.md` PRESENT — TEST-GUIDE update still
  committed at HEAD (blob unchanged, §C8).
- RELEASE22 sibling: `RELEASE22-AUDIT.md` PRESENT at snapshot (30882 B,
  mtime 02:23:22 — now committed at HEAD `049529e` via PUSH107;
  `scripts/test-release22.py` PRESENT; `logs/phase-release22-*`
  count 6 at freeze; `tmp/phase-release22` absent at freeze per its
  own logs) — gate verdicts `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 1` (C11 verdict unchanged, G7 refinement token only).
- RELEASE21 sibling: `RELEASE21-AUDIT.md` PRESENT (28892 B, mtime
  02:19:10 unchanged) — carried, `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 1` RELEASE21 (G5) form.
- RELEASE20 sibling: `RELEASE20-AUDIT.md` PRESENT — committed at HEAD
  `049529e` (via `cfaed56c` PUSH105 bundle); `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 0` RELEASE20 form.
- HANGSYNTH24 sibling: `acpi/HANGSYNTH24-AUDIT.md` PRESENT (34020 B —
  now committed at HEAD `049529e` via PUSH107; `scripts/test-hangsynth24.py`
  PRESENT; `logs/phase-hangsynth24-*` count 6 at freeze) —
  `READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  boot-cause NONE (§Build-chain).
- HANGSYNTH23 sibling: `acpi/HANGSYNTH23-AUDIT.md` PRESENT
  (30566 B) — `READINESS-CHAIN: PASS-L5`, carried.
- WEBSTOCK1 sibling: `WEBSTOCK1-AUDIT.md` PRESENT (10786 B, mtime
  02:20:56; `scripts/test-webstock1.py` PRESENT;
  `logs/phase-webstock1-*` count 4; `tmp/phase-webstock1` absent) —
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, now committed at `9fec3005`
  via PUSH106 (assignment sense only, §Device-gate).
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at HEAD `049529e`. `git show HEAD:TEST-GUIDE.md`
  (661 lines) tokens PRESENT — line 522 `BOOT_bytes = parsed_int × F`,
  line 523 `BOOT_bytes` unknown → STOP all, line 524
  `PIT-BOOT-OVERSIZE`, line 525 `BOOT_bytes ≥ 1564672` → size-GO only
  (GO*), line 526 `GO* alone never unlocks a branch`, line 527
  exact-device `16384` blocks, line 528 `APPLICABLE-4096` (type8 UFS
  sourced) `16384×4096=67108864` B vs rejected `16384×512=8388608` B,
  line 529 `BOOT_bytes=67108864` all thresholds size-GO — size-GO
  only, not flash-GO (inventory log TG_HEAD); `FACTOR-CONFLICT`
  count 0 at HEAD; `git ls-tree HEAD TEST-GUIDE.md`
  = blob `0c4f678d3deea7d79aa92280b68e416903f8e75c` (same blob at
  STATUS28 HEAD `cfaed56c`). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS28: YES, unchanged).
- STOCK-READY@HEAD (YES at HEAD, snapshot-or-absent check): PRESENT at
  HEAD `049529e`, blob `60e559315bb38c9684d2e0e8a717f781e1b59ab4`
  (`git ls-tree HEAD STOCK-READY.md`), 42 lines in worktree and at HEAD,
  `SLOT-ORDER-PROVEN` count 1 at HEAD / count 1 worktree,
  `git status --porcelain -- STOCK-READY.md` empty — YES, GUIDE41 fold
  committed (STATUS28: NO @HEAD, `M STOCK-READY.md` uncommitted at
  `cfaed56c`). STOCK-READY@HEAD YES folds no flash/release verdict.
- Sibling snapshot states (snapshot 2026-12-12T02:26:50):
  `STATUS28-AUDIT.md` PRESENT (35132 B, mtime 02:24:15) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`, disk `8831356928`;
  baseline for this delta.
  `DEVSESS1-AUDIT.md` PRESENT (14658 B, mtime 02:25:29) — §§0-6 spec
  ready, execution gated user+device; script PRESENT, logs count 5,
  tmp absent.
  `GUIDE41-AUDIT.md` PRESENT (3525 B, mtime 02:23:00) — STOCK-READY.md
  L40 fold, 42 lines, `SLOT-ORDER-PROVEN` in STOCK-READY, now @HEAD
  via PUSH107 (blob `60e55931…`, worktree clean).
  `RELEASE22-AUDIT.md` PRESENT (30882 B, mtime 02:23:22) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1`, `READINESS-CHAIN: PRESENT-L1-L5`, G3 still
  blocked on `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`; now committed @HEAD.
  `RELEASE23-AUDIT.md` ABSENT — audit absent, script absent, logs
  count 0, tmp present in-flight at freeze; no verdict folded.
  `RELEASE21-AUDIT.md` PRESENT (28892 B, mtime 02:19:10) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 form.
  `GUIDE40-AUDIT.md` PRESENT — `APPLICABLE-4096`, `BOOT_bytes=67108864`,
  rejected `8388608`, flash STOP pending device dump; committed at HEAD.
  `WEBPIT3-AUDIT.md` PRESENT — verdict `APPLICABLE-4096`, BOOT
  `16384 * 4096 = 67108864` B, rejected candidate `8388608` B;
  committed at HEAD.
  `PUSH104-AUDIT.md` PRESENT — audit landed at `cfaed56c`.
  `PUSH105-AUDIT.md` PRESENT — audit landed at `9fec3005` via PUSH106.
  `PUSH106-AUDIT.md` PRESENT (6421 B) — commit `9fec3005` landed,
  audit committed at HEAD `049529e` via PUSH107.
  `PUSH107-AUDIT.md` ABSENT (audit absent in-flight; script PRESENT
  9180 B, logs count 6, tmp present in-flight) — commit `049529e`
  13 files / 3034 insertions(+), 1 deletion(-), remote==HEAD at snapshot.
  `STOCKZIP1-AUDIT.md` ABSENT (audit absent, script absent, probe logs
  count 3, tmp present in-flight) — no verdict folded.
  `WEBSTOCK1-AUDIT.md` PRESENT (10786 B) — landed
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, committed at `9fec3005`
  (§Device-gate).
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT (30566 B) — carried.
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT (34020 B) — now committed @HEAD.
  `PITGATE1-AUDIT.md` PRESENT — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS28 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status28.py` PRESENT (14459 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS28 § rule carried). Remaining
device-gate blockers, all user/device-gated. DEVSESS1 §§0-6 is the
spec for the session that would clear items 1-2 — spec ready,
**execution gated user+device**, not executed here:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   DEVSESS1 §5 restates the same step exactly (no reboot command after
   `BOOT upload successful`, whole-screen photo, `PHOTO-INTAKE.md`
   fields, `MemoryBaseAddress=` / `Exception at` SEC-vs-DXE
   discriminators, VolDn+Power ~10 s hang recovery only after photo) —
   spec ready, no photo landed.
   RELEASE22 device gates remain blocked; RELEASE21 device gates remain
   blocked; HANGSYNTH24 DEVICE-GATE STOP pending print-pit+photo.
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `NEGATIVE-absent — no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse. DEVSESS1 §1-§3 specs exactly that sequence
   (`heimdall detect` positive → `heimdall print-pit > tmp/phase-flash-pit.txt`
   fresh file → `python3 scripts/pit-parse.py tmp/phase-flash-pit.txt`
   → stated `F = 4096` next to `parsed_int` → measured
   `BOOT_bytes ≥ img size`, bisect 1517568 B first) — spec ready,
   execution gated user+device, no dump landed.
   BOOT block count UNKNOWN on device, margin uncomputable;
   every 1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT3 carried
   (`WEBPIT3-AUDIT.md` PRESENT, committed at HEAD): verdict `APPLICABLE-4096` —
   the 4096 B rule's stated condition (PIT Device Type `8`, entry
   `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`) is met by this exact BOOT
   entry and by SM-A715F UFS 2.1 storage, while the 512 B Samsung
   header's condition for SM7150 is nowhere established; BOOT =
   `67108864` B under the verdict factor, thresholds GO under both
   candidates regardless (min candidate 8388608 > 1564672) — and still:
   even a resolved factor applied to a web PIT is not a device dump,
   so flash stays STOP until a same-session on-device print-pit.
   Web BOOT `67108864` size-GO ≠ flash GO, STOP pending dump.
   Quote (WEBPIT3-AUDIT.md §5): "Thresholds GO under both regardless of
   this verdict; size-GO is not flash-GO." And its arithmetic:
   "`16384 * 4096 = 67108864 B`" (verdict factor) vs
   "`16384 * 512  = 8388608 B`" (rejected candidate) — every listed
   threshold including `1564672` clears under both candidate factors
   on size alone; size-GO is not flash-GO. At HEAD, `TEST-GUIDE.md:528`
   still reads `APPLICABLE-4096` and `BOOT_bytes=67108864` is PRESENT
   at HEAD (blob `0c4f678d…`, §Git/C8) — a committed guide fold, still
   not a device dump.
   Carried token
   `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
   (STATUS18/19/HANGSYNTH17) stays superseded as snapshot state by the
   landed WEBPIT1/WEBPIT2/WEBPIT3 audits, but the device-dump UNKNOWN
   itself stays open.
   `PITGATE1-AUDIT.md` PRESENT
   and its GO/STOP table in `TEST-GUIDE.md` lines 522-526 committed in
   HEAD (blob `0c4f678d…`, §Git; `BOOT_bytes = parsed_int × F`,
   unknown → STOP all, `< 1564672` → `PIT-BOOT-OVERSIZE`,
   `≥ 1564672` → size-GO only GO*) — spec landed (now incl. lines
   527-530 at HEAD), no PIT dump landed, gate unchanged. No PIT/BOOT token
   invented this lane.
3. **Stock-restore slot-order (WEBSTOCK1 PRESENT, GUIDE41 fold @HEAD,
   web-only token)** —
   `WEBSTOCK1-AUDIT.md` PRESENT (10786 B, mtime 02:20:56) with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence; no source asserts a required
   temporal order). Web-research verdict only (S1 strong-exact-secondary);
   it does not supply a device PIT dump or photo and does not change
   the flash STOP above. GUIDE41 sibling (`GUIDE41-AUDIT.md` PRESENT
   3525 B) folds that map into `STOCK-READY.md` L40 only (42 lines,
   `SLOT-ORDER-PROVEN` count 1 in STOCK-READY.md at HEAD and worktree,
   blob `60e559315bb38c9684d2e0e8a717f781e1b59ab4` @HEAD via PUSH107
   `049529e`, worktree clean, both ≤BOOT gates preserved) —
   `STOCK-READY@HEAD` YES now (STATUS28: NO, modified-uncommitted):
   stock slot-order proven web-only token, now also committed in
   STOCK-READY words; it is not folded into TEST-GUIDE (blob unchanged
   `0c4f678d…`, C8), both-guides form carried from RELEASE22 still
   unmet there, CP/CSC exact-build packages still not verified
   on disk per WEBSTOCK1 §4, Heimdall `.lz4` direct `NO-EVIDENCE` per
   its §3. `STOCKZIP1-AUDIT.md` ABSENT at snapshot folds nothing here.
   Slot-order proven ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS28 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS29 live tokens
agree on L1-L4 and L5 (HANGSYNTH24 `READINESS-CHAIN: PASS-L5` PRESENT
now @HEAD, RELEASE22 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS28): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH24-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE21/RELEASE22 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS28,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH24, unchanged,
now @HEAD) + `READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE22,
carried). Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS28 live `8831356928`, margin `+1389436928`;
  STATUS27 live `8863768576`, margin `+1421848576`;
  STATUS26 live `8769126400`, margin `+1327206400`;
  STATUS25 live `8880013312`, margin `+1438093312`;
  STATUS24 live `8889159680`, margin `+1447239680`;
  STATUS23 live `8894537728`, margin `+1452617728`;
  STATUS22 live `8534126592`, margin `+1092206592`;
  STATUS21 live `8908783616`, margin `+1466863616`;
  STATUS20 live `8908914688`, margin `+1466994688`;
  STATUS19 live `8910110720`, margin `+1468190720`;
  STATUS18 live `8911831040`, margin `+1469911040`;
  STATUS17 live `8548110336`, margin `+1106190336`;
  STATUS16 live `8564023296`, margin `+1122103296`.
- Live at STATUS29 inventory: `DF_FREE 8842424320`, margin
  `+1400504320` vs gate `7441920000` at 2026-12-12T02:26:50 snapshot
  (inventory log). Trend vs STATUS28: `8842424320-8831356928=+11067392`
  free (delta token `+11067392`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS29 consumption claimed, no gate verdict
  rested on a single reading. The STATUS28→29 delta `+11067392` folds
  no growth claim; re-measure live before any build.
- RELEASE22 sibling (disk note there): volatile band at its snapshot
  `8856391680`, same band; build-capacity note only, no gate effect.
  PUSH106/PUSH107 bundles are record files only (12 + 13 files), no img.

## Release gates (RELEASE22 present @HEAD, RELEASE23 absent)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE22-AUDIT.md` PRESENT
at snapshot (RELEASE22 §1: G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining
`G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`, device gates blocked,
G5/G6/G7 `STILL-BLOCKED`; gate `CHANGED: 0`, `UNCHANGED: 7`,
`BLOCKER-REFINED: 1` — G7 WEBSTOCK1 `SLOT-ORDER-PROVEN` slot-order
sub-evidence landed under unchanged verdict, audit-words only, guides
not edited there in both-guides form).
RELEASE21 carried same `PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 1`
(G5 SHAFIX47/48 form, counted there, not re-counted in RELEASE22);
RELEASE20 same with `BLOCKER-REFINED: 0`.
`RELEASE23-AUDIT.md` ABSENT at snapshot (audit absent, script absent,
logs count 0, tmp present in-flight) — no newer release verdict exists
at freeze, RELEASE22 remains latest landed.
RELEASE22's own snapshot already had HEAD `47a4417d`, so it folds not
the PUSH106/PUSH107 HEAD moves to `9fec3005`/`049529e` — and neither a
HEAD move nor `APPLICABLE-4096` at HEAD (4096 B condition met on the
web entry, BOOT `67108864` B, thresholds GO under both candidates
regardless, web ≠ dump) nor GUIDE41 STOCK-READY fold now @HEAD
(STOCK-READY only, TEST-GUIDE blob unchanged) nor DEVSESS1 spec-ready
(§§0-6 sequence spec, execution gated user+device) would refine
anything toward PASS in any case
(PASS still needs a landed device PIT dump + photo gates; spec ≠ dump,
size-GO ≠ flash-GO, slot-order words ≠ dump). FD12BUILD `BUILD PASS`
closes build-chain L5 only; it is not a release-gate PASS (C11).
PUSH106 `9fec3005` + PUSH107 `049529e` commits landed since STATUS28
(HEAD moved, C1; TEST-GUIDE blob unchanged, C8; STOCK-READY@HEAD YES)
— no gate verdict folded by those bundles beyond HEAD/STOCK tokens.
No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status29.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `049529e` + full SHA as found, parent token
  `9fec3005` + full SHA `9fec3005707ef52f2b2e74ff91ef5d7262f15b67`,
  grandparent token `cfaed56c` + full SHA `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`,
  PUSH107 ABSENT-snapshot token + PUSH106 PRESENT token,
  STOCKZIP1 ABSENT-snapshot token, RELEASE23 ABSENT-snapshot token,
  DEVSESS1 PRESENT token + §§0-6 spec tokens,
  GUIDE41 PRESENT token + STOCK-READY@HEAD YES token,
  RELEASE22 PRESENT token,
  RELEASE21 PRESENT token,
  HANGSYNTH24 PRESENT token, HANGSYNTH23 PRESENT token,
  RELEASE20 PRESENT token, WEBPIT3 PRESENT token, `APPLICABLE-4096`,
  `FACTOR-CONFLICT` + `8388608` + `67108864` + `9fec3005` tokens,
  `16384` token, `512 B vs 4096 B` carried form,
  TEST-GUIDE@HEAD blob `0c4f678d…` + old blob `2bf5778d…` carried,
  STOCK-READY@HEAD blob `60e55931…`,
  TEST-GUIDE@HEAD applicable YES token, lines 527-530 tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8842424320` / `1400504320` / `+11067392` / `8831356928` / `1389436928` /
  `8863768576` / `1421848576` /
  `8769126400` / `1327206400` /
  `8880013312` / `1438093312` /
  `8889159680` / `1447239680` /
  `8894537728` / `1452617728` / `8534126592` / `1092206592` /
  `8908783616` / `1466863616` / `8908914688` / `1466994688` /
  `8910110720` / `1468190720` / `8911831040` / `1469911040` /
  `8548110336` / `1106190336` / `8564023296` / `1122103296` /
  `7441920000`,
  feed tokens `mu_basecore-8f10084c` / `mu_basecore-89034cbb`,
  `readlink=mu_basecore-89034cbb`, feeds count 2, `lexists=True`,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, FEEDRESTORE7 verdict +
  `SYMLINK_CREATED=1` + board sha `e2485a67…`, GENFW3 verdict +
  `GENFW_SIZE=335784` + `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` + `GENFDS-IN-FOUND=PRESENT`,
  `CHAIN-L4=PRESENT-BUILD`, `CHAIN-L5=PASS-BUILD` + `READINESS-CHAIN: PASS-L5`
  as found + `PASS-L5` token + `READINESS-CHAIN: PRESENT-L1-L5` release form +
  carried `READINESS-CHAIN: BLOCKED-L5`,
  `BUILD PASS`, `VERIFY_PASS=True`, FD12 FD `853c87ce…` + full sha,
  img `5b82dc20…` + full sha, descriptor count 89,
  `byte_equal_to_built=True`, R09 tokens FD `36a8fc07…` + full sha,
  img `10cd638f…` + full sha, `1564672`, `1533952`, `+30720`,
  `Mu-a71-boot-r09rev.img`, `Mu-a71-boot12-fd12.img` PRESENT token,
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE22-AUDIT.md` PRESENT,
  `RELEASE21-AUDIT.md` PRESENT,
  `RELEASE20-AUDIT.md` PRESENT,
  `GUIDE41-AUDIT.md` PRESENT, `STOCK-READY@HEAD` YES token,
  `PUSH107-AUDIT.md` ABSENT token, `PUSH106-AUDIT.md` PRESENT,
  `STOCKZIP1-AUDIT.md` ABSENT token, `RELEASE23-AUDIT.md` ABSENT token,
  `DEVSESS1-AUDIT.md` PRESENT,
  `WEBSTOCK1-AUDIT.md` PRESENT,
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT, `acpi/HANGSYNTH23-AUDIT.md` PRESENT,
  `WEBPIT3-AUDIT.md` PRESENT, `GUIDE40-AUDIT.md` PRESENT,
  `SLOT-ORDER-PROVEN` token + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `BLOCKER-REFINED: 1` (RELEASE22/RELEASE21 forms), `BLOCKER-REFINED: 0` (RELEASE20 form),
  `CHANGED: 0`, `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `60e559315bb38c9684d2e0e8a717f781e1b59ab4`,
  `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`, `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT, `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T02:26:50`), named-source tokens per source file
  (STATUS28, DEVSESS1, RELEASE22, RELEASE21, GUIDE41, WEBSTOCK1, HANGSYNTH24, HANGSYNTH23, GUIDE40, WEBPIT3, RELEASE20, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT, PUSH106 audit) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order token asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes PUSH107/STOCKZIP1/RELEASE23/DEVSESS1;
  HEAD/remote/TEST-GUIDE@HEAD/STOCK-READY@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status29/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status29/` removed at lane end, verified absent.
  Logs: `logs/phase-status29-*.log`.
  Deliverables only: `STATUS29-AUDIT.md`, `scripts/test-status29.py`,
  `logs/phase-status29-*.log`.
