# STATUS14-AUDIT — status delta since STATUS13 (report only)

Lane STATUS14. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status14/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log -1` / `ls-remote` / `tag` / `remote` / `show --stat`) only.
Logs: `logs/phase-status14-*.log`. Harness: `scripts/test-status14.py`.

Inventory snapshot `logs/phase-status14-inventory.log`, snapshot
2026-12-12T01:48:25+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
PUSH90 commit `84870d99` (§Git); `PITGATE1-AUDIT.md` PRESENT at snapshot
(pre-flash spec landed, spec only — no PIT gate passed, §Git);
`acpi/HANGSYNTH15-AUDIT.md` PRESENT; `TRIAGE2-AUDIT.md` PRESENT;
`PUSH89-AUDIT.md` PRESENT; `PUSH90-AUDIT.md` ABSENT at the 01:48:25
inventory snapshot (no audit file, no PUSH90 root name, despite PUSH90
commit `84870d99` landed+pushed and `logs/phase-push90-*.log` count 8
by name at snapshot), PRESENT at harness recheck (5105 B, mtime
01:48:28 — PUSH90 commit record only, no gate verdict folded). Recheck
state is stated as recheck-only below and never back-dated.

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS13 claim → current evidence token → verdict)

| # | STATUS13 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `f50df08`, full `f50df086f2993c50c8ab26fca62e0d833c62973a`, parent `400e40c29dd01aea86f4e4f0d278031dfb25dc23` (`STATUS13-AUDIT.md` C1) | HEAD short `84870d9`, full `84870d99ac404bcda847639cff7d57cdd74061c6`; parent `3e27fd582091cb146f951722faacf58194908477` (start token `3e27fd58`, PUSH89 commit), its parent `f50df086f2993c50c8ab26fca62e0d833c62973a` (start token `f50df086`, STATUS13 HEAD `f50df08`); subject `work: triage2 harness dispositions, health21, assets8 chain-pass snapshot, push89 record` (inventory log HEAD_LOG1) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS13-AUDIT.md` C2) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS13 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS13-AUDIT.md` C3) | `git ls-remote origin HEAD = 84870d99ac404bcda847639cff7d57cdd74061c6 HEAD` == local HEAD at snapshot (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS13-AUDIT.md` C4) | Still outstanding in named sources read: HANGSYNTH15 PRESENT states photo discriminators as form fields only (§3c, no photo text, `no device photo evidence`); TRIAGE2 PRESENT is harness triage only; PITGATE1 PRESENT photo step is a spec step (§1.2 step 10), not a photo; RELEASE12 PRESENT G1/G4 `BLOCKED-SNAPSHOT` (no photo received/transcribed). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS13-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS13; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS13-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8946335744` margin `+1504415744` vs gate `7441920000` (`STATUS13-AUDIT.md` C7) | STATUS14 live `8938098688` margin `+1496178688` at 01:48:25 snapshot (inventory log; §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS13-AUDIT.md` C8) | Gate still GATED, no flash verdict in named sources: `PITGATE1-AUDIT.md` PRESENT at snapshot (14267 B, mtime 01:47:50 — pre-flash PIT-size gate/spec landed: GO requires fresh same-session detect+print-pit rc0+pit-parse rc0+stated conversion, every other state STOP; no PIT dump landed); HANGSYNTH15 D15-03 `PITGATE1-SPEC-LANDED-BLOCKER-OPEN` (spec only, flashes nothing); RELEASE12 PRESENT G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); PIT gate token still absent (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS13-AUDIT.md` C9) | No contradicting evidence in named sources read; HANGSYNTH15/PITGATE1/TRIAGE2/RELEASE12 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS13-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: `RELEASE12-AUDIT.md` PRESENT but `PASS: 0 BLOCKED: 7` with G1/G4 device-snapshot blocked and G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) — that is a release-gate verdict, not a FLASHDRY G1–G3 closure; TRIAGE2/HANGSYNTH15/PITGATE1 record no FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS13-AUDIT.md` C11) | Same counts now directly in `RELEASE12-AUDIT.md` PRESENT: `PASS: 0 BLOCKED: 7`, `CHANGED: 0` `UNCHANGED: 7` (RELEASE12's own gate delta), `BLOCKER-REFINED: 2`; tag still `v0.1.0-alpha` only; G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (not a PASS). FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS13-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS13 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS13 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH14 (`STATUS13-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH14 PRESENT and HANGSYNTH15 PRESENT, and, in the distinct release form, `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE12 PRESENT (§Build-chain). PASS-L5 label formalizes STATUS13's PASS state; no link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS13. L5 PASS-BUILD
(STATUS13) stands; HANGSYNTH15 (PRESENT) labels the same state
`READINESS-CHAIN: PASS-L5`, RELEASE12 (PRESENT) labels its release-form
chain `READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, RELEASE12 does not promote it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS13 snapshot (01:46:28): PUSH89 commit
`3e27fd58` landed (8-file bundle since `f50df086`, `PUSH89-AUDIT.md`
PRESENT §Git) and PUSH90 commit `84870d99` landed on top of it
(10-file bundle since `3e27fd58`: TRIAGE2/HANGSYNTH15-folded harness
dispositions, HEALTH21, ASSETS8, PUSH89 record; `git show --stat` HEAD
10 files, PUSH90 logs present by name) so HEAD advanced
`f50df08` -> `3e27fd58` -> `84870d99` (parent chain §Git);
`PITGATE1-AUDIT.md` ABSENT at STATUS13 inventory snapshot → PRESENT at
STATUS14 snapshot (14267 B, mtime 01:47:50; pre-flash spec landed,
14146 B at STATUS13 recheck grew to freeze size — spec only, verdict
unchanged GATED, §Device-gate);
`acpi/HANGSYNTH14-AUDIT.md` PRESENT → `acpi/HANGSYNTH15-AUDIT.md`
PRESENT (28368 B at freeze; `DELTA-ROWS: 3`, D15-01 TRIAGE2
fixed-3/obsolete-4, D15-02 SHAFIX42, D15-03 PITGATE1 spec-landed;
`READINESS-CHAIN: PASS-L5` unchanged, boot-cause NONE every row);
`TRIAGE2-AUDIT.md` PRESENT → PRESENT committed in `84870d99`
(8618 B, harness triage/fixes only, no chain/gate flip; obsolete set
exact 4 below); `PUSH90-AUDIT.md` ABSENT at snapshot → state at
recheck (commit+logs present at snapshot, audit file not yet landed
at freeze — see §Git recheck line).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `84870d9`; HEAD full
  `84870d99ac404bcda847639cff7d57cdd74061c6` (inventory log), parent
  `3e27fd582091cb146f951722faacf58194908477` (start token `3e27fd58`,
  PUSH89 commit `3e27fd582091cb146f951722faacf58194908477`),
  whose parent is `f50df086f2993c50c8ab26fca62e0d833c62973a` (STATUS13
  HEAD `f50df08`, start token `f50df086`).
  HEAD subject at freeze:
  `work: triage2 harness dispositions, health21, assets8 chain-pass snapshot, push89 record`.
  STATUS13 headline HEAD was
  `f50df086f2993c50c8ab26fca62e0d833c62973a` (parent `400e40c2`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA (inventory log).
- PUSH90 commit at snapshot: `git show --stat HEAD` = 10 files,
  947 insertions(+), 8 deletions(-) (`ASSETS8-AUDIT.md`,
  `HEALTH21-AUDIT.md`, `PUSH89-AUDIT.md`, `TRIAGE2-AUDIT.md`,
  `scripts/test-assets8.py`, `scripts/test-guide34.py`,
  `scripts/test-guide36.py`, `scripts/test-health21.py`,
  `scripts/test-photoform4.py`, `scripts/test-push89.py`);
  `logs/phase-push90-*.log` count 8 at snapshot (pre/staged/commit/
  push/harness/seed/cleanup, inventory log), `scripts/test-push90.py`
  PRESENT at snapshot. PUSH90 is the `84870d99` commit itself.
- Sibling snapshot states (snapshot 01:48:25):
  `STATUS13-AUDIT.md` PRESENT — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD `f50df086f2993c50c8ab26fca62e0d833c62973a`.
  `PITGATE1-AUDIT.md` PRESENT at snapshot (14267 B, mtime 01:47:50) —
  pre-flash spec LANDED (answers STATUS13's absent-at-snapshot token):
  pre-flash PIT-size gate + device-session sequence SPEC (static only,
  flashes nothing; GO requires fresh same-session detect + print-pit
  rc0 + pit-parse rc0 + stated unit→bytes conversion with
  `BOOT_bytes = parsed_int × F`, every other state STOP) — spec state
  only, no PIT dump/gate verdict folded. Supersedes STATUS13's
  PITGATE1 ABSENT-at-inventory token.
  `TRIAGE2-AUDIT.md` PRESENT — pending-flip harness triage post
  GUIDE36/37 (fixed exact 3 `scripts/test-guide36.py`,
  `scripts/test-guide34.py`, `scripts/test-photoform4.py`; obsolete
  exact 4 `scripts/test-guide35.py`, `scripts/test-outcome4.py`,
  `scripts/test-specx2.py`, `scripts/test-guide33.py`,
  `OBSOLETE-BY-DESIGN` FAIL-by-design); no chain/gate verdict folded there.
  `acpi/HANGSYNTH15-AUDIT.md` PRESENT — `READINESS-CHAIN: PASS-L5`
  as found, L1..L5 PASS (§2), `## 3. DEVICE-GATE` sourced quotes
  (§3a PIT exit-2 contract, §3b oversize, §3c photo discriminators),
  D15-03 `PITGATE1-SPEC-LANDED-BLOCKER-OPEN`.
  `acpi/HANGSYNTH14-AUDIT.md` PRESENT — superseded sibling, PASS-L5 carried.
  `RELEASE12-AUDIT.md` PRESENT — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`
  (distinct release form), G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`.
  `PUSH90-AUDIT.md` ABSENT at the 01:48:25 inventory snapshot — no
  audit file, root PUSH90 names `[]` (inventory log), despite commit
  `84870d99` + 8 `logs/phase-push90-*.log` + `scripts/test-push90.py`
  PRESENT (above); `PUSH90-AUDIT.md` PRESENT at harness recheck (5105 B, mtime 01:48:28):
  PUSH90 commit+push 10-file bundle record since `3e27fd58`
  (`84870d99ac404bcda847639cff7d57cdd74061c6`) — recheck state only,
  not folded into the frozen snapshot counts above.
  `PUSH89-AUDIT.md` PRESENT — commit+push 8-file bundle since
  `f50df086` (`3e27fd582091cb146f951722faacf58194908477`, PUSH89 commit,
  start token `3e27fd58`); `scripts/test-push89.py` PRESENT by its audit.
  `3e27fd58` is HEAD's parent at freeze (§Git above).
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS13 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS13/HANGSYNTH15 §3 rule). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). `PHOTO-INTAKE.md` §§1–5 fields are blank;
   the discriminators in HANGSYNTH15 §3c (`MemoryBaseAddress=` line,
   1-line vs ~47-line `Exception at`, last line verbatim) need a
   verbatim whole-screen photo no host audit can supply. RELEASE12
   G1/G4 remain `BLOCKED-SNAPSHOT`.
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `NEGATIVE-absent — no usable PIT dump on host`).
   Contract (HANGSYNTH15 §3a): pit-parse absent/unreadable =
   `BOOT-SIZE-NOT-FOUND`, exit 2; require same-session print-pit
   rc 0 with `--- Entry #` lines before pit-parse. BOOT block count
   UNKNOWN, margin uncomputable; every 1564672 B candidate
   (r09rev, boot12-fd12) is oversize vs the 1533952 B boot10 token
   by +30720 B, fit NOT claimed. Flash additionally needs explicit
   go-ahead + pit-parse BOOT size ≥ img size (BISECT 3-FD12 row,
   GUIDE37 APPLIED wording). `PITGATE1-AUDIT.md` PRESENT at snapshot
   as a pre-flash spec only (GO/STOP sequence above,
   `BOOT_bytes = parsed_int × F`) — spec landed, no PIT dump landed,
   gate unchanged. No PIT/BOOT token invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS13 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS14 live tokens
