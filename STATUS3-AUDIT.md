# STATUS3-AUDIT — status delta since STATUS2 (report only)

Lane STATUS3. Report only: NO EMULATION/QEMU, NO builds, NO img hashing,
NO doc edits. Python harness only (`nice -n 10`, ≤60s; named audits only).
Scratch ONLY `tmp/phase-status3/` (seed copy, removed at end, verified
absent). Git read-only (`rev-parse`/`ls-remote`/`tag`/`log`) only.
Logs: `logs/phase-status3-*.log`. Harness: `scripts/test-status3.py`.

Inventory snapshot `logs/phase-status3-inventory.log`, checked
2026-12-12T01:21:36+02:00 this lane. Values are that snapshot, not a live
claim after it; concurrent sibling lanes moved HEAD during this lane
(`2e0f16ea` at lane start → `75489cf` at inventory) and disk readings
fluctuated (see §Disk).

CLAIMS: 12
CHANGED: 5
UNCHANGED: 7

## Delta table (STATUS2 claim → current evidence token → verdict)

| # | STATUS2 claim (source) | Current evidence token (this lane) | Verdict |
|---|---|---|---|
| C1 | HEAD short `d2aefdd`, full `d2aefdd9ccdcb85524cfb731084e32aa1ff74e0f` (`STATUS2-AUDIT.md`) | HEAD short `75489cf`, full `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c` (inventory log); lane-start/PUSH73 HEAD `2e0f16ea`, full `2e0f16eafe1389e96840382ed7554c31eccbd681`, is its parent (PUSH73/PUSH74 lanes) | CHANGED |
| C2 | Tag `v0.1.0-alpha` only, target `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (`STATUS2-AUDIT.md`) | `git tag -l 'v*' = v0.1.0-alpha`; target full `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb` (inventory log); `v0.2.0-alpha-absent` (RELEASE4) | UNCHANGED |
| C3 | Remote HEAD == local HEAD (`STATUS2-AUDIT.md`) | `ls-remote origin HEAD = 75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c HEAD` == local HEAD (inventory log) | UNCHANGED |
| C4 | Photo outstanding: no photo received/transcribed, outcome class unrecorded (`STATUS2-AUDIT.md` C4, RELEASE3 G1) | Still outstanding: RELEASE4 G1 `BLOCKED-SNAPSHOT`, "No photo received/transcribed, outcome class unrecorded"; HANGSYNTH8 residual (i) unmodelled photo text unchanged, rank 1 of 4 | UNCHANGED |
| C5 | Feed basis unblocked: `FEEDTOML2_VERDICT=DEVICE-INDEPENDENT-FEED`, `FEEDWEB4_VERDICT=SWEET-REPO-FOUND`, sweet repo `https://github.com/CrackerCat/UniXNU-sweet` (`STATUS2-AUDIT.md` C5) | Basis completed: FEEDRESTORE4 fetch rc0 landed (`FETCH_RC=0`, `PIN-MISMATCH`); `FEEDHASH_VERDICT=HASH-EXPLAINED` — schema1 ref `release/202608` vs schema2 commit (see §Feed) | CHANGED |
| C6 | Feed dir `mu_basecore-8f10084c` ABSENT (`STATUS2-AUDIT.md` C6) | Still absent at inventory: `mu_basecore-8f10084c` ABSENT, `mu_basecore-89034cbb` PRESENT (inventory log); exact-name path = FEEDRESTORE5 schema2 refetch (snapshot state, §Feed) | UNCHANGED |
| C7 | Disk post-reclaim `9429254144`, STATUS2 live `8997023744` (`STATUS2-AUDIT.md` C7) | Live inventory `7998124032` (2026-12-12T01:21:36+02:00, volatile; see §Disk); TMPIMAGE4 census tokens carried in §Tmp | CHANGED |
| C8 | Flash gates added GUIDE26 `4 gate lines inserted` + GUIDE27 `7 gate lines added` (`STATUS2-AUDIT.md` C8) | Further gates: GUIDE31 STOCK-READY A-9/A-10 GATED (gate L10/flash L11 bisect `1517568`; gate L37/flash L38 stock boot); `ungated=[]` real ungated flash lines now 0 in STOCK-READY.md | CHANGED |
| C9 | PHONE-READY U-gaps closed `U-gaps closed (8/8)` (`STATUS2-AUDIT.md` C9, GUIDE28) | No contradicting evidence in sources read; RELEASE4 G5/G7 doc gates still blocked for FD12+ wording (not a U-gap reopening) | UNCHANGED |
| C10 | FLASHDRY G1–G3 missing from all flow docs, GUIDE28 untouched (`STATUS2-AUDIT.md` C10) | Still absent in sources read: no G1–G3 closure recorded in GUIDE31 / RELEASE4 / HANGSYNTH8; RELEASE4 G5 `STILL-BLOCKED` (edited docs + FD12+ tokens missing) | UNCHANGED |
| C11 | Release gates `PASS: 0 BLOCKED: 7`, host-only 5 / device 2, no `v0.2.0-alpha` (`STATUS2-AUDIT.md` C11) | Same counts in RELEASE4: `PASS: 0 BLOCKED: 7`; host gates rechecked 0/5 closed — `CLOSED-EVIDENCE-PRESENT: 0`, `HOST-GATES-CHECKED: 5`, `STILL-BLOCKED: 4`, `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` (G2/G5/G6/G7 + G3); tag still `v0.1.0-alpha` only | UNCHANGED |
| C12 | `FETCH_ATTEMPT=1`, `FETCH_RC=1`, `FEEDRESTORE3_VERDICT=STOP-FETCH-RC1` (`STATUS2-AUDIT.md` C12) | Correct-path fetch landed: FEEDRESTORE4 `FETCH_RC=0`, `FEEDRESTORE4_VERDICT=PIN-MISMATCH`, found `mu_basecore-89034cbb` at commit `cfb93724a06ff86ff5ba971413368a7809ee42a5`; exact-name dir still ABSENT (C6) | CHANGED |

