# STATUS4-AUDIT — status delta since STATUS3 (report only)

Lane STATUS4. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits only +
live df/listdir tokens). Scratch ONLY `tmp/phase-status4/` (seed copy,
removed at end, verified absent). Git read-only
(`rev-parse`/`ls-remote`/`tag`) only. Logs: `logs/phase-status4-*.log`.
Harness: `scripts/test-status4.py`.

Inventory snapshot `logs/phase-status4-inventory.log`, checked
2026-12-12T01:26:02+02:00, rechecked 2026-12-12T01:26:15+02:00 this lane.
Values are that snapshot, not a live claim after it; concurrent sibling
lanes moved HEAD and disk during this lane (see §Git, §Disk).

CLAIMS: 12
CHANGED: 3
UNCHANGED: 9

## Delta table (STATUS3 claim → current evidence token → verdict)

| # | STATUS3 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `75489cf`, full `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c` (`STATUS3-AUDIT.md`) | HEAD short `d5e45c1`, full `d5e45c14620f6ece996fe91a160fe3c172698473` (inventory log; PUSH76 commit, parent `60420237` full `60420237502ef9c4d2612994a6a9f87a0f6368fd` PUSH75B, grandparent `75489cf`) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; `v0.2.0-alpha-absent` (`STATUS3-AUDIT.md`) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (RELEASE5) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS3-AUDIT.md`) | `ls-remote origin HEAD = d5e45c14620f6ece996fe91a160fe3c172698473 HEAD` == local HEAD (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS3-AUDIT.md` C4, RELEASE5 G1) | Still outstanding: RELEASE5 G1 `BLOCKED-SNAPSHOT`, "No photo received/transcribed, outcome class unrecorded"; HANGSYNTH9 residual (i) unmodelled photo text unchanged, rank 1 of 4 | UNCHANGED |
| C5 | Feed basis completed: `FEEDHASH_VERDICT=HASH-EXPLAINED`, schema1 ref `release/202608` vs schema2 commit (`STATUS3-AUDIT.md` C5) | Basis token unchanged: `FEEDHASH_VERDICT=HASH-EXPLAINED` carried in HANGSYNTH9 D9-01 (both sha1 inputs reproduced, same commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`); later fetch attempts counted under C12/§Build-chain, not this basis claim | UNCHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` ABSENT, `mu_basecore-89034cbb` PRESENT (`STATUS3-AUDIT.md` C6) | Still absent at inventory+recheck: `mu_basecore-8f10084c` ABSENT (`8f_PRESENT False`), `mu_basecore-89034cbb` PRESENT, `out/feeds` count 9 (inventory log) | UNCHANGED |
| C7 | Live disk `7998124032` (STATUS3 inventory; post-reclaim `9429254144`) (`STATUS3-AUDIT.md` C7) | ASSETS5 snapshot `DF_FREE 7835652096`, gate margin `+393732096` vs `7441920000`; STATUS4 live readings volatile: `7355564032` margin `-86355968` at 01:26:02, then `7955873792` margin `+513953792` at 01:26:15 (see §Disk) | CHANGED |
| C8 | Flash gates GUIDE31 STOCK-READY A-9/A-10 GATED (`1517568`) (`STATUS3-AUDIT.md` C8) | No contradicting evidence in named sources read; GUIDE31 gate token `1517568` carried, `ungated=[]` from STATUS3 not reopened by FEEDRESTORE5/6, RELEASE5, GENFW2, HANGSYNTH9, PUSH76 | UNCHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS3-AUDIT.md` C9) | No contradicting evidence in named sources read (RELEASE5 G5/G7 doc gates still blocked for FD12+ wording, not a U-gap reopening) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs (`STATUS3-AUDIT.md` C10) | Still absent in named sources read: no G1–G3 closure recorded in FEEDRESTORE5/6, RELEASE5, GENFW2, HANGSYNTH9 | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS3-AUDIT.md` C11) | Same counts in RELEASE5: `PASS: 0 BLOCKED: 7`, `CHANGED: 0` gate verdicts, `BLOCKER-REFINED: 1` (G3 FEEDRESTORE5 rc1); tag still `v0.1.0-alpha` only | UNCHANGED |
| C12 | Correct-path fetch landed: FEEDRESTORE4 `FETCH_RC=0`, `FEEDRESTORE4_VERDICT=PIN-MISMATCH` (`STATUS3-AUDIT.md` C12) | Latest fetch state changed twice: FEEDRESTORE5 `FEEDRESTORE5_VERDICT=STOP-NEGATIVE-FETCH-RC1`, `FETCH_RC=1`, error `schema_version = 2 requires [board] soc_source and os_profile`; then FEEDRESTORE6 `FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE`, `BOARD_EDIT=0`, `FETCH_ATTEMPT=0`, `FETCH_RC=NOT-ATTEMPTED` (see §Build-chain) | CHANGED |

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `d5e45c1`; HEAD full
  `d5e45c14620f6ece996fe91a160fe3c172698473` (inventory log). This is the
  PUSH76 commit (parent `60420237`, full
  `60420237502ef9c4d2612994a6a9f87a0f6368fd`, the PUSH75B commit;
  grandparent `75489cf`, the STATUS3 snapshot HEAD). Commit `d5e45c1`
  subject: "work: phone-ready G lines, feedrestore5 schema2 attempt,
  status3, health9, push75b record".
