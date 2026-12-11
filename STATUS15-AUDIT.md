# STATUS15-AUDIT — status delta since STATUS14 (report only)

Lane STATUS15. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status15/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log -1` / `ls-remote` / `tag` / `remote` / `show --stat`) only.
Logs: `logs/phase-status15-*.log`. Harness: `scripts/test-status15.py`.

Inventory snapshot `logs/phase-status15-inventory.log`, snapshot
2026-12-12T01:50:59+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
PUSH92 commit `f64ad2cf` (§Git); `PITGATE1-AUDIT.md` PRESENT at snapshot
(14267 B, mtime 01:47:50 — pre-flash spec landed in HEAD, spec only —
no PIT gate passed, §Git); `GUIDE38-AUDIT.md` PRESENT at snapshot
(3510 B, mtime 01:50:11 — PITGATE1 GO/STOP decision table folded into
`TEST-GUIDE.md` working tree lines 522-526, token present §Git, but
excluded from PUSH92 commit `f64ad2cf`, uncommitted at freeze);
`acpi/HANGSYNTH16-AUDIT.md` PRESENT at snapshot (33873 B, mtime 01:50:49);
`PUSH92-AUDIT.md` PRESENT at snapshot (5010 B, mtime 01:50:59 — PUSH92
commit record for HEAD itself, no gate verdict folded);
`PUSH91-AUDIT.md` PRESENT (4965 B).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS14 claim → current evidence token → verdict)

| # | STATUS14 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `84870d9`, full `84870d99ac404bcda847639cff7d57cdd74061c6`, parent `3e27fd582091cb146f951722faacf58194908477` (`STATUS14-AUDIT.md` C1) | HEAD short `f64ad2c`, full `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`; parent `0953a546e20ed4baebbedf989f2e6b5441884bfb` (start token `0953a546`, PUSH91 commit), its parent `84870d99ac404bcda847639cff7d57cdd74061c6` (start token `84870d99`, STATUS14 HEAD `84870d9`); subject `work: shafix44 status12 fix, pitgate1 spec, tmpimage6, health23, status14, push91 record` (inventory log HEAD_LOG1) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS14-AUDIT.md` C2) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS14 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS14-AUDIT.md` C3) | `git ls-remote origin HEAD = f64ad2cf3942f5dcb5a7256470c5e753de25d4d5 HEAD` == local HEAD at snapshot (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS14-AUDIT.md` C4) | Still outstanding in named sources read: HANGSYNTH16 PRESENT states photo discriminators as form fields only (§3c, no photo text, `no device photo evidence`); PITGATE1 PRESENT photo step is a spec step (§1.2 step 10), not a photo; RELEASE12 PRESENT G1/G4 `BLOCKED-SNAPSHOT` (no photo received/transcribed). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS14-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS14; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS14-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8938098688` margin `+1496178688` vs gate `7441920000` (`STATUS14-AUDIT.md` C7) | STATUS15 live `8928215040` margin `+1486295040` at 01:50:59 snapshot (inventory log; §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS14-AUDIT.md` C8) | Gate still GATED, no flash verdict in named sources: `PITGATE1-AUDIT.md` PRESENT in HEAD (14267 B — pre-flash PIT-size gate/spec: GO requires fresh same-session detect+print-pit rc0+pit-parse rc0+stated conversion, every other state STOP; no PIT dump landed); gate spec now also in `TEST-GUIDE.md` working tree (§Git GUIDE38 fold, lines 522-526 token present, excluded from `f64ad2cf`); HANGSYNTH16 D16-01 `PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE` (spec only, flashes nothing); RELEASE12 PRESENT G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT gate token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS14-AUDIT.md` C9) | No contradicting evidence in named sources read; HANGSYNTH16/PITGATE1/GUIDE38/RELEASE12 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS14-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: `RELEASE12-AUDIT.md` PRESENT but `PASS: 0 BLOCKED: 7` with G1/G4 device-snapshot blocked and G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) — that is a release-gate verdict, not a FLASHDRY G1–G3 closure; HANGSYNTH16/PITGATE1/GUIDE38 record no FLASHDRY G1–G3 closure (GUIDE38 adds only the PITGATE1 decision lines after G3) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS14-AUDIT.md` C11) | Same counts now directly in `RELEASE12-AUDIT.md` PRESENT: `PASS: 0 BLOCKED: 7`, `CHANGED: 0` `UNCHANGED: 7` (RELEASE12's own gate delta), `BLOCKER-REFINED: 2`; tag still `v0.1.0-alpha` only; G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (not a PASS). FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS14-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS14 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS14 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH15 (`STATUS14-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH15 PRESENT and HANGSYNTH16 PRESENT, and, in the distinct release form, `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE12 PRESENT (§Build-chain). PASS-L5 label formalizes STATUS14's PASS state; no link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS14. L5 PASS-BUILD
(STATUS14) stands; HANGSYNTH16 (PRESENT) labels the same state
`READINESS-CHAIN: PASS-L5`, RELEASE12 (PRESENT) labels its release-form
chain `READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, RELEASE12 does not promote it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS14 snapshot (01:48:25): PUSH91 commit
`0953a546` landed (parent of HEAD, subject §Git) and PUSH92 commit
`f64ad2cf` landed on top of it (12-file bundle since `0953a546`:
SHAFIX44/STATUS12 fix, PITGATE1, TMPIMAGE6, HEALTH23, STATUS14, PUSH91
record; `git show --stat` HEAD 12 files, `PUSH92-AUDIT.md` PRESENT
§Git) so HEAD advanced `84870d9` -> `0953a546` -> `f64ad2cf` (parent
chain §Git); `PITGATE1-AUDIT.md` PRESENT at STATUS14 snapshot →
PRESENT committed in `f64ad2cf` (14267 B, spec only, verdict unchanged
GATED, §Device-gate) and its GO/STOP table now folded into
`TEST-GUIDE.md` working tree by GUIDE38 (lines 522-526, uncommitted,
excluded from `f64ad2cf` per PUSH92 §Exclusions — gate spec in
TEST-GUIDE is worktree state at freeze, not HEAD state);
`acpi/HANGSYNTH15-AUDIT.md` PRESENT → `acpi/HANGSYNTH16-AUDIT.md`
PRESENT (33873 B at freeze; `DELTA-ROWS: 2`, D16-01 PITGATE1 decision
table folded into DEVICE-GATE, D16-02 STATUS14 absent-at-its-snapshot
state-only; `READINESS-CHAIN: PASS-L5` unchanged, boot-cause NONE
every row); `GUIDE38-AUDIT.md` ABSENT at STATUS14 snapshot → PRESENT
at STATUS15 snapshot (3510 B, TEST-GUIDE-only fold, BISECT unchanged);
`PUSH92-AUDIT.md` ABSENT at STATUS14 snapshot → PRESENT at STATUS15
snapshot (5010 B, commit+push record for HEAD itself).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `f64ad2c`; HEAD full
  `f64ad2cf3942f5dcb5a7256470c5e753de25d4d5` (inventory log), parent
  `0953a546e20ed4baebbedf989f2e6b5441884bfb` (start token `0953a546`,
  PUSH91 commit `0953a546e20ed4baebbedf989f2e6b5441884bfb`),
  whose parent is `84870d99ac404bcda847639cff7d57cdd74061c6` (STATUS14
  HEAD `84870d9`, start token `84870d99`).
  HEAD subject at freeze:
  `work: shafix44 status12 fix, pitgate1 spec, tmpimage6, health23, status14, push91 record`.
  STATUS14 headline HEAD was
  `84870d99ac404bcda847639cff7d57cdd74061c6` (parent `3e27fd58`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA (inventory log).
- PUSH92 commit at snapshot: `git show --stat HEAD` = 12 files,
  2066 insertions(+) (`HEALTH23-AUDIT.md`, `PITGATE1-AUDIT.md`,
  `PUSH91-AUDIT.md`, `SHAFIX44-AUDIT.md`, `STATUS14-AUDIT.md`,
  `TMPIMAGE6-AUDIT.md`, `scripts/test-health23.py`,
  `scripts/test-pitgate1.py`, `scripts/test-push91.py`,
  `scripts/test-status12.py`, `scripts/test-status14.py`,
  `scripts/test-tmpimage6.py`); `logs/phase-push92-*.log` count 7
  by name at snapshot (pre/staged/commit/push/harness/seed, inventory
  log). PUSH92 is the `f64ad2cf` commit itself (`0953a54..f64ad2c`).
- TEST-GUIDE gate fold (GUIDE38, snapshot-or-absent): `GUIDE38-AUDIT.md`
  PRESENT (3510 B, mtime 01:50:11); `TEST-GUIDE.md` gate-table token
  PRESENT at snapshot — `BOOT_bytes = parsed_int × F` line 522,
  `BOOT_bytes` unknown → STOP all line 523, `PIT-BOOT-OVERSIZE` line 524,
  `BOOT_bytes ≥ 1564672` → size-GO only (GO*) line 525,
  `GO* alone never unlocks a branch` line 526 (inventory log TG tokens
  count=1 each). Fold is working-tree only at freeze: PUSH92 excluded
  GUIDE38 pair + `TEST-GUIDE.md` from `f64ad2cf` (PUSH92 §Exclusions,
  editing in flight — PUSH93); git status at snapshot shows
  `TEST-GUIDE.md` modified, `GUIDE38-AUDIT.md` untracked. Gate spec now
  in TEST-GUIDE if GUIDE38 landed — landed on disk, not in HEAD.
- Sibling snapshot states (snapshot 01:50:59):
  `STATUS14-AUDIT.md` PRESENT — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD `84870d99ac404bcda847639cff7d57cdd74061c6`.
  `PITGATE1-AUDIT.md` PRESENT (14267 B, mtime 01:47:50, committed in
  `f64ad2cf`) — pre-flash spec LANDED (answers STATUS14's spec-landed
  token): pre-flash PIT-size gate + device-session sequence SPEC
  (static only, flashes nothing; GO requires fresh same-session detect +
  print-pit rc0 + pit-parse rc0 + stated unit→bytes conversion with
  `BOOT_bytes = parsed_int × F`, every other state STOP) — spec state
  only, no PIT dump/gate verdict folded.
  `GUIDE38-AUDIT.md` PRESENT — PITGATE1 GO/STOP decision table folded
  into `TEST-GUIDE.md` only (5 lines, ≤8 cap; unknowns → STOP all,
  `< 1564672` → STOP oversize class, `≥ 1564672` → size-GO only GO*);
  harness `scripts/test-guide38.py` PRESENT (4619 B); BISECT unchanged.
  `acpi/HANGSYNTH16-AUDIT.md` PRESENT — `READINESS-CHAIN: PASS-L5`
  as found, L1..L5 PASS (§2), `## 3. DEVICE-GATE` sourced quotes
  (§3a PITGATE1 §1.1 arithmetic, §3b per-candidate thresholds, §3c photo
  discriminators), D16-01 `PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE`,
  D16-02 `STATUS14-ABSENT-STATE-ONLY` (at its 01:49:00 snapshot), `DELTA-ROWS: 2`.
  `acpi/HANGSYNTH15-AUDIT.md` PRESENT — superseded sibling, PASS-L5 carried.
  `RELEASE12-AUDIT.md` PRESENT — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`
  (distinct release form), G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`.
  `PUSH92-AUDIT.md` PRESENT at snapshot (5010 B, mtime 01:50:59):
  PUSH92 commit+push 12-file bundle since `0953a546`
  (`f64ad2cf3942f5dcb5a7256470c5e753de25d4d5`); GUIDE38/TEST-GUIDE/
  STATUS15/HANGSYNTH16 explicitly excluded from that commit.
  `PUSH91-AUDIT.md` PRESENT — `0953a546` is HEAD's parent at freeze (§Git above).
  `TRIAGE2-AUDIT.md` PRESENT — carried sibling, no chain/gate verdict folded there.
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS14 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS14/HANGSYNTH16 §3 rule). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). `PHOTO-INTAKE.md` §§1–5 fields are blank;
   the discriminators in HANGSYNTH16 §3c (`MemoryBaseAddress=` line,
   1-line vs ~47-line `Exception at`, last line verbatim) need a
   verbatim whole-screen photo no host audit can supply. RELEASE12
   G1/G4 remain `BLOCKED-SNAPSHOT`.
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `NEGATIVE-absent — no usable PIT dump on host`).
   Contract (HANGSYNTH16 §3a): pit-parse absent/unreadable =
   `BOOT-SIZE-NOT-FOUND`, exit 2; require same-session print-pit
   rc 0 with `--- Entry #` lines before pit-parse. BOOT block count
   UNKNOWN, margin uncomputable; every 1564672 B candidate
   (r09rev, boot12-fd12) is oversize vs the 1533952 B boot10 token
   by +30720 B, fit NOT claimed. Flash additionally needs explicit
   go-ahead + pit-parse BOOT size ≥ img size (BISECT 3-FD12 row,
   GUIDE37 APPLIED wording). `PITGATE1-AUDIT.md` PRESENT in HEAD and
   its GO/STOP table now in `TEST-GUIDE.md` lines 522-526 (GUIDE38
   working-tree fold, §Git) as a pre-flash spec only
   (`BOOT_bytes = parsed_int × F`) — spec landed in two places, no PIT
   dump landed, gate unchanged. No PIT/BOOT token invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS14 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS15 live tokens
