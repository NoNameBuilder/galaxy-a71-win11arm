# SHAFIX58-AUDIT — scripts/test-hangsynth60.py HEALTH89 `OUTCOME-CURRENT` FAIL already resolved, no edit

Lane SHAFIX58. Python harness only (`nice -n 10 timeout 60`, ≤60s each).
No emulation/QEMU, no builds/compiles. Scratch only
`tmp/phase-shafix58/` (removed, verified absent below).
Edited: NOTHING (`scripts/test-hangsynth60.py` untouched,
`acpi/HANGSYNTH60-AUDIT.md` untouched — STOP-as-fix, neither audit-token
append nor harness live-guard edit; race proven below).
Logs: `logs/phase-shafix58-*.log`.

HEAD: `d8f87e528cec20dd158bd5cbac672e2c0bd57567` at diag/cleanup
(`logs/phase-shafix58-diag.log`, `logs/phase-shafix58-cleanup.log`;
HEALTH89 turn HEAD moved `cfdbd532…` → `d8f87e5…` mid-sweep).

## HEALTH89 repro claim (verbatim)

HEALTH89-AUDIT.md Results table + FAIL-STATE classification:

```text
| scripts/test-hangsynth60.py | 1 | `FAIL  audit: token 'OUTCOME-CURRENT'` + `RESULT FAIL: 1` | logs/phase-health89-test-hangsynth60.log |
FAIL  audit: token 'OUTCOME-CURRENT'
RESULT FAIL: 1
```

(`logs/phase-health89-test-hangsynth60.log` same sole FAIL, `rc=1`.
HEALTH89 also recorded script ABSENT at prerun → PRESENT `14981 B` at
turn/end, and `acpi/HANGSYNTH60-AUDIT.md` PRESENT `34482 B` at
prerun/end — see Timing.)

## Repro now (verbatim; `logs/phase-shafix58-repro.log`)

| harness | rc | result |
|---|---|---|
| `scripts/test-hangsynth60.py` | 0 | `RESULT PASS` (all audit + live checks pass) |

Discrepancy is timing, not a live mismatch — see Diagnosis.

## Diagnosis: race, both sides quoted

- Harness side — `scripts/test-hangsynth60.py:29` (TOKENS, checked by
  `check()` against `acpi/HANGSYNTH60-AUDIT.md`):
  `"HANGSYNTH59-AUDIT.md","33646 B","407 lines","test-hangsynth59.py","14628 B","D59-01","D58-01","D56-01","OUTCOME-CURRENT","DECISION-ROWS: 27",`
- Audit side (live) — `acpi/HANGSYNTH60-AUDIT.md:279` (`34573 B`,
  token at byte offset `23308`, count `1`, line `65 B`):
  `D59-01 / STOCKSESS8 D58-01 / OUTCOMERC4 D57-02 (\`OUTCOME-CURRENT\``
  continued `:280` `` @`9c16c7472f13bdea40eab67cb9bec95db2085b72`, `DECISION-ROWS: 27` there) ``
  Live measured (`logs/phase-shafix58-diag.log`): token
  `'OUTCOME-CURRENT'` present, count 1.

Timing (in-flight HANGSYNTH60 landing raced HEALTH89's turn;
`logs/phase-shafix58-diag.log`, `HEALTH89-AUDIT.md:93,114`):

- HEALTH89 turn log `logs/phase-health89-test-hangsynth60.log`
  mtime `2026-12-12T04:32:58`, sole `FAIL` line is the token above,
  `RESULT FAIL: 1`, `rc=1`; HEALTH89 recorded audit `34482 B` at
  prerun/end, script `14981 B` at turn/end (landed between prerun
  and turn).
- `scripts/test-hangsynth60.py` mtime `2026-12-12T04:32:57`, size
  `14981 B`, sha256
  `9d5d24bc47057a5036280d177ee6c47289b52cba023615d2c6eb5fa67f60cc04`;
  `acpi/HANGSYNTH60-AUDIT.md` final mtime `2026-12-12T04:33:38`,
  size `34573 B`, sha256
  `1db44097609afe6109cc32107ea1bf1286632d1846a171850461b0a666b07219`.
  Delta `34573-34482 = 91 B`: the completed audit grew past the
  `34482 B` in-flight form HEALTH89 measured, after HEALTH89's turn
  (`HEALTH89-AUDIT.md` mtime `04:33:17`) and before HANGSYNTH60's own
  runs. The token-bearing carried-gate-words segment at `:279-280`
  was absent in the `34482 B` form HEALTH89 ran against.
