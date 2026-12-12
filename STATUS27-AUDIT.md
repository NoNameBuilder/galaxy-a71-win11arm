# STATUS27-AUDIT — status delta since STATUS26 (report only)

Lane STATUS27. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status27/` (inventory
script/output, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree`) only.
Logs: `logs/phase-status27-*.log`. Harness: `scripts/test-status27.py`.

Inventory snapshot `logs/phase-status27-inventory.log`, snapshot
2026-12-12T02:19:48+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `47a4417` (§Git, PUSH104 bundle `phase-push104-*` logs landed
+pushed since STATUS26 HEAD `bf52108`);
`STATUS26-AUDIT.md` PRESENT at snapshot (32013 B, mtime 02:17:35 —
`CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`);
`RELEASE21-AUDIT.md` PRESENT at snapshot (28892 B, mtime 02:19:10,
`PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 1`;
script PRESENT 21484 B, logs count 6, `tmp/phase-release21` absent);
`acpi/HANGSYNTH23-AUDIT.md` PRESENT at snapshot (30566 B, mtime 02:18:54 —
was ABSENT at STATUS26 freeze; `scripts/test-hangsynth23.py` PRESENT 16255 B,
`logs/phase-hangsynth23-*` count 1 snapshot log, `tmp/phase-hangsynth23`
present empty in-flight);
`WEBSTOCK1-AUDIT.md` ABSENT at snapshot (no audit, no script, no logs,
no `tmp/phase-webstock1`; no `*WEBSTOCK*` file found — no stock-restore
slot-order verdict landed, §Device-gate);
`PUSH104-AUDIT.md` ABSENT at snapshot (no audit file yet;
`scripts/test-push104.py` PRESENT 9527 B, logs count 5,
`tmp/phase-push104` present empty — its 12-file commit `47a4417`
described in §Git landed and pushed).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS26 claim → current evidence token → verdict)

