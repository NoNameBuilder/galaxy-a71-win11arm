# STATUS21-AUDIT — status delta since STATUS20 (report only)

Lane STATUS21. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status21/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `cat-file -e`) only.
Logs: `logs/phase-status21-*.log`. Harness: `scripts/test-status21.py`.

Inventory snapshot `logs/phase-status21-inventory.log`, snapshot
2026-12-12T02:02:56+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `166e9b16` (§Git, PUSH97 commit landed+pushed mid-lane);
`STATUS20-AUDIT.md` PRESENT at snapshot (27916 B, mtime 02:00:43 —
`CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`);
`WEBPIT2-AUDIT.md` PRESENT at snapshot (11771 B, mtime 02:00:54,
`FACTOR-CONFLICT` verdict, §Device-gate; was ABSENT at STATUS20 freeze);
`RELEASE17-AUDIT.md` PRESENT at snapshot (26661 B, mtime 02:02:08 —
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 1`, §Git);
`PUSH97-AUDIT.md` PRESENT at snapshot (5924 B, mtime 02:02:01;
`logs/phase-push97-*` count 8, `tmp/phase-push97` absent —
its commit `166e9b16` landed+pushed, §Git);
`acpi/HANGSYNTH19-AUDIT.md` PRESENT at snapshot (42870 B, mtime 02:02:38;
`logs/phase-hangsynth19-*` count 2, `tmp/phase-hangsynth19` present
in-flight; `acpi/HANGSYNTH18-AUDIT.md` PRESENT 41525 B landed, §Build-chain).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS20 claim → current evidence token → verdict)

| # | STATUS20 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `c674b55`, full `c674b55fb20da3011b0b362d5526584d2ff22cdb`, parent `05e684c9c88101872cb9221e7a3dfe5c769779d7` (`STATUS20-AUDIT.md` C1) | HEAD short `166e9b16`, full `166e9b1681b4465e3e829619feb18c0c58c8a820`; parent `c674b55fb20da3011b0b362d5526584d2ff22cdb` (start token `c674b55f`, PUSH96 commit), its parent `05e684c9c88101872cb9221e7a3dfe5c769779d7` (start token `05e684c9`), its parent `5e6dd2632961290f9612cbd513736c1de51dea1e` (start token `5e6dd26`); subject `work: status18, health28 clean, release15/16, diskgrowth1 transient, webpit1 16384 blocks, hangsynth18, push96 record` (inventory log HEAD_LOG). PUSH97 commit landed+pushed mid-lane (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS20-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS20 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS20-AUDIT.md` C3) | `git ls-remote origin HEAD = 166e9b1681b4465e3e829619feb18c0c58c8a820 HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH97 push) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS20-AUDIT.md` C4) | Still outstanding in named sources read: PITGATE1 photo step is a spec step (§1.2 step 10), not a photo; HANGSYNTH18 §3 blockers PIT dump + photo stay open; RELEASE17 G1/G4 `BLOCKED-SNAPSHOT` (no photo/transcription record); WEBPIT2/RELEASE17/PUSH97 carry no photo text; STATUS20-carried photo tokens unchanged (`no photo received/transcribed`). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS20-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS20; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS20-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8908914688` margin `+1466994688` vs gate `7441920000` (`STATUS20-AUDIT.md` C7) | STATUS21 live `8908783616` margin `+1466863616` at 02:02:56 snapshot (inventory log; §Disk). STATUS20 `8908914688` / `+1466994688` carried; delta `-131072` vs STATUS20. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `c674b55`: `TEST-GUIDE.md` lines 522-526 IN HEAD, blob `40e838ae56b27316456a81f3c0cc98d0a494d592`, gate spec only (`STATUS20-AUDIT.md` C8) | Gate verdict still GATED, no flash verdict in named sources; fold sub-state UNCHANGED at new HEAD: `git show HEAD:TEST-GUIDE.md` lines 522-526 present (`BOOT_bytes = parsed_int × F`, `STOP all`, `PIT-BOOT-OVERSIZE`, inventory log TG_HEAD tokens), `git ls-tree HEAD` lists `TEST-GUIDE.md` blob `40e838ae56b27316456a81f3c0cc98d0a494d592` (same blob at `166e9b16`), `git cat-file -e HEAD:TEST-GUIDE.md` ok. Spec committed, census 202 via SHAFIX45 in `240ce00` (carried); gate spec only. RELEASE17 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately. WEBPIT2 PRESENT verdict `FACTOR-CONFLICT` (16384 blocks; 512 B vs 4096 B, both clear size-only) now landed since STATUS20, but no device dump, so oversize/flash-GO stays STOP — refined evidence under an unchanged GATED verdict, not a flip | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS20-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE38/SHAFIX45/RELEASE17/STATUS20/HANGSYNTH18 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS20-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: STATUS20-carried `RELEASE16-AUDIT.md` `PASS: 0 BLOCKED: 7` and RELEASE17 same counts with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) are release-gate verdicts, not a FLASHDRY G1–G3 closure; PITGATE1/GUIDE38/SHAFIX45/STATUS20 record no FLASHDRY G1–G3 closure (GUIDE38 adds only the PITGATE1 decision lines after G3) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS20-AUDIT.md` C11) | Same counts token-checked live in `RELEASE17-AUDIT.md` PRESENT (new sibling since STATUS20 freeze): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` (G3 WEBPIT2 wording only, verdict unchanged), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); RELEASE16 carried same counts; tag still `v0.1.0-alpha` only. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS20-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS20 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS20 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH17/HANGSYNTH18 (`STATUS20-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH18 PRESENT and `acpi/HANGSYNTH19-AUDIT.md` PRESENT (42870 B, landed since STATUS20), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE16/RELEASE17 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS20. L5 PASS-BUILD
(STATUS20) stands; HANGSYNTH18 `READINESS-CHAIN: PASS-L5` unchanged,
RELEASE16/RELEASE17 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, neither promotes it to G3 PASS. Carried superseded
label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS20 snapshot (01:59:12, HEAD `c674b55f`):
`STATUS20-AUDIT.md` itself PRESENT (27916 B, `CLAIMS: 13`
`CHANGED: 2` `UNCHANGED: 11` at its snapshot, disk `8908914688`);
`WEBPIT2-AUDIT.md` PRESENT (11771 B — `FACTOR-CONFLICT` verdict,
16384 blocks, 512 B vs 4096 B both clearing size-only, §Device-gate;
was ABSENT at STATUS20 freeze);
`RELEASE17-AUDIT.md` PRESENT (26661 B, `PASS: 0 BLOCKED: 7` /
`CHANGED: 0` / `BLOCKER-REFINED: 1` G3-WEBPIT2-wording-only; its own
snapshot folded WEBPIT2 and HEAD `c674b55f`);
`PUSH97-AUDIT.md` PRESENT at snapshot (5924 B, script PRESENT,
logs count 8, `tmp/phase-push97` absent — its 6-file commit `166e9b16`
landed and pushed, §Git; was ABSENT at STATUS20 freeze);
`acpi/HANGSYNTH19-AUDIT.md` PRESENT at snapshot (42870 B, script PRESENT,
logs count 2, `tmp/phase-hangsynth19` present in-flight —
`acpi/HANGSYNTH18-AUDIT.md` PRESENT folded in §Build-chain);
only HEAD and disk flipped among STATUS20 claims (§Delta C1+C7,
`CHANGED: 2`). No gate verdict folded by any sibling.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `166e9b16`; HEAD full
  `166e9b1681b4465e3e829619feb18c0c58c8a820` (inventory log), parent
  `c674b55fb20da3011b0b362d5526584d2ff22cdb` (token `c674b55f`,
  STATUS20 HEAD / start token `c674b55`, PUSH96 commit), whose parent is
  `05e684c9c88101872cb9221e7a3dfe5c769779d7` (token `05e684c9`,
  PUSH95-era commit), whose parent is
  `5e6dd2632961290f9612cbd513736c1de51dea1e` (token `5e6dd26`,
  PUSH94 commit), whose parent is
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (token `240ce000`,
  STATUS17 HEAD `240ce00`, PUSH93 commit). HEAD subject at freeze:
  `work: status18, health28 clean, release15/16, diskgrowth1 transient, webpit1 16384 blocks, hangsynth18, push96 record`.
  STATUS20 headline HEAD was `c674b55fb20da3011b0b362d5526584d2ff22cdb`
  — HEAD moved once since (PUSH97 commit, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `166e9b1681b4465e3e829619feb18c0c58c8a820`
  (inventory log).
- PUSH97 sibling: `PUSH97-AUDIT.md` PRESENT at snapshot (5924 B,
  mtime 02:02:01; `scripts/test-push97.py` PRESENT 9205 B;
  `logs/phase-push97-*` count 8, `tmp/phase-push97` absent) — its
  6-file bundle commit
  `166e9b1681b4465e3e829619feb18c0c58c8a820` landed and pushed
  mid-lane (`git show --stat HEAD` = 6 files, 1453 insertions(+),
  inventory log). At STATUS20 freeze PUSH97 was ABSENT (no audit,
  no script) and HEAD was still `c674b55f`; the move
  is folded here as C1 CHANGED only — no gate verdict folded by
  this bundle. A landing after 02:02:56 is a
  successor-lane recheck, not folded here.
- WEBPIT2 sibling: `WEBPIT2-AUDIT.md` PRESENT at snapshot (11771 B,
  mtime 02:00:54; `scripts/test-webpit2.py` PRESENT 3952 B;
  `logs/phase-webpit2-*` count 6; `tmp/phase-webpit2` absent) —
  verdict `FACTOR-CONFLICT` folded §Device-gate (was ABSENT at
  STATUS20 freeze; factor conflict landed, no factor picked,
  flash gate still STOP pending device dump).
- RELEASE17 sibling: `RELEASE17-AUDIT.md` PRESENT at snapshot (26661 B,
  mtime 02:02:08; `scripts/test-release17.py` PRESENT 18859 B;
  `logs/phase-release17-*` count 6; `tmp/phase-release17` absent
  at snapshot) — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `BLOCKER-REFINED: 1` (G3 WEBPIT2 wording, verdict unchanged).
- HANGSYNTH19 sibling: `acpi/HANGSYNTH19-AUDIT.md` PRESENT at snapshot
  (42870 B, mtime 02:02:38; `scripts/test-hangsynth19.py` PRESENT 19867 B,
  `logs/phase-hangsynth19-*` count 2, `tmp/phase-hangsynth19` present
  in-flight) — `READINESS-CHAIN: PASS-L5` unchanged (§Build-chain).
- TEST-GUIDE@HEAD (GUIDE38 fold, snapshot-or-absent): YES committed,
  unchanged blob at new HEAD. `git show HEAD:TEST-GUIDE.md` (657 lines) tokens
  PRESENT — line 522 `BOOT_bytes = parsed_int × F`, line 523
  `BOOT_bytes` unknown → STOP all, line 524 `PIT-BOOT-OVERSIZE`,
  line 525 `BOOT_bytes ≥ 1564672` → size-GO only (GO*), line 526
  `GO* alone never unlocks a branch` (inventory log TG_HEAD lines);
  `git cat-file -e HEAD:TEST-GUIDE.md` ok; `git ls-tree HEAD
  TEST-GUIDE.md` = blob `40e838ae56b27316456a81f3c0cc98d0a494d592`
  (same blob as STATUS20 at `c674b55`). Gate verdict itself remains GATED.
- Sibling snapshot states (snapshot 02:02:56):
  `STATUS20-AUDIT.md` PRESENT (27916 B, mtime 02:00:43) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `c674b55fb20da3011b0b362d5526584d2ff22cdb`, disk `8908914688`;
  baseline for this delta.
  `WEBPIT1-AUDIT.md` PRESENT (9888 B, mtime 01:56:56) — verdict
  `NO-EVIDENCE`, exact-device token `16384` blocks, no stated factor
  (§Device-gate); `scripts/test-webpit1.py` PRESENT (3792 B);
  `logs/phase-webpit1-*` count 6 at STATUS20 snapshot.
  `WEBPIT2-AUDIT.md` PRESENT (11771 B, mtime 02:00:54) — verdict
  `FACTOR-CONFLICT`, exact-device token `16384` blocks, 512 B vs
  4096 B conflict, both clear size-only (§Device-gate).
  `RELEASE17-AUDIT.md` PRESENT (26661 B, mtime 02:02:08) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1`,
  `READINESS-CHAIN: PRESENT-L1-L5`, G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`; `scripts/test-release17.py` PRESENT (18859 B).
  `RELEASE16-AUDIT.md` PRESENT (25316 B, mtime 01:59:00) — `PASS: 0 BLOCKED: 7` carried.
  `PUSH96-AUDIT.md` PRESENT (5334 B, mtime 01:59:11) — commit `c674b55f`
  16 files / 3812 insertions(+), remote==HEAD at STATUS20 snapshot.
  `PUSH97-AUDIT.md` PRESENT (5924 B, mtime 02:02:01) — commit `166e9b16` 6 files /
  1453 insertions(+), remote==HEAD at snapshot.
  `acpi/HANGSYNTH18-AUDIT.md` PRESENT (41525 B, mtime 01:58:04) —
  `READINESS-CHAIN: PASS-L5` unchanged (§Build-chain).
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT (42870 B, mtime 02:02:38) —
  `READINESS-CHAIN: PASS-L5` unchanged (§Build-chain).
  `GUIDE38-AUDIT.md` PRESENT — PITGATE1 GO/STOP in `TEST-GUIDE.md`
  lines 522-526 (committed, §above).
  `SHAFIX45-AUDIT.md` PRESENT (4427 B) — census 202:
  `Census total: 202 lines`, per-file 84/17/84/7/10, `SAFE-CONSISTENT: 202`,
  `AMBIGUOUS: 0`, `CONTRADICTION: 0`; committed in `240ce00` (carried).
  `PITGATE1-AUDIT.md` PRESENT (14267 B) — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS20 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status20.py` PRESENT (12110 B).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS20 § rule carried). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   RELEASE17 G1/G4 remain `BLOCKED-SNAPSHOT`; HANGSYNTH18 §3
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
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT2 sibling
   PRESENT at snapshot (`WEBPIT2-AUDIT.md` PRESENT, 11771 B): verdict
   `FACTOR-CONFLICT` — one exact-device (`SM-A715F`) published PIT gives BOOT
   `16384` blocks; primary sources disagree 512 B vs 4096 B per block
   (no single blocks→bytes factor pick),
   both size-only clear `1564672` (`16384 × 512 = 8388608` B,
   `16384 × 4096 = 67108864` B), no factor pick made, and web PIT ≠
   device dump, so flash stays STOP until a same-session on-device
   print-pit. WEBPIT1 `NO-EVIDENCE` state is superseded as snapshot
   state by the landed WEBPIT2 audit, but the device-dump UNKNOWN
   itself stays open.
   Quote (WEBPIT2-AUDIT.md verdict): "`FACTOR-CONFLICT`: primary sources disagree on the bytes-per-block unit of the printed `Partition Block Count` field (512 B vs 4096 B); both candidates are presented below with no pick, and — size only — both clear every listed threshold; the flash gate itself stays STOP until a same-session on-device print-pit (§3)."
   And its arithmetic: "`16384 * 512  = 16384 * (500 + 12)   = 8192000 + 196608    = 8388608 B`" and "`16384 * 4096 = 16384 * (4000 + 96)  = 65536000 + 1572864  = 67108864 B`" — every listed threshold including `1564672` clears under both candidate factors on size alone; size-GO is not flash-GO.
   Carried token `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
   (STATUS18/19/HANGSYNTH17) stays superseded as snapshot state by the
   landed WEBPIT1/WEBPIT2 audits, but the UNKNOWN itself stays open.
   `PITGATE1-AUDIT.md` PRESENT
   and its GO/STOP table in `TEST-GUIDE.md` lines 522-526 committed in
   HEAD (same blob `40e838ae`, §Git; `BOOT_bytes = parsed_int × F`,
   unknown → STOP all, `< 1564672` → `PIT-BOOT-OVERSIZE`,
   `≥ 1564672` → size-GO only GO*) — spec landed, census 202 (SHAFIX45,
   carried), no PIT dump landed, gate unchanged. No PIT/BOOT token
   invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS20 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS21 live tokens
agree on L1-L4 and L5 (HANGSYNTH18 `READINESS-CHAIN: PASS-L5` PRESENT,
HANGSYNTH19 PRESENT, RELEASE16/RELEASE17 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS20): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH18-AUDIT.md` PRESENT and `acpi/HANGSYNTH19-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE16/RELEASE17 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS20,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH18, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE16/RELEASE17, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS20 live `8908914688`, margin `+1466994688`;
  STATUS19 live `8910110720`, margin `+1468190720`;
  STATUS18 live `8911831040`, margin `+1469911040`;
  STATUS17 live `8548110336`, margin `+1106190336`;
  STATUS16 live `8564023296`, margin `+1122103296`;
  STATUS15 live `8928215040`, margin `+1486295040`;
  STATUS14 live `8938098688`, margin `+1496178688`.
- Live at STATUS21 inventory: `DF_FREE 8908783616`, margin
  `+1466863616` vs gate `7441920000` at 02:02:56 snapshot
  (inventory log). Trend vs STATUS20: `8908783616-8908914688=-131072`
  free (delta token `-131072`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS21 consumption claimed, no gate verdict
  rested on a single reading. The STATUS20→21 delta `-131072` sits
  inside the volatile band sourced in STATUS20/DISKGROWTH1
  (transient ±~30MB across concurrent lanes, re-measure live before
  any build) and folds no growth claim.
- RELEASE17 sibling (disk note there): `DF_FREE 8910544896` at its
  snapshot, same volatile band; build-capacity note only, no gate
  effect. PUSH97 bundle is record files only (6 files), no img.

## Release gates (RELEASE17 present)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE17-AUDIT.md` PRESENT
(RELEASE17 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`;
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 1` G3-WEBPIT2-wording-only).
RELEASE17's own
snapshot still had HEAD `c674b55f`, so it folds not the PUSH97
HEAD move — and neither a HEAD
move nor WEBPIT2 `FACTOR-CONFLICT` (both candidate factors clear
size-only, no pick, web ≠ dump) would refine anything toward PASS in
any case (PASS still needs a landed device PIT
dump, spec ≠ dump). FD12BUILD `BUILD PASS` closes build-chain L5
only; it is not a release-gate PASS (C11). PUSH97 commit `166e9b16`
landed since STATUS20 (HEAD moved, C1) — no gate verdict folded by
that bundle beyond the HEAD token. No tag created, nothing pushed
by this lane.

## Harness / seed / cleanup

- `scripts/test-status21.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `166e9b16` + full SHA as found, parent/start token `c674b55f`
  + full SHA `c674b55fb20da3011b0b362d5526584d2ff22cdb`,
  `05e684c9` + full SHA
  `05e684c9c88101872cb9221e7a3dfe5c769779d7`,
  `5e6dd26` + full SHA
  `5e6dd2632961290f9612cbd513736c1de51dea1e`,
  `240ce000` + full SHA, PUSH97 PRESENT token + commit token `166e9b1681b4465e3e829619feb18c0c58c8a820`,
  WEBPIT2 PRESENT token, `FACTOR-CONFLICT` + `8388608` + `67108864`,
  `16384` token, `512 B vs 4096 B`,
  TEST-GUIDE@HEAD committed token + same blob `40e838ae…`,
  census tokens `202` / `Census total: 202 lines` /
  `SAFE-CONSISTENT: 202` / per-file 84/17/84/7/10, tag target full,
  `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8908783616` / `1466863616` / `-131072` / `8908914688` / `1466994688` /
  `8910110720` / `1468190720` /
  `8911831040` / `1469911040` /
  `8548110336` / `1106190336` / `363720704`/`8564023296` / `1122103296` /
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
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE17-AUDIT.md` PRESENT,
  `RELEASE16-AUDIT.md` PRESENT, `STATUS20-AUDIT.md` PRESENT,
  `WEBPIT1-AUDIT.md` PRESENT, `WEBPIT2-AUDIT.md` PRESENT,
  `PUSH97-AUDIT.md` PRESENT, `NO-EVIDENCE` + `16384` + `SM-A715F`
  WEBPIT1 tokens, `BLOCKER-REFINED: 1` (RELEASE17/RELEASE16 form),
  `CHANGED: 0` (RELEASE17 form), `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY`,
  `40e838ae56b27316456a81f3c0cc98d0a494d592`,
  `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH18-AUDIT.md` PRESENT, `acpi/HANGSYNTH19-AUDIT.md` PRESENT,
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
  snapshot time `2026-12-12T02:02:56`), named-source tokens per source file
  (STATUS20, WEBPIT2, RELEASE17, WEBPIT1, RELEASE16, PUSH96, PUSH97, HANGSYNTH18, HANGSYNTH19, GUIDE38, SHAFIX45, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status21/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status21/` removed at lane end, verified absent.
  Logs: `logs/phase-status21-*.log`.
  Deliverables only: `STATUS21-AUDIT.md`, `scripts/test-status21.py`,
  `logs/phase-status21-*.log`.
