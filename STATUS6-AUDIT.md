# STATUS6-AUDIT — status delta since STATUS5 (report only)

Lane STATUS6. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits only +
live df/listdir tokens). Scratch ONLY `tmp/phase-status6/` (seed copy,
removed at end, verified absent). Git read-only
(`rev-parse`/`ls-remote`/`tag`) only. Logs: `logs/phase-status6-*.log`.
Harness: `scripts/test-status6.py`.

Inventory snapshot `logs/phase-status6-inventory.log`, first check
2026-12-12T01:29:53+02:00, final snapshot 2026-12-12T01:30:40+02:00 this
lane. Values are those snapshots, not a live claim after them; concurrent
sibling lanes moved HEAD, the PUSH79 push, and the GENFW3 GenFw binary
during this lane (§Git, §Build-chain).

CLAIMS: 12
CHANGED: 3
UNCHANGED: 9

## Delta table (STATUS5 claim → current evidence token → verdict)

| # | STATUS5 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `165af4d`, full `165af4d2f5e7ce8d83e8c421bbfc36322a5f2aec` (`STATUS5-AUDIT.md`) | HEAD short `4d903151`, full `4d903151c80664a52c03a27ea4cd289f67d14fad` (inventory log; PUSH79 commit, parent `c8772353` full `c8772353a42a45680e0e2192825bd9189b33508e` PUSH78, whose parent is `165af4d`) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS5-AUDIT.md`) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (RELEASE7 carried) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS5-AUDIT.md`) | `ls-remote origin HEAD = 4d903151c80664a52c03a27ea4cd289f67d14fad HEAD` == local HEAD at final snapshot (inventory final log; PUSH79 push log `REMOTE_EQ_HEAD PASS`). Transient at 01:29:53 first inventory: local `4d903151` committed, remote still `c8772353` (push in flight) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS5-AUDIT.md` C4, RELEASE5 G1) | Still outstanding in named sources read: RELEASE7 G1 `BLOCKED-SNAPSHOT`, "No photo received/transcribed, outcome class unrecorded"; HANGSYNTH10 residual (i) unmodelled photo text unchanged, rank 1 of 4 | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS5-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried in HANGSYNTH10; TMPRM4 deletions / GENFW3 make below are cache/build facts, not a basis change | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` symlink PRESENT readlink `mu_basecore-89034cbb`, `mu_basecore-89034cbb` PRESENT, `out/feeds` count 10 (`STATUS5-AUDIT.md` C6) | `mu_basecore-89034cbb` PRESENT (real dir), `mu_basecore-8f10084c` lexists=True islink=True exists=True readlink=mu_basecore-89034cbb (readlink_target mu_basecore-89034cbb), feeds count 2 in `/home/signalss/a71/UniXNU/out/feeds` (inventory log); TMPRM4 deleted the other 8 feed caches, 347161698 B total (`TMPRM4-AUDIT.md`) | CHANGED |
| C7 | Live disk `8676671488` margin `+1234751488`, recheck `8676556800` margin `+1234636800` vs gate `7441920000` (`STATUS5-AUDIT.md` C7) | TMPRM4 after `9040936960` (deleted 347161698 B); STATUS6 live `9018195968` at 01:29:53, final `9014448128` margin `+1572528128` at 01:30:40 (inventory log; §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS5-AUDIT.md` C8) | No contradicting evidence in named sources read; GUIDE31 gate token `1517568` carried, not reopened by TMPRM4, GENFW3, RELEASE7, HANGSYNTH10, PUSH79 | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS5-AUDIT.md` C9) | No contradicting evidence in named sources read (RELEASE7 doc gates still blocked for FD12+ wording, not a U-gap reopening) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS5-AUDIT.md` C10) | Still absent in named sources read: no G1–G3 closure recorded in TMPRM4, GENFW3, RELEASE7, HANGSYNTH10 | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha`; `RELEASE6-AUDIT.md` ABSENT at STATUS5 snapshot (`STATUS5-AUDIT.md` C11) | Same counts now carried by RELEASE6 PRESENT and RELEASE7 PRESENT: `PASS: 0 BLOCKED: 7`, `BLOCKER-REFINED: 1`, RELEASE7 gate verdicts `CHANGED: 0` / `UNCHANGED: 7`; tag still `v0.1.0-alpha` only. Evidence source updated, gate claim unchanged | UNCHANGED |
| C12 | Latest fetch state: FEEDRESTORE7 `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `BOARD_EDIT=1`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`; board sha `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` size 972, `schema_version = 2` absent; symlink `mu_basecore-8f10084c` -> `mu_basecore-89034cbb`, no fetch (`STATUS5-AUDIT.md` C12) | Still the latest fetch state: FEEDRESTORE7 verdict/symlink/board tokens unchanged live (inventory readlink + GENFW3/RELEASE7 board tokens); TMPRM4 deletions and GENFW3 make are not a fetch, `FETCH_ATTEMPT=0` carried. No fetch verdict since STATUS5 | UNCHANGED |

