# STATUS17-AUDIT — status delta since STATUS15 (report only)

Lane STATUS17. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status17/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log -1` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `cat-file -e`) only.
Logs: `logs/phase-status17-*.log`. Harness: `scripts/test-status17.py`.

Inventory snapshot `logs/phase-status17-inventory.log`, snapshot
2026-12-12T01:52:59+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
PUSH93 commit `240ce00` (§Git); `STATUS16-AUDIT.md` PRESENT at snapshot
(22686 B, mtime 01:52:30 — sibling snapshot, its HEAD was `f64ad2cf`,
§Git); `PUSH93-AUDIT.md` PRESENT at snapshot (4977 B, mtime 01:52:15 —
PUSH93 commit `240ce0004e26efe61e7883767b38ca3c11e7f55e` landed, §Git);
`PUSH94-AUDIT.md` ABSENT at snapshot (name absent); `RELEASE14-AUDIT.md`
ABSENT at snapshot; `RELEASE13-AUDIT.md` PRESENT at snapshot (22249 B,
mtime 01:51:25 — `PASS: 0 BLOCKED: 7` carried, §Git); `GUIDE38-AUDIT.md`
PRESENT (3510 B, mtime 01:50:11 — PITGATE1 GO/STOP table now committed
in HEAD via PUSH93, §Git).

CLAIMS: 13
CHANGED: 3
UNCHANGED: 10

## Delta table (STATUS15 claim → current evidence token → verdict)

| # | STATUS15 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `f64ad2c`, full `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, parent `0953a546e20ed4baebbedf989f2e6b5441884bfb` (`STATUS15-AUDIT.md` C1) | HEAD short `240ce00`, full `240ce0004e26efe61e7883767b38ca3c11e7f55e`; parent `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (start token `f64ad2cf`, STATUS15 HEAD `f64ad2c`), its parent `0953a546e20ed4baebbedf989f2e6b5441884bfb` (start token `0953a546`, PUSH91 commit); subject `work: guide38 PIT gate in TEST-GUIDE, shafix45 census202, health24, assets9, push92 record` (inventory log HEAD_LOG1) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS15-AUDIT.md` C2) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS15 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS15-AUDIT.md` C3) | `git ls-remote origin HEAD = 240ce0004e26efe61e7883767b38ca3c11e7f55e HEAD` == local HEAD at snapshot (inventory log). Relation unchanged; SHA itself moved with C1 | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS15-AUDIT.md` C4) | Still outstanding in named sources read: PITGATE1 photo step is a spec step (§1.2 step 10), not a photo; PUSH93/STATUS16/GUIDE38 carry no photo text; STATUS15-carried HANGSYNTH16/RELEASE12 photo tokens unchanged (`no photo received/transcribed`). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS15-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS15; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS15-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8928215040` margin `+1486295040` vs gate `7441920000` (`STATUS15-AUDIT.md` C7) | STATUS17 live `8548110336` margin `+1106190336` at 01:52:59 snapshot (inventory log; §Disk). STATUS16 intermediate `8564023296` / `+1122103296` carried | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`); PITGATE1 spec in HEAD + GUIDE38 fold in `TEST-GUIDE.md` working tree lines 522-526, uncommitted/excluded from `f64ad2cf` (`STATUS15-AUDIT.md` C8) | Gate verdict still GATED, no flash verdict in named sources; fold sub-state CHANGED: PUSH93 commit `240ce00` landed (§Git) and `TEST-GUIDE.md` gate-table tokens are now IN HEAD — `git show HEAD:TEST-GUIDE.md` lines 522-526 present (`BOOT_bytes = parsed_int × F`, `STOP all`, `PIT-BOOT-OVERSIZE`, inventory log TG_HEAD tokens True), `git ls-tree HEAD` lists `TEST-GUIDE.md` blob `40e838ae56b27316456a81f3c0cc98d0a494d592`, `git cat-file -e HEAD:TEST-GUIDE.md` ok. Spec committed, census 202 via SHAFIX45 in same commit; gate spec only. STATUS15-carried RELEASE12/RELEASE13 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately | CHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS15-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE38/SHAFIX45/PUSH93/STATUS16 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS15-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: STATUS15-carried `RELEASE12-AUDIT.md` `PASS: 0 BLOCKED: 7` and RELEASE13 same counts with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) are release-gate verdicts, not a FLASHDRY G1–G3 closure; PITGATE1/GUIDE38/SHAFIX45/PUSH93 record no FLASHDRY G1–G3 closure (GUIDE38 adds only the PITGATE1 decision lines after G3) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS15-AUDIT.md` C11) | Same counts token-checked live in `RELEASE13-AUDIT.md` PRESENT: `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); RELEASE12 carried same; tag still `v0.1.0-alpha` only (`RELEASE14-AUDIT.md` ABSENT at freeze). FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS15-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS15 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS15 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH16 (`STATUS15-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH16 PRESENT (STATUS15-carried) and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE12/RELEASE13 PRESENT (§Build-chain). No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS15. L5 PASS-BUILD
(STATUS15) stands; HANGSYNTH16 (STATUS15-carried) labels the same state
`READINESS-CHAIN: PASS-L5`, RELEASE12/RELEASE13 label its release-form
chain `READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, neither promotes it to G3 PASS. Carried superseded
label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS15 snapshot (01:50:59, HEAD `f64ad2cf`):
PUSH93 commit `240ce00` landed on top of `f64ad2cf` (parent of HEAD,
11-file bundle in §Git; `PUSH93-AUDIT.md` PRESENT at STATUS17 freeze,
4977 B — answers the lane prompt: yes, PUSH93 landed as `240ce00`);
`TEST-GUIDE.md` GUIDE38 fold moved working-tree-only → committed in
HEAD (C8 CHANGED, gate verdict unchanged); `GUIDE38-AUDIT.md`,
`SHAFIX45-AUDIT.md`, `HEALTH24-AUDIT.md`, `ASSETS9-AUDIT.md` and
`PUSH92-AUDIT.md` record files committed in that bundle;
`STATUS16-AUDIT.md` PRESENT at STATUS17 freeze (22686 B, mtime 01:52:30,
its snapshot HEAD `f64ad2c`, `CLAIMS: 13` `CHANGED: 1` disk-only);
only disk otherwise flipped among STATUS15 claims (`8564023296` in
STATUS16, see §Disk); `RELEASE13-AUDIT.md` PRESENT (22249 B,
`PASS: 0 BLOCKED: 7` unchanged); `RELEASE14-AUDIT.md` ABSENT and
`PUSH94-AUDIT.md` ABSENT at freeze (name + ls-tree absent). No gate
verdict folded by PUSH93 other than the TEST-GUIDE commit state.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `240ce00`; HEAD full
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (inventory log), parent
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (token `f64ad2cf`,
  STATUS15 HEAD `f64ad2c`, PUSH92 commit), whose parent is
  `0953a546e20ed4baebbedf989f2e6b5441884bfb` (token `0953a546`,
  PUSH91 commit), whose parent is
  `84870d99ac404bcda847639cff7d57cdd74061c6` (token `84870d9`,
  STATUS14 HEAD).
  HEAD subject at freeze:
  `work: guide38 PIT gate in TEST-GUIDE, shafix45 census202, health24, assets9, push92 record`.
  STATUS15 headline HEAD was
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (parent `0953a546`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA (inventory log).
- PUSH93 commit at snapshot: `git show --stat HEAD` = 11 files,
  1179 insertions(+), 16 deletions(-) (`ASSETS9-AUDIT.md`,
  `GUIDE38-AUDIT.md`, `HEALTH24-AUDIT.md`, `PUSH92-AUDIT.md`,
  `SHAFIX45-AUDIT.md`, `TEST-GUIDE.md`, `scripts/test-assets9.py`,
  `scripts/test-guide38.py`, `scripts/test-health24.py`,
  `scripts/test-push92.py`, `scripts/test-safety1.py`); PUSH93-AUDIT
  §Commit: commit `240ce0004e26efe61e7883767b38ca3c11e7f55e`, parent
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, push `f64ad2c..240ce00`.
  `logs/phase-push93-*.log` count 8 by name at snapshot (inventory log);
  `PUSH93-AUDIT.md` itself is a next-batch deliverable (not in `240ce00`
  per PUSH93 header).
- TEST-GUIDE@HEAD (GUIDE38 fold, snapshot-or-absent): YES committed.
  `git show HEAD:TEST-GUIDE.md` (657 lines) tokens PRESENT — line 522
  `BOOT_bytes = parsed_int × F`, line 523 `BOOT_bytes` unknown → STOP all,
  line 524 `PIT-BOOT-OVERSIZE`, line 525 `BOOT_bytes ≥ 1564672` → size-GO
  only (GO*), line 526 `GO* alone never unlocks a branch` (inventory log
  TG_HEAD lines + TG_HEAD_TOKEN_* True); `git cat-file -e HEAD:TEST-GUIDE.md`
  ok; `git ls-tree HEAD TEST-GUIDE.md GUIDE38-AUDIT.md` =
  `TEST-GUIDE.md` blob `40e838ae56b27316456a81f3c0cc98d0a494d592`,
  `GUIDE38-AUDIT.md` blob `cc9843d1808047eef8e74abb431432a91a592081`.
  Working-tree `TEST-GUIDE.md` (41445 B) matches those lines 522-526 live.
  This flips STATUS15's uncommitted/excluded state (§Delta C8); gate
  verdict itself remains GATED.
- Sibling snapshot states (snapshot 01:52:59):
  `STATUS15-AUDIT.md` PRESENT (23515 B, mtime 01:51:55) — `CLAIMS: 13`,
  `CHANGED: 2`, `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`; baseline for this delta.
  `STATUS16-AUDIT.md` PRESENT (22686 B, mtime 01:52:30) — `CLAIMS: 13`,
  `CHANGED: 1`, `UNCHANGED: 12`, HEAD `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`,
  disk `8564023296`; snapshot-or-absent sibling, not baseline here.
  `PUSH93-AUDIT.md` PRESENT (4977 B, mtime 01:52:15) — PUSH93 landed
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (11 files, above);
  `scripts/test-push93.py` PRESENT (8202 B).
  `PUSH94-AUDIT.md` ABSENT at snapshot (name absent, not in HEAD tree).
  `RELEASE13-AUDIT.md` PRESENT (22249 B, mtime 01:51:25) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `READINESS-CHAIN: PRESENT-L1-L5`,
  G3 still blocked on `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`.
  `RELEASE14-AUDIT.md` ABSENT at snapshot.
  `GUIDE38-AUDIT.md` PRESENT — PITGATE1 GO/STOP decision table folded
  into `TEST-GUIDE.md` only (5 lines at 522-526; unknown → STOP all,
  `< 1564672` → STOP oversize class, `≥ 1564672` → size-GO only GO*);
  `scripts/test-guide38.py` PRESENT; BISECT unchanged there.
  `SHAFIX45-AUDIT.md` PRESENT (4427 B, mtime 01:50:41) — census 202:
  `Census total: 202 lines`, per-file 84/17/84/7/10
  (`TEST-GUIDE.md: 84 token lines` there), `SAFE-CONSISTENT: 202`,
  `AMBIGUOUS: 0`, `CONTRADICTION: 0`; committed in `240ce00` via
  `scripts/test-safety1.py`. Census token `202` required by harness.
  `PITGATE1-AUDIT.md` PRESENT (14267 B, mtime 01:47:50, committed in
  `f64ad2cf`) — pre-flash spec (static only, flashes nothing; GO requires
  fresh same-session detect + print-pit rc0 + pit-parse rc0 + stated
  unit→bytes conversion with `BOOT_bytes = parsed_int × F`, every other
  state STOP) — spec state only, no PIT dump/gate verdict folded.
  `PUSH92-AUDIT.md` PRESENT at snapshot (5010 B, mtime 01:50:59, now
  committed in `240ce00`): PUSH92 commit+push 12-file bundle since
  `0953a546` (`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`).
  `acpi/HANGSYNTH16-AUDIT.md` PRESENT (34669 B, mtime 01:52:04).
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS15 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status15.py` PRESENT (10883 B), `scripts/test-status16.py`
  PRESENT (10509 B) at snapshot (listdir/stat only).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS15 §3 rule carried). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   STATUS15-carried RELEASE12/RELEASE13 G1/G4 remain `BLOCKED-SNAPSHOT`.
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
   1533952 B boot10 token by +30720 B, fit NOT claimed. `PITGATE1-AUDIT.md`
   PRESENT in HEAD and its GO/STOP table now in `TEST-GUIDE.md` lines
   522-526 committed in HEAD (GUIDE38 fold in `240ce00`, §Git;
   `BOOT_bytes = parsed_int × F`, unknown → STOP all,
   `< 1564672` → `PIT-BOOT-OVERSIZE`, `≥ 1564672` → size-GO only GO*) —
   spec landed in two places, census now 202 (SHAFIX45), no PIT dump
   landed, gate unchanged. No PIT/BOOT token invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS15 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS17 live tokens
agree on L1-L4 and L5 (HANGSYNTH16 `READINESS-CHAIN: PASS-L5` carried
via STATUS15, RELEASE12/RELEASE13 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS15): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH16-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE12/RELEASE13 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS15,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH16, carried) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE12/RELEASE13, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS15 live `8928215040`, margin `+1486295040`;
  STATUS16 live `8564023296`, margin `+1122103296`;
  STATUS14 live `8938098688`, margin `+1496178688`.
- Live at STATUS17 inventory: `DF_FREE 8548110336`, margin
  `+1106190336` vs gate `7441920000` at 01:52:59 snapshot
  (inventory log). Volatile across concurrent lanes (PUSH93 landed,
  sibling audits in window; snapshot value frozen above, not
  re-asserted live); no STATUS17 consumption claimed, no gate verdict
  rested on a single reading.

## Release gates (RELEASE13 present)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE13-AUDIT.md` PRESENT
(RELEASE13 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`;
`CHANGED: 0`, `UNCHANGED: 7`). FD12BUILD `BUILD PASS` closes
build-chain L5 only; it is not a release-gate PASS (C11). PUSH93
committed/pushed the `240ce00` 11-file bundle — no gate verdict folded
by this lane beyond TEST-GUIDE@HEAD state (C8). No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status17.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `240ce00` + full SHA as found, parent/start token `f64ad2cf`
  + full SHA `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`, `0953a546` + full SHA,
  STATUS15 HEAD carried, PUSH93 commit `240ce0004e26efe61e7883767b38ca3c11e7f55e`
  landed token, TEST-GUIDE@HEAD committed token + blob `40e838ae…`,
  census tokens `202` / `Census total: 202 lines` /
  `SAFE-CONSISTENT: 202` / per-file 84/17/84/7/10, tag target full,
  `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 3` / `UNCHANGED: 10`, disk tokens
  `8548110336` / `1106190336` / `8928215040` / `1486295040` /
  `8564023296` / `1122103296` / `7441920000`, feed tokens
  `mu_basecore-8f10084c` / `mu_basecore-89034cbb`,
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
  `Mu-a71-boot12-fd12.img` PRESENT token,
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE13-AUDIT.md` PRESENT,
  `PUSH94-AUDIT.md` ABSENT, `RELEASE14-AUDIT.md` ABSENT,
  `acpi/HANGSYNTH16-AUDIT.md` PRESENT, `PUSH93-AUDIT.md` PRESENT at snapshot,
  `GUIDE38-AUDIT.md` PRESENT (TEST-GUIDE fold committed in HEAD),
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `SHAFIX45-AUDIT.md` PRESENT (census 202),
  `PITGATE1-AUDIT.md` PRESENT (spec landed),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`, `STATUS15-AUDIT.md` PRESENT,
  `STATUS16-AUDIT.md` PRESENT,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  snapshot time `2026-12-12T01:52:59`), named-source tokens per source file
  (STATUS15, STATUS16, GUIDE38, SHAFIX45, PUSH93, PITGATE1, TEST-GUIDE gate,
  RELEASE13, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named source (oversize
  ⇒ size recorded + skip-with-token, token check skipped). Live:
  feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status17/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status17/` removed at lane end, verified absent.
  Logs: `logs/phase-status17-*.log`.
  Deliverables only: `STATUS17-AUDIT.md`, `scripts/test-status17.py`,
  `logs/phase-status17-*.log`.