agree on L1-L4 and L5, HANGSYNTH16 PRESENT labels the chain
`READINESS-CHAIN: PASS-L5` as found (L1..L5 PASS), RELEASE12 PRESENT
labels its release-form chain `READINESS-CHAIN: PRESENT-L1-L5`.
No fetch, no build this lane. L5 PASS rests on the landed FD12BUILD audit tokens quoted
below, not on img presence alone (PASS only on landed-audit tokens);
`out/` img names are listdir names only (no img hashing this lane).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live at snapshot: islink=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784 (inventory log) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes at snapshot, inventory): `FfsInfStatement.py` 56034 B, `Section.py` 6664 B. Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS14): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH15-AUDIT.md` PRESENT and `acpi/HANGSYNTH16-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE12 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS14,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH16) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE12).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS14 live `8938098688`, margin `+1496178688`;
  STATUS13 live `8946335744`, margin `+1504415744`.
- Live at STATUS15 inventory: `DF_FREE 8928215040`, margin
  `+1486295040` vs gate `7441920000` at 01:50:59 snapshot
  (inventory log). Volatile across concurrent lanes (HEAD/sibling
  audits landed in the snapshot window); no STATUS15 consumption
  claimed, no gate verdict rested on a single reading.

## Release gates (RELEASE12 present)