agree on L1-L4 and L5, HANGSYNTH15 PRESENT labels the chain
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
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS13): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH14-AUDIT.md` PRESENT and `acpi/HANGSYNTH15-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE12 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS13,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH15) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE12).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS13 live `8946335744`, margin `+1504415744`;
  STATUS12 live `8954261504`, margin `+1512341504`.
- Live at STATUS14 inventory: `DF_FREE 8938098688`, margin
  `+1496178688` vs gate `7441920000` at 01:48:25 snapshot
  (inventory log). Volatile across concurrent lanes (HEAD/sibling
  audits landed in the snapshot window); no STATUS14 consumption
  claimed, no gate verdict rested on a single reading.

## Release gates (RELEASE12 present)

`PASS: 0 BLOCKED: 7` now directly in `RELEASE12-AUDIT.md` PRESENT
(RELEASE12 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`).
FD12BUILD `BUILD PASS` closes build-chain L5 only; it is not a
release-gate PASS (C11). PUSH90 committed/pushed the `84870d99`
10-file bundle — no gate verdict folded by this lane. No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status14.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `84870d9` + full SHA as found, parent/start token `3e27fd58`
  + full SHA, `f50df08` + full SHA, STATUS13 HEAD carried,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8938098688` / `1496178688` / `8946335744` / `1504415744` /
  `8954261504` / `1512341504` / `7441920000`, feed tokens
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
  `TRIAGE2-AUDIT.md` PRESENT, `acpi/HANGSYNTH15-AUDIT.md` PRESENT,
  `PUSH89-AUDIT.md` PRESENT, `PUSH90-AUDIT.md` ABSENT at snapshot,
  `PITGATE1-AUDIT.md` PRESENT at snapshot (spec landed),
  `PITGATE1-SPEC-LANDED-BLOCKER-OPEN`,
  `OBSOLETE-BY-DESIGN` + obsolete set `test-guide35.py` /
  `test-outcome4.py` / `test-specx2.py` / `test-guide33.py`,
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`, `STATUS13-AUDIT.md` PRESENT,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  snapshot time `2026-12-12T01:48:25`), named-source tokens per source file
  (STATUS13, RELEASE12, TRIAGE2, HANGSYNTH15, PUSH89, PITGATE1, FD12BUILD,
  PIT-AUDIT) and the ≤200KB size guard per named source (oversize
  ⇒ size recorded + skip-with-token, token check skipped). Live:
  feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote printed via inventory log, not re-asserted live).
  PUSH90 audit presence is snapshot-only in live output for the same
  reason — the frozen ABSENT-at-snapshot claim above is not re-asserted.
- Seed `--seed`: copies this audit to `tmp/phase-status14/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status14/` removed at lane end, verified absent.
  Logs: `logs/phase-status14-*.log`.
  Deliverables only: `STATUS14-AUDIT.md`, `scripts/test-status14.py`,
  `logs/phase-status14-*.log`.
