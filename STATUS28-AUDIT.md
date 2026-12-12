# STATUS28-AUDIT — status delta since STATUS27 (report only)

Lane STATUS28. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status28/` (seed
copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree`) only.
Logs: `logs/phase-status28-*.log`. Harness: `scripts/test-status28.py`.

Inventory snapshot `logs/phase-status28-inventory.log`, snapshot
2026-12-12T02:23:15+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `cfaed56c` (§Git, PUSH105 bundle `phase-push105-*` logs landed
+pushed since STATUS27 HEAD `47a4417d`);
`STATUS27-AUDIT.md` PRESENT at snapshot (34483 B, mtime 02:21:54 —
`CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`);
`GUIDE41-AUDIT.md` PRESENT at snapshot (3525 B, mtime 02:23:00;
STOCK-READY fold state: `STOCK-READY.md` PRESENT 4171 B, 42 lines,
modified-uncommitted at snapshot, L40 carries
`SLOT-ORDER-PROVEN` assignment-map wording folded from WEBSTOCK1 —
see §Device-gate item 3; script PRESENT 4761 B, logs count 11,
`tmp/phase-guide41` absent);
`RELEASE22-AUDIT.md` PRESENT at snapshot (30852 B, mtime 02:22:46 —
`PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` G7
slot-order sub-evidence under unchanged verdict; script PRESENT,
logs count 3 at freeze, `tmp/phase-release22` present in-flight);
`acpi/HANGSYNTH24-AUDIT.md` PRESENT at snapshot (34020 B, mtime
02:23:10 — `READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29
DEAD=27 LIVE=2`; script PRESENT, logs count 3 at freeze,
`tmp/phase-hangsynth24` present in-flight);
`PUSH105-AUDIT.md` PRESENT at snapshot (5906 B — its 10-file commit
`cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (§Git) landed and pushed).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS27 claim → current evidence token → verdict)

| # | STATUS27 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `47a4417`, full `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`, parent `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (STATUS27 `STATUS27-AUDIT.md` C1) | HEAD short `cfaed56`, full `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`; parent `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (token `47a4417d`, STATUS27 HEAD, PUSH104 bundle), its parent `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`; subject `work: release20, hangsynth22 guide40@HEAD, health37 clean, assets14, push104 record` (inventory log HEAD_LOG / SHOW_STAT_HEAD). One commit landed since STATUS27 snapshot: PUSH105 bundle `cfaed56c`, 10 files changed, 2404 insertions(+) (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS27-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log + `rev-list -n 1` this lane); `v0.2.0-alpha-absent` (STATUS27 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS27-AUDIT.md` C3) | `git ls-remote origin HEAD = cfaed56c3095fb202d6ed5aeda1cf3788b495ca4 HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH105 push, `47a4417..cfaed56`) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS27-AUDIT.md` C4) | Still outstanding in named sources read: RELEASE22 G1/G4 `BLOCKED-SNAPSHOT`; HANGSYNTH24 DEVICE-GATE STOP pending print-pit+photo; PUSH105 folds no photo. No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS27-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS27; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS27-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8863768576` margin `+1421848576` vs gate `7441920000`, delta `+94642176` vs STATUS26 (`STATUS27-AUDIT.md` C7) | STATUS28 live `8831356928` margin `+1389436928` at 2026-12-12T02:23:15 snapshot (inventory log; §Disk). STATUS27 `8863768576` / `1421848576` carried; delta `-32411648` vs STATUS27. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `47a4417`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit; worktree clean (`STATUS27-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at new HEAD `cfaed56c` (PUSH105 10-file bundle does not touch TEST-GUIDE), lines 522-530 at HEAD identical to STATUS27 snapshot (inventory log TG_HEAD: 522 `BOOT_bytes = parsed_int × F`, 527 WEBPIT3, 528 `APPLICABLE-4096`, 529 `BOOT_bytes=67108864`, 530 STOP pending dump); `FACTOR-CONFLICT` count 0 at HEAD, `8388608` / `67108864` tokens at HEAD, `APPLICABLE-4096` PRESENT at HEAD, `BOOT_bytes=67108864` PRESENT at HEAD. Worktree sub-state UNCHANGED for TEST-GUIDE: `git status --porcelain -- TEST-GUIDE.md` empty at snapshot, worktree lines 522-530 = HEAD (line count 661). TEST-GUIDE@HEAD applicable YES — unchanged blob + tokens (STATUS27: YES at `47a4417d`). RELEASE22 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS27-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE41/RELEASE22/STATUS27/WEBPIT3/HANGSYNTH24 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS27-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE22 `PASS: 0 BLOCKED: 7` with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) is a release-gate verdict, not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE21-AUDIT.md` PRESENT at STATUS27 snapshot (`STATUS27-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE22-AUDIT.md` PRESENT at snapshot (30852 B, mtime 02:22:46 — new lane since STATUS27), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (RELEASE22 form: G7 WEBSTOCK1 `SLOT-ORDER-PROVEN` slot-order sub-evidence landed under unchanged verdict; RELEASE21 form was G5 SHAFIX47/48 `BLOCKER-REFINED: 1`, RELEASE20 form was `BLOCKER-REFINED: 0`), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); tag still `v0.1.0-alpha` only. RELEASE22 own gate `CHANGED: 0` — verdict UNCHANGED here, refinement token only. GUIDE41 STOCK-READY fold / PUSH105 / HANGSYNTH24 folds fold no gate verdict. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS27-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS27 carried + live readlink this lane). No fetch verdict since STATUS27 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH23 (`STATUS27-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH19/HANGSYNTH23/HANGSYNTH24 PRESENT, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE21/RELEASE22 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS27. L5 PASS-BUILD
(STATUS27) stands; HANGSYNTH24 `READINESS-CHAIN: PASS-L5` PRESENT
(was wip at STATUS27-era snapshots — HANGSYNTH23 was latest landed
there), RELEASE22 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact, different
gate forms, neither promotes it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS27 snapshot (02:19:48, HEAD `47a4417d`):
`PUSH104-AUDIT.md` PRESENT committed at HEAD `cfaed56c` via PUSH105
bundle (§Git);
`RELEASE20-AUDIT.md` PRESENT committed at HEAD `cfaed56c` via PUSH105;
`acpi/HANGSYNTH22-AUDIT.md` PRESENT committed at HEAD `cfaed56c` via PUSH105;
`HEALTH37-AUDIT.md` / `ASSETS14-AUDIT.md` PRESENT committed at HEAD
`cfaed56c` via PUSH105 (record bundles only, no gate verdict folded);
`GUIDE41-AUDIT.md` PRESENT (3525 B — STOCK-READY.md L40 fold,
42 lines, `SLOT-ORDER-PROVEN` wording, modified-uncommitted at
snapshot; script PRESENT 4761 B, logs count 11, tmp absent);
`RELEASE22-AUDIT.md` PRESENT (30852 B — new lane, `PASS: 0 BLOCKED: 7`,
gate `CHANGED: 0`, `BLOCKER-REFINED: 1` G7 slot-order refinement;
script PRESENT, logs count 3 at freeze, tmp present in-flight);
`acpi/HANGSYNTH24-AUDIT.md` PRESENT (34020 B at freeze — new lane;
script PRESENT, logs count 3, tmp present in-flight;
`READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`);
`WEBSTOCK1-AUDIT.md` PRESENT (10786 B — ABSENT at STATUS27 freeze,
landed at its recheck 02:20:56 with
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, §Device-gate item 3; now
PRESENT at this snapshot, not ABSENT);
`PUSH105-AUDIT.md` PRESENT (5906 B — audit file itself uncommitted
deliverable; its 10-file commit `cfaed56c` landed and pushed, §Git).
HEAD and disk flipped among STATUS27 claims (§Delta C1+C7, `CHANGED: 2`).
No gate verdict folded by any sibling (RELEASE22 gate `CHANGED: 0`).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `cfaed56`; HEAD full
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` (inventory log), parent
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (token `47a4417d`,
  STATUS27 HEAD / PUSH104 bundle commit), whose parent is
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (token `bf52108b`,
  PUSH103 bundle commit), whose parent is
  `a26d8dfe18f47f12c175bfd148b911990c722da1` (token `a26d8df`,
  PUSH102 bundle commit).
  HEAD subject at freeze:
  `work: release20, hangsynth22 guide40@HEAD, health37 clean, assets14, push104 record`.
  STATUS27 headline HEAD was `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
  — HEAD moved once since (PUSH105 commit, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4`
  (inventory log).
- PUSH105 sibling: `PUSH105-AUDIT.md` PRESENT at snapshot (5906 B —
  audit file itself uncommitted next-batch deliverable;
  `scripts/test-push105.py` PRESENT 9005 B;
  `logs/phase-push105-*` count 8 — step0/pre/commit/push/
  harness/harness-postcleanup/seed/cleanup, `tmp/phase-push105`
  absent) — its 10-file bundle commit
  `cfaed56c3095fb202d6ed5aeda1cf3788b495ca4` landed and pushed
  (`git show --stat HEAD` at freeze = PUSH104/RELEASE20/
  HANGSYNTH22/HEALTH37/ASSETS14 audits + their test scripts,
  10 files changed, 2404 insertions(+); PUSH105 audit lines 52-63:
  parent `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`, push
  `47a4417..cfaed56 main -> main`, remote verify == HEAD,
  inventory log). TEST-GUIDE not in this bundle (blob unchanged, C8).
  STATUS27/RELEASE21/RELEASE22/HANGSYNTH23/HANGSYNTH24/WEBSTOCK1/GUIDE41
  not in PUSH105 tree per PUSH105 harness/exclusions tokens.
  The move is folded here as C1 CHANGED only — no gate verdict
  folded by this bundle. A landing after 2026-12-12T02:23:15 is a
  successor-lane recheck, not folded here.
- PUSH104 sibling: `PUSH104-AUDIT.md` PRESENT at snapshot (audit file
  itself now committed at HEAD `cfaed56c` via PUSH105 bundle;
  `scripts/test-push104.py` PRESENT, logs count from PUSH105 step0).
- GUIDE41 sibling: `GUIDE41-AUDIT.md` PRESENT at snapshot (3525 B,
  mtime 02:23:00) — STOCK-READY fold present at snapshot, uncommitted:
  `STOCK-READY.md` 42 lines (cap ≤42, L40 replaced in place 1→1),
  `SLOT-ORDER-PROVEN` count 1 / `WEBSTOCK1` count 1 in STOCK-READY.md
  (inventory log), L40_after verbatim in GUIDE41 audit: Odin fact
  (Windows only, SLOT-ORDER-PROVEN assignment map, WEBSTOCK1), slot map
  BL→BL/AP→AP/CP→CP/CSC-or-HOME_CSC→CSC, CSC erases / HOME_CSC keeps
  data, no temporal order; both ≤BOOT gates preserved (L10/L37,
  GUIDE41 anchor quote); `git status --porcelain -- STOCK-READY.md`
  = `M STOCK-READY.md` at snapshot (fold not in HEAD `cfaed56c`).
  Fold state only — this lane edits no doc; TEST-GUIDE/BISECT-PROTOCOL
  still carry `SLOT-ORDER-PROVEN` count 0 per RELEASE22 §0/§1 G7
  (both-guides form still unmet).
- GUIDE40 sibling: `GUIDE40-AUDIT.md` PRESENT (3864 B at STATUS27) —
  TEST-GUIDE update still committed at HEAD (blob unchanged, §C8).
- RELEASE22 sibling: `RELEASE22-AUDIT.md` PRESENT at snapshot (30852 B,
  mtime 02:22:46 — new since STATUS27 snapshot;
  `scripts/test-release22.py` PRESENT; `logs/phase-release22-*`
  count 3 at freeze; `tmp/phase-release22` present in-flight) —
  gate verdicts `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 1` (C11 verdict unchanged, G7 refinement token only).
- RELEASE21 sibling: `RELEASE21-AUDIT.md` PRESENT (28892 B, mtime
  02:19:10 unchanged) — carried, `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 1` RELEASE21 (G5) form.
- RELEASE20 sibling: `RELEASE20-AUDIT.md` PRESENT — now committed at
  HEAD `cfaed56c` via PUSH105 bundle; `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 0` RELEASE20 form.
- HANGSYNTH24 sibling: `acpi/HANGSYNTH24-AUDIT.md` PRESENT at snapshot
  (34020 B at freeze, mtime 02:23:10 — new since STATUS27 snapshot;
  `scripts/test-hangsynth24.py` PRESENT; `logs/phase-hangsynth24-*`
  count 3 at freeze; `tmp/phase-hangsynth24` present in-flight) —
  `READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  boot-cause NONE (§Build-chain).
- HANGSYNTH23 sibling: `acpi/HANGSYNTH23-AUDIT.md` PRESENT
  (30566 B) — `READINESS-CHAIN: PASS-L5`, carried.
- WEBSTOCK1 sibling: `WEBSTOCK1-AUDIT.md` PRESENT at snapshot (10786 B,
  mtime 02:20:56 — was ABSENT at STATUS27 freeze, landed at its recheck;
  `scripts/test-webstock1.py` PRESENT 3345 B;
  `logs/phase-webstock1-*` count 4; `tmp/phase-webstock1` absent) —
  `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, stock-restore slot-order
  verdict now landed in tree (assignment sense only, §Device-gate).
- TEST-GUIDE@HEAD (applicable YES at HEAD, snapshot-or-absent): still
  committed, blob UNCHANGED at new HEAD. `git show HEAD:TEST-GUIDE.md`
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
  STATUS27 HEAD `47a4417d`). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS27: YES, unchanged).
- Sibling snapshot states (snapshot 2026-12-12T02:23:15):
  `STATUS27-AUDIT.md` PRESENT (34483 B, mtime 02:21:54) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`, disk `8863768576`;
  baseline for this delta.
  `GUIDE41-AUDIT.md` PRESENT (3525 B, mtime 02:23:00) —
  STOCK-READY.md L40 fold, 42 lines, `SLOT-ORDER-PROVEN` in STOCK-READY,
  uncommitted `M STOCK-READY.md` at snapshot; both-guides counts still 0
  per RELEASE22 (§Device-gate item 3).
  `RELEASE22-AUDIT.md` PRESENT (30852 B, mtime 02:22:46) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1`, `READINESS-CHAIN: PRESENT-L1-L5`, G3 still
  blocked on `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`; new since STATUS27.
  `RELEASE21-AUDIT.md` PRESENT (28892 B, mtime 02:19:10) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1` G5 form.
  `GUIDE40-AUDIT.md` PRESENT — `APPLICABLE-4096`, `BOOT_bytes=67108864`,
  rejected `8388608`, flash STOP pending device dump; committed at HEAD.
  `WEBPIT3-AUDIT.md` PRESENT — verdict `APPLICABLE-4096`, BOOT
  `16384 * 4096 = 67108864` B, rejected candidate `8388608` B;
  committed at HEAD.
  `PUSH104-AUDIT.md` PRESENT — audit landed at HEAD `cfaed56c`.
  `PUSH105-AUDIT.md` PRESENT (5906 B, uncommitted deliverable) — script
  PRESENT 9005 B, logs count 8, commit `cfaed56c` 10 files /
  2404 insertions(+), remote==HEAD at snapshot.
  `WEBSTOCK1-AUDIT.md` PRESENT (10786 B) — was ABSENT at STATUS27 freeze,
  now landed `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (§Device-gate).
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT (30566 B) — carried.
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT snapshot (34020 B at freeze) —
  new since STATUS27; script PRESENT, logs count 3, tmp present in-flight.
  `PITGATE1-AUDIT.md` PRESENT — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS27 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status27.py` PRESENT (13733 B at snapshot).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS27 § rule carried). Remaining