Chain delta outside the 12 claims: L2 flips (see §Build-chain) —
`CHAIN-GENFW-BINARY=ABSENT` at STATUS5 → present at STATUS6 final
snapshot, chain `READINESS-CHAIN: BLOCKED-L2` → `READINESS-CHAIN: BLOCKED-L4`.

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `4d903151`; HEAD full
  `4d903151c80664a52c03a27ea4cd289f67d14fad` (inventory final log). This is
  the PUSH79 commit (parent `c8772353a42a45680e0e2192825bd9189b33508e`,
  the PUSH78 commit / STATUS6 lane-start HEAD), subject per
  `logs/phase-push79-commit.log`: "work: shafix34/35 harness fixes,
  feedrestore7 symlink, status5, push78 record".
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`, RELEASE7 carried).
- Remote match at final snapshot: `git ls-remote origin HEAD` == local
  HEAD full SHA; `logs/phase-push79-push.log` shows
  `c877235..4d90315 main -> main`, `REMOTE_EQ_HEAD PASS`. At the
  01:29:53 first inventory remote was still `c8772353` (transient).
- Sibling snapshot states (first check → final snapshot):
  `GENFW3-AUDIT.md` ABSENT at first check, PRESENT at final —
  `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `GENFW_SIZE=335784`.
  `RELEASE7-AUDIT.md` ABSENT at lane start, PRESENT at final —
  `PASS: 0 BLOCKED: 7`, chain at its 01:28:48 snapshot still
  `READINESS-CHAIN: BLOCKED-L2` (L2 ABSENT then; superseded by GENFW3
  live token below, §Build-chain).
  `acpi/HANGSYNTH10-AUDIT.md` PRESENT at final — at its 01:29:19
  snapshot `READINESS-CHAIN: BLOCKED-L2`, bin empty / GenFw absent then
  (superseded likewise); registry counts carried, boot-cause NONE.
  `PUSH79-AUDIT.md` ABSENT at first check and at final snapshot —
  commit+push logs PRESENT (`phase-push79-commit.log`,
  `phase-push79-push.log`), no push79 audit verdict folded.
  `TMPRM4-AUDIT.md` PRESENT — 8 feeds deleted 347161698B, DF
  `9040936960` after, feeds after 2 names.
  `RELEASE6-AUDIT.md` PRESENT — `PASS: 0 BLOCKED: 7`,
  `READINESS-CHAIN: BLOCKED-L2` at its snapshot.

## Device