- HANGSYNTH60's own logs then PASS: `logs/phase-hangsynth60-harness.log`
  (mtime `04:33:40`) `RESULT PASS`;
  `logs/phase-hangsynth60-postclean.log` (mtime `04:33:44`)
  `RESULT PASS`.

Source lineage is intact, not an omitted fold: `OUTCOMERC5-AUDIT.md`
(mtime `04:31:52`, `6205 B`) carries `` `OUTCOME-CURRENT` @``
`cfdbd53255a7923924e467483b7e52ccb9d1950f` (`cfdbd53`), and the
live `:279-280` wording cites the predecessor
`` (`OUTCOME-CURRENT` @`9c16c747…`) `` snapshot carried from v59 —
exactly the snapshot-token wording the harness pins. So at
HEALTH89's turn the audit was still the in-flight form without that
segment and the assert correctly failed; the HANGSYNTH60 lane itself
completed it ~40s later. Audit not corrupt/missing token now,
harness token not stale.

## Classification: ALREADY-RESOLVED (TRANSIENT-RACE at HEALTH89 turn) → STOP, NO EDIT

Per SHAFIX54/55/56/57 precedent (audit completed after health turn,
harness correct rc0, STOP no-edit): audit-token asserts are the live
contract and they PASS unchanged; token present at `:279`; hence no
edit. Neither audit-token append (token already live at `:279-280`)
nor live-guard token update (pinned wording already equals live
wording) applies. Docstring (`scripts/test-hangsynth60.py:2-4`)
is `"""test-hangsynth60.py — stdlib harness for
acpi/HANGSYNTH60-AUDIT.md.` / `Usage: nice -n 10 python3
scripts/test-hangsynth60.py [--seed]` / `--seed flips PASS-L5 ->
PASS-L9 in tmp copy (must FAIL rc1)."""` with no snapshot-frozen
statement, and the live audit now satisfies it.

Preserved unchanged: all of `scripts/test-hangsynth60.py` (sha256
`9d5d24bc47057a5036280d177ee6c47289b52cba023615d2c6eb5fa67f60cc04`
pre- and post-lane, incl. the `OUTCOME-CURRENT` assert :29, gate
asserts in §3/§6, seed path, and live checks) and
`acpi/HANGSYNTH60-AUDIT.md` (sha256
`1db44097609afe6109cc32107ea1bf1286632d1846a171850461b0a666b07219`
pre- and post-lane).

## Verification

| run | result | log |
|---|---|---|
| hangsynth60 repro (unchanged harness, live audit) | `RESULT PASS`, rc0 | `logs/phase-shafix58-repro.log` |
| OUTCOME-CURRENT seed (tmp copy in `tmp/phase-shafix58/`, token flipped to `OUTCOME-STALE!`, harness `check()` on copy) | sole `FAIL  seed: token 'OUTCOME-CURRENT'`, `RESULT FAIL (seed expected): 1`, rc1 | `logs/phase-shafix58-seed.log` |
| hangsynth60 post-fix (unchanged) | `RESULT PASS`, rc0 | `logs/phase-shafix58-postfix.log` |
| post-cleanup hangsynth60 | `RESULT PASS`, rc0 | `logs/phase-shafix58-postcleanup.log` |

## Cleanup

Scratch `tmp/phase-shafix58/` removed, verified absent
(`logs/phase-shafix58-cleanup.log` `SCRATCH_ABSENT_OK`);
`tmp/phase-hangsynth60/` absent (manual seed stayed in lane scratch;
harness `--seed` path not invoked this lane).
Deliverables only: untouched `scripts/test-hangsynth60.py`,
untouched `acpi/HANGSYNTH60-AUDIT.md`, `SHAFIX58-AUDIT.md`,
`logs/phase-shafix58-*.log`.