device-gate blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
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
   pit-parse. BOOT block count UNKNOWN on device, margin uncomputable;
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
3. **Stock-restore slot-order (WEBSTOCK1 PRESENT, GUIDE41 fold present,
   web-only token)** —
   `WEBSTOCK1-AUDIT.md` PRESENT at snapshot (10786 B, mtime 02:20:56;
   was ABSENT at STATUS27 02:19:48 freeze, landed at its recheck) with
   verdict `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` (token
   `SLOT-ORDER-PROVEN`) — slot assignment BL→BL, AP→AP, CP→CP,
   CSC-or-HOME_CSC→CSC slot for exact-device SM-A715F (slot assignment,
   not a temporal loading sequence; no source asserts a required
   temporal order). Web-research verdict only (S1 strong-exact-secondary);
   it does not supply a device PIT dump or photo and does not change
   the flash STOP above. GUIDE41 sibling (`GUIDE41-AUDIT.md` PRESENT
   3525 B) folds that map into `STOCK-READY.md` L40 only (42 lines,
   `SLOT-ORDER-PROVEN` count 1 in STOCK-READY.md at snapshot,
   uncommitted `M STOCK-READY.md`, both ≤BOOT gates preserved) —
   stock slot-order proven web-only token, now also in STOCK-READY
   words; it is not folded into TEST-GUIDE/BISECT-PROTOCOL (counts 0
   there per RELEASE22), CP/CSC exact-build packages still not verified
   on disk per WEBSTOCK1 §4, Heimdall `.lz4` direct `NO-EVIDENCE` per
   its §3. Slot-order proven ≠ PIT dump ≠ photo ≠ flash GO.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS27 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS28 live tokens
