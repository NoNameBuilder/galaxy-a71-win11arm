# STATUS5-AUDIT — status delta since STATUS4 (report only)

Lane STATUS5. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits only +
live df/listdir tokens). Scratch ONLY `tmp/phase-status5/` (seed copy,
removed at end, verified absent). Git read-only
(`rev-parse`/`ls-remote`/`tag`) only. Logs: `logs/phase-status5-*.log`.
Harness: `scripts/test-status5.py`.

Inventory snapshot `logs/phase-status5-inventory.log`, checked
2026-12-12T01:27:20+02:00, rechecked 2026-12-12T01:27:22+02:00 this lane.
Values are that snapshot, not a live claim after it; concurrent sibling
lanes moved HEAD, board, symlink, and disk during this lane (§Git, §Disk).

CLAIMS: 12
CHANGED: 4
UNCHANGED: 8

## Delta table (STATUS4 claim → current evidence token → verdict)

| # | STATUS4 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d5e45c1`, full `d5e45c14620f6ece996fe91a160fe3c172698473` (`STATUS4-AUDIT.md`) | HEAD short `165af4d`, full `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec` (inventory log; PUSH77 commit, parent `d5e45c1` full `d5e45c14620f6ece996fe91a160fe3c172698473` PUSH76) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS4-AUDIT.md`) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (RELEASE5 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS4-AUDIT.md`) | `ls-remote origin HEAD = 165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec HEAD` == local HEAD (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS4-AUDIT.md` C4, RELEASE5 G1) | Still outstanding in named sources read: RELEASE5 G1 `BLOCKED-SNAPSHOT`, "No photo received/transcribed, outcome class unrecorded"; HANGSYNTH9 residual (i) unmodelled photo text unchanged, rank 1 of 4; RELEASE6 absent at snapshot adds no closure | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS4-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried in HANGSYNTH9 D9-01 (`cfb93724a06ff86ff5ba971413368a7809ee42a5` both sha1 inputs); board revert/symlink below are name-path actions, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` ABSENT, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 9 (`STATUS4-AUDIT.md` C6) | `mu_basecore-8f10084c` lexists=True islink=True exists=True readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, feeds count 10 in `/home/signalss/a71/UniXNU/out/feeds` (inventory log); project `out/feeds` lexists=False (path note, DISKGUARD2 §1) | CHANGED |
| C7 | Live disk `7355564032` margin `-86355968`, recheck `7955873792` margin `+513953792` vs gate `7441920000` (`STATUS4-AUDIT.md` C7) | STATUS5 live: `8676671488` margin `+1234751488` at 01:27:20, recheck `8676556800` margin `+1234636800` at 01:27:22 (inventory log; §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS4-AUDIT.md` C8) | No contradicting evidence in named sources read; GUIDE31 gate token `1517568` carried, not reopened by FEEDRESTORE7, GENFW2, DISKGUARD2, HANGSYNTH9, PUSH77 | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS4-AUDIT.md` C9) | No contradicting evidence in named sources read (RELEASE5 doc gates still blocked for FD12+ wording, not a U-gap reopening) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS4-AUDIT.md` C10) | Still absent in named sources read: no G1–G3 closure recorded in FEEDRESTORE7, GENFW2, DISKGUARD2, HANGSYNTH9 | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS4-AUDIT.md` C11) | Same counts carried from RELEASE5: `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1`; `RELEASE6-AUDIT.md` ABSENT at inventory snapshot (no RELEASE6 verdict folded); tag still `v0.1.0-alpha` only | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE6 `STOP-NEGATIVE-P1-NOT-UNIQUE`, board BROKEN-schema2 sha `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c`, no fetch (`STATUS4-AUDIT.md` C12) | FEEDRESTORE7 landed mid-lane: `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board live sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink above. No fetch verdict — revert+symlink only | CHANGED |

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `165af4d`; HEAD full
  `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec` (inventory log). This is the
  PUSH77 commit (parent `d5e45c1`, full
  `d5e45c14620f6ece996fe91a160fe3c172698473`, the PUSH76 / STATUS4 snapshot
  HEAD). Commit `165af4d` subject: "work: push72/73 snapshot-scope harness
  fixes, release5 chain states, assets5 disk snapshot, push76 record".
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`, RELEASE5 carried).
- Remote match: `git ls-remote origin HEAD` == local HEAD full SHA at
  inventory.
