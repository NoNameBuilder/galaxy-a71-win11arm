# STATUS22-AUDIT — status delta since STATUS21 (report only)

Lane STATUS22. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status22/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `cat-file -e` / `rev-list`) only.
Logs: `logs/phase-status22-*.log`. Harness: `scripts/test-status22.py`.

Inventory snapshot `logs/phase-status22-inventory.log`, snapshot
2026-12-12T02:05:11+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `4a55e37d` (§Git, PUSH99 commit landed+pushed between this
lane's start check at HEAD `6c2731a4` and the freeze);
`STATUS21-AUDIT.md` PRESENT at snapshot (29184 B, mtime 02:04:00 —
`CLAIMS: 13`, `CHANGED: 2`, `UNCHANGED: 11`);
`WEBPIT3-AUDIT.md` PRESENT at snapshot (12531 B, mtime 02:04:26,
`APPLICABLE-4096` verdict, §Device-gate; script ABSENT, logs count 0,
`tmp/phase-webpit3` present in-flight at snapshot);
`RELEASE18-AUDIT.md` PRESENT at snapshot (26890 B, mtime 02:05:02 —
`PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `BLOCKER-REFINED: 0`, §Git; its
own snapshot 02:03:31 folded WEBPIT3 as ABSENT);
`GUIDE39-AUDIT.md` PRESENT (3703 B, mtime 02:02:51 — `TEST-GUIDE.md`
lines 527-530 fold, §Git);
`PUSH99-AUDIT.md` ABSENT at snapshot (its commit `4a55e37d` landed+pushed
mid-lane, §Git; `logs/phase-push99-*` count 4, `tmp/phase-push99`
present in-flight at snapshot).

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS21 claim → current evidence token → verdict)

| # | STATUS21 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `166e9b16`, full `166e9b1681b4465e3e829619feb18c0c58c8a820`, parent `c674b55fb20da3011b0b362d5526584d2ff22cdb` (start token `c674b55f`, PUSH96 commit) (`STATUS21-AUDIT.md` C1) | HEAD short `4a55e37d`, full `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`; parent `6c2731a4b0c413f01c3b792b55fae87614217a1f` (start token `6c2731a4`, PUSH98 commit), its parent `166e9b1681b4465e3e829619feb18c0c58c8a820` (STATUS21 HEAD, PUSH97 commit), its parent `c674b55fb20da3011b0b362d5526584d2ff22cdb` (token `c674b55f`), its parent `05e684c9c88101872cb9221e7a3dfe5c769779d7` (token `05e684c9`); subject `work: guide39 webpit arithmetic in TEST-GUIDE, status21, release17, hangsynth19, health31 clean` (inventory log HEAD_LOG). Two commits landed since STATUS21 snapshot: PUSH98 `6c2731a4`, then PUSH99 `4a55e37d` mid-lane (§Git) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS21-AUDIT.md` C2) | `git tag -l 'v*' = ['v0.1.0-alpha']`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log + `rev-list -n 1` this lane); `v0.2.0-alpha-absent` (STATUS21 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS21-AUDIT.md` C3) | `git ls-remote origin HEAD = 4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9 HEAD` == local HEAD at snapshot (inventory log; both moved together via PUSH98 then PUSH99 pushes) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS21-AUDIT.md` C4) | Still outstanding in named sources read: PITGATE1 photo step is a spec step (§1.2 step 10), not a photo; RELEASE18 G1/G4 `BLOCKED-SNAPSHOT` (no photo/transcription record); GUIDE39/WEBPIT3/RELEASE18 carry no photo text; STATUS21-carried photo tokens unchanged (`no photo received/transcribed`). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS21-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS21; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS21-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8908783616` margin `+1466863616` vs gate `7441920000` (`STATUS21-AUDIT.md` C7) | STATUS22 live `8534126592` margin `+1092206592` at 02:05:11 snapshot (inventory log; §Disk). STATUS21 `8908783616` / `+1466863616` carried; delta `-374657024` vs STATUS21. Volatile band, no growth claim folded | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `166e9b16`: `TEST-GUIDE.md` lines 522-526 IN HEAD, blob `40e838ae56b27316456a81f3c0cc98d0a494d592`, gate spec only (`STATUS21-AUDIT.md` C8) | Gate verdict still GATED/STOP, no flash verdict in named sources; fold sub-state CHANGED at new HEAD: `git show HEAD:TEST-GUIDE.md` lines 522-530 present — 522-526 as before (`BOOT_bytes = parsed_int × F`, `STOP all`, `PIT-BOOT-OVERSIZE`, inventory log TG_HEAD tokens) plus GUIDE39 lines 527-530 now IN HEAD (`16384` blocks, `FACTOR-CONFLICT`, `8388608` / `67108864`, size-GO under BOTH, flash STOP pending print-pit), `git ls-tree HEAD` lists `TEST-GUIDE.md` blob `2bf5778dcc46ec8e69f4026833d7bc45abff89d5` (new blob at `4a55e37d`, was `40e838ae…` at `166e9b16`), `git cat-file -e HEAD:TEST-GUIDE.md` ok. Spec committed via PUSH99 bundle (GUIDE39 pair + modified `TEST-GUIDE.md`, its step0/pre logs); gate spec only. RELEASE18 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately. WEBPIT2 `FACTOR-CONFLICT` (both factors size-GO) carried, GUIDE39 fold now committed, and WEBPIT3 sibling PRESENT verdict `APPLICABLE-4096` (4096 B condition met, §Device-gate) landed since STATUS21 — refined factor evidence under an unchanged STOP verdict, and `TEST-GUIDE.md:528` at HEAD still carries the no-pick `FACTOR-CONFLICT` text (WEBPIT3 not folded into the guide) | CHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS21-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE39/RELEASE18/STATUS21/WEBPIT3 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS21-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: STATUS21-carried `RELEASE17-AUDIT.md` `PASS: 0 BLOCKED: 7` and RELEASE18 same counts with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) are release-gate verdicts, not a FLASHDRY G1–G3 closure; PITGATE1/GUIDE39/STATUS21 record no FLASHDRY G1–G3 closure (GUIDE39 adds only the four arithmetic lines after the PITGATE1 decision lines) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS21-AUDIT.md` C11) | Same counts token-checked live in `RELEASE18-AUDIT.md` PRESENT at snapshot (new sibling since STATUS21 freeze): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` (its snapshot folded WEBPIT3 ABSENT, GUIDE39 already counted in RELEASE17 form; verdict unchanged), `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); RELEASE17 carried same counts (its `BLOCKER-REFINED: 1` WEBPIT2 wording); tag still `v0.1.0-alpha` only. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS21-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS21 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS21 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH18/HANGSYNTH19 (`STATUS21-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH18 PRESENT and `acpi/HANGSYNTH19-AUDIT.md` PRESENT (42870 B), and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE17/RELEASE18 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS21. L5 PASS-BUILD
(STATUS21) stands; HANGSYNTH18 `READINESS-CHAIN: PASS-L5` unchanged,
RELEASE17/RELEASE18 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, neither promotes it to G3 PASS. Carried superseded
label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS21 snapshot (02:02:56, HEAD `166e9b16`):
`PUSH98-AUDIT.md` PRESENT (5938 B — its 16-file commit `6c2731a4`
landed and pushed, §Git; was ABSENT at STATUS21 freeze);
`GUIDE39-AUDIT.md` PRESENT (3703 B — 4-line `TEST-GUIDE.md:527-530`
fold, now committed at HEAD via PUSH99, §Git);
`WEBPIT3-AUDIT.md` PRESENT at snapshot (12531 B — `APPLICABLE-4096`
verdict, 4096 B condition met for Device Type `8`, §Device-gate;
script/logs ABSENT, tmp present in-flight at snapshot; was ABSENT at
STATUS21 freeze and at RELEASE18's 02:03:31 snapshot);
`RELEASE18-AUDIT.md` PRESENT at snapshot (26890 B, `PASS: 0 BLOCKED: 7` /
`CHANGED: 0` / `BLOCKER-REFINED: 0`; its own snapshot folded HEAD
`6c2731a4` and WEBPIT3 ABSENT);
`PUSH99-AUDIT.md` ABSENT at snapshot (no audit/script; logs count 4,
`tmp/phase-push99` present in-flight — its 13-file commit `4a55e37d`
landed and pushed mid-lane, §Git);
HEAD, disk and the TEST-GUIDE@HEAD fold flipped among STATUS21 claims
(§Delta C1+C7+C8, `CHANGED: 3`). No gate verdict folded by any sibling.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `4a55e37d`; HEAD full
  `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` (inventory log), parent
  `6c2731a4b0c413f01c3b792b55fae87614217a1f` (token `6c2731a4`,
  PUSH98 commit / this lane start token), whose parent is
  `166e9b1681b4465e3e829619feb18c0c58c8a820` (token `166e9b16`,
  STATUS21 HEAD / PUSH97 commit), whose parent is
  `c674b55fb20da3011b0b362d5526584d2ff22cdb` (token `c674b55f`,
  PUSH96 commit), whose parent is
  `05e684c9c88101872cb9221e7a3dfe5c769779d7` (token `05e684c9`).
  HEAD subject at freeze:
  `work: guide39 webpit arithmetic in TEST-GUIDE, status21, release17, hangsynth19, health31 clean`.
  STATUS21 headline HEAD was `166e9b1681b4465e3e829619feb18c0c58c8a820`
  — HEAD moved twice since (PUSH98 then PUSH99 commits, C1 CHANGED).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`
  (inventory log).
- PUSH98 sibling: `PUSH98-AUDIT.md` PRESENT at snapshot (5938 B,
  mtime 02:03:44; `scripts/test-push98.py` PRESENT 9105 B;
  `logs/phase-push98-*` count 8, `tmp/phase-push98` absent) — its
  16-file bundle commit
  `6c2731a4b0c413f01c3b792b55fae87614217a1f` landed and pushed
  (`git show --stat 6c2731a4` = 16 files, 3184 insertions(+),
  inventory-area git log this lane; PUSH98-AUDIT.md §Commit).
  At STATUS21 freeze HEAD was still `166e9b16` and PUSH98 was ABSENT.
- PUSH99 sibling: `PUSH99-AUDIT.md` ABSENT at snapshot (no audit,
  no `scripts/test-push99.py`; `logs/phase-push99-*` count 4 —
  step0/pre/commit/push, `tmp/phase-push99` present in-flight) — its
  13-file bundle commit
  `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9` landed and pushed
  mid-lane, between this lane's start check (HEAD `6c2731a4`) and
  the 02:05:11 freeze (`git show --stat HEAD` at freeze = GUIDE39
  pair, `TEST-GUIDE.md` +4, STATUS21/RELEASE17/HANGSYNTH19/HEALTH31/
  PUSH98 pairs per `logs/phase-push99-pre.log` staged list,
  13 files / 3071 insertions(+); inventory log HEAD_LOG).
  The move is folded here as C1 CHANGED only — no gate verdict
  folded by this bundle. A landing after 02:05:11 is a
  successor-lane recheck, not folded here.
- WEBPIT3 sibling: `WEBPIT3-AUDIT.md` PRESENT at snapshot (12531 B,
  mtime 02:04:26; `scripts/test-webpit3.py` ABSENT;
  `logs/phase-webpit3-*` count 0; `tmp/phase-webpit3` present
  in-flight) — verdict `APPLICABLE-4096` folded §Device-gate (was
  ABSENT at STATUS21 freeze and at RELEASE18's 02:03:31 snapshot;
  applicability landed, flash gate still STOP pending device dump).
- RELEASE18 sibling: `RELEASE18-AUDIT.md` PRESENT at snapshot (26890 B,
  mtime 02:05:02; `scripts/test-release18.py` ABSENT at snapshot;
  `logs/phase-release18-*` count 1 (inventory only);
  `tmp/phase-release18` present in-flight at snapshot) —
  `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`,
  `BLOCKER-REFINED: 0` (its snapshot folded HEAD `6c2731a4`,
  WEBPIT3 ABSENT, GUIDE39 already counted in RELEASE17 form).
- GUIDE39 sibling: `GUIDE39-AUDIT.md` PRESENT (3703 B, mtime 02:02:51;
  `scripts/test-guide39.py` PRESENT 4359 B;
  `logs/phase-guide39-*` count 10; `tmp/phase-guide39` absent) —
  4 inserted lines at `TEST-GUIDE.md:527-530` (§Git below).
- TEST-GUIDE@HEAD (GUIDE39 fold, snapshot-or-absent): YES committed,
  changed blob at new HEAD (was worktree-only at PUSH98 STEP0).
  `git show HEAD:TEST-GUIDE.md` (661 lines) tokens PRESENT — line 522
  `BOOT_bytes = parsed_int × F`, line 523 `BOOT_bytes` unknown →
  STOP all, line 524 `PIT-BOOT-OVERSIZE`, line 525 `BOOT_bytes ≥ 1564672`
  → size-GO only (GO*), line 526 `GO* alone never unlocks a branch`,
  line 527 Web PIT exact-device `16384` blocks, line 528
  `FACTOR-CONFLICT` (no pick) `16384×512=8388608` B vs
  `16384×4096=67108864` B, line 529 all listed thresholds size-GO
  under BOTH factors — size-GO only, not flash-GO, line 530 Flash
  gate STOP pending same-session device print-pit (inventory log
  TG_HEAD lines); `git cat-file -e HEAD:TEST-GUIDE.md` ok;
  `git ls-tree HEAD TEST-GUIDE.md` = blob
  `2bf5778dcc46ec8e69f4026833d7bc45abff89d5` (STATUS21 blob at
  `166e9b16` was `40e838ae56b27316456a81f3c0cc98d0a494d592`).
  Gate verdict itself remains GATED/STOP.
- Sibling snapshot states (snapshot 02:05:11):
  `STATUS21-AUDIT.md` PRESENT (29184 B, mtime 02:04:00) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `166e9b1681b4465e3e829619feb18c0c58c8a820`, disk `8908783616`;
  baseline for this delta.
  `WEBPIT2-AUDIT.md` PRESENT (11771 B, mtime 02:00:54) — verdict
  `FACTOR-CONFLICT`, exact-device token `16384` blocks, 512 B vs
  4096 B conflict, both clear size-only (§Device-gate);
  `scripts/test-webpit2.py` PRESENT.
  `WEBPIT3-AUDIT.md` PRESENT (12531 B, mtime 02:04:26) — verdict
  `APPLICABLE-4096`, BOOT `16384 * 4096 = 67108864` B, rejected
  candidate `8388608` B, thresholds GO under both (§Device-gate).
  `RELEASE18-AUDIT.md` PRESENT (26890 B, mtime 02:05:02) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0`,
  `READINESS-CHAIN: PRESENT-L1-L5`, G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`.
  `RELEASE17-AUDIT.md` PRESENT (26661 B, mtime 02:02:08) — `PASS: 0 BLOCKED: 7` carried.
  `GUIDE39-AUDIT.md` PRESENT (3703 B, mtime 02:02:51) — GUIDE39 fold
  committed at HEAD (§above); its `test-safety1.py` census rc1 stale
  (`total=205` vs 202) carried from GUIDE39-AUDIT.md, SHAFIX follow-up
  not in named sources read.
  `PUSH97-AUDIT.md` PRESENT — commit `166e9b16` carried.
  `PUSH98-AUDIT.md` PRESENT (5938 B, mtime 02:03:44) — commit `6c2731a4`
  16 files / 3184 insertions(+), remote==HEAD at its snapshot.
  `PUSH99-AUDIT.md` ABSENT at snapshot — commit `4a55e37d` 13 files /
  3071 insertions(+), remote==HEAD at snapshot (per its landed
  step0/pre/commit/push logs, §above).
  `acpi/HANGSYNTH19-AUDIT.md` PRESENT (42870 B, mtime 02:02:38) —
  `READINESS-CHAIN: PASS-L5` unchanged (§Build-chain).
  `PITGATE1-AUDIT.md` PRESENT (14267 B) — pre-flash spec only.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS21 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status21.py` PRESENT (12366 B).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS21 § rule carried). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   RELEASE18 G1/G4 remain `BLOCKED-SNAPSHOT`; RELEASE17 G1/G4 remain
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
   1533952 B boot10 token by +30720 B, fit NOT claimed. WEBPIT2 carried
   (`WEBPIT2-AUDIT.md` PRESENT, 11771 B): verdict `FACTOR-CONFLICT` —
   one exact-device (`SM-A715F`) published PIT gives BOOT `16384` blocks;
   primary sources disagree 512 B vs 4096 B per block (no single
   blocks→bytes factor pick in WEBPIT2 / TEST-GUIDE:528 at HEAD),
   both size-only clear `1564672` (`16384 × 512 = 8388608` B,
   `16384 × 4096 = 67108864` B). GUIDE39 fold of that arithmetic is now
   committed at `TEST-GUIDE.md:527-530` (blob `2bf5778d…`, §Git):
   "size-GO under BOTH factors — size-GO only, not flash-GO" and
   "Flash gate STOP pending same-session device print-pit".
   WEBPIT3 sibling PRESENT at snapshot (`WEBPIT3-AUDIT.md` PRESENT,
   12531 B): verdict `APPLICABLE-4096` — the 4096 B rule's stated
   condition (PIT Device Type `8`, entry `(0, 8, 21, 5, 1, 103435, 16384, 0, 0)`)
   is met by this exact BOOT entry and by SM-A715F UFS 2.1 storage,
   while the 512 B Samsung header's condition for SM7150 is nowhere
   established; BOOT = `67108864` B under the verdict factor, thresholds
   GO under both candidates regardless (min candidate 8388608 >
   1564672) — and still: even a resolved factor applied to a web PIT
   is not a device dump, so flash stays STOP until a same-session
   on-device print-pit. Size-GO both factors ≠ flash GO.
   Quote (WEBPIT3-AUDIT.md §5): "Thresholds GO under both regardless of
   this verdict; size-GO is not flash-GO." And its arithmetic:
   "`16384 * 4096 = 67108864 B`" (verdict factor) vs
   "`16384 * 512  = 8388608 B`" (rejected candidate) — every listed
   threshold including `1564672` clears under both candidate factors
   on size alone; size-GO is not flash-GO. WEBPIT3's verdict is NOT
   folded into `TEST-GUIDE.md:528` at HEAD, which still reads
   `FACTOR-CONFLICT` (no pick).
   Carried token `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`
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
presence does not satisfy a real-dir link. STATUS21 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS22 live tokens
agree on L1-L4 and L5 (HANGSYNTH18 `READINESS-CHAIN: PASS-L5` PRESENT,
HANGSYNTH19 PRESENT, RELEASE17/RELEASE18 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS21): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH18-AUDIT.md` PRESENT and `acpi/HANGSYNTH19-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE17/RELEASE18 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS21,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH18, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE17/RELEASE18, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS21 live `8908783616`, margin `+1466863616`;
  STATUS20 live `8908914688`, margin `+1466994688`;
  STATUS19 live `8910110720`, margin `+1468190720`;
  STATUS18 live `8911831040`, margin `+1469911040`;
  STATUS17 live `8548110336`, margin `+1106190336`;
  STATUS16 live `8564023296`, margin `+1122103296`;
  STATUS15 live `8928215040`, margin `+1486295040`;
  STATUS14 live `8938098688`, margin `+1496178688`.
- Live at STATUS22 inventory: `DF_FREE 8534126592`, margin
  `+1092206592` vs gate `7441920000` at 02:05:11 snapshot
  (inventory log). Trend vs STATUS21: `8534126592-8908783616=-374657024`
  free (delta token `-374657024`). Volatile across concurrent lanes
  (siblings landing in window); snapshot value frozen above, not
  re-asserted live; no STATUS22 consumption claimed, no gate verdict
  rested on a single reading. The STATUS21→22 delta `-374657024` folds
  no growth claim; re-measure live before any build.
- RELEASE18 sibling (disk note there): `DF_FREE 8906633216` at its
  02:03:31 snapshot, same volatile band; build-capacity note only, no
  gate effect. PUSH98/PUSH99 bundles are record files only (16 / 13
  files), no img.

## Release gates (RELEASE18 present)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE18-AUDIT.md` PRESENT
at snapshot (RELEASE18 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`;
`CHANGED: 0`, `UNCHANGED: 7`, `BLOCKER-REFINED: 0` — its snapshot folded
WEBPIT3 ABSENT and GUIDE39 as already-counted RELEASE17 wording).
RELEASE18's own snapshot still had HEAD `6c2731a4`, so it folds not
the PUSH99 HEAD move or the WEBPIT3 landing — and neither a HEAD
move nor WEBPIT3 `APPLICABLE-4096` (4096 B condition met on the web
entry, thresholds GO under both candidates regardless, web ≠ dump)
would refine anything toward PASS in any case (PASS still needs a
landed device PIT dump + photo gates; spec ≠ dump, size-GO ≠ flash-GO).
FD12BUILD `BUILD PASS` closes build-chain L5 only; it is not a
release-gate PASS (C11). PUSH98 `6c2731a4` and PUSH99 `4a55e37d`
commits landed since STATUS21 (HEAD moved, C1; GUIDE39 fold committed,
C8) — no gate verdict folded by those bundles beyond HEAD/fold tokens.
No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status22.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `4a55e37d` + full SHA as found, parent/start token `6c2731a4`
  + full SHA `6c2731a4b0c413f01c3b792b55fae87614217a1f`,
  `166e9b16` + full SHA
  `166e9b1681b4465e3e829619feb18c0c58c8a820`,
  `c674b55f` + full SHA
  `c674b55fb20da3011b0b362d5526584d2ff22cdb`,
  `05e684c9` + full SHA, PUSH99 commit token `4a55e37d971ca62f3f8fde3b6bb5a26e52ce88e9`,
  PUSH98 PRESENT token + commit token `6c2731a4`,
  WEBPIT3 PRESENT token, `APPLICABLE-4096`,
  WEBPIT2 PRESENT token, `FACTOR-CONFLICT` + `8388608` + `67108864`,
  `16384` token, `512 B vs 4096 B`,
  TEST-GUIDE@HEAD committed token + new blob `2bf5778d…` + old blob `40e838ae…`,
  lines 527-530 tokens, census carried tokens, tag target full,
  `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, disk tokens
  `8534126592` / `1092206592` / `-374657024` / `8908783616` / `1466863616` /
  `8908914688` / `1466994688` /
  `8910110720` / `1468190720` /
  `8911831040` / `1469911040` /
  `8548110336` / `1106190336` / `8564023296` / `1122103296` /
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
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE18-AUDIT.md` PRESENT,
  `RELEASE17-AUDIT.md` PRESENT, `STATUS21-AUDIT.md` PRESENT,
  `WEBPIT1-AUDIT.md` PRESENT, `WEBPIT2-AUDIT.md` PRESENT,
  `WEBPIT3-AUDIT.md` PRESENT, `GUIDE39-AUDIT.md` PRESENT,
  `PUSH98-AUDIT.md` PRESENT, `PUSH99-AUDIT.md` ABSENT,
  `NO-EVIDENCE` + `16384` + `SM-A715F` WEBPIT1 tokens,
  `BLOCKER-REFINED: 0` (RELEASE18 form), `BLOCKER-REFINED: 1` (RELEASE17 form),
  `CHANGED: 0` (RELEASE18 form), `UNCHANGED: 7`,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `40e838ae56b27316456a81f3c0cc98d0a494d592`,
  `2bf5778dcc46ec8e69f4026833d7bc45abff89d5`,
  `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH18-AUDIT.md` PRESENT, `acpi/HANGSYNTH19-AUDIT.md` PRESENT,
  `GUIDE39-AUDIT.md` PRESENT (TEST-GUIDE fold committed in HEAD),
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `PITGATE1-AUDIT.md` PRESENT (spec landed),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  `size-GO both factors ≠ flash GO`,
  snapshot time `2026-12-12T02:05:11`), named-source tokens per source file
  (STATUS21, WEBPIT3, WEBPIT2, GUIDE39, RELEASE18, RELEASE17, PUSH98, HANGSYNTH18, HANGSYNTH19, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status22/seed-audit.md`,
  flips token `8388608` -> `8388609` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status22/` removed at lane end, verified absent.
  Logs: `logs/phase-status22-*.log`.
  Deliverables only: `STATUS22-AUDIT.md`, `scripts/test-status22.py`,
  `logs/phase-status22-*.log`.