agree on L1-L4 and L5 (HANGSYNTH24 `READINESS-CHAIN: PASS-L5` PRESENT,
RELEASE22 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS27): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH24-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE21/RELEASE22 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS27,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH24, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE22, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS27 live `8863768576`, margin `+1421848576`;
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
- Live at STATUS28 inventory: `DF_FREE 8831356928`, margin
  `+1389436928` vs gate `7441920000` at 2026-12-12T02:23:15 snapshot
  (inventory log). Trend vs STATUS27: `8831356928-8863768576=-32411648`
  free (delta token `-32411648`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS28 consumption claimed, no gate verdict
  rested on a single reading. The STATUS27→28 delta `-32411648` folds
  no growth claim; re-measure live before any build.
- RELEASE22 sibling (disk note there): volatile band at its snapshot
  `8856391680`, same band; build-capacity note only, no gate effect.
  PUSH105 bundle is record files only (10 files), no img.

## Release gates (RELEASE22 present, RELEASE21 carried)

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
RELEASE22's own snapshot already had HEAD `47a4417d`, so it folds not
the PUSH105 HEAD move to `cfaed56c` — and neither a
HEAD move nor `APPLICABLE-4096` at HEAD (4096 B condition met on the
web entry, BOOT `67108864` B, thresholds GO under both candidates
regardless, web ≠ dump) nor GUIDE41 STOCK-READY fold (STOCK-READY only,
both-guides counts 0) would refine anything toward PASS in any case
(PASS still needs a landed device PIT dump + photo gates; spec ≠ dump,
size-GO ≠ flash-GO, slot-order words ≠ dump). FD12BUILD `BUILD PASS`
closes build-chain L5 only; it is not a release-gate PASS (C11).
PUSH105 `cfaed56c` commit landed since STATUS27 (HEAD moved, C1;
TEST-GUIDE blob unchanged, C8) — no gate verdict folded by that bundle
beyond HEAD token. No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status28.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `cfaed56` + full SHA as found, parent token
  `47a4417d` + full SHA `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`,
  `bf52108b` + full SHA `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`,
  PUSH105 PRESENT token, PUSH104 PRESENT token,
  GUIDE41 PRESENT token + STOCK-READY fold token,
  RELEASE22 PRESENT token (new audit),
  RELEASE21 PRESENT token,
  HANGSYNTH24 PRESENT token, HANGSYNTH23 PRESENT token,
  RELEASE20 PRESENT token, WEBPIT3 PRESENT token, `APPLICABLE-4096`,
  `FACTOR-CONFLICT` + `8388608` + `67108864` + `47a4417d` tokens,
  `16384` token, `512 B vs 4096 B` carried form,
  TEST-GUIDE@HEAD blob `0c4f678d…` + old blob `2bf5778d…` carried,
  TEST-GUIDE@HEAD applicable YES token, lines 527-530 tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8831356928` / `1389436928` / `-32411648` / `8863768576` / `1421848576` /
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
  `GUIDE41-AUDIT.md` PRESENT, `STOCK-READY.md` fold token,
  `PUSH105-AUDIT.md` PRESENT, `PUSH104-AUDIT.md` PRESENT,
  `WEBSTOCK1-AUDIT.md` PRESENT,
  `acpi/HANGSYNTH24-AUDIT.md` PRESENT, `acpi/HANGSYNTH23-AUDIT.md` PRESENT,
  `WEBPIT3-AUDIT.md` PRESENT, `GUIDE40-AUDIT.md` PRESENT,
  `SLOT-ORDER-PROVEN` token + `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`,
  `BLOCKER-REFINED: 1` (RELEASE22/RELEASE21 forms), `BLOCKER-REFINED: 0` (RELEASE20 form),
  `CHANGED: 0`, `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `0c4f678d3deea7d79aa92280b68e416903f8e75c`,
  `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`, `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT, `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T02:23:15`), named-source tokens per source file
  (STATUS27, RELEASE22, RELEASE21, GUIDE41, WEBSTOCK1, HANGSYNTH24, HANGSYNTH23, GUIDE40, WEBPIT3, RELEASE20, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT, PUSH105 audit) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, STOCK-READY slot-order token asserted live,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status28/seed-audit.md`,
  flips token `SLOT-ORDER-PROVEN` -> `SLOT-ORDER-UNKNOWN` (all
  occurrences in the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status28/` removed at lane end, verified absent.
  Logs: `logs/phase-status28-*.log`.
  Deliverables only: `STATUS28-AUDIT.md`, `scripts/test-status28.py`,
  `logs/phase-status28-*.log`.
