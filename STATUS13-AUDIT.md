# STATUS13-AUDIT — status delta since STATUS12 (report only)

Lane STATUS13. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits +
live df/listdir/stat tokens). Scratch ONLY `tmp/phase-status13/` (inventory
script + seed copy, removed at end, verified absent). Git read-only
(`rev-parse` / `log -1` / `ls-remote` / `tag` / `remote`) only.
Logs: `logs/phase-status13-*.log`. Harness: `scripts/test-status13.py`.

Inventory snapshot `logs/phase-status13-inventory.log`, snapshot
2026-12-12T01:46:28+02:00 this lane (frozen; values are that snapshot,
not a live claim after it). Concurrent siblings at freeze: HEAD is
PUSH88 commit `f50df086` (§Git); `RELEASE12-AUDIT.md` PRESENT
(`PRESENT-L1-L5`, `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`);
`acpi/HANGSYNTH14-AUDIT.md` PRESENT; `TRIAGE2-AUDIT.md` PRESENT;
`PUSH88-AUDIT.md` PRESENT; `PITGATE1-AUDIT.md` ABSENT at the
01:46:28 inventory snapshot (no audit, no `logs/phase-pitgate1-*.log`
by name, no PITGATE root name), PRESENT at harness recheck (14146 B,
mtime 01:46:55 — pre-flash spec only, no PIT gate passed, §Git).

CLAIMS: 13
CHANGED: 2
UNCHANGED: 11

## Delta table (STATUS12 claim → current evidence token → verdict)

