# STATUS18-AUDIT — status delta since STATUS17 (report only)

Lane STATUS18. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status18/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log -1` / `ls-remote` / `tag` / `remote` / `show --stat` /
`show HEAD:TEST-GUIDE.md` / `ls-tree` / `cat-file -e`) only.
Logs: `logs/phase-status18-*.log`. Harness: `scripts/test-status18.py`.

Inventory snapshot `logs/phase-status18-inventory.log`, snapshot
2026-12-12T01:54:56+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
commit `05e684c` (§Git); `PUSH94-AUDIT.md` PRESENT at snapshot (4827 B,
mtime 01:54:04 — PUSH94 commit `5e6dd26` landed, §Git);
`STATUS17-AUDIT.md` PRESENT at snapshot (24304 B, mtime 01:53:49,
now committed in HEAD `05e684c`); `DISKGROWTH1-AUDIT.md` ABSENT at
snapshot (only `logs/phase-diskgrowth1-probe.log` PRESENT, §Disk);
`WEBPIT1-AUDIT.md` ABSENT at snapshot (no audit, no logs, §Device-gate);
`acpi/HANGSYNTH17-AUDIT.md` PRESENT at snapshot (33943 B, mtime
01:54:50 — `READINESS-CHAIN: PASS-L5` unchanged, §Build-chain);
`RELEASE14-AUDIT.md` PRESENT at snapshot (21295 B, mtime 01:53:58 —
`PASS: 0 BLOCKED: 7` carried, §Git).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS17 claim → current evidence token → verdict)

| # | STATUS17 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `240ce00`, full `240ce0004e26efe61e7883767b38ca3c11e7f55e`, parent `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (`STATUS17-AUDIT.md` C1) | HEAD short `05e684c`, full `05e684c9c88101872cb9221e7a3dfe5c769779d7`; parent `5e6dd2632961290f9612cbd513736c1de51dea1e` (start token `5e6dd26`, PUSH94 commit), its parent `240ce0004e26efe61e7883767b38ca3c11e7f55e` (start token `240ce000`, STATUS17 HEAD `240ce00`), its parent `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`; subject `work: hangsynth16 pitgate, status16/17, assets10, health26, push94 record` (inventory log HEAD_LOG1) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS17-AUDIT.md` C2) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS17 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS17-AUDIT.md` C3) | `git ls-remote origin HEAD = 05e684c9c88101872cb9221e7a3dfe5c769779d7 HEAD` == local HEAD at snapshot (inventory log). Relation unchanged; SHA itself moved with C1 | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS17-AUDIT.md` C4) | Still outstanding in named sources read: PITGATE1 photo step is a spec step (§1.2 step 10), not a photo; HANGSYNTH17 §3 blockers PIT dump + photo stay open (D17-02 notes); PUSH94/RELEASE14 carry no photo text; STATUS17-carried HANGSYNTH16/RELEASE13 photo tokens unchanged (`no photo received/transcribed`). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS17-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS17; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS17-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8548110336` margin `+1106190336` vs gate `7441920000` (`STATUS17-AUDIT.md` C7) | STATUS18 live `8911831040` margin `+1469911040` at 01:54:56 snapshot (inventory log; §Disk). STATUS17 `8548110336` / `+1106190336` carried; delta `+363720704` vs STATUS17 | CHANGED |
| C8 | Flash gates GATED; fold in HEAD `240ce00`: `TEST-GUIDE.md` lines 522-526 IN HEAD, blob `40e838ae56b27316456a81f3c0cc98d0a494d592`, gate spec only (`STATUS17-AUDIT.md` C8) | Gate verdict still GATED, no flash verdict in named sources; fold sub-state UNCHANGED: `git show HEAD:TEST-GUIDE.md` lines 522-526 present (`BOOT_bytes = parsed_int × F`, `STOP all`, `PIT-BOOT-OVERSIZE`, inventory log TG_HEAD tokens True), `git ls-tree HEAD` lists `TEST-GUIDE.md` blob `40e838ae56b27316456a81f3c0cc98d0a494d592` (same blob at `05e684c`), `git cat-file -e HEAD:TEST-GUIDE.md` ok. Spec committed, census 202 via SHAFIX45 in `240ce00` (carried); gate spec only. RELEASE13/RELEASE14 G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS17-AUDIT.md` C9) | No contradicting evidence in named sources read; PITGATE1/GUIDE38/SHAFIX45/PUSH94/STATUS17/HANGSYNTH17 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS17-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: STATUS17-carried `RELEASE13-AUDIT.md` `PASS: 0 BLOCKED: 7` and RELEASE14 same counts with G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) are release-gate verdicts, not a FLASHDRY G1–G3 closure; PITGATE1/GUIDE38/SHAFIX45/PUSH94 record no FLASHDRY G1–G3 closure (GUIDE38 adds only the PITGATE1 decision lines after G3) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS17-AUDIT.md` C11) | Same counts token-checked live in `RELEASE14-AUDIT.md` PRESENT (was ABSENT at STATUS17 freeze): `PASS: 0 BLOCKED: 7`, `CHANGED: 0`, `UNCHANGED: 7`, `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` remaining (not a PASS); RELEASE13 carried same; tag still `v0.1.0-alpha` only. FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS17-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS17 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS17 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH16 (`STATUS17-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH16 PRESENT and in `acpi/HANGSYNTH17-AUDIT.md` PRESENT (chain remains PASS-L5 unchanged, §Build-chain) and in distinct release form `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE13/RELEASE14 PRESENT. No link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS17. L5 PASS-BUILD
(STATUS17) stands; HANGSYNTH17 (new sibling, PRESENT at snapshot)
labels the same state `READINESS-CHAIN: PASS-L5` unchanged,
RELEASE13/RELEASE14 label its release-form chain
`READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, neither promotes it to G3 PASS. Carried superseded
label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS17 snapshot (01:52:59, HEAD `240ce000`):
PUSH94 commit `5e6dd26` landed on top of `240ce000` (10-file bundle,
2 insertions-count §Git; `PUSH94-AUDIT.md` PRESENT at STATUS18 freeze,
4827 B — answers the lane prompt: yes, PUSH94 landed as `5e6dd26`);
then HEAD commit `05e684c` landed on top of `5e6dd26` (12-file bundle
in §Git, incl. `STATUS17-AUDIT.md` record itself, `acpi/HANGSYNTH16-AUDIT.md`,
`ASSETS10-AUDIT.md`, `HEALTH26-AUDIT.md`, `PUSH94-AUDIT.md` records);
`TEST-GUIDE.md` GUIDE38 fold state unchanged in HEAD (C8 UNCHANGED,
same blob `40e838ae`, gate verdict unchanged);
`STATUS17-AUDIT.md` PRESENT/committed (24304 B, `CLAIMS: 13`
`CHANGED: 3` `UNCHANGED: 10` at its snapshot, disk `8548110336`);
only HEAD + disk flipped among STATUS17 claims (§Delta C1/C7);
`RELEASE14-AUDIT.md` PRESENT (21295 B, `PASS: 0 BLOCKED: 7` unchanged,
was ABSENT at STATUS17 freeze); `DISKGROWTH1-AUDIT.md` ABSENT at
STATUS18 freeze (probe log only, §Disk); `WEBPIT1-AUDIT.md` ABSENT
at freeze (HANGSYNTH17 D17-02 `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`);
`acpi/HANGSYNTH17-AUDIT.md` PRESENT (33943 B, chain PASS-L5 unchanged).
No gate verdict folded by PUSH94/`05e684c` other than HEAD/disk state.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `05e684c`; HEAD full
  `05e684c9c88101872cb9221e7a3dfe5c769779d7` (inventory log), parent
  `5e6dd2632961290f9612cbd513736c1de51dea1e` (token `5e6dd26`,
  PUSH94 commit), whose parent is
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (token `240ce000`,
  STATUS17 HEAD `240ce00`, PUSH93 commit), whose parent is
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (token `f64ad2cf`).
  HEAD subject at freeze:
  `work: hangsynth16 pitgate, status16/17, assets10, health26, push94 record`.
  STATUS17 headline HEAD was
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (parent `f64ad2cf`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA (inventory log).
- PUSH94 commit (parent of HEAD): commit
  `5e6dd2632961290f9612cbd513736c1de51dea1e` (PUSH94-AUDIT §Commit:
  10 files, 2026 insertions(+), push `240ce00..5e6dd26`);
  `PUSH94-AUDIT.md` PRESENT at snapshot (4827 B, mtime 01:54:04),
  `logs/phase-push94-*.log` count 8 by name at snapshot (inventory log).
- HEAD commit `05e684c` at snapshot: `git show --stat HEAD` = 12 files,
  2738 insertions(+) (`ASSETS10-AUDIT.md`, `HEALTH26-AUDIT.md`,
  `PUSH94-AUDIT.md`, `STATUS16-AUDIT.md`, `STATUS17-AUDIT.md`,
  `acpi/HANGSYNTH16-AUDIT.md`, `scripts/test-assets10.py`,
  `scripts/test-hangsynth16.py`, `scripts/test-health26.py`,
  `scripts/test-push94.py`, `scripts/test-status16.py`,
  `scripts/test-status17.py`). No gate verdict folded by this bundle.
- TEST-GUIDE@HEAD (GUIDE38 fold, snapshot-or-absent): YES committed,
  unchanged blob. `git show HEAD:TEST-GUIDE.md` (657 lines) tokens
  PRESENT — line 522 `BOOT_bytes = parsed_int × F`, line 523
  `BOOT_bytes` unknown → STOP all, line 524 `PIT-BOOT-OVERSIZE`,
  line 525 `BOOT_bytes ≥ 1564672` → size-GO only (GO*), line 526
  `GO* alone never unlocks a branch` (inventory log TG_HEAD lines);
  `git cat-file -e HEAD:TEST-GUIDE.md` ok; `git ls-tree HEAD
  TEST-GUIDE.md` = blob `40e838ae56b27316456a81f3c0cc98d0a494d592`
  (same blob as STATUS17 at `240ce00`). Gate verdict itself remains GATED.
- Sibling snapshot states (snapshot 01:54:56):
  `STATUS17-AUDIT.md` PRESENT (24304 B, mtime 01:53:49) — `CLAIMS: 13`,
  `CHANGED: 3`, `UNCHANGED: 10`, `CHAIN-L5=PASS-BUILD`, HEAD
  `240ce0004e26efe61e7883767b38ca3c11e7f55e`; baseline for this delta.
  `PUSH94-AUDIT.md` PRESENT (4827 B, mtime 01:54:04) — PUSH94 landed
  `5e6dd2632961290f9612cbd513736c1de51dea1e` (10 files, above);
  `scripts/test-push94.py` PRESENT (8531 B).
  `DISKGROWTH1-AUDIT.md` ABSENT at snapshot (name absent, not in HEAD
  tree; `scripts/test-diskgrowth1.py` ABSENT; only
  `logs/phase-diskgrowth1-probe.log` PRESENT 9826 B, §Disk).
  `WEBPIT1-AUDIT.md` ABSENT at snapshot (name absent, logs count 0;
  `scripts/test-webpit1.py` ABSENT).
  `acpi/HANGSYNTH17-AUDIT.md` PRESENT (33943 B, mtime 01:54:50) —
  `READINESS-CHAIN: PASS-L5`, D17-01 `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY`,
  D17-02 `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`; `logs/phase-hangsynth17-snapshot.log`
  PRESENT (774 B, mtime 01:54:11, DISKGROWTH1 lexists=False there);
  `scripts/test-hangsynth17.py` ABSENT at snapshot.
  `RELEASE14-AUDIT.md` PRESENT (21295 B, mtime 01:53:58) — `PASS: 0 BLOCKED: 7`,
  `CHANGED: 0`, `UNCHANGED: 7`, `READINESS-CHAIN: PRESENT-L1-L5`,
  G3 still blocked on `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`
  (was ABSENT at STATUS17 freeze).
  `RELEASE13-AUDIT.md` PRESENT (22249 B) — `PASS: 0 BLOCKED: 7` carried.
  `HEALTH26-AUDIT.md` PRESENT (11450 B, committed in `05e684c`).
  `GUIDE38-AUDIT.md` PRESENT — PITGATE1 GO/STOP in `TEST-GUIDE.md`
  lines 522-526 (committed, §above).
  `SHAFIX45-AUDIT.md` PRESENT (4427 B) — census 202:
  `Census total: 202 lines`, per-file 84/17/84/7/10, `SAFE-CONSISTENT: 202`,
  `AMBIGUOUS: 0`, `CONTRADICTION: 0`; committed in `240ce00` (carried).
  `PITGATE1-AUDIT.md` PRESENT (14267 B) — pre-flash spec only.
  `acpi/HANGSYNTH16-AUDIT.md` PRESENT (34669 B, now committed in `05e684c`).
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS17 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).
  `scripts/test-status17.py` PRESENT (10860 B, now committed in HEAD).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS17 § rule carried). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). The discriminators need a verbatim whole-screen
   photo no host audit can supply; PITGATE1 §1.2 step 10 is the spec step
   that would produce it (photograph at freeze, fill `PHOTO-INTAKE.md`,
   send photo + form + exact host outputs) — step spec'd, not done.
   RELEASE13/RELEASE14 G1/G4 remain `BLOCKED-SNAPSHOT`; HANGSYNTH17 §3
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
   ABSENT at snapshot (`WEBPIT1-AUDIT.md` ABSENT, logs count 0):
   HANGSYNTH17 D17-02 `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN` — absent
   audit is no exact-device source and closes nothing; oversize UNKNOWN
   stays open. `PITGATE1-AUDIT.md` PRESENT and its GO/STOP table in
   `TEST-GUIDE.md` lines 522-526 committed in HEAD (same blob
   `40e838ae`, §Git; `BOOT_bytes = parsed_int × F`, unknown → STOP all,
   `< 1564672` → `PIT-BOOT-OVERSIZE`, `≥ 1564672` → size-GO only GO*) —
   spec landed, census 202 (SHAFIX45, carried), no PIT dump landed,
   gate unchanged. No PIT/BOOT token invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS17 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS18 live tokens
agree on L1-L4 and L5 (HANGSYNTH17 `READINESS-CHAIN: PASS-L5` PRESENT,
RELEASE13/RELEASE14 release form carried). No fetch, no build
this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS17): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH16-AUDIT.md` PRESENT and `acpi/HANGSYNTH17-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE13/RELEASE14 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS17,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH17, unchanged) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE13/RELEASE14, carried).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS17 live `8548110336`, margin `+1106190336`;
  STATUS16 live `8564023296`, margin `+1122103296`;
  STATUS15 live `8928215040`, margin `+1486295040`;
  STATUS14 live `8938098688`, margin `+1496178688`.
- Live at STATUS18 inventory: `DF_FREE 8911831040`, margin
  `+1469911040` vs gate `7441920000` at 01:54:56 snapshot
  (inventory log). Trend vs STATUS17: `8911831040-8548110336=363720704`
  free increase, margin `+363720704` vs STATUS17. Volatile across
  concurrent lanes (PUSH94 + HEAD bundle landed, sibling audits in
  window; snapshot value frozen above, not re-asserted live); no
  STATUS18 consumption claimed, no gate verdict rested on a single reading.
- DISKGROWTH1 sibling (growth source): `DISKGROWTH1-AUDIT.md` ABSENT
  at snapshot — DISKGROWTH1 not landed, so no margin-watch token folded
  this lane (`no margin-watch token folded`, DISKGROWTH1 ABSENT).
  Only evidence at freeze: `logs/phase-diskgrowth1-probe.log` PRESENT
  (9826 B, mtime 01:54:29) with `DF_FREE_NOW 8914292736` at probe start
  01:53:59, `DF_FREE_END 8912592896`, and one recent-scan hit
  `RECENT_HIT size=1677721600 path=out/a71-winpe.img` (mtime
  2026-12-11T21:18:51, pre-STATUS17) — source unattributed at this
  snapshot; HANGSYNTH17 D17-01 likewise `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY`
  (disk = build capacity only, no PIT effect). A DISKGROWTH1 landing
  after 01:54:56 is a successor-lane recheck, not folded here.

## Release gates (RELEASE14 present)

`PASS: 0 BLOCKED: 7` token-checked live in `RELEASE14-AUDIT.md` PRESENT
(RELEASE14 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`;
`CHANGED: 0`, `UNCHANGED: 7`). FD12BUILD `BUILD PASS` closes
build-chain L5 only; it is not a release-gate PASS (C11). PUSH94
committed/pushed the `5e6dd26` 10-file bundle and HEAD `05e684c`
committed the 12-file bundle — no gate verdict folded by this lane
beyond HEAD/disk state (C1/C7). No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status18.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `05e684c` + full SHA as found, parent/start token `5e6dd26`
  + full SHA `5e6dd2632961290f9612cbd513736c1de51dea1e`, `240ce000` + full SHA
  `240ce0004e26efe61e7883767b38ca3c11e7f55e` (STATUS17 HEAD carried, PUSH93 commit),
  `f64ad2cf` + full SHA, PUSH94 commit `5e6dd2632961290f9612cbd513736c1de51dea1e`
  landed token, TEST-GUIDE@HEAD committed token + same blob `40e838ae…`,
  census tokens `202` / `Census total: 202 lines` /
  `SAFE-CONSISTENT: 202` / per-file 84/17/84/7/10, tag target full,
  `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8911831040` / `1469911040` / `363720704` / `8548110336` / `1106190336` /
  `8564023296` / `1122103296` / `8928215040` / `1486295040` /
  `8938098688` / `1496178688` / `7441920000`, DISKGROWTH1 probe tokens
  `8914292736` / `8912592896` / `1677721600`, `no margin-watch token folded`,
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
  `Mu-a71-boot12-fd12.img` PRESENT token,
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE14-AUDIT.md` PRESENT,
  `DISKGROWTH1-AUDIT.md` ABSENT, `WEBPIT1-AUDIT.md` ABSENT,
  `WEBPIT1-IN-FLIGHT-OVERSIZE-UNKNOWN-OPEN`,
  `DISKGROWTH1-ABSENT-IN-FLIGHT-BUILD-CAPACITY-ONLY`,
  `40e838ae56b27316456a81f3c0cc98d0a494d592`,
  `TEST-GUIDE@HEAD`,
  `acpi/HANGSYNTH17-AUDIT.md` PRESENT, `acpi/HANGSYNTH16-AUDIT.md` PRESENT,
  `PUSH94-AUDIT.md` PRESENT at snapshot, `5e6dd26` landed token,
  `GUIDE38-AUDIT.md` PRESENT (TEST-GUIDE fold committed in HEAD),
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `SHAFIX45-AUDIT.md` PRESENT (census 202),
  `PITGATE1-AUDIT.md` PRESENT (spec landed),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`, `STATUS17-AUDIT.md` PRESENT,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  snapshot time `2026-12-12T01:54:56`), named-source tokens per source file
  (STATUS17, PUSH94, RELEASE14, HANGSYNTH17, GUIDE38, SHAFIX45, PITGATE1,
  TEST-GUIDE gate, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named
  source (oversize ⇒ size recorded + skip-with-token, token check skipped).
  Live: feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote/TEST-GUIDE@HEAD printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status18/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status18/` removed at lane end, verified absent.
  Logs: `logs/phase-status18-*.log`.
  Deliverables only: `STATUS18-AUDIT.md`, `scripts/test-status18.py`,
  `logs/phase-status18-*.log`.
