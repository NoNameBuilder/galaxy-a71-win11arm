# OUTCOME3-AUDIT — OUTCOME-AUDIT.md re-validated post GUIDE46 fold (static only)

Lane OUTCOME3. LIGHT only: NO EMULATION/QEMU ever, NO builds, NO device
ops, NO doc edits (this audit + `scripts/test-outcome3.py` + logs are the
only writes). Python reads only (`nice -n 10`, ≤60s). Scratch ONLY
`tmp/phase-outcome3/` (seed copy, self-cleaned, verified absent at end).
Git read-only. Logs `logs/phase-outcome3-*.log`.

Sources read live: `GUIDE46-AUDIT.md` (§0 `37 → 48` + §2 boot12-fd12 row),
`OUTCOME2-AUDIT.md` (prior narrow stale list: §0 37-vs-48, §2 missing
boot12-fd12 row), `OUTCOME-AUDIT.md` live (189 lines, `DECISION-ROWS: 27`),
`PHOTO-INTAKE.md` live (48 lines), `FD12BUILD-AUDIT.md` (boot12-fd12 token:
packed `out/Mu-a71-boot12-fd12.img` sha256
`5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
1564672 B, lines 18-20 and pack table line 200),
`BISECT3-AUDIT.md` (`SPEC-CURRENT`), `DEVSESS4-AUDIT.md` (`SPEC-CURRENT`).

## Verdict in one line

`OUTCOME-CURRENT`: 0 stale items remain in `OUTCOME-AUDIT.md` live.
Both OUTCOME2 narrow stale items are resolved by the GUIDE46 fold
(§0 48-line token live, §2 boot12-fd12 row live); decision rows
R01–R27 intact (27/27); `67108864` still absent-and-correctly-absent
(web-only candidate, no dump claim in OUTCOME).

Counts (live, `logs/phase-outcome3-live.log`): `DECISION-ROWS: 27`
token == R-row count 27 (R01..R27 sequential, no dup/gap);
`AMBIGUITY-ROWS: 8` == AM rows 8; `NOFLASH-ROWS: 6` == NF rows 6.

## Check table (check → live quote verbatim → verdict)

| # | Check | Live source quote (verbatim) | Verdict |
|---|---|---|---|
| 1 | §0 PHOTO 48 live? | `OUTCOME-AUDIT.md:52` "`PHOTO-INTAKE.md` \| PRESENT (landed, 48 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source" (= GUIDE46 "After" line 25); live `PHOTO-INTAKE.md` = 48 lines; `37 lines` count 0 in OUTCOME live | MATCH — OUTCOME2 STALE 1 resolved by GUIDE46 Fix 1 |
| 2 | §2 boot12-fd12 row live with sha token? | `OUTCOME-AUDIT.md:142` "\| `out/Mu-a71-boot12-fd12.img` \| 1564672 \| `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15` \| ⚠ oversize-flag (>1533952 B, fit NOT claimed); Stage 3 late flash candidate, device-gated; pit gate still required \|" (= GUIDE46 "After" line 38); full sha + 1564672 B match `FD12BUILD-AUDIT.md` lines 18-20/200; R27 short token `5b82dc20…ae5db15` also live at `OUTCOME-AUDIT.md:107` | MATCH — OUTCOME2 STALE 2 resolved by GUIDE46 Fix 2 |
| 3 | R01–R27 intact? | `OUTCOME-AUDIT.md:42` "`DECISION-ROWS: 27`"; R-rows R01..R27 sequential count 27, AM 8, NF 6 (live log); GUIDE46 preserved: `git diff -- OUTCOME-AUDIT.md` = 1 line modified (§0) + 1 line added (§2 row) only, no decision-row changes | MATCH — GUIDE46 fold touched no R-row |
| 4 | `67108864` absent-and-correctly-absent? | 0× in `OUTCOME-AUDIT.md` live, 0× in `BISECT-PROTOCOL.md`, 0× in `PHOTO-INTAKE.md` (live log); live only as web candidate: `DEVSESS4-AUDIT.md:60` "`16384 × 4096 = 67108864` B", `BISECT3-AUDIT.md:46` "web `16384 × 4096 = 67108864` B clears arithmetically, measured-dump-governs → STOP all." OUTCOME gate stays measured pit-parse (`img size must be ≤ BOOT size else STOP`; `BOOT-SIZE-NOT-FOUND`), never web-size GO, no dump claim invented | MATCH — correctly absent, not stale (OUTCOME2 row 8 / GUIDE46 lines 47-49) |
| 5 | Prior OUTCOME2 stale list (§§ STALE/MISSING 1-4) | 1 (§0 37 lines) → row 1 MATCH; 2 (§2 missing boot12-fd12 row) → row 2 MATCH; 3 (`67108864` missing-token context, not row stale) → row 4 still correctly absent; 4 (PHOTO no FD12 §5 field / BISECT Stage-3 table no FD12 row, live-source gap not row stale) → unchanged context, OUTCOME R27 "boot12-fd12 branches words-only, no next asset named" remains accurate | MATCH — 0 row-class stale remain |

## STALE verbatim

No STALE item live against `OUTCOME-AUDIT.md` after the GUIDE46 fold.
Prior verbatim stale items, now resolved (OUTCOME2-AUDIT.md:48-58):

1. STALE — "`PHOTO-INTAKE.md` | PRESENT (landed, 37 lines) — intake fields §1 img/sha/BOOT/heimdall/gate, §2 first/last/ASSERT/`MemoryBaseAddress=`/`Exception at`/blank-frozen, §3 classes A–D, §4 next-step lines; used as the intake-field source" → live token now `PRESENT (landed, 48 lines)` (row 1).
2. MISSING — "`OUTCOME-AUDIT.md` §2 gate table `:131-141` lists 9 imgs (bisect..r09rev)" with no `out/Mu-a71-boot12-fd12.img` §2 row → row now live at `:142` (row 2).

Context notes carried from OUTCOME2 rows 3-4 / row 7-8 (`67108864`
web-only, PHOTO/BISECT·Stage-3 FD12-field gap) are unchanged and were
ruled "not a row defect" / "live-source gap" in OUTCOME2; they do not
flip `OUTCOME-CURRENT` to `OUTCOME-STALE`.

## Harness / seed / cleanup

- `scripts/test-outcome3.py` (stdlib only, `nice -n 10` ≤60s): asserts
  tokens in this audit — `OUTCOME-CURRENT`, `67108864`,
  `BOOT-SIZE-NOT-FOUND`, boot12-fd12 sha-short token
  `5b82dc20…ae5db15`, full fd12 sha
  `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`,
  `out/Mu-a71-boot12-fd12.img`, `DECISION-ROWS: 27`,
  `PRESENT (landed, 48 lines)`, `SPEC-CURRENT`, `tmp/phase-outcome3/`,
  `test-outcome3` — plus live checks: OUTCOME `DECISION-ROWS: 27` ==
  R01–R27 count 27 sequential, AM 8 / NF 6, `37 lines` absent,
  `67108864` absent in OUTCOME, §2 boot12-fd12 row (1564672 + full
  sha + Stage 3 gate wording), PHOTO == 48 lines, FD12BUILD
  sha+1564672 present. Scratch only `tmp/phase-outcome3/`,
  self-cleaned every exit.
- Seed `--seed`: copies this audit into `tmp/phase-outcome3/`, flips
  token `OUTCOME-CURRENT` → `OUTCOME-STALE` in the copy, validates
  copy → FAIL rc1 expected; production audit untouched.
- Logs: `logs/phase-outcome3-live.log`,
  `logs/phase-outcome3-harness.log` (PASS rc0),
  `logs/phase-outcome3-seed.log` (FAIL rc1 expected),
  `logs/phase-outcome3-pass-postclean.log` (post-cleanup PASS rc0),
  `logs/phase-outcome3-cleanup.log` (scratch absent).

Deliverables only: this audit (`OUTCOME3-AUDIT.md`),
`scripts/test-outcome3.py`, `logs/phase-outcome3-*.log`. No doc edited,
no build, no device ops in this lane.