| # | STATUS12 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `400e40c`, full `400e40c29dd01aea86f4e4f0d278031dfb25dc23`, parent `960ecee87b7b72546361a71f92bdba2f47f404a8` (`STATUS12-AUDIT.md` C1) | HEAD short `f50df08`, full `f50df086f2993c50c8ab26fca62e0d833c62973a`; parent `400e40c29dd01aea86f4e4f0d278031dfb25dc23` (start token `400e40c2`, full `400e40c29dd01aea86f4e4f0d278031dfb25dc23`), its parent `960ecee87b7b72546361a71f92bdba2f47f404a8` (inventory log HEAD_LOG1; subject `work: guide37 FD12 fold-in R27, shafix41 release10 fix, hangsynth13 PASS-L5, health20, push87 record`) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS12-AUDIT.md` C2) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (STATUS12 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS12-AUDIT.md` C3) | `git ls-remote origin HEAD = f50df086f2993c50c8ab26fca62e0d833c62973a HEAD` == local HEAD at snapshot (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS12-AUDIT.md` C4) | Still outstanding in named sources read: HANGSYNTH14 PRESENT states photo discriminators as form fields only (§3c, no photo text); TRIAGE2 PRESENT is harness triage only; RELEASE12 PRESENT G1/G4 `BLOCKED-SNAPSHOT` (no photo received/transcribed). No photo/device evidence in any named source | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS12-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried via STATUS12; live symlink feed at snapshot is the same feed, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 2 (`STATUS12-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` islink=True readlink=mu_basecore-89034cbb, feeds count 2 at snapshot, feeds path `/home/signalss/a71/UniXNU/out/feeds` (inventory log) | UNCHANGED |
| C7 | Live disk `8954261504` margin `+1512341504` vs gate `7441920000` (`STATUS12-AUDIT.md` C7) | STATUS13 live `8946335744` margin `+1504415744` at 01:46:28 snapshot (inventory log; §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS12-AUDIT.md` C8) | Gate still GATED, no flash verdict in named sources: `PITGATE1-AUDIT.md` ABSENT at inventory snapshot, PRESENT at recheck (pre-flash PIT-size gate/spec sequence only — GO requires fresh same-session detect+print-pit rc0+pit-parse rc0+stated conversion, every other state STOP; no PIT dump landed); RELEASE12 PRESENT G3 remaining `PIT-BOOT-OVERSIZE` (`BOOT-SIZE-NOT-FOUND`, 1564672 > 1533952); HANGSYNTH14 §3a pit-parse `BOOT-SIZE-NOT-FOUND` exit-2 contract + §3b oversize `1564672` > `1533952` by `+30720`, fit NOT claimed; PIT gate token absent at snapshot (`tmp/phase-flash-pit.txt` size=389 failed Heimdall log, 0 `Entry #` blocks, §Device-gate) — BOOT size UNKNOWN, flash gated separately | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS12-AUDIT.md` C9) | No contradicting evidence in named sources read; HANGSYNTH14/RELEASE12/TRIAGE2/PUSH88 snapshot tokens fold no U-gap reopening | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS12-AUDIT.md` C10) | Still no G1–G3 closure folded in named sources read: `RELEASE12-AUDIT.md` now PRESENT but `PASS: 0 BLOCKED: 7` with G1/G4 device-snapshot blocked and G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (remaining `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`) — that is a release-gate verdict, not a FLASHDRY G1–G3 closure; TRIAGE2/HANGSYNTH14/PUSH88 record no FLASHDRY G1–G3 closure | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS12-AUDIT.md` C11) | Same counts now directly in `RELEASE12-AUDIT.md` PRESENT: `PASS: 0 BLOCKED: 7`, `CHANGED: 0` `UNCHANGED: 7` (RELEASE12's own gate delta), `BLOCKER-REFINED: 2`; tag still `v0.1.0-alpha` only; G3 remaining tokens `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE` (not a PASS). FD12BUILD `BUILD PASS` / chain PASS-L5 are build-chain verdicts, not release-gate counts | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS12-AUDIT.md` C12) | Still latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged (STATUS12 carried + live readlink + GenFw/GenFds sizes this lane). No fetch verdict since STATUS12 | UNCHANGED |
| C13 | Chain L1-L5 PASS: `CHAIN-L5=PASS-BUILD` on FD12BUILD landed-audit tokens, `READINESS-CHAIN: PASS-L5` as found in HANGSYNTH14 (`STATUS12-AUDIT.md` C13/chain) | Chain state unchanged PASS: L4 still `CHAIN-L4=PRESENT-BUILD` (live r09rev lexists=True size=1564672, listdir+stat only). L5 still `CHAIN-L5=PASS-BUILD` (FD12BUILD PRESENT, `BUILD PASS` + `VERIFY_PASS=True` carried; `Mu-a71-boot12-fd12.img` PRESENT size 1564672 B at snapshot, listdir+stat only, no hash this lane), labelled `READINESS-CHAIN: PASS-L5` in HANGSYNTH14 PRESENT and, in the distinct release form, `READINESS-CHAIN: PRESENT-L1-L5` in RELEASE12 PRESENT (§Build-chain). PASS-L5 label formalizes STATUS12's PASS state; no link verdict flipped | UNCHANGED |

Chain delta: no link verdict flipped since STATUS12. L5 PASS-BUILD
(STATUS12) stands; HANGSYNTH14 (PRESENT) labels the same state
`READINESS-CHAIN: PASS-L5`, RELEASE12 (PRESENT) labels its release-form
chain `READINESS-CHAIN: PRESENT-L1-L5` — same FD12BUILD PASS fact,
different gate forms, RELEASE12 does not promote it to G3 PASS.
Carried superseded label `READINESS-CHAIN: BLOCKED-L5` remains superseded.

Sibling delta since STATUS12 snapshot (01:44:16): PUSH88 commit
`f50df086` landed (13-file bundle since `400e40c2`, `PUSH88-AUDIT.md`
PRESENT §Git) and HEAD advanced to `f50df086` (parent `400e40c2`);
`RELEASE12-AUDIT.md` ABSENT → PRESENT (22431 B, `PASS: 0 BLOCKED: 7`,
`PRESENT-L1-L5`, G3 `G2-NOT-LANDED` + `PIT-BOOT-OVERSIZE`);
`TRIAGE2-AUDIT.md` ABSENT → PRESENT (8618 B, harness triage/fixes only,
no chain/gate flip); `acpi/HANGSYNTH14-AUDIT.md` PRESENT → PRESENT
(24858 B at freeze; its own 01:43:13 snapshot ABSENT for GUIDE37/
RELEASE12, 01:44:57 recheck PRESENT — superseded state folded there);
`PITGATE1-AUDIT.md` ABSENT at inventory snapshot → PRESENT at
recheck (14146 B, mtime 01:46:55; pre-flash spec only, verdict
unchanged GATED).

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `f50df08`; HEAD full
  `f50df086f2993c50c8ab26fca62e0d833c62973a` (inventory log), parent
  `400e40c29dd01aea86f4e4f0d278031dfb25dc23` (STATUS12 HEAD `400e40c`,
  PUSH87 commit `400e40c2`),
  whose parent is `960ecee87b7b72546361a71f92bdba2f47f404a8` (start token `960ecee`).
  HEAD subject at freeze:
  `work: guide37 FD12 fold-in R27, shafix41 release10 fix, hangsynth13 PASS-L5, health20, push87 record`.
  STATUS12 headline HEAD was
  `400e40c29dd01aea86f4e4f0d278031dfb25dc23` (parent `960ecee`).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`). Remote `origin` =
  `https://github.com/NoNameBuilder/galaxy-a71-win11arm.git`.
- Remote match at snapshot: `git ls-remote origin HEAD` ==
  local HEAD full SHA (inventory log).
- Sibling snapshot states (snapshot 01:46:28):
  `STATUS12-AUDIT.md` PRESENT — `CLAIMS: 13`, `CHANGED: 2`,
  `UNCHANGED: 11`, `CHAIN-L5=PASS-BUILD`, HEAD `400e40c29dd01aea86f4e4f0d278031dfb25dc23`.
  `RELEASE12-AUDIT.md` PRESENT — `PASS: 0 BLOCKED: 7`, `CHANGED: 0`,
  `UNCHANGED: 7`, `BLOCKER-REFINED: 2`, `READINESS-CHAIN: PRESENT-L1-L5`
  (distinct release form), G3 still blocked on `G2-NOT-LANDED` +
  `PIT-BOOT-OVERSIZE`; supersedes STATUS12's RELEASE12 ABSENT token.
  `acpi/HANGSYNTH14-AUDIT.md` PRESENT — `READINESS-CHAIN: PASS-L5`
  as found, L1..L5 PASS (§2), `## 3. DEVICE-GATE` sourced quotes
  (§3a PIT exit-2 contract, §3b oversize, §3c photo discriminators).
  `TRIAGE2-AUDIT.md` PRESENT — pending-flip harness triage post
  GUIDE36/37 (3 harness fixes, HEAD-at-repro `400e40c29dd01aea86f4e4f0d278031dfb25dc23`);
  no chain/gate verdict folded there.
  `PITGATE1-AUDIT.md` ABSENT at the 01:46:28 inventory snapshot — no
  audit file, no `logs/phase-pitgate1-*.log` by name, root PITGATE
  names `[]` (inventory log); PRESENT at harness recheck (14146 B,
  mtime 01:46:55): pre-flash PIT-size gate + device-session sequence
  SPEC (static only, flashes nothing; GO requires fresh same-session
  detect + print-pit rc0 + pit-parse rc0 + stated unit→bytes
  conversion, every other state STOP) — spec state only, no PIT
  dump/gate verdict folded.
  `PUSH88-AUDIT.md` PRESENT — commit+push 13-file bundle since
  `400e40c2` (`f50df086f2993c50c8ab26fca62e0d833c62973a`, PUSH88 commit);
  `scripts/test-push88.py` PRESENT by its audit; PUSH88 logs present
  by name (inventory log). `f50df086` is HEAD at freeze (§Git above).
  `FD12BUILD-AUDIT.md` PRESENT — unchanged since STATUS12 (`BUILD PASS`,
  `VERIFY_PASS=True`, pack tokens §Build-chain).

## Device-gate (remaining blockers, sourced)

PASS-L5 is build readiness only — **asset only, not a fix**, no device
evidence, no flash this lane (STATUS12/HANGSYNTH14 §3 rule). Remaining
device-gate blockers, both user/device-gated:

1. **Photo outstanding (user/device-gated)** — no photo received/transcribed, outcome
   class unrecorded (C4). `PHOTO-INTAKE.md` §§1–5 fields are blank;
   the discriminators in HANGSYNTH14 §3c (`MemoryBaseAddress=` line,
   1-line vs ~47-line `Exception at`, last line verbatim) need a
   verbatim whole-screen photo no host audit can supply. RELEASE12
   G1/G4 remain `BLOCKED-SNAPSHOT`.
2. **PIT dump absent (BOOT size UNKNOWN) (user/device-gated)** — PIT gate token absent:
   `tmp/phase-flash-pit.txt` lexists=True size=389 B at snapshot
   (inventory log; size token `389`, entry_count=0, 0 `Entry #` blocks), but its content is a failed
   Heimdall log (`ERROR: Protocol initialisation failed!`), 0
   `Entry #` blocks — no usable PIT dump on host
   (`PIT-AUDIT.md` verdict `NEGATIVE-absent — no usable PIT dump on host`).
   Contract (HANGSYNTH14 §3a): pit-parse absent/unreadable =
   `BOOT-SIZE-NOT-FOUND`, exit 2; require same-session print-pit
   rc 0 with `--- Entry #` lines before pit-parse. BOOT block count
   UNKNOWN, margin uncomputable; every 1564672 B candidate
   (r09rev, boot12-fd12) is oversize vs the 1533952 B boot10 token
   by +30720 B, fit NOT claimed. Flash additionally needs explicit
   go-ahead + pit-parse BOOT size ≥ img size (BISECT 3-FD12 row,
   GUIDE37 APPLIED wording). `PITGATE1-AUDIT.md` ABSENT at inventory
   snapshot, PRESENT at recheck as a pre-flash spec only (GO/STOP
   sequence above) — no PIT dump landed, gate unchanged. No PIT/BOOT token invented this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. STATUS12 carried L1-L5
all PRESENT/PASS with `CHAIN-L5=PASS-BUILD`; STATUS13 live tokens
agree on L1-L4 and L5, HANGSYNTH14 PRESENT labels the chain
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
| L4 R09 retry | `CHAIN-L4=PRESENT-BUILD` | `R09FD4-AUDIT.md` PRESENT PASS (carried via STATUS12): FD 3145728 B sha `36a8fc07720956b809b2832f6426d87af631755b707ea7a6ce421eef04f333fa`, descriptor count 87 both methods, Heap 2/1; packed `out/Mu-a71-boot-r09rev.img` 1564672 B sha `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`, embedded FD byte-equal (`byte_equal_to_built=True`). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). BOOT oversize flag noted (1564672 > 1533952, +30720) |
| L5 FD12 build | `CHAIN-L5=PASS-BUILD` | `FD12BUILD-AUDIT.md` PRESENT PASS: `BUILD PASS` rc0 MODE-A symlink feed, full canonical stack ZERO omissions; FD 3145728 B sha256 `853c87cef17bca3aaec0e9a65b028354bd2b01f6b0e0317eceda807fa8bb9dd7`, descriptor count 89 both methods, Heap exact-name 1 + Upper absent, `VERIFY_PASS=True`, STOP-v2 S1/S2/S3 absent; packed `out/Mu-a71-boot12-fd12.img` 1564672 B sha256 `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`, embedded FD byte-equal (`byte_equal_to_built=True`), OVERSIZE FLAG (1564672 > 1533952). Live at snapshot: lexists=True size=1564672 (listdir+stat only, no hash this lane). Also as found in `acpi/HANGSYNTH14-AUDIT.md` PRESENT: `READINESS-CHAIN: PASS-L5`, L5 FD12 PASS on FD sha + desc89 audit tokens only; RELEASE12 PRESENT release-form `READINESS-CHAIN: PRESENT-L1-L5` + `CHAIN-L5-FD12=PRESENT-PASS` as found there |

