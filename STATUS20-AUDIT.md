# STATUS20-AUDIT — status delta since STATUS19 (report only)

Lane STATUS20. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status20/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `cat-file -e`) only.
Logs: `logs/phase-status20-*.log`. Harness: `scripts/test-status20.py`.

Inventory snapshot `logs/phase-status20-inventory.log`, snapshot
2026-12-12T01:59:12+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `c674b55` (§Git, PUSH96 commit landed+pushed mid-lane);
`STATUS19-AUDIT.md` PRESENT at snapshot (27337 B, mtime 01:57:51 —
`CLAIMS: 13`, `CHANGED: 1`, `UNCHANGED: 12`);
`WEBPIT1-AUDIT.md` PRESENT at snapshot (9888 B, mtime 01:56:56,
`NO-EVIDENCE` verdict, §Device-gate);
`WEBPIT2-AUDIT.md` ABSENT at snapshot (audit, script,
`logs/phase-webpit2-*`, and `tmp/phase-webpit2` all absent — no factor
verdict landed, §Device-gate);
`RELEASE16-AUDIT.md` PRESENT at snapshot (25316 B, mtime 01:59:00 —
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 1`, §Git);
`PUSH96-AUDIT.md` PRESENT at snapshot (5334 B, mtime 01:59:11 — the
16-file bundle commit `c674b55` landed and pushed mid-lane, §Git);
`acpi/HANGSYNTH17-AUDIT.md` PRESENT at snapshot (34153 B, mtime 01:55:37 —
`READINESS-CHAIN: PASS-L5` unchanged, §Build-chain).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS19 claim → current evidence token → verdict)

| # | STATUS19 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `05e684c`, full `05e684c9c88101872cb9221e7a3dfe5c769779d7`, parent `5e6dd2632961290f9612cbd513736c1de51dea1e` (`STATUS19-AUDIT.md` C1) | HEAD short `c674b55`, full `c674b55fb20da3011b0b362d5526584d2ff22cdb`; parent `05e684c9c88101872cb9221e7a3dfe5c769779d7` (start token `05e684c9`, PUSH96 commit), its parent `5e6dd2632961290f9612cbd513736c1de51dea1e` (start token `5e6dd26`), its parent `240ce0004e26efe61e7883767b38ca3c11e7f55e` (start token `240ce000`); subject `work: release14 gates unchanged, health26 clean, push95 record` (inventory log HEAD_LOG1). PUSH96 commit landed+pushed mid-lane (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS19-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS19 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS19-AUDIT.md` C3) | `git ls-remote origin HEAD = c674b55fb20da3011b0b362d5526584d2ff22cdb HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH96 push) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS19-AUDIT.md` C4) | Still outstanding in named sources read: PITGATE1 photo step is a spec step (§1.2 step 10), not a photo; HANGSYNTH17 §3 blockers PIT dump + photo stay open; RELEASE16 G1/G4 `BLOCKED-SNAPSHOT` (no photo/transcription record); WEBPIT1/WEBPIT2-absent/RELEASE16/PUSH96 carry no photo text; STATUS19-carried photo tokens unchanged (`no photo received/transcribed`). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS19-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS19; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS19-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8910110720` margin `+1468190720` vs gate `7441920000` (`STATUS19-AUDIT.md` C7) | STATUS20 live `8908914688` margin `+1466994688` at 01:59:12 snapshot (inventory log; §Disk). STATUS19 `8910110720` / `+1468190720` carried; delta `-1196032` vs STATUS19. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `05e684c`: `TEST-GUIDE.md` lines 522-526 IN HEAD, blob `40e838ae56b27316456a81f3c0cc98d0a494d592`, gate spec only (`STATUS19-AUDIT.md` C8) | Gate verdict still GATED, no flash verdict in named sources; fold sub-state UNCHANGED at new HEAD: `git show HEAD:TEST-GUIDE.md` lines 522-526 present (`BOOT_bytes = parsed_int × F`, `STOP all`, `PIT-BOOT-OVERSIZE`, inventory log TG_HEAD tokens), `git ls-tree HEAD` lists `TEST-GUIDE.md` blob `40e838ae56b27316456a81f3c0cc98d0a494d592` (same blob at `c674b55`), `git cat-file -e HEAD:TEST-GUIDE.md` ok. Spec committed, census 202 via SHAFIX45 in `240ce00` (carried); gate spec only. RELEASE16 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately. WEBPIT1 PRESENT verdict `NO-EVIDENCE` (16384 blocks, no stated factor) and WEBPIT2 ABSENT at snapshot (no factor verdict), so oversize UNKNOWN stays open — refined evidence under an unchanged GATED verdict, not a flip | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS19-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE38/SHAFIX45/RELEASE16/STATUS19/HANGSYNTH17 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS19-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: STATUS19-carried `RELEASE15-AUDIT.md` `PASS: 0 BLOCKED: 7` and RELEASE16 same counts with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) are release-gate verdicts, not a FLASHDRY G1–G3 closure; PITGATE1/GUIDE38/SHAFIX45/STATUS19 record no FLASHDRY G1–G3 closure (GUIDE38 adds only the PITGATE1 decision lines after G3) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS19-AUDIT.md` C11) | Same counts token-checked live in `RELEASE16-AUDIT.md` PRESENT (new sibling since STATUS19 freeze): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G3 WEBPIT1 wording only, verdict unchanged), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); RELEASE15 carried same counts; tag still `v0.1.0-alpha` only. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS19-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS19 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS19 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH16/HANGSYNTH17 (`STATUS19-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH16 PRESENT and in `acpi/HANGSYNTH17-AUDIT.md` PRESENT (chain remains PASS-L5 unchanged, §Build-chain) and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE15/RELEASE16 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS19. L5 PASS-BUILD
(STATUS19) stands; HANGSYNTH17 `READINESS-CHAIN: PASS-L5` unchanged,
RELEASE15/RELEASE16 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, neither promotes it to G3 PASS. Carried superseded
label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS19 snapshot (01:57:13, HEAD `05e684c9`):
`STATUS19-AUDIT.md` itself PRESENT (27337 B, `CLAIMS: 13`
`CHANGED: 1` `UNCHANGED: 12` at its snapshot, disk `8910110720`);
`WEBPIT2-AUDIT.md` ABSENT (no audit, no script, logs count 0,
`tmp/phase-webpit2` absent — no factor verdict landed, §Device-gate);
`RELEASE16-AUDIT.md` PRESENT (25316 B, `PASS: 0 BLOCKED: 7` /
`CHANGED: 0` / `BLOCKER-REFINED: 1` G3-wording-only; its own snapshot
folded STATUS19 landed-mid-lane but HEAD was still `05e684c9` there);
`PUSH96-AUDIT.md` PRESENT (5334 B — commit `c674b55` 16 files landed
and pushed, HEAD moved, §Git; was ABSENT at STATUS19 freeze);
only HEAD and disk flipped among STATUS19 claims (§Delta C1+C7,
`CHANGED: 2`). No gate verdict folded by any sibling.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `c674b55`; HEAD full
  `c674b55fb20da3011b0b362d5526584d2ff22cdb` (inventory log), parent
  `05e684c9c88101872cb9221e7a3dfe5c769779d7` (token `05e684c9`,
  STATUS19 HEAD / start token `05e684c`, PUSH95-era commit), whose parent is
  `5e6dd2632961290f9612cbd513736c1de51dea1e` (token `5e6dd26`,
  PUSH94 commit), whose parent is
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (token `240ce000`,
  STATUS17 HEAD `240ce00`, PUSH93 commit), whose parent is
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (token `f64ad2cf`, carried).
  HEAD subject at freeze:
  `work: release14 gates unchanged, health26 clean, push95 record`.
  STATUS19 headline HEAD was `05e684c9c88101872cb9221e7a3dfe5c769779d7`
  — HEAD moved once since (PUSH96 commit, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `c674b55fb20da3011b0b362d5526584d2ff22cdb`
  (inventory log).
- PUSH96 sibling: `PUSH96-AUDIT.md` PRESENT at snapshot (5334 B,
  mtime 01:59:11; `scripts/test-push96.py` PRESENT 9222 B;
  `logs/phase-push96-*` count 7) — its 16-file bundle commit
  `c674b55fb20da3011b0b362d5526584d2ff22cdb` landed and pushed
  mid-lane (`git show --stat HEAD` = 16 files, 3812 insertions(+),
  inventory log). At STATUS19 freeze PUSH96 was ABSENT (no audit,
  no script, logs count 0) and HEAD was still `05e684c9`; the move
  is folded here as C1 CHANGED only — no gate verdict folded by
  this bundle. `tmp/phase-push96` PRESENT at snapshot = its lane
  cleanup still in flight; a landing after 01:59:12 is a
  successor-lane recheck, not folded here.
- WEBPIT2 sibling: `WEBPIT2-AUDIT.md` ABSENT at snapshot (audit ABSENT,
  `scripts/test-webpit2.py` ABSENT, `logs/phase-webpit2-*` count 0,
  `tmp/phase-webpit2` absent) — no WEBPIT2 factor verdict exists to
  fold; factor stays unproven (§Device-gate). A landing after
  01:59:12 is a successor-lane recheck, not folded here.
- TEST-GUIDE@HEAD (GUIDE38 fold, snapshot-or-absent): YES committed,
  unchanged blob at new HEAD. `git show HEAD:TEST-GUIDE.md` (657 lines) tokens
  PRESENT — line 522 `BOOT_bytes = parsed_int × F`, line 523
  `BOOT_bytes` unknown → STOP all, line 524 `PIT-BOOT-OVERSIZE`,
  line 525 `BOOT_bytes ≥ 1564672` → size-GO only (GO*), line 526
  `GO* alone never unlocks a branch` (inventory log TG_HEAD lines);
  `git cat-file -e HEAD:TEST-GUIDE.md` ok; `git ls-tree HEAD
  TEST-GUIDE.md` = blob `40e838ae56b27316456a81f3c0cc98d0a494d592`
  (same blob as STATUS19 at `05e684c`). Gate verdict itself remains GATED.
- Sibling snapshot states (snapshot 01:59:12):
  `STATUS19-AUDIT.md` PRESENT (27337 B, mtime 01:57:51) — `CLAIMS: 13`,
  `CHANGED: 1`, `UNCHANGED: 12`, `CHAIN-L5=PASS-BUILD`, HEAD
  `05e684c9c88101872cb9221e7a3dfe5c769779d7`, disk `8910110720`;
  baseline for this delta.
  `WEBPIT1-AUDIT.md` PRESENT (9888 B, mtime 01:56:56) — verdict
  `NO-EVIDENCE`, exact-device token `16384` blocks, no stated factor
  (§Device-gate); `scripts/test-webpit1.py` PRESENT (3792 B);
  `logs/phase-webpit1-*` count 6 at snapshot.
  `WEBPIT2-AUDIT.md` ABSENT (audit ABSENT, script ABSENT, logs count 0,
  `tmp/phase-webpit2` absent).
  `RELEASE16-AUDIT.md` PRESENT (25316 B, mtime 01:59:00) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`,
  `READINESS-CHAIN: PRESENT-L1-L5`, G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`; `scripts/test-release16.py` PRESENT (18898 B);
  `logs/phase-release16-*` count 6; `tmp/phase-release16` ABSENT at snapshot.
  `RELEASE15-AUDIT.md` PRESENT (23039 B, mtime 01:56:20) — `PASS: 0 BLOCKED: 7` carried.
  `PUSH96-AUDIT.md` PRESENT (5334 B, mtime 01:59:11) — commit `c674b55`
  16 files / 3812 insertions(+), remote==HEAD at snapshot.
  `acpi/HANGSYNTH17-AUDIT.md` PRESENT (34153 B, mtime 01:55:37) —
  `READINESS-CHAIN: PASS-L5`, carried tokens
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN` and
  `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY` as found there
  (both superseded as snapshot state by the landed WEBPIT1 /
  DISKGROWTH1 audits; neither flips a gate verdict; no WEBPIT2 token
  exists there to supersede).
  `GUIDE38-AUDIT.md` PRESENT — PITGATE1 GO/STOP in `TEST-GUIDE.md`
  lines 522-526 (committed, §above).
  `SHAFIX45-AUDIT.md` PRESENT (4427 B) — census 202:
  `Census total: 202 lines`, per-file 84/17/84/7/10, `SAFE-CONSISTENT: 202`,
  `AMBIGUOUS: 0`, `CONTRADICTION: 0`; committed in `240ce00` (carried).
  `PITGATE1-AUDIT.md` PRESENT (14267 B) — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS19 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status19.py` PRESENT (11929 B).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS19 § rule carried). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   RELEASE16 G1/G4 remain `BLOCKED-SNAPSHOT`; HANGSYNTH17 §3
   blockers PIT dump + photo stay open.
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `NEGATIVE-absent — no usable PIT dump on host`).
   Contract: pit-parse absent/unreadable = `BOOT-SIZE-NOT-FOUND`, exit 2;
   require same-session print-pit rc 0 with `--- Entry #` lines before
   pit-parse. BOOT block count UNKNOWN, margin uncomputable; every
   1564672 B candidate (r09rev, boot12-fd12) is oversize vs the
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT1 sibling
   PRESENT at snapshot (`WEBPIT1-AUDIT.md` PRESENT, 9888 B): verdict
   `NO-EVIDENCE` — one exact-device (`SM-A715F`) published PIT gives BOOT
   `16384` blocks, but no fetched page states a blocks→bytes factor, so
   no byte comparison vs `1564672` is provable without invented
   arithmetic; size-GO stays UNKNOWN, boot10 1533952 B proven-fit
   unchanged. WEBPIT2 sibling ABSENT at snapshot (no audit, no script,
   no logs, no scratch), so no factor verdict has landed to change
   that: web PIT 16384 blocks ≠ dump unless WEBPIT2 factor proven.
   Quote (WEBPIT1-AUDIT.md verdict): "`NO-EVIDENCE` vs the `1564672` B
   threshold: one exact-device (`SM-A715F`) published PIT file gives a
   BOOT block-count token (`16384` blocks), but no fetched page states
   a blocks→bytes factor for this PIT version, so no byte comparison
   against `1564672` is provable without invented arithmetic." And
   its factor check: "No fetched page states a bytes-per-block factor
   for this PIT version" — `F = 1` only for byte-unit entries,
   `F = <stated block size>` only when the entry itself states it;
   here the entry states a Start Block (offset), so `F` is unknown.
   Carried token `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
   (STATUS18/19/HANGSYNTH17) stays superseded as snapshot state by the
   landed WEBPIT1 audit, but the UNKNOWN itself stays open.
   `PITGATE1-AUDIT.md` PRESENT
   and its GO/STOP table in `TEST-GUIDE.md` lines 522-526 committed in
   HEAD (same blob `40e838ae`, §Git; `BOOT_bytes = parsed_int × F`,
   unknown → STOP all, `< 1564672` → `PIT-BOOT-OVERSIZE`,
   `≥ 1564672` → size-GO only GO*) — spec landed, census 202 (SHAFIX45,
   carried), no PIT dump landed, gate unchanged. No PIT/BOOT token
   invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS19 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS20 live tokens
agree on L1-L4 and L5 (HANGSYNTH17 `READINESS-CHAIN: PASS-L5` PRESENT,
RELEASE15/RELEASE16 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS19): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH16-AUDIT.md` PRESENT and `acpi/HANGSYNTH17-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE15/RELEASE16 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS19,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH17, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE15/RELEASE16, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS19 live `8910110720`, margin `+1468190720`;
  STATUS18 live `8911831040`, margin `+1469911040`;
  STATUS17 live `8548110336`, margin `+1106190336`;
  STATUS16 live `8564023296`, margin `+1122103296`;
  STATUS15 live `8928215040`, margin `+1486295040`;
  STATUS14 live `8938098688`, margin `+1496178688`.
- Live at STATUS20 inventory: `DF_FREE 8908914688`, margin
  `+1466994688` vs gate `7441920000` at 01:59:12 snapshot
  (inventory log). Trend vs STATUS19: `8908914688-8910110720=-1196032`
  free (delta token `-1196032`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS20 consumption claimed, no gate verdict
  rested on a single reading. The STATUS19→20 delta `-1196032` sits
  inside the volatile band sourced in STATUS19/DISKGROWTH1
  (transient ±~30MB across concurrent lanes, re-measure live before
  any build) and folds no growth claim.
- RELEASE16 sibling (disk note there): `DF_FREE 8909877248` at its
  snapshot, same volatile band; build-capacity note only, no gate
  effect. PUSH96 bundle is record files only (16 files), no img.

## Release gates (RELEASE16 present)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE16-AUDIT.md` PRESENT
(RELEASE16 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`;
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`). RELEASE16's own
snapshot still had HEAD `05e684c9`, so it folds neither the PUSH96
HEAD move nor WEBPIT2 (absent there and here) — and neither a HEAD
move nor WEBPIT1 `NO-EVIDENCE` would refine anything toward PASS in
any case (no stated factor; PASS still needs a landed device PIT
dump, spec ≠ dump). FD12BUILD `BUILD PASS` closes build-chain L5
only; it is not a release-gate PASS (C11). PUSH96 commit `c674b55`
landed since STATUS19 (HEAD moved, C1) — no gate verdict folded by
that bundle beyond the HEAD token. No tag created, nothing pushed
by this lane.

## Harness / seed / cleanup

- `scripts/test-status20.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `c674b55` + full SHA as found, parent/start token `05e684c9`
  + full SHA `05e684c9c88101872cb9221e7a3dfe5c769779d7`, `5e6dd26` + full SHA
  `5e6dd2632961290f9612cbd513736c1de51dea1e`,
  `240ce000` + full SHA
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (STATUS17 HEAD carried, PUSH93 commit),
  `f64ad2cf` + full SHA, PUSH96 PRESENT token + commit token `c674b55fb20da3011b0b362d5526584d2ff22cdb`,
  WEBPIT2 ABSENT token,
  TEST-GUIDE@HEAD committed token + same blob `40e838ae…`,
  census tokens `202` / `Census total: 202 lines` /
  `SAFE-CONSISTENT: 202` / per-file 84/17/84/7/10, tag target full,
  `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8908914688` / `1466994688` / `-1196032` / `8910110720` / `1468190720` /
  `8911831040` / `1469911040` /
  `8548110336` / `1106190336` / `363720704` / `8564023296` / `1122103296` /
  `8928215040` / `1486295040` / `8938098688` / `1496178688` / `7441920000`,
  feed tokens `mu_basecore-8f10084c` / `mu_basecore-89034cbb`,
  `readlink=mu_basecore-89034cbb`, feeds count 2, `lexists=True`,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, FEEDRESTORE7 verdict +
  `SYMLINK_CREATED=1` + board sha `e2485a67…`, GENFW3 verdict +
  `GENFW_SIZE=335784` + `CHAIN-L2-GENFW-BINARY=PRESENT`,
  `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` + `GENFDS-IN-FOUND=PRESENT`,
  `CHAIN-L4=PRESENT-BUILD`, `CHAIN-L5=PASS-BUILD` (PASS-BUILD token
  as found) + `READINESS-CHAIN: PASS-L5` as found + `PASS-L5` token +
  `READINESS-CHAIN: PRESENT-L1-L5` release form + carried
  `READINESS-CHAIN: BLOCKED-L5`,
  `BUILD PASS`, `VERIFY_PASS=True`, FD12 FD `853c87ce…` + full sha,
  img `5b82dc20…` + full sha, descriptor count 89,
  `byte_equal_to_built=True`, R09 tokens FD `36a8fc07…` + full sha,
  img `10cd638f…` + full sha, `1564672`, `1533952`, `+30720`,
  `Mu-a71-boot-r09rev.img`, `Mu-a71-boot12-fd12.img` PRESENT token,
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE16-AUDIT.md` PRESENT,
  `RELEASE15-AUDIT.md` PRESENT, `STATUS19-AUDIT.md` PRESENT,
  `WEBPIT1-AUDIT.md` PRESENT, `WEBPIT2-AUDIT.md` ABSENT,
  `PUSH96-AUDIT.md` PRESENT, `NO-EVIDENCE` + `16384` + `SM-A715F`
  WEBPIT1 tokens, `BLOCKER-REFINED: 1`, `BLOCKER-REFINED: 0` (RELEASE15 form carried),
  `CHANGED: 0` (RELEASE16 form), `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY`,
  `40e838ae56b27316456a81f3c0cc98d0a494d592`,
  `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH17-AUDIT.md` PRESENT, `acpi/HANGSYNTH16-AUDIT.md` PRESENT,
  `GUIDE38-AUDIT.md` PRESENT (TEST-GUIDE fold committed in HEAD),
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `SHAFIX45-AUDIT.md` PRESENT (census 202),
  `PITGATE1-AUDIT.md` PRESENT (spec landed),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  snapshot time `2026-12-12T01:59:12`), named-source tokens per source file
  (STATUS19, WEBPIT1, RELEASE16, RELEASE15, PUSH96, HANGSYNTH17, GUIDE38, SHAFIX45, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status20/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status20/` removed at lane end, verified absent.
  Logs: `logs/phase-status20-*.log`.
  Deliverables only: `STATUS20-AUDIT.md`, `scripts/test-status20.py`,
  `logs/phase-status20-*.log`.