## Git / tags (snapshot-or-absent siblings stated)

- HEAD short `75489cf`; HEAD full
  `75489cfd59bcef1c8ba4b6279cdfa7fda0392e7c` (inventory log). Lane-start
  HEAD was `2e0f16ea` (`2e0f16eafe1389e96840382ed7554c31eccbd681`, the
  PUSH73 commit, parent of `75489cf`); STATUS2 snapshot was `d2aefdd`.
  Commit `75489cf` subject: "work: protocol gate+G lines, stock-ready
  gates, triage1, tmp cleanups, feedrestore4+feedhash, push73 record".
- Tag `v0.1.0-alpha` target full
  `e5b8ea1226a9188d2f65f9e3c7e83b5927e053bb`; only `v*` tag. No
  `v0.2.0-alpha` tag (`v0.2.0-alpha-absent`, RELEASE4).
- Remote match: `git ls-remote origin HEAD` == local HEAD full SHA at
  inventory.
- `PUSH74-AUDIT.md`: ABSENT at this lane's first check, PRESENT at
  inventory (snapshot-or-absent state only; its commit is HEAD
  `75489cf` above, parent `2e0f16ea`). `PUSH73-AUDIT.md`: PRESENT —
  commit `2e0f16eafe1389e96840382ed7554c31eccbd681`, remote==HEAD at
  its lane.

## Device

- Photo still outstanding (C4). RELEASE4 G1/G4 remain
  `BLOCKED-SNAPSHOT`: exact unblock is photo file + full transcription
  (all visible lines, last line first) with class letter recorded.
- `acpi/HANGSYNTH8-AUDIT.md` delta rows D8-01..D8-04 (feed facts only,
  boot-cause effect NONE on every row): D8-01 `FETCH-RC0`, D8-02
  `PIN-MISMATCH` (found `mu_basecore-89034cbb`, expected
  `mu_basecore-8f10084c` ABSENT), D8-03 `SWEET-REPO-DEVICE-PATH`,
  D8-04 `EXAMPLE-DEAD-END` (SM8550 example rc1
  `REQUIRED_SOC_COMMIT`). Registry carried `29 DEAD=27 LIVE=2`,
  `LIVE-RESIDUALS-V8: 4` order confirmed, `TREE-LEAVES: 14` unchanged.
  No device boot claimed this lane.

## Feed section

HASH-EXPLAINED (`FEEDHASH-AUDIT.md`, `FEEDHASH_VERDICT=HASH-EXPLAINED`):
both dir hashes come from the same current `_clone_dir` code,
`sha1(f'{git}\n{revision}')[:8]` with the full
`https://github.com/microsoft/mu_basecore.git` URL. Only the revision
operand differs: schema_version==2 → full commit
`cfb93724a06ff86ff5ba971413368a7809ee42a5` → `8f10084c` (expected);
schema1 (sweet board has no `schema_version`, defaults to 1) → ref
`release/202608` → `89034cbb` (found). Schema1 `release/202608` vs
schema2 commit — same fetched content commit, different dir-name key.

- Exact-name path = FEEDRESTORE5 schema2 refetch (snapshot state):
  `FEEDRESTORE5-AUDIT.md` ABSENT at this lane's first check, PRESENT
  at inventory 2026-12-12T01:21:36+02:00; `tmp/phase-feedrestore5/`
  PRESENT (scratch `gates.txt`) and `logs/phase-feedrestore5-*.log`
  present — schema2 refetch in flight/heavy, state only. No
  FEEDRESTORE5 outcome folded into this audit.
- Live feed dirs at inventory: `mu_basecore-8f10084c` ABSENT,
  `mu_basecore-89034cbb` PRESENT at commit
  `cfb93724a06ff86ff5ba971413368a7809ee42a5` (FEEDHASH/FEEDRESTORE4).