Chain state: L1 symlink follow, L2 GenFw PRESENT (335784 B), L3
reachable via symlink, L4 closed by R09FD4 PASS (FD `36a8fc07…333fa`
desc 87 + img `10cd638f…90dd0d` byte-equal), L5 closed by FD12BUILD
PASS (FD `853c87ce…bb9dd7` desc 89 + img `5b82dc20…db15`
byte-equal). Chain L1..L5 PASS — `CHAIN-L5=PASS-BUILD` (STATUS12,
carried) + `READINESS-CHAIN: PASS-L5` as found (HANGSYNTH14) +
`READINESS-CHAIN: PRESENT-L1-L5` release form (RELEASE12).
Superseded label `READINESS-CHAIN: BLOCKED-L5` does not remain in force. Flash and
release gates are separate (§Device-gate, §Release gates).

## Disk

- Carried tokens: STATUS12 live `8954261504`, margin `+1512341504`;
  STATUS11 live `8964366336`, margin `+1522446336`.
- Live at STATUS13 inventory: `DF_FREE 8946335744`, margin
  `+1504415744` vs gate `7441920000` at 01:46:28 snapshot
  (inventory log). Volatile across concurrent lanes (HEAD/sibling
  audits landed in the snapshot window); no STATUS13 consumption
  claimed, no gate verdict rested on a single reading.