- Sibling snapshot states (first check → inventory):
  `FEEDRESTORE7-AUDIT.md` ABSENT at first check, PRESENT at inventory —
  `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`.
  `PUSH77-AUDIT.md` ABSENT at first check, PRESENT at inventory — commit
  `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec`, parent
  `d5e45c14620f6ece996fe91a160fe3c172698473`, remote==HEAD at its lane.
  `RELEASE6-AUDIT.md` ABSENT at first check and at inventory — no RELEASE6
  verdict folded (snapshot-or-absent).
  `DISKGUARD2-AUDIT.md` PRESENT — DF tokens `7835652096` / `8078807040` /
  `7358517248`, 8f ABSENT at its censuses (superseded by STATUS5 live
  symlink token above).
  `GENFW2-AUDIT.md` PRESENT — `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`.

## Device

- Photo still outstanding (C4). RELEASE5 G1/G4 remain
  `BLOCKED-SNAPSHOT`. HANGSYNTH9: `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  `LIVE-RESIDUALS-V9: 4`, `TREE-LEAVES: 14` unchanged; D9 rows are
  feed/build facts only, boot-cause effect NONE. No device boot claimed
  this lane.

## Build-chain (L1 name → L2 GenFw make spec → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. HANGSYNTH9 snapshot carried
`READINESS-CHAIN: BLOCKED-L1` (FEEDRESTORE6 then landed, §C12); FEEDRESTORE7
landed by STATUS5 inventory — its outcome is stated here from its own
audit plus live tokens. No fetch, no build in FEEDRESTORE7. Predecessor token:
`FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE` (board then BROKEN-schema2).

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board reverted `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c` (991 B, BROKEN-schema2) → `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, `schema_version = 2` removed, FEEDRESTORE6 option D spec); symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb` (FEEDDECIDE OPTION B). Live: lexists=True islink=True exists=True, feeds count 10 (inventory log). Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW2 make spec) | `CHAIN-GENFW-BINARY=ABSENT` | `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`: documented `make` chain (BaseTools / Source/C, Common lib first) produces exactly `Source/C/bin/GenFw` — spec recorded, NOT executed; live via symlink: `BaseTools/Source/C/bin/GenFw` lexists=False, wrapper `BaseTools/BinWrappers/PosixLike/GenFw` present 43 B only (inventory log). Producing it clears only the script gate, not the SCMDIAG `VERDICT-A-IN-TREE-GENFDS` class-(a) GenFds failure (GENFW2 §4) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (FEEDRESTORE7 Gate3A, live sizes inventory): `FfsInfStatement.py` 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519), `Section.py` 6664 B (`is not same with file type` line 134). Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | R09 retry ABSENT-build | `out/Mu-a71-boot-r09rev.img` ABSENT-build at HANGSYNTH9 snapshot carried; no R09 retry outcome in named sources read (FEEDRESTORE7: no fetch/build; RELEASE6 absent at snapshot). No R09 state change claimed |
| L5 FD12 build | `CHAIN-BUILD=ABSENT` | RELEASE5 G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (build log + sha256sum form needs a build, forbidden here); `PASS: 0 BLOCKED: 7`; HANGSYNTH9 L5 FD12 ABSENT-pass. No FD12 build log/sha in named sources |

Chain state: `READINESS-CHAIN: BLOCKED-L2` (was `READINESS-CHAIN: BLOCKED-L1`
in STATUS4/HANGSYNTH9) — L1 name path now resolves only as a symlink follow
into the found tree, with the board reverted to schema1; blocked
independently at L2 (GenFw binary absent even through the symlink, make
spec recorded not run). RELEASE5 carried blocker refinement stands:
`BLOCKER-REFINED: 1`, FEEDRESTORE5 rc1 token, gate verdicts unchanged
(RELEASE6 absent folds nothing).

## Disk

- Carried tokens: STATUS3 live `7998124032`; ASSETS5 snapshot `7835652096`
  margin `+393732096`; STATUS4 `7355564032` / `7955873792`; DISKGUARD2
  start `8078807040`, end `7358517248` margin `-83402752` vs gate
  `7441920000`.
- Live at STATUS5 inventory: `DF_FREE 8676671488`, margin `+1234751488`
  (above gate) at 2026-12-12T01:27:20+02:00; recheck
  `DF_FREE 8676556800`, margin `+1234636800` at 01:27:22+02:00 (inventory
  log). FEEDRESTORE7 G4 read `8678998016` B ≥ `1000000000` mid-lane —
  same order, still volatile across concurrent lanes; no STATUS5
  consumption claimed, no gate verdict rested on a single reading. The
  DISKGUARD2 no-headroom estimate for an added real 8f tree (336274761 B)
  is superseded for the name path only: symlink adds no tree; the estimate
  still applies to any future real-dir fetch/build — re-measure live.

## Release gates (carried, RELEASE5; RELEASE6 absent)

`RELEASE5-AUDIT.md`: `GATE-CRITERIA: 7`, `HOST-GATES-CHECKED: 5`,
`CLOSED-EVIDENCE-PRESENT: 0`, `STILL-BLOCKED: 4`,
`EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
`PASS: 0 BLOCKED: 7`, gate verdicts `CHANGED: 0` / `UNCHANGED: 7`,
`BLOCKER-REFINED: 1`. `RELEASE6-AUDIT.md` ABSENT at snapshot — carried,
not updated. No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status5.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `165af4d` + full SHA as found, parent `d5e45c1` +
  full SHA, tag target full, `v0.2.0-alpha-absent`, delta counts
  `CLAIMS: 12` / `CHANGED: 4` / `UNCHANGED: 8`, disk tokens
  `8676671488` / `1234751488` / `8676556800` / `1234636800` /
  `7835652096` / `7355564032` / `7955873792` / `7441920000`, feed tokens
  `mu_basecore-8f10084c` lexists / `mu_basecore-89034cbb`,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, CHAIN-L1 token as above,
  FEEDRESTORE7 verdict + `SYMLINK_CREATED=1` + board shas
  `c9b5e82d…`→`e2485a67…`, FEEDRESTORE6 P1 STOP token, GENFW2 verdict +
  `CHAIN-GENFW-BINARY=ABSENT`, `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` +
  `GENFDS-IN-FOUND=PRESENT`, `READINESS-CHAIN: BLOCKED-L2` (was
  `BLOCKED-L1`), `CHAIN-BUILD=ABSENT`, RELEASE5 counts
  `PASS: 0 BLOCKED: 7` / `BLOCKER-REFINED: 1`, sibling snapshot tokens
  incl. RELEASE6 ABSENT), named-source tokens per source file above, and
  the ≤200KB size guard per named source (oversize ⇒ size recorded +
  skip-with-token, token check skipped). Live df/listdir printed
  snapshot-only, not asserted (volatile, §Disk).
- Seed `--seed`: copies this audit to `tmp/phase-status5/seed-audit.md`,
  flips HEAD token `165af4d` -> `165af4X` (all occurrences in the copy);
  seeded verify must FAIL rc1; production audit untouched; seed copy
  self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status5/` removed at lane end, verified absent.
  Logs: `logs/phase-status5-*.log`.
  Deliverables only: `STATUS5-AUDIT.md`, `scripts/test-status5.py`,
  `logs/phase-status5-*.log`.