`PASS: 0 BLOCKED: 7` now directly in `RELEASE12-AUDIT.md` PRESENT
(RELEASE12 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`).
FD12BUILD `BUILD PASS` closes build-chain L5 only; it is not a
release-gate PASS (C11). PUSH92 committed/pushed the `f64ad2cf`
12-file bundle — no gate verdict folded by this lane. No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status15.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `f64ad2c` + full SHA as found, parent/start token `0953a546`
  + full SHA, `84870d9` + full SHA, STATUS14 HEAD carried,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8928215040` / `1486295040` / `8938098688` / `1496178688` /
  `8946335744` / `1504415744` / `7441920000`, feed tokens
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
  `FD12BUILD-AUDIT.md` PRESENT, `RELEASE12-AUDIT.md` PRESENT,
  `acpi/HANGSYNTH16-AUDIT.md` PRESENT, `acpi/HANGSYNTH15-AUDIT.md` PRESENT,
  `PUSH91-AUDIT.md` PRESENT, `PUSH92-AUDIT.md` PRESENT at snapshot,
  `GUIDE38-AUDIT.md` PRESENT (TEST-GUIDE fold landed on disk),
  `TEST-GUIDE.md` gate-table token present (`BOOT_bytes = parsed_int × F`),
  `PITGATE1-AUDIT.md` PRESENT (spec landed),
  `PITGATE1-DECISION-TABLE-FOLDED-INTO-DEVICE-GATE`, `DELTA-ROWS: 2`,
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`, `STATUS14-AUDIT.md` PRESENT,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  snapshot time `2026-12-12T01:50:59`), named-source tokens per source file
  (STATUS14, RELEASE12, HANGSYNTH16, PUSH92, GUIDE38, TEST-GUIDE gate,
  PITGATE1, FD12BUILD, PIT-AUDIT) and the ≤200KB size guard per named source (oversize
  ⇒ size recorded + skip-with-token, token check skipped). Live:
  feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  TEST-GUIDE gate token, sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status15/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status15/` removed at lane end, verified absent.
  Logs: `logs/phase-status15-*.log`.
  Deliverables only: `STATUS15-AUDIT.md`, `scripts/test-status15.py`,
  `logs/phase-status15-*.log`.