## Release gates (RELEASE12 present)

`PASS: 0 BLOCKED: 7` now directly in `RELEASE12-AUDIT.md` PRESENT
(RELEASE12 §1: G1 `BLOCKED-SNAPSHOT`, G2 `STILL-BLOCKED`, G3
`EVIDENCE-FORM-UNPRODUCIBLE-HERE` remaining `G2-NOT-LANDED` +
`PIT-BOOT-OVERSIZE`, G4 `BLOCKED-SNAPSHOT`, G5/G6/G7 `STILL-BLOCKED`).
FD12BUILD `BUILD PASS` closes build-chain L5 only; it is not a
release-gate PASS (C11). PUSH88 committed/pushed the `f50df086`
13-file bundle — no gate verdict folded by this lane. No tag created,
nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status13.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `f50df08` + full SHA as found, parent/start token `400e40c2`
  + full SHA, `960ecee` + full SHA, STATUS12 HEAD carried,
  tag target full, `v0.2.0-alpha-absent`, remote URL, delta counts
  `CLAIMS: 13` / `CHANGED: 2` / `UNCHANGED: 11`, disk tokens
  `8946335744` / `1504415744` / `8954261504` / `1512341504` /
  `8964366336` / `1522446336` / `7441920000`, feed tokens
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
  `TRIAGE2-AUDIT.md` PRESENT, `acpi/HANGSYNTH14-AUDIT.md` PRESENT,
  `PUSH88-AUDIT.md` PRESENT, `PITGATE1-AUDIT.md` ABSENT at snapshot +
  `PITGATE1-AUDIT.md` PRESENT at recheck (spec only),
  `G2-NOT-LANDED`, `PIT-BOOT-OVERSIZE`,
  `EVIDENCE-FORM-UNPRODUCIBLE-HERE`, `STATUS12-AUDIT.md` PRESENT,
  DEVICE-GATE section, PIT tokens
  `tmp/phase-flash-pit.txt` size=389 + 0 `Entry #` blocks +
  `BOOT-SIZE-NOT-FOUND` + `no usable PIT dump on host`,
  `no photo received/transcribed`, `PASS: 0 BLOCKED: 7`,
  snapshot time `2026-12-12T01:46:28`), named-source tokens per source file
  (STATUS12, RELEASE12, TRIAGE2, HANGSYNTH14, PUSH88, PITGATE1-at-recheck, FD12BUILD,
  PIT-AUDIT) and the ≤200KB size guard per named source (oversize
  ⇒ size recorded + skip-with-token, token check skipped). Live:
  feeds listdir/readlink + GenFw-via-expected lexists/size +
  GenFds sizes asserted; r09rev + boot12-fd12 lexists/size asserted
  (listdir+stat, no hash); df, PIT gate stat/`Entry #` count,
  sibling audits/logs printed snapshot-only, not asserted
  (volatile in-flight lanes; HEAD/remote printed via inventory log, not re-asserted live).
- Seed `--seed`: copies this audit to `tmp/phase-status13/seed-audit.md`,
  flips L5 token `PASS-L5` -> `PASS-LX` (all occurrences in
  the copy); seeded verify must FAIL rc1; production audit
  untouched; seed copy self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status13/` removed at lane end, verified absent.
  Logs: `logs/phase-status13-*.log`.
  Deliverables only: `STATUS13-AUDIT.md`, `scripts/test-status13.py`,
  `logs/phase-status13-*.log`.