| # | STATUS26 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `bf52108`, full `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`, parent `a26d8dfe18f47f12c175bfd148b911990c722da1` (STATUS26 `STATUS26-AUDIT.md` C1) | HEAD short `47a4417`, full `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`; parent `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (STATUS26 HEAD, PUSH103 bundle, token `bf52108b`), its parent `a26d8dfe18f47f12c175bfd148b911990c722da1`; subject `work: shafix47 census204 guide39 fix, shafix48 status22 hangsynth20 fixes, hangsynth21, status25, push103 record` (inventory log HEAD_LOG / SHOW_STAT_HEAD). One commit landed since STATUS26 snapshot: PUSH104 bundle `47a4417`, 12 files changed, 1968 insertions(+), 43 deletions(-) (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS26-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log + `rev-list -n 1` this lane); `v0.2.0-alpha-absent` (STATUS26 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS26-AUDIT.md` C3) | `git ls-remote origin HEAD = 47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH104 push, `bf52108..47a4417`) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS26-AUDIT.md` C4) | Still outstanding in named sources read: RELEASE21 device-snapshot gates `BLOCKED` (no photo/transcription record); RELEASE20 G1/G4 `BLOCKED-SNAPSHOT`; HANGSYNTH23 DEVICE-GATE STOP pending print-pit+photo; PUSH104 folds no photo. No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS26-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS26; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS26-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8769126400` margin `+1327206400` vs gate `7441920000`, delta `-110886912` vs STATUS25 (`STATUS26-AUDIT.md` C7) | STATUS27 live `8863768576` margin `+1421848576` at 2026-12-12T02:19:48 snapshot (inventory log; §Disk). STATUS26 `8769126400` / `1327206400` carried; delta `+94642176` vs STATUS26. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `bf52108`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `0c4f678d3deea7d79aa92280b68e416903f8e75c`, line 528 `APPLICABLE-4096`, line 529 `BOOT_bytes=67108864`, line 530 Flash gate STOP pending print-pit; worktree clean (`STATUS26-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: blob still `0c4f678d3deea7d79aa92280b68e416903f8e75c` at new HEAD `47a4417` (PUSH104 12-file bundle does not touch TEST-GUIDE), lines 522-530 at HEAD identical to STATUS26 snapshot (inventory log TG_HEAD: 522 `BOOT_bytes = parsed_int × F`, 527 WEBPIT3, 528 `APPLICABLE-4096`, 529 `BOOT_bytes=67108864`, 530 STOP pending dump); `FACTOR-CONFLICT` count 0 at HEAD, `8388608` / `67108864` tokens at HEAD, `APPLICABLE-4096` PRESENT at HEAD, `BOOT_bytes=67108864` PRESENT at HEAD. Worktree sub-state UNCHANGED: `git status --porcelain -- TEST-GUIDE.md` empty at snapshot, worktree lines 522-530 identical to HEAD (inventory log TG_WT, line count 661). TEST-GUIDE@HEAD applicable YES — unchanged blob + tokens (STATUS26: YES at `bf52108`). RELEASE21 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN on device, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump. 67108864 size-GO ≠ flash GO STOP | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS26-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE40/RELEASE21/STATUS26/WEBPIT3/HANGSYNTH23 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS26-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE21 `PASS: 0 BLOCKED: 7` with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) is a release-gate verdict, not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE20-AUDIT.md` PRESENT at STATUS26 snapshot (`STATUS26-AUDIT.md` C11) | Gate verdict numbers same: `RELEASE21-AUDIT.md` PRESENT at snapshot (28892 B, mtime 02:19:10 — new lane since STATUS26), `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (RELEASE21 form: G5 SHAFIX47/48 harness-fix sub-blocker cleared under unchanged verdict; RELEASE20 form was `BLOCKER-REFINED: 0`, RELEASE19 `BLOCKER-REFINED: 2`), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); tag still `v0.1.0-alpha` only. RELEASE21 own gate `CHANGED: 0` — verdict UNCHANGED here, refinement token only. PUSH104/HANGSYNTH23 folds fold no gate verdict. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS26-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS26 carried + live readlink this lane). No fetch verdict since STATUS26 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH19/HANGSYNTH22 (`STATUS26-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH19/HANGSYNTH22/HANGSYNTH23 PRESENT, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE20/RELEASE21 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS26. L5 PASS-BUILD
(STATUS26) stands; HANGSYNTH23 `READINESS-CHAIN: PASS-L5` PRESENT
(was ABSENT at STATUS26 freeze, now landed), RELEASE21 label its
release-form chain `READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD
PASS fact, different gate forms, neither promotes it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS26 snapshot (02:16:48, HEAD `bf52108`):
`PUSH103-AUDIT.md` PRESENT committed at HEAD `47a4417` via PUSH104
bundle (§Git);
`STATUS25-AUDIT.md` PRESENT committed at HEAD `47a4417` via PUSH104;
`SHAFIX47-AUDIT.md` PRESENT / `SHAFIX48-AUDIT.md` PRESENT committed
at HEAD `47a4417` via PUSH104 (harness edits only);
`RELEASE21-AUDIT.md` PRESENT (28892 B — new lane, `PASS: 0 BLOCKED: 7`,
gate `CHANGED: 0`, `BLOCKER-REFINED: 1`; script PRESENT 21484 B,
logs count 6, tmp absent);
`acpi/HANGSYNTH23-AUDIT.md` PRESENT (30566 B — was ABSENT at STATUS26
freeze, now landed with script PRESENT 16255 B, logs count 1,
tmp present empty in-flight; `READINESS-CHAIN: PASS-L5`);
`WEBSTOCK1-AUDIT.md` ABSENT at snapshot (no audit/script/logs/tmp;
landed at post-freeze recheck 02:20:56 with
`WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN`, §Device-gate item 3);
`PUSH104-AUDIT.md` ABSENT at snapshot (no audit file yet; script
PRESENT 9527 B, logs count 5 — its 12-file commit `47a4417` landed
and pushed, §Git).
HEAD and disk flipped among STATUS26 claims (§Delta C1+C7, `CHANGED: 2`).
No gate verdict folded by any sibling (RELEASE21 gate `CHANGED: 0`).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `47a4417`; HEAD full
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` (inventory log), parent
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82` (token `bf52108b`,
  STATUS26 HEAD / PUSH103 bundle commit), whose parent is
  `a26d8dfe18f47f12c175bfd148b911990c722da1` (token `a26d8df`,
  PUSH102 bundle commit), whose parent is
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` (token `c33cb63`,
  PUSH101 commit).
  HEAD subject at freeze:
  `work: shafix47 census204 guide39 fix, shafix48 status22 hangsynth20 fixes, hangsynth21, status25, push103 record`.
  STATUS26 headline HEAD was `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`
  — HEAD moved once since (PUSH104 commit, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e`
  (inventory log).
- PUSH104 sibling: `PUSH104-AUDIT.md` ABSENT at snapshot (no audit
  file yet; `scripts/test-push104.py` PRESENT 9527 B;
  `logs/phase-push104-*` count 5 — step0/pre/commit/push/harness,
  `tmp/phase-push104` present empty) — its 12-file bundle commit
  `47a4417dc54f1f81f8ce7a7c4adb774008c4ad1e` landed and pushed
  (`git show --stat HEAD` at freeze = PUSH103/SHAFIX47/SHAFIX48/
  STATUS25/HANGSYNTH21 audits + test-guide39/test-hangsynth20/
  test-hangsynth21/test-push103/test-safety1/test-status22/
  test-status25 scripts, 12 files changed, 1968 insertions(+),
  43 deletions(-); `logs/phase-push104-commit.log` +
  `logs/phase-push104-push.log`
  `bf52108..47a4417 main -> main`, inventory log).
  TEST-GUIDE not in this bundle (blob unchanged, C8).
  STATUS26/RELEASE20/RELEASE21/HANGSYNTH22/HANGSYNTH23 not in tree
  per PUSH104 harness log tokens (`status26-not-in-tree`,
  `hangsynth23-not-in-tree`).
  The move is folded here as C1 CHANGED only — no gate verdict
  folded by this bundle. A landing after 2026-12-12T02:19:48 is a
  successor-lane recheck, not folded here.
- PUSH103 sibling: `PUSH103-AUDIT.md` PRESENT at snapshot (6146 B —
  audit file itself now committed at HEAD `47a4417` via PUSH104
  bundle; `scripts/test-push103.py` PRESENT, logs count 8,
  `tmp/phase-push103` absent at STATUS26 freeze).
- GUIDE40 sibling: `GUIDE40-AUDIT.md` PRESENT at snapshot (3864 B,
  mtime 02:08:45) — TEST-GUIDE update still committed at HEAD:
  `git status --porcelain -- TEST-GUIDE.md` empty at snapshot,
  worktree lines 522-530 = HEAD lines 522-530 (inventory log
  TG_HEAD): line 527 adds WEBPIT3, line 528 `APPLICABLE-4096`
  (type8 UFS sourced), line 529 `BOOT_bytes=67108864` with `8388608`
  rejected candidate noted; line count 661 unchanged.
- RELEASE21 sibling: `RELEASE21-AUDIT.md` PRESENT at snapshot (28892 B,
  mtime 02:19:10 — new since STATUS26 freeze;
  `scripts/test-release21.py` PRESENT 21484 B; `logs/phase-release21-*`
  count 6; `tmp/phase-release21` absent) — gate verdicts
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 1` (C11 verdict
  unchanged, refinement token only).
- RELEASE20 sibling: `RELEASE20-AUDIT.md` PRESENT (29858 B, mtime
  02:10:19 unchanged) — carried, `PASS: 0 BLOCKED: 7`,
  `BLOCKER-REFINED: 0` RELEASE20 form.
- SHAFIX47 sibling: `SHAFIX47-AUDIT.md` PRESENT (7305 B — now committed
  at HEAD `47a4417`; no `scripts/test-shafix47.py`, edits to
  `scripts/test-safety1.py` + `scripts/test-guide39.py`) — harness-fix
  only, no gate verdict folded here.
- SHAFIX48 sibling: `SHAFIX48-AUDIT.md` PRESENT (7781 B — now committed
  at HEAD `47a4417`; no `scripts/test-shafix48.py`, edits to
  `scripts/test-status22.py` + `scripts/test-hangsynth20.py`) —
  harness-fix only, no gate folded.
- HANGSYNTH23 sibling: `acpi/HANGSYNTH23-AUDIT.md` PRESENT at snapshot
  (30566 B, mtime 02:18:54 — was ABSENT at STATUS26 freeze;
  `scripts/test-hangsynth23.py` PRESENT 16255 B;
  `logs/phase-hangsynth23-*` count 1 snapshot log;
  `tmp/phase-hangsynth23` present empty in-flight) —
  `READINESS-CHAIN: PASS-L5`, `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  boot-cause NONE (§Build-chain).
- HANGSYNTH22 sibling: `acpi/HANGSYNTH22-AUDIT.md` PRESENT
  (30842 B) — `READINESS-CHAIN: PASS-L5`, PUSH102 landed fold.
- WEBSTOCK1 sibling: `WEBSTOCK1-AUDIT.md` ABSENT at snapshot (no audit;
  `scripts/test-webstock1.py` ABSENT; `logs/phase-webstock1-*` count 0;
  `tmp/phase-webstock1` absent; no `*WEBSTOCK*` file) — stock-restore
  slot-order verdict NOT landed at snapshot, no slot-order verdict
  folded here. Successor-lane recheck if it lands after freeze.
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
  STATUS26 HEAD `bf52108`). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` PRESENT at HEAD
  and `APPLICABLE-4096` PRESENT at HEAD — YES applicable at HEAD
  (STATUS26: YES, unchanged).
- Sibling snapshot states (snapshot 2026-12-12T02:19:48):
  `STATUS26-AUDIT.md` PRESENT (32013 B, mtime 02:17:35) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`, disk `8769126400`;
  baseline for this delta.
  `RELEASE21-AUDIT.md` PRESENT (28892 B, mtime 02:19:10) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 1`, `READINESS-CHAIN: PRESENT-L1-L5`, G3 still
  blocked on `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`; new since STATUS26.
  `RELEASE20-AUDIT.md` PRESENT (29858 B, mtime 02:10:19) —
  `PASS: 0 BLOCKED: 7`, gate `CHANGED: 0`, `BLOCKER-REFINED: 0`.
  `GUIDE40-AUDIT.md` PRESENT (3864 B, mtime 02:08:45) —
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, rejected `8388608`,
  flash STOP pending device dump; committed at HEAD.
  `WEBPIT3-AUDIT.md` PRESENT (12531 B, mtime 02:04:26) — verdict
  `APPLICABLE-4096`, BOOT `16384 * 4096 = 67108864` B, rejected
  candidate `8388608` B, thresholds GO under both (§Device-gate);
  committed at HEAD.
  `RELEASE19-AUDIT.md` PRESENT (31576 B, mtime 02:07:24) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`,
  `READINESS-CHAIN: PRESENT-L1-L5`, G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`; committed at HEAD.
  `SHAFIX47-AUDIT.md` PRESENT (7305 B) — harness-fix only, committed at HEAD.
  `SHAFIX48-AUDIT.md` PRESENT (7781 B, mtime 02:15:12) — harness-fix only, committed at HEAD.
  `SHAFIX46-AUDIT.md` PRESENT — census205 carried.
  `GUIDE39-AUDIT.md` PRESENT — GUIDE39 fold committed at HEAD (§above).
  `PUSH101-AUDIT.md` PRESENT — audit landed at HEAD.
  `PUSH102-AUDIT.md` PRESENT (6039 B) — audit landed at HEAD `bf52108`.
  `PUSH103-AUDIT.md` PRESENT (6146 B) — audit landed at HEAD `47a4417`.
  `PUSH104-AUDIT.md` ABSENT at snapshot — script PRESENT 9527 B, logs count 5,
  commit `47a4417` 12 files / 1968 insertions(+), remote==HEAD at snapshot.
  `WEBSTOCK1-AUDIT.md` ABSENT at snapshot — no audit/script/logs/tmp,
  stock-restore slot-order verdict not landed (§Device-gate).
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT — `READINESS-CHAIN: PASS-L5` unchanged (§Build-chain).
  `acpi/HANGSYNTH20-AUDIT.md` PRESENT — committed earlier.
  `acpi/HANGSYNTH22-AUDIT.md` PRESENT (30842 B) — `READINESS-CHAIN: PASS-L5` unchanged.
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT (30566 B) — was ABSENT at STATUS26
  freeze; script PRESENT 16255 B, logs count 1, tmp present empty.
  `PITGATE1-AUDIT.md` PRESENT (14267 B) — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS26 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status26.py` PRESENT (12316 B).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS26 § rule carried). Remaining
device-gate blockers, all user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   RELEASE21 device gates remain blocked; RELEASE20 G1/G4 remain
   `BLOCKED-SNAPSHOT`; HANGSYNTH23 DEVICE-GATE STOP pending print-pit+photo.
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
   (`WEBPIT3-AUDIT.md` PRESENT, 12531 B, committed at HEAD): verdict `APPLICABLE-4096` —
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
3. **Stock-restore slot-order (WEBSTOCK1 ABSENT at freeze, landed at recheck)** —
   `WEBSTOCK1-AUDIT.md` ABSENT at snapshot (no audit, no
   `scripts/test-webstock1.py`, no `logs/phase-webstock1-*`, no
   `tmp/phase-webstock1`, no `*WEBSTOCK*` file found, inventory log).
   Recheck before delivery: `WEBSTOCK1-AUDIT.md` PRESENT (10786 B,
   mtime 02:20:56, after the 02:19:48 freeze) with verdict
   `WEBSTOCK1_VERDICT=SLOT-ORDER-PROVEN` — slot assignment
   BL→BL, AP→AP, CP→CP, CSC-or-HOME_CSC→CSC slot for exact-device
   SM-A715F (slot assignment, not a temporal loading sequence; no
   source asserts a required temporal order). Web-research verdict
   only; it does not supply a device PIT dump or photo and does not
   change the flash STOP above.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS26 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS27 live tokens
agree on L1-L4 and L5 (HANGSYNTH23 `READINESS-CHAIN: PASS-L5` PRESENT,
RELEASE21 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS26): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH23-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE20/RELEASE21 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS26,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH23, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE21, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS26 live `8769126400`, margin `+1327206400`;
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
- Live at STATUS27 inventory: `DF_FREE 8863768576`, margin
  `+1421848576` vs gate `7441920000` at 2026-12-12T02:19:48 snapshot
  (inventory log). Trend vs STATUS26: `8863768576-8769126400=+94642176`
  free (delta token `+94642176`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS27 consumption claimed, no gate verdict
  rested on a single reading. The STATUS26→27 delta `+94642176` folds
  no growth claim; re-measure live before any build.
- RELEASE21 sibling (disk note there): volatile band at its snapshot,
  same band; build-capacity note only, no gate effect. PUSH104 bundle
  is record files only (12 files), no img.

## Release gates (RELEASE21 present, RELEASE20 carried)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE21-AUDIT.md` PRESENT
at snapshot (RELEASE21 §1: G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining
`G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`, device gates blocked,
G5/G6/G7 `STILL-BLOCKED`; gate `CHANGED: 0`, `UNCHANGED: 7`,
`BLOCKER-REFINED: 1` — G5 SHAFIX47/48 harness-fix sub-blocker cleared
under unchanged verdict, harness-state only, docs not edited there).
RELEASE20 carried same `PASS: 0 BLOCKED: 7` with `BLOCKER-REFINED: 0`;
RELEASE19 same with `BLOCKER-REFINED: 2`.
RELEASE21's own snapshot already had HEAD `bf52108`, so it folds not
the PUSH104 HEAD move to `47a4417` — and neither a
HEAD move nor `APPLICABLE-4096` at HEAD (4096 B condition met on the
web entry, BOOT `67108864` B, thresholds GO under both candidates
regardless, web ≠ dump) would refine anything toward PASS in any case
(PASS still needs a landed device PIT dump + photo gates; spec ≠ dump,
size-GO ≠ flash-GO). FD12BUILD `BUILD PASS` closes build-chain L5 only;
it is not a release-gate PASS (C11). PUSH104 `47a4417` commit landed
since STATUS26 (HEAD moved, C1; TEST-GUIDE blob unchanged, C8) — no
gate verdict folded by that bundle beyond HEAD token. No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status27.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `47a4417` + full SHA as found, parent token
  `bf52108b` + full SHA `bf52108bbc0f6ed2bcbc68ed7c6aae6b4ed74a82`,
  `a26d8df` + full SHA `a26d8dfe18f47f12c175bfd148b911990c722da1`,
  PUSH104 ABSENT token, PUSH103 PRESENT token,
  RELEASE21 PRESENT token (new audit),
  RELEASE20 PRESENT token,
  SHAFIX47 PRESENT token, SHAFIX48 PRESENT token,
  WEBSTOCK1 ABSENT token + stock-restore slot-order token,
  HANGSYNTH23 PRESENT token, HANGSYNTH22 PRESENT token,
  RELEASE19 PRESENT token, WEBPIT3 PRESENT token, `APPLICABLE-4096`,
  `FACTOR-CONFLICT` + `8388608` + `67108864` + `bf52108b` tokens,
  `16384` token, `512 B vs 4096 B` carried form,
  TEST-GUIDE@HEAD blob `0c4f678d…` + old blob `2bf5778d…` carried,
  TEST-GUIDE@HEAD applicable YES token, lines 527-530 tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8863768576` / `1421848576` / `+94642176` / `8769126400` / `1327206400` /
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
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE21-AUDIT.md` PRESENT,
  `RELEASE20-AUDIT.md` PRESENT,
  `RELEASE19-AUDIT.md` PRESENT,
  `SHAFIX47-AUDIT.md` PRESENT, `SHAFIX48-AUDIT.md` PRESENT,
  `RELEASE18-AUDIT.md` PRESENT, `STATUS26-AUDIT.md` PRESENT,
  `WEBPIT3-AUDIT.md` PRESENT, `GUIDE39-AUDIT.md` PRESENT,
  `GUIDE40-AUDIT.md` PRESENT, `PUSH101-AUDIT.md` PRESENT,
  `PUSH102-AUDIT.md` PRESENT, `PUSH103-AUDIT.md` PRESENT,
  `PUSH104-AUDIT.md` ABSENT,
  `WEBSTOCK1-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH23-AUDIT.md` PRESENT,
  `BLOCKER-REFINED: 1` (RELEASE21 form), `BLOCKER-REFINED: 0` (RELEASE20 form), `BLOCKER-REFINED: 2` (RELEASE19 form),
  `CHANGED: 0` (RELEASE21 gate form), `UNCHANGED: 7`,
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
  snapshot time `2026-12-12T02:19:48`), named-source tokens per source file
  (STATUS26, RELEASE21, RELEASE20, GUIDE40, WEBPIT3, RELEASE19, GUIDE39, RELEASE18, HANGSYNTH19, HANGSYNTH23, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT, PUSH104 harness log) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status27/seed-audit.md`,
  flips token `67108864` -> `67108865` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status27/` removed at lane end, verified absent.
  Logs: `logs/phase-status27-*.log`.
  Deliverables only: `STATUS27-AUDIT.md`, `scripts/test-status27.py`,
  `logs/phase-status27-*.log`.
