# STATUS24-AUDIT — status delta since STATUS23 (report only)

Lane STATUS24. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status24/` (inventory
script, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree`) only.
Logs: `logs/phase-status24-*.log`. Harness: `scripts/test-status24.py`.

Inventory snapshot `logs/phase-status24-inventory.log`, snapshot
2026-12-12T02:09:59+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `c33cb63` (§Git, PUSH101 bundle `phase-push101-*` logs landed
+pushed since STATUS23 HEAD `4957a0e2`);
`STATUS23-AUDIT.md` PRESENT at snapshot (28906 B, mtime 02:08:30 —
`CLAIMS: 13`, `CHANGED: 3`, `UNCHANGED: 10`);
`GUIDE40-AUDIT.md` PRESENT at snapshot (3864 B, mtime 02:08:45,
TEST-GUIDE `APPLICABLE-4096` lines landed in worktree,
§Git; script PRESENT 4733 B, logs count 10, `tmp/phase-guide40` absent);
`RELEASE20-AUDIT.md` ABSENT at snapshot (no audit; `scripts/test-release20.py`
ABSENT, `logs/phase-release20-*` count 2, `tmp/phase-release20` present
in-flight with `inventory.py`);
`PUSH101-AUDIT.md` ABSENT at snapshot (no audit;
`scripts/test-push101.py` PRESENT 9394 B, `logs/phase-push101-*` count 6,
`tmp/phase-push101` present empty in-flight — its commit `c33cb63` landed
and pushed, §Git);
`SHAFIX47-AUDIT.md` ABSENT at snapshot (no audit;
`scripts/test-shafix47.py` ABSENT, `logs/phase-shafix47-*` count 3,
`tmp/phase-shafix47` present in-flight with `census47.py`);
`RELEASE19-AUDIT.md` PRESENT (31576 B, `PASS: 0 BLOCKED: 7`);
`PUSH100-AUDIT.md` PRESENT (5767 B, now committed at HEAD `c33cb63`,
was ABSENT at STATUS23 freeze).

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS23 claim → current evidence token → verdict)