- Lane-start expectation was PUSH75B `60420237`; HEAD advanced to
  `d5e45c1` during this lane (PUSH76 landed mid-lane).
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`, RELEASE5).
- Remote match: `git ls-remote origin HEAD` == local HEAD full SHA at
  inventory.
- Sibling snapshot states (first check → inventory):
  `PUSH76-AUDIT.md` ABSENT at first check, PRESENT at inventory —
  commit `d5e45c14620f6ece996fe91a160fe3c172698473`, parent
  `60420237502ef9c4d2612994a6a9f87a0f6368fd`, remote==HEAD at its lane.
  `acpi/HANGSYNTH9-AUDIT.md` ABSENT (root glob) at first check, PRESENT
  at inventory — `READINESS-CHAIN: BLOCKED-L1`, delta rows D9-01..D9-04,
  boot-cause effect NONE on every row.
  `FEEDRESTORE6-AUDIT.md` ABSENT at first check (companion refetch heavy
  in flight — state only), PRESENT at inventory — verdict below.
  `GENFW2-AUDIT.md` PRESENT — `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`.

## Device

- Photo still outstanding (C4). RELEASE5 G1/G4 remain
  `BLOCKED-SNAPSHOT`. HANGSYNTH9: `REGISTRY-CARRIED: 29 DEAD=27 LIVE=2`,
  `LIVE-RESIDUALS-V9: 4`, `TREE-LEAVES: 14` unchanged; D9 rows are
  feed/build facts only, boot-cause effect NONE. No device boot claimed
  this lane.

## Build-chain (FEEDRESTORE6 → GenFw binary GENFW2 spec → R09 → FD12)

Link states at expected path `mu_basecore-8f10084c`; found-dir-only
presence does not satisfy an expected-path link. HANGSYNTH9 snapshot
2026-12-12T01:25:22+02:00 (FEEDRESTORE6 then ABSENT, in flight/heavy,
no outcome folded there); FEEDRESTORE6 landed by STATUS4 inventory —
its outcome is stated here from its own audit.

| Link | State token | Audit evidence |
|---|---|---|
| L1 feed name / FEEDRESTORE6 | `CHAIN-FEED-NAME=ABSENT` | `FEEDRESTORE6_VERDICT=STOP-NEGATIVE-P1-NOT-UNIQUE`, `BOARD_EDIT=0`, `FETCH_ATTEMPT=0`, `FETCH_RC=NOT-ATTEMPTED`: `soc_source`/`os_profile` not uniquely documented for SM7150/sweet, so no board edit and no fetch; board left BROKEN-schema2 at sha256 `c9b5e82dfeb0957dd108c1a5fbcef6786f47f6594c192097cde3a5b81da8eb4c` (single `schema_version = 2` line from FEEDRESTORE5, fetch rc1 `schema_version = 2 requires [board] soc_source and os_profile`). Live: `mu_basecore-8f10084c` ABSENT, `mu_basecore-89034cbb` PRESENT (inventory). Coordinator options A–E in FEEDRESTORE6, none taken |
| L2 GenFw binary (GENFW2 spec) | `CHAIN-GENFW-BINARY=ABSENT` | `GENFW2_VERDICT=GENFW-PRODUCIBLE-SPEC-RECORDED`: `BaseTools/Source/C/bin/GenFw` ABSENT in found feed (no `bin/` dir), wrapper `BaseTools/BinWrappers/PosixLike/GenFw` 43 B only; documented `make` chain (BaseTools / Source/C, Common lib first) produces exactly `Source/C/bin/GenFw` — spec recorded, NOT executed; producing it clears only the script gate, not the SCMDIAG class-(a) GenFds failure |
| L3 feed GenFds at expected | `CHAIN-GENFDS-AT-EXPECTED=ABSENT` | At expected `mu_basecore-8f10084c`: both GenFds files ABSENT (dir absent). Found-only: `GENFDS-IN-FOUND=PRESENT` — in `mu_basecore-89034cbb`, `FfsInfStatement.py` (56034 B, lines 519/620) and `Section.py` (6664 B, line 134) present; HANGSYNTH9 L3 `PRESENT-found-only` |
| L4 R09 retry | L4 R09 retry ABSENT-build | `out/Mu-a71-boot-r09rev.img` ABSENT-build at HANGSYNTH9 snapshot; ASSETS5 census: r09rev.img ABSENT, 13 img names unchanged. No R09 retry outcome in named sources |
| L5 FD12 build | `CHAIN-BUILD=ABSENT` | RELEASE5 G3 `EVIDENCE-FORM-UNPRODUCIBLE-HERE` (build log + sha256sum form needs a build, forbidden here); `PASS: 0 BLOCKED: 7`; HANGSYNTH9 L5 FD12 ABSENT-pass. No FD12 build log/sha in named sources |

Chain state: `READINESS-CHAIN: BLOCKED-L1` (HANGSYNTH9) — blocked at L1
(FEEDRESTORE6 STOP, no fetch attempted), independently blocked at L2
(GenFw binary absent even if the name were resolved by repoint alone).
RELEASE5 carried blocker refinement stands at L1's predecessor step:
`BLOCKER-REFINED: 1`, FEEDRESTORE5 rc1 token, verdicts unchanged.

## Disk

- Carried tokens: STATUS3 live `7998124032`; ASSETS5 snapshot
  `DF_FREE 7835652096` (margin `+393732096` vs gate `7441920000`).
- Live at STATUS4 inventory: `DF_FREE 7355564032`, margin `-86355968`
  (below gate) at 2026-12-12T01:26:02+02:00; recheck 13s later
  `DF_FREE 7955873792`, margin `+513953792` (above gate). Concurrent
  sibling-lane writes/deletes on the same filesystem (FEEDRESTORE6
  companion refetch heavy in flight at lane start) make the reading
  volatile within seconds; no STATUS4 consumption claimed, no gate
  verdict rested on either single reading.

## Release gates (carried, RELEASE5)

`RELEASE5-AUDIT.md`: `GATE-CRITERIA: 7`, `HOST-GATES-CHECKED: 5`,
`CLOSED-EVIDENCE-PRESENT: 0`, `STILL-BLOCKED: 4`,
`EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1`, `DEVICE-SNAPSHOT-BLOCKED: 2`,
`PASS: 0 BLOCKED: 7`, gate verdicts `CHANGED: 0` / `UNCHANGED: 7`,
`BLOCKER-REFINED: 1`. No tag created, nothing pushed by this lane.

## Harness / seed / cleanup

- `scripts/test-status4.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `d5e45c1` + full SHA, parent `60420237` + full
  SHA, `75489cf`, tag target full, `v0.2.0-alpha-absent`, delta counts
  `CLAIMS: 12` / `CHANGED: 3` / `UNCHANGED: 9`, disk tokens
  `7835652096` / `393732096` / `7355564032` / `7955873792` /
  `7441920000`, feed tokens `mu_basecore-8f10084c` ABSENT /
  `mu_basecore-89034cbb`, FEEDRESTORE6 verdict + `FETCH_RC=NOT-ATTEMPTED`,
  FEEDRESTORE5 rc1 + `soc_source and os_profile` error line, GENFW2
  verdict, all `CHAIN-*` tokens incl. `CHAIN-GENFW-BINARY=ABSENT`,
  `READINESS-CHAIN: BLOCKED-L1`, RELEASE5 counts `PASS: 0 BLOCKED: 7` /
  `BLOCKER-REFINED: 1`, sibling PRESENT-at-inventory tokens), named-source
  tokens per source file above, and the ≤200KB size guard per named source
  (oversize ⇒ size recorded + skip-with-token, token check skipped).
- Seed `--seed`: copies this audit to `tmp/phase-status4/seed-audit.md`,
  flips token `60420237` -> `6042023X` (all occurrences in the copy);
  seeded verify must FAIL rc1; production audit untouched; seed copy
  self-cleans (scratch dir removed by harness).
- Cleanup: `tmp/phase-status4/` removed at lane end, verified absent.
  Logs: `logs/phase-status4-*.log`.
  Deliverables only: `STATUS4-AUDIT.md`, `scripts/test-status4.py`,
  `logs/phase-status4-*.log`.