- GENFW-BINARY-GAP: `BaseTools/Source/C/bin/GenFw` ABSENT in found
  `mu_basecore-89034cbb` (BinWrappers `PosixLike/GenFw` wrapper
  present only). Renaming/repoint alone does not pass Gate 3A; MODE-A
  remains blocked on exact-name + GenFw-binary gap. Restored≠approved
  (HANGSYNTH8 D8-01/D8-02).

## Disk

- STATUS2 tokens: `8024834048` (STATUS1), post-reclaim `9429254144`
  (TMPRM1), STATUS2 live `8997023744`, margin `582914048` / gate
  `7441920000` (STATUS1-era).
- Live at inventory: `DF_FREE 7998124032` (2026-12-12T01:21:36+02:00).
  Readings minutes earlier this lane ranged higher (`8314589184` at
  first check) and fell during inventory — concurrent sibling-lane
  activity on the same filesystem. Volatile; not STATUS3 consumption.

## Tmp

`TMPIMAGE4-AUDIT.md` census post TMPRM2/TMPRM3 deletions (census
2026-12-12T01:19:29+02:00, carried here; no new census this lane):

- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_PHASE_DIRS_LIVE 6
- NONZERO_TOTAL_BYTES 7622662
- NONZERO_EXCL_TODAY_ACTIVE 4 (7615140 B)
- STOCKXBL_PRESENT True (`tmp/stockxbl`, not a phase-* dir)
- TMPRM3 deletions done: `tmp/phase-sectouch` ABSENT,
  `tmp/phase-fvsize` ABSENT (171585 B pair); TMPRM2 targets
  `phase-prodimg2`/`phase-vendrv`/`phase-fd9` ABSENT (3).
- Remaining nonzero (depth≤2): phase-pack10 5816676, phase-fd10
  1668659, phase-ipa 117808, phase-drivers2 11997, plus today-mtime
  phase-feedhash/phase-tmprm3 (ACTIVE-UNKNOWN, all rows).

Live at STATUS3 inventory (listdir only, churny): `tmp/` 38 names,
28 `phase-*` dirs — sibling scratch (`phase-feedrestore5`,
`phase-guide32`, `phase-health9`) present; membership churned since
TMPIMAGE4. No tmp deletions this lane.

## Docs gates

- GUIDE26/27 gate lines (STATUS2 C8) carried. GUIDE31
  (`GUIDE31-AUDIT.md`): STOCK-READY.md A-9/A-10 now GATED — bisect
  gate `1517568 B must be ≤ BOOT size` directly above flash L11;
  generic decompressed-stock-boot gate directly above flash L38;
  post-edit 42 lines, token lines 5→7, real ungated flash lines 0.
  `test-safety1.py` rc1 there is stale-census only (195 vs 190), no
  prohibition failure; not edited by this lane.
- PHONE-READY U-gaps (C9) and FLASHDRY G1–G3 absence (C10) unchanged
  in sources read (see delta table).

## Release gates

`RELEASE4-AUDIT.md` (host gates G2,G3,G5,G6,G7 rechecked):

- `GATE-CRITERIA: 7`
- `HOST-GATES-CHECKED: 5` — 0/5 host gates closed
- `CLOSED-EVIDENCE-PRESENT: 0`
- `STILL-BLOCKED: 4` — G2, G5, G6, G7
- `EVIDENCE-FORM-UNPRODUCIBLE-HERE: 1` — G3 (needs a build)
- `DEVICE-SNAPSHOT-BLOCKED: 2` — G1, G4 (photo)
- `PASS: 0 BLOCKED: 7`

Counts unchanged from STATUS2/RELEASE3 (C11); new in RELEASE4 is the
per-gate host evidence verdict (0/5), not a pass. No tag created.

## Harness / seed / cleanup

- `scripts/test-status3.py` (stdlib only, `nice -n 10`, ≤60s): audit
  tokens (HEAD tokens `75489cf` + full SHA and lane-start `2e0f16ea`
  + full SHA, tag target `e5b8ea1` full, feed tokens `89034cbb` /
  `8f10084c` / `HASH-EXPLAINED` / `release/202608` / GENFW-BINARY-GAP,
  disk tokens `7998124032` / `9429254144`, tmp tokens, GUIDE31 gate
  token `1517568`, RELEASE4 counts, HANGSYNTH8 D8 tokens, delta counts
  `CLAIMS: 12` / `CHANGED: 5` / `UNCHANGED: 7`), named-source tokens
  per source file above, and the ≤200KB size guard per named source
  (oversize ⇒ size recorded + skip-with-token, token check skipped).
- Seed `--seed`: copies this audit to `tmp/phase-status3/seed-audit.md`,
  flips HEAD tokens `75489cf` -> `75489cX` and `2e0f16ea` ->
  `2e0f16eX` (all occurrences in the copy); seeded verify must FAIL
  rc1; production audit untouched; seed copy self-cleans (scratch dir
  removed by harness).
- Cleanup: `tmp/phase-status3/` removed at lane end, verified absent.
  Logs: `logs/phase-status3-*.log`.
  Deliverables only: `STATUS3-AUDIT.md`, `scripts/test-status3.py`,
  `logs/phase-status3-*.log`.