| # | STATUS23 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `4957a0e2`, full `4957a0e296c01e4cf7a63f2428174331b262ce6c`, parent `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` (STATUS23 `STATUS23-AUDIT.md` C1) | HEAD short `c33cb63`, full `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`; parent `4957a0e296c01e4cf7a63f2428174331b262ce6c` (STATUS23 HEAD, PUSH100 commit), its parent `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`; subject `work: webpit1 exact PIT, hangsynth20, status22, health34 clean, push100 record` (inventory log HEAD_LOG / SHOW_STAT_HEAD). One commit landed since STATUS23 snapshot: PUSH101 bundle `c33cb63`, 8 files (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS23-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log + `rev-list -n 1` this lane); `v0.2.0-alpha-absent` (STATUS23 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS23-AUDIT.md` C3) | `git ls-remote origin HEAD = c33cb634b9b46a817c299c46d4bbd1c5ae936d6d HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH101 push, `4957a0e..c33cb63`) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS23-AUDIT.md` C4) | Still outstanding in named sources read: RELEASE19 G1/G4 `BLOCKED-SNAPSHOT` (no photo/transcription record); GUIDE40 carries no photo text; STATUS23-carried photo tokens unchanged (`no photo received/transcribed`). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS23-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS23; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS23-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8894537728` margin `+1452617728` vs gate `7441920000` (`STATUS23-AUDIT.md` C7) | STATUS24 live `8889159680` margin `+1447239680` at 02:09:59 snapshot (inventory log; §Disk). STATUS23 `8894537728` / `1452617728` carried; delta `-5378048` vs STATUS23. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `4957a0e2`: `TEST-GUIDE.md` lines 522-530 IN HEAD, blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`, gate spec only; WEBPIT3 `APPLICABLE-4096` NOT folded into guide at HEAD (line 528 still `FACTOR-CONFLICT` no-pick at HEAD); worktree lines 527-529 rewritten by GUIDE40 in-flight, `GUIDE40-AUDIT.md` ABSENT at STATUS23 snapshot (`STATUS23-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; HEAD sub-state UNCHANGED: `2bf5778dcc46ec8e69f4026833d7bc45abff89d5` blob at new HEAD `c33cb63` (8-file PUSH101 bundle does not touch TEST-GUIDE), lines 522-530 at HEAD still `FACTOR-CONFLICT` (no pick), `8388608` / `67108864`, size-GO under BOTH, `APPLICABLE-4096` absent at HEAD, `BOOT_bytes=67108864` absent at HEAD, flash STOP pending print-pit (inventory log TG_HEAD). Worktree sub-state CHANGED (audit now landed, still uncommitted): `GUIDE40-AUDIT.md` PRESENT 3864 B at snapshot (was ABSENT at STATUS23), `git status --porcelain -- TEST-GUIDE.md` = `M TEST-GUIDE.md` at snapshot; worktree lines 527-529 GUIDE40 fold — line 527 adds WEBPIT3, line 528 now `APPLICABLE-4096` (type8 UFS sourced), line 529 `BOOT_bytes=67108864` (16384×4096), rejected 512B candidate `8388608` noted rejected; line count still 661 (inventory log TG_WT + `GUIDE40-AUDIT.md`). TEST-GUIDE applicable lines landed worktree only, NOT at HEAD — counted CHANGED on the audit/worktree evidence, HEAD blob unchanged. RELEASE19 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately. WEBPIT3 `APPLICABLE-4096` (BOOT `67108864` B) is web-PIT size-GO only, ≠ flash GO, STOP pending dump | CHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS23-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE40/RELEASE19/STATUS23/WEBPIT3 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS23-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: RELEASE19 `PASS: 0 BLOCKED: 7` with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) is a release-gate verdict, not a FLASHDRY G1–G3 closure; no named source records a FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS23-AUDIT.md` C11) | Same counts token-checked live in `RELEASE19-AUDIT.md` PRESENT at snapshot: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2` (G3 WEBPIT3 `APPLICABLE-4096` wording refinement + G5 SHAFIX46 census sub-blocker cleared; verdicts unchanged), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); RELEASE18 carried same counts (its `BLOCKER-REFINED: 0`); tag still `v0.1.0-alpha` only. `RELEASE20-AUDIT.md` ABSENT at snapshot (in-flight) — no new release verdict folded. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS23-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS23 carried + live readlink this lane). No fetch verdict since STATUS23 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH18/HANGSYNTH19 (`STATUS23-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH18/HANGSYNTH19 PRESENT, and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE18/RELEASE19 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS23. L5 PASS-BUILD
(STATUS23) stands; HANGSYNTH19 `READINESS-CHAIN: PASS-L5` unchanged,
RELEASE19 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, neither promotes it to G3 PASS. Carried superseded
label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS23 snapshot (02:08:03, HEAD `4957a0e2`):
`PUSH100-AUDIT.md` PRESENT (5767 B — its commit `4957a0e2` was STATUS23
HEAD; audit file itself was ABSENT then, now landed at HEAD
`c33cb63` in the PUSH101 bundle, §Git);
`GUIDE40-AUDIT.md` PRESENT (3864 B — TEST-GUIDE `APPLICABLE-4096` /
`BOOT_bytes=67108864` lines landed in worktree, still `M TEST-GUIDE.md`
uncommitted, §Git/C8);
`RELEASE20-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 2,
tmp present in-flight — no release verdict folded);
`PUSH101-AUDIT.md` ABSENT at snapshot (script PRESENT 9394 B, logs
count 6, tmp present empty in-flight — its 8-file commit `c33cb63`
landed and pushed);
`SHAFIX47-AUDIT.md` ABSENT at snapshot (script ABSENT, logs count 3,
tmp present in-flight with `census47.py` — census follow-up to GUIDE40
in-flight, no verdict folded);
HEAD, disk and the GUIDE40 audit/worktree fold flipped among STATUS23 claims
(§Delta C1+C7+C8, `CHANGED: 3`). No gate verdict folded by any sibling.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `c33cb63`; HEAD full
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` (inventory log), parent
  `4957a0e296c01e4cf7a63f2428174331b262ce6c` (token `4957a0e2`,
  STATUS23 HEAD / PUSH100 commit), whose parent is
  `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` (token `4a55e37d`,
  PUSH99 commit).
  HEAD subject at freeze:
  `work: webpit1 exact PIT, hangsynth20, status22, health34 clean, push100 record`.
  STATUS23 headline HEAD was `4957a0e296c01e4cf7a63f2428174331b262ce6c`
  — HEAD moved once since (PUSH101 commit, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d`
  (inventory log).
- PUSH101 sibling: `PUSH101-AUDIT.md` ABSENT at snapshot (no audit;
  `scripts/test-push101.py` PRESENT 9394 B; `logs/phase-push101-*`
  count 6 — step0/pre/commit/push/harness/seed, `tmp/phase-push101`
  present empty in-flight) — its 8-file bundle commit
  `c33cb634b9b46a817c299c46d4bbd1c5ae936d6d` landed and pushed
  (`git show --stat HEAD` at freeze = HEALTH34/PUSH100/STATUS22/
  HANGSYNTH20 audits + test-hangsynth20/test-health34/test-push100/
  test-status22 scripts, 8 files changed, 1904 insertions(+);
  `logs/phase-push101-commit.log` + `logs/phase-push101-push.log`
  `4957a0e..c33cb63  main -> main`, inventory log).
  The move is folded here as C1 CHANGED only — no gate verdict
  folded by this bundle. A landing after 02:09:59 is a
  successor-lane recheck, not folded here.
- PUSH100 sibling: `PUSH100-AUDIT.md` PRESENT at snapshot (5767 B —
  was ABSENT at STATUS23 freeze; own commit `4957a0e2` was STATUS23 HEAD,
  audit file itself now committed at HEAD `c33cb63` via PUSH101 bundle).
- GUIDE40 sibling: `GUIDE40-AUDIT.md` PRESENT at snapshot (3864 B,
  mtime 02:08:45 — was ABSENT at STATUS23 snapshot;
  `scripts/test-guide40.py` PRESENT 4733 B; `logs/phase-guide40-*`
  count 10; `tmp/phase-guide40` absent) — TEST-GUIDE update landed
  in worktree, uncommitted at HEAD: worktree `TEST-GUIDE.md` modified
  (`M TEST-GUIDE.md`), lines 527-529 rewritten per `GUIDE40-AUDIT.md`
  (inventory log TG_WT): line 527 adds WEBPIT3, line 528
  `APPLICABLE-4096` (type8 UFS sourced), line 529
  `BOOT_bytes=67108864` with `8388608` rejected candidate noted;
  line count 661 unchanged. Not committed at HEAD (see below).
- RELEASE20 sibling: `RELEASE20-AUDIT.md` ABSENT at snapshot (no audit;
  `scripts/test-release20.py` ABSENT; `logs/phase-release20-*` count 2;
  `tmp/phase-release20` present in-flight with `inventory.py`) — no
  release-gate verdict folded; RELEASE19 counts stand (C11).
- SHAFIX47 sibling: `SHAFIX47-AUDIT.md` ABSENT at snapshot (no audit;
  `scripts/test-shafix47.py` ABSENT; `logs/phase-shafix47-*` count 3 —
  census + repro-guide39 + repro-safety1; `tmp/phase-shafix47` present
  in-flight with `census47.py`) — GUIDE40-noted census refresh in-flight,
  no census verdict folded here.
- TEST-GUIDE@HEAD (GUIDE39 fold, snapshot-or-absent): still committed,
  blob UNCHANGED at new HEAD. `git show HEAD:TEST-GUIDE.md` (661 lines)
  tokens PRESENT — line 522 `BOOT_bytes = parsed_int × F`, line 523
  `BOOT_bytes` unknown → STOP all, line 524 `PIT-BOOT-OVERSIZE`, line 525
  `BOOT_bytes ≥ 1564672` → size-GO only (GO*), line 526
  `GO* alone never unlocks a branch`, line 527 exact-device `16384`
  blocks, line 528 `FACTOR-CONFLICT` (no pick) `16384×512=8388608` B vs
  `16384×4096=67108864` B, line 529 all listed thresholds size-GO under
  BOTH factors — size-GO only, not flash-GO, line 530 Flash gate STOP
  pending same-session device print-pit (inventory log TG_HEAD);
  `git cat-file -e HEAD:TEST-GUIDE.md` ok (STATUS23 lane);
  `git ls-tree HEAD TEST-GUIDE.md`
  = blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5` (same blob STATUS23
  recorded at `4957a0e2`). Gate verdict itself remains GATED/STOP.
  TEST-GUIDE@HEAD gate tokens `BOOT_bytes=67108864` absent and
  `APPLICABLE-4096` absent at HEAD; the GUIDE40 worktree rewrite
  (§above) has the 67108864 gate token in worktree only, NOT at HEAD.
- Sibling snapshot states (snapshot 02:09:59):
  `STATUS23-AUDIT.md` PRESENT (28906 B, mtime 02:08:30) — `CLAIMS: 13`,
  `CHANGED: 3`, `UNCHANGED: 10`, `CHAIN-L5=PASS-BUILD`, HEAD
  `4957a0e296c01e4cf7a63f2428174331b262ce6c`, disk `8894537728`;
  baseline for this delta.
  `GUIDE40-AUDIT.md` PRESENT (3864 B, mtime 02:08:45) —
  `APPLICABLE-4096`, `BOOT_bytes=67108864`, rejected `8388608`,
  flash STOP pending device dump; worktree fold only.
  `WEBPIT3-AUDIT.md` PRESENT (12531 B, mtime 02:04:26) — verdict
  `APPLICABLE-4096`, BOOT `16384 * 4096 = 67108864` B, rejected
  candidate `8388608` B, thresholds GO under both (§Device-gate).
  `RELEASE20-AUDIT.md` ABSENT at snapshot — script ABSENT, logs count 2,
  tmp present in-flight.
  `RELEASE19-AUDIT.md` PRESENT (31576 B, mtime 02:07:24) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2`,
  `READINESS-CHAIN: PRESENT-L1-L5`, G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`.
  `RELEASE18-AUDIT.md` PRESENT (26890 B, mtime 02:05:02) — `PASS: 0 BLOCKED: 7` carried.
  `SHAFIX47-AUDIT.md` ABSENT at snapshot — script ABSENT, logs count 3,
  tmp present in-flight.
  `SHAFIX46-AUDIT.md` PRESENT (4584 B, mtime 02:03:47) — census205 carried.
  `GUIDE39-AUDIT.md` PRESENT (3703 B, mtime 02:02:51) — GUIDE39 fold
  committed at HEAD (§above).
  `PUSH100-AUDIT.md` PRESENT (5767 B) — commit `4957a0e2` carried, audit
  file landed at HEAD via PUSH101.
  `PUSH101-AUDIT.md` ABSENT at snapshot — commit `c33cb63` 8 files /
  1904 insertions(+), remote==HEAD at snapshot (§above).
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT (42870 B, mtime 02:02:38) —
  `READINESS-CHAIN: PASS-L5` unchanged (§Build-chain).
  `acpi/HANGSYNTH20-AUDIT.md` PRESENT — committed at HEAD via PUSH101.
  `PITGATE1-AUDIT.md` PRESENT (14267 B) — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS23 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status23.py` PRESENT (11319 B).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS23 § rule carried). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   RELEASE19 G1/G4 remain `BLOCKED-SNAPSHOT`; RELEASE18 G1/G4 remain
   `BLOCKED-SNAPSHOT` carried.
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
   (`WEBPIT3-AUDIT.md` PRESENT, 12531 B): verdict `APPLICABLE-4096` —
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
   still reads `FACTOR-CONFLICT` (no pick) and `BOOT_bytes=67108864`
   is absent at HEAD; the GUIDE40 worktree fold (§Git/C8) replaces it
   with `APPLICABLE-4096` / `67108864` in worktree only, uncommitted
   at snapshot — neither form is a device dump.
   Carried token
   `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
   (STATUS18/19/HANGSYNTH17) stays superseded as snapshot state by the
   landed WEBPIT1/WEBPIT2/WEBPIT3 audits, but the device-dump UNKNOWN
   itself stays open.
   `PITGATE1-AUDIT.md` PRESENT
   and its GO/STOP table in `TEST-GUIDE.md` lines 522-526 committed in
   HEAD (blob `2bf5778d…`, §Git; `BOOT_bytes = parsed_int × F`,
   unknown → STOP all, `< 1564672` → `PIT-BOOT-OVERSIZE`,
   `≥ 1564672` → size-GO only GO*) — spec landed (now incl. lines
   527-530), no PIT dump landed, gate unchanged. No PIT/BOOT token
   invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS23 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS24 live tokens
agree on L1-L4 and L5 (HANGSYNTH19 `READINESS-CHAIN: PASS-L5` PRESENT,
RELEASE19 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS23): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH19-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`; RELEASE19 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS23,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH19, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE19, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS23 live `8894537728`, margin `+1452617728`;
  STATUS22 live `8534126592`, margin `+1092206592`;
  STATUS21 live `8908783616`, margin `+1466863616`;
  STATUS20 live `8908914688`, margin `+1466994688`;
  STATUS19 live `8910110720`, margin `+1468190720`;
  STATUS18 live `8911831040`, margin `+1469911040`;
  STATUS17 live `8548110336`, margin `+1106190336`;
  STATUS16 live `8564023296`, margin `+1122103296`.
- Live at STATUS24 inventory: `DF_FREE 8889159680`, margin
  `+1447239680` vs gate `7441920000` at 02:09:59 snapshot
  (inventory log). Trend vs STATUS23: `8889159680-8894537728=-5378048`
  free (delta token `-5378048`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS24 consumption claimed, no gate verdict
  rested on a single reading. The STATUS23→24 delta `-5378048` folds
  no growth claim; re-measure live before any build.
- RELEASE19 sibling (disk note there): `DF_FREE 8898064384` at its
  02:06:43 snapshot, same volatile band; build-capacity note only, no
  gate effect. PUSH101 bundle is record files only (8 files), no img.

## Release gates (RELEASE19 present, RELEASE20 absent)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE19-AUDIT.md` PRESENT
at snapshot (RELEASE19 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`;
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 2` — G3 WEBPIT3
`APPLICABLE-4096` wording refinement + G5 SHAFIX46 census sub-blocker
cleared, verdicts unchanged).
RELEASE19's own snapshot still had HEAD `4a55e37d`, so it folds not
the PUSH100/PUSH101 HEAD moves — and neither a HEAD move nor WEBPIT3
`APPLICABLE-4096` (4096 B condition met on the web entry, BOOT
`67108864` B, thresholds GO under both candidates regardless, web ≠ dump)
would refine anything toward PASS in any case (PASS still needs a
landed device PIT dump + photo gates; spec ≠ dump, size-GO ≠ flash-GO).
`RELEASE20-AUDIT.md` ABSENT at snapshot — no new release verdict.
FD12BUILD `BUILD PASS` closes build-chain L5 only; it is not a
release-gate PASS (C11). PUSH101 `c33cb63` commit landed since
STATUS23 (HEAD moved, C1) — no gate verdict folded by that bundle
beyond HEAD token. No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status24.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `c33cb63` + full SHA as found, parent token
  `4957a0e2` + full SHA `4957a0e296c01e4cf7a63f2428174331b262ce6c`,
  `4a55e37d` + full SHA `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`,
  PUSH101 ABSENT token, PUSH100 PRESENT token,
  GUIDE40 PRESENT token + TEST-GUIDE worktree `M` in-flight token +
  `BOOT_bytes=67108864` worktree token,
  RELEASE20 ABSENT token, SHAFIX47 ABSENT token,
  RELEASE19 PRESENT token, WEBPIT3 PRESENT token, `APPLICABLE-4096`,
  `FACTOR-CONFLICT` + `8388608` + `67108864` + `4957a0e2` tokens,
  `16384` token, `512 B vs 4096 B` carried form,
  TEST-GUIDE@HEAD blob `2bf5778d…` unchanged, lines 527-530 tokens,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, disk tokens
  `8889159680` / `1447239680` / `-5378048` / `8894537728` / `1452617728` /
  `8534126592` / `1092206592` / `8908783616` / `1466863616` /
  `8908914688` / `1466994688` / `8910110720` / `1468190720` /
  `8911831040` / `1469911040` / `8548110336` / `1106190336` /
  `8564023296` / `1122103296` / `7441920000`,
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
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE19-AUDIT.md` PRESENT,
  `RELEASE20-AUDIT.md` ABSENT, `SHAFIX47-AUDIT.md` ABSENT,
  `RELEASE18-AUDIT.md` PRESENT, `STATUS23-AUDIT.md` PRESENT,
  `WEBPIT3-AUDIT.md` PRESENT, `GUIDE39-AUDIT.md` PRESENT,
  `GUIDE40-AUDIT.md` PRESENT, `PUSH100-AUDIT.md` PRESENT,
  `PUSH101-AUDIT.md` ABSENT,
  `BLOCKER-REFINED: 2` (RELEASE19 form), `BLOCKER-REFINED: 0` (RELEASE18 form),
  `CHANGED: 0` (RELEASE19 form), `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`, `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT, `PITGATE1-AUDIT.md` PRESENT,
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `67108864` size-GO ≠ flash GO token, user/device-gated blocker tokens,
  snapshot time `2026-12-12T02:09:59`), named-source tokens per source file
  (STATUS23, GUIDE40, WEBPIT3, RELEASE19, GUIDE39, RELEASE18, HANGSYNTH19, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status24/seed-audit.md`,
  flips token `67108864` -> `67108865` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status24/` removed at lane end, verified absent.
  Logs: `logs/phase-status24-*.log`.
  Deliverables only: `STATUS24-AUDIT.md`, `scripts/test-status24.py`,
  `logs/phase-status24-*.log`.
