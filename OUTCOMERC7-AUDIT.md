# OUTCOMERC7-AUDIT — OUTCOME-AUDIT.md re-validated (static only)

Lane OUTCOMERC7. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO
doc edits to `OUTCOME-AUDIT.md` (this audit + `scripts/test-outcomerc7.py`
+ logs are the only writes). Python reads only (`nice -n 10`, ≤60s).
Scratch ONLY `tmp/phase-outcomerc7/` (seed copy, self-cleaned, verified
absent at end). Git read-only. Logs `logs/phase-outcomerc7-*.log`.
Never create/edit `scripts/test-outcome4.py` (obsolete exact4 name,
not used in this lane).

Sources read live: `OUTCOMERC6-AUDIT.md` (`OUTCOME-CURRENT` @
`cfdbd53255a7923924e467483b7e52ccb9d1950f`, short `cfdbd53`),
`GUIDE46-AUDIT.md` (§0 `37 → 48` + §2 boot12-fd12 row),
`OUTCOME-AUDIT.md` live (189 lines, `DECISION-ROWS: 27`),
`PHOTO-INTAKE.md` live (48 lines), `FD12BUILD-AUDIT.md`
(boot12-fd12 token: packed `out/Mu-a71-boot12-fd12.img` sha256
`5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
1564672 B, lines 18-20 and pack table line 200),
`DEVSESS12-AUDIT.md` (`SPEC-CURRENT` @
`093a3aec29c966d0f660da13fcca2df228e27078`, short `093a3ae`).
Live probe: `logs/phase-outcomerc7-live.log` (HEAD
`093a3aec29c966d0f660da13fcca2df228e27078`, short `093a3ae`, at probe
time; git diff vs `cfdbd53` and vs `36cbb96` and vs `9c3d5ff` and vs
`093a3ae` over OUTCOME/PHOTO/FD12BUILD/GUIDE46 = empty).

## Verdict in one line

`OUTCOME-CURRENT`: 0 stale items live in `OUTCOME-AUDIT.md`.
R01–R27 intact (27/27), §0 48-line token live, §2 boot12-fd12 row
live, `67108864` absent-and-correctly-absent (web-only candidate,
no dump/GO claim in OUTCOME; gate stays measured pit-parse,
`BOOT-SIZE-NOT-FOUND` fallback). Not `OUTCOME-STALE`.

Counts (live): `DECISION-ROWS: 27` == R-row count 27 (R01..R27
sequential, no dup/gap); `AMBIGUITY-ROWS: 8` == AM rows 8;
`NOFLASH-ROWS: 6` == NF rows 6.

## Check table (check → live quote verbatim → verdict)

| # | Check | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | R01–R27 intact? | `OUTCOME-AUDIT.md:42` "`DECISION-ROWS: 27`"; R-rows R01..R27 sequential count 27, AM 8, NF 6 (live log) | MATCH |
| 2 | §0 48 live? | `OUTCOME-AUDIT.md:52` "`PHOTO-INTAKE.md` \| PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source" (= GUIDE46 "After" line 25); live `PHOTO-INTAKE.md` = 48 lines; `37 lines` count 0 in OUTCOME live | MATCH |
| 3 | §2 boot12-fd12 row live with sha token? | `OUTCOME-AUDIT.md:142` "\| `out/Mu-a71-boot12-fd12.img` \| 1564672 \| `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` \| ⚠ oversize-flag (>1533952 B, fit NOT claimed); Stage 3 late flash candidate, device-gated; pit gate still required \|" (= GUIDE46 "After" line 38); full sha + 1564672 B match `FD12BUILD-AUDIT.md` lines 18-20/200; R27 short token `5b82dc20…ae5db15` also live at `OUTCOME-AUDIT.md:107`; boot12-fd12 token live | MATCH |
| 4 | `67108864` absent-and-correctly-absent? | 0× in `OUTCOME-AUDIT.md` live (live log); web-only per `DEVSESS12-AUDIT.md` rows 16/23 (`16384 × 4096 = 67108864` B, `SPEC-CURRENT` @ `093a3ae`): clears arithmetically, measured-dump-governs → STOP. OUTCOME gate stays measured pit-parse (`img size must be ≤ BOOT size else STOP`; `BOOT-SIZE-NOT-FOUND`), never web-size GO, no dump claim invented | MATCH — correctly absent, not stale |
| 5 | Prior `OUTCOMERC6-AUDIT.md` (`OUTCOME-CURRENT` @ `cfdbd53`) still holds? | OUTCOMERC6 rows 1-4 (48 token, §2 row, R01–R27, `67108864` absent) all re-verified live above; no OUTCOME/PHOTO/FD12BUILD/GUIDE46 diff vs `cfdbd53` or `36cbb96` or `9c3d5ff` or `093a3ae` (live log; HEAD `093a3ae` at probe) | MATCH — 0 row-class stale remain |

## STALE verbatim

No STALE item live against `OUTCOME-AUDIT.md` in this lane.
Prior verbatim stale items, resolved by GUIDE46 fold (per
`OUTCOMERC6-AUDIT.md` § STALE, unchanged live):

1. STALE — "`PHOTO-INTAKE.md` | PRESENT (landed, 37 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source" → live token now `PRESENT (landed, 48 lines)` (row 2). Absent live: `37 lines` count 0.
2. MISSING — "`OUTCOME-AUDIT.md` §2 gate table `:131-141` lists 9 imgs (bisect..r09rev)" with no `out/Mu-a71-boot12-fd12.img` §2 row → row now live at `:142` (row 3).

No new STALE verbatim found this lane; verdict stays
`OUTCOME-CURRENT`, not `OUTCOME-STALE`.

## Harness / seed / cleanup

- `scripts/test-outcomerc7.py` (stdlib only, `nice -n 10` ≤60s):
  asserts tokens in this audit — `OUTCOME-CURRENT`, `67108864`,
  `BOOT-SIZE-NOT-FOUND`, boot12-fd12 token, boot12-fd12 sha-short token
  `5b82dc20…ae5db15`, full fd12 sha
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`,
  `out/Mu-a71-boot12-fd12.img`, `DECISION-ROWS: 27`,
  `PRESENT (landed, 48 lines)`, `SPEC-CURRENT`, `cfdbd53`,
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`, `36cbb96`,
  `36cbb9636f2256aaafe85f37249f2a323549e95e`, `9c3d5ff`,
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`, `093a3ae`,
  `093a3aec29c966d0f660da13fcca2df228e27078`, `1564672`,
  `Stage 3 late flash candidate, device-gated; pit gate still required`,
  `tmp/phase-outcomerc7/`, `test-outcomerc7` — plus live checks:
  OUTCOME `DECISION-ROWS: 27` == R01–R27 count 27 sequential,
  AM 8 / NF 6, `37 lines` absent, `67108864` absent in OUTCOME,
  §2 boot12-fd12 row (1564672 + full sha + Stage 3 gate wording),
  PHOTO == 48 lines, FD12BUILD sha+1564672 present. Scratch only
  `tmp/phase-outcomerc7/`, self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-outcomerc7/`,
  flips token `OUTCOME-CURRENT` → `OUTCOME-STALE` in the copy,
  validates copy → FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-outcomerc7-live.log`,
  `logs/phase-outcomerc7-harness.log` (PASS rc0),
  `logs/phase-outcomerc7-seed.log` (FAIL rc1 expected),
  `logs/phase-outcomerc7-pass-postclean.log` (post-cleanup PASS rc0),
  `logs/phase-outcomerc7-cleanup.log` (scratch absent).

Deliverables only: this audit (`OUTCOMERC7-AUDIT.md`),
`scripts/test-outcomerc7.py`, `logs/phase-outcomerc7-*.log`.
No doc edited, no build, no device ops in this lane.