- Photo still outstanding (C4). RELEASE7 G1/G4 remain
  `BLOCKED-SNAPSHOT`. HANGSYNTH10: `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  `LIVE-RESIDUALS-V10: 4`, `TREE-LEAVES: 14` unchanged; D10 rows are
  feed/board/disk/GenFw facts only, boot-cause effect NONE. No device
  boot claimed this lane.

## Build-chain (L1 name → L2 GenFw make → L3 GenFds → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy a real-dir link. RELEASE7 (01:28:48) and
HANGSYNTH10 (01:29:19) snapshots both carried
`READINESS-CHAIN: BLOCKED-L2` with L2 ABSENT (bin present-empty);
GENFW3 make completed between those snapshots and STATUS6 final
snapshot — stated here from GENFW3's own audit/log plus live tokens.
No fetch in TMPRM4/GENFW3/RELEASE7/HANGSYNTH10; GENFW3 ran the make
(sibling lane), this lane ran no build.

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE7 | `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS` | `FEEDRESTORE7_VERDICT=REVERT-SYMLINK-DONE`, `SYMLINK_CREATED=1`, `FETCH_ATTEMPT=0`: board `e2485a67ce5ef5ec498acacdf518ba6ed9ef635066e6e06ca187568b3e443191` (972 B, schema1). Live: lexists=True islink=True exists=True, readlink=mu_basecore-89034cbb, feeds count 2 (inventory log). TMPRM4 kept mu+symlink through R1-R8 deletions. Symlink follow, not a fetched real dir |
| L2 GenFw binary (GENFW3 make) | `CHAIN-L2-GENFW-BINARY=PRESENT` | Was `CHAIN-GENFW-BINARY=ABSENT` at STATUS5. Now GENFW3: `GENFW3_VERDICT=GENFW-COMPILED-MAKE-RC0`, `MAKE_RC=0`, `GENFW_SIZE=335784`. Live via expected symlink path at STATUS6 final snapshot: `BaseTools/Source/C/bin/GenFw` lexists=True size 335784, bin listdir `['BrotliCompress', 'DevicePath', 'EfiRom', 'GenCrc32', 'GenFfs', 'GenFv', 'GenFw', 'GenSec', 'GenStm', 'LzmaCompress', 'TianoCompress', 'VfrCompile', 'VolInfo']` (13 names, inventory log; `logs/phase-genfw3-verify.log` ELF exec `0o100755`). Wrapper `BaseTools/BinWrappers/PosixLike/GenFw` present 43 B. Producing it clears only the script gate, not the SCMDIAG `VERDICT-A-IN-TREE-GENFDS` class-(a) GenFds failure (GENFW2 §4 / GENFW3 STATE) |
| L3 feed GenFds at expected (via symlink) | `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` | Via expected symlink path (live sizes inventory): `FfsInfStatement.py` 56034 B (`Trying to apply common rule` line 620, `Packing binaries from inf file` line 519), `Section.py` 6664 B (`is not same with file type` line 134). Continuity token `GENFDS-IN-FOUND=PRESENT` — content is the found `mu_basecore-89034cbb` tree reached through the symlink, not a real `8f10084c` dir |
| L4 R09 retry | R09 retry ABSENT-build | `out/Mu-a71-boot-r09rev.img` lexists=False at STATUS6 final snapshot (inventory log); HANGSYNTH10/RELEASE7 snapshots agree. No R09 retry outcome in named sources read |
| L5 FD12 build | `CHAIN-BUILD=ABSENT` | RELEASE7 G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (build log + sha256sum form needs a build, forbidden here); `PASS: 0 BLOCKED: 7`; HANGSYNTH10 L5 FD12 ABSENT-pass. No FD12 build log/sha in named sources |

Chain state: `READINESS-CHAIN: BLOCKED-L4` (was `READINESS-CHAIN: BLOCKED-L2`
in STATUS5/RELEASE6/RELEASE7/HANGSYNTH10 snapshots) — L1 name path resolves
as a symlink follow into the found tree, L2 GenFw binary now PRESENT via
that symlink (335784 B, GENFW3 make rc0), L3 content reachable through the
symlink; blocked next at L4 (R09 retry ABSENT-build, FD12 not run).
RELEASE7 carried blocker refinement stands: `BLOCKER-REFINED: 1`, gate
verdicts unchanged (its L2-absent sub-token is superseded by the GENFW3
live token above, not a gate verdict change).

## Disk

- Carried tokens: STATUS5 live `8676671488` / `8676556800`; TMPRM4
  before `8671936512`, after `9040936960` (8 feeds deleted 347161698B,
  delta 369000448); RELEASE7 snapshot `9041477632`; HANGSYNTH10 snapshot
  `9033621504`; GENFW3 after `9018683392`.
- Live at STATUS6 inventory: `DF_FREE 9018195968` at
  2026-12-12T01:29:53+02:00; final snapshot `DF_FREE 9014448128`, margin
  `+1572528128` vs gate `7441920000` at 01:30:40+02:00 (inventory log).
  Volatile across concurrent lanes (GENFW3 make, PUSH79); no STATUS6
  consumption claimed, no gate verdict rested on a single reading.

## Release gates (carried, RELEASE7; RELEASE6 agrees)

`RELEASE7-AUDIT.md`: `GATE-CRITERIA: 7`, `HOST-GATES-CHECKED: 5`,
`CLOSED-EVIDENCE-PRESENT: 0`, `STILL-BLOCKED: 4`,
`EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
`PASS: 0 BLOCKED: 7`, gate verdicts `CHANGED: 0` / `UNCHANGED: 7`,
`BLOCKER-REFINED: 1`, `CHAIN-STATE-CHANGED: 0` at its snapshot (L2 flip
above is GENFW3-live, after that snapshot). `RELEASE6-AUDIT.md` same
counts. No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status6.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `4d903151` + full SHA as found, parent `c8772353` +
  full SHA, STATUS5 HEAD `165af4d` + full SHA, tag target full,
  `v0.2.0-alpha-absent`, delta counts `CLAIMS: 12` / `CHANGED: 3` /
  `UNCHANGED: 9`, disk tokens `9040936960` / `9018195968` /
  `9014448128` / `1572528128` / `8676671488` / `7441920000`, TMPRM4
  deletion total `347161698`, feed tokens `mu_basecore-8f10084c` lexists /
  `mu_basecore-89034cbb`, readlink target token
  `readlink=mu_basecore-89034cbb`, feeds count 2,
  `CHAIN-L1=SYMLINK-PRESENT-FOLLOW-EXISTS`, FEEDRESTORE7 verdict +
  `SYMLINK_CREATED=1` + board sha `e2485a67…`, GENFW3 verdict +
  `GENFW_SIZE=335784` + `CHAIN-L2-GENFW-BINARY=PRESENT` (was
  `CHAIN-GENFW-BINARY=ABSENT`), `CHAIN-L3=GENFDS-VIA-SYMLINK-PRESENT` +
  `GENFDS-IN-FOUND=PRESENT`, `READINESS-CHAIN: BLOCKED-L4` (was
  `BLOCKED-L2`), `CHAIN-BUILD=ABSENT`, RELEASE7 counts
  `PASS: 0 BLOCKED: 7` / `BLOCKER-REFINED: 1`, sibling snapshot tokens
  incl. `PUSH79-AUDIT.md` ABSENT), named-source tokens per source file
  above, and the ≤200KB size guard per named source (oversize ⇒ size
  recorded + skip-with-token, token check skipped). Live: feeds
  listdir/readlink + GenFw-via-expected lexists asserted; df printed
  snapshot-only, not asserted (volatile, §Disk).
- Seed `--seed`: copies this audit to `tmp/phase-status6/seed-audit.md`,
  flips HEAD token `4d903151` -> `4d90315X` (all occurrences in the copy);
  seeded verify must FAIL rc1; production audit untouched; seed copy
  self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status6/` removed at lane end, verified absent.
  Logs: `logs/phase-status6-*.log`.
  Deliverables only: `STATUS6-AUDIT.md`, `scripts/test-status6.py`,
  `logs/phase-status6-*.log`.
