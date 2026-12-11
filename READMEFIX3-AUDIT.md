# READMEFIX3 audit — test-readme8 obsolete asserts fixed after README9

Host-only Python harness fix, no QEMU/emulation, no builds. Only existing
project file edited: `scripts/test-readme8.py` (token updates only, no
logic changes). New files: this audit, `logs/phase-readmefix3-*.log`.
Scratch only `tmp/phase-readmefix3/` (deleted, verified absent; seed-mode
note under Cleanup). Git read-only only (`git diff`/`git status`).

## Repro (pre-edit, `logs/phase-readmefix3-repro.log`)

`nice -n 10 python3 scripts/test-readme8.py` -> `RESULT FAIL`, `rc=1`.
Exactly 3 failing asserts, verbatim:

```text
[FAIL] README contains count arithmetic 36+1+2=39 '36+1+2=39' -- missing '36+1+2=39'
[FAIL] README contains SHAFIX21 +1 'SHAFIX21 +1' -- missing 'SHAFIX21 +1'
[FAIL] README contains SHAFIX22 +2 'SHAFIX22 +2' -- missing 'SHAFIX22 +2'
```

Matches `README9-AUDIT.md` § Harness results (test-readme8 post-edit
FAIL rc1, same 3 obsolete tokens). Note: `new fixed count 39`
(`SHAFIX3-22 fixed 39 harnesses`) still substring-matched the README8-era
clause in README9 wording, but as the "new count" it is superseded by
the SHAFIX3-27/48 wording — updated to present-truth below, former
wording kept as `README8-era count kept` token.

## Ground truth (`logs/phase-readmefix3-groundtruth.log`)

Current count line, `README.md:128` (verbatim):

```text
SHAFIX3-27 fixed 48 harnesses since (39+2+2+2+1+2=48: SHAFIX23 +2, SHAFIX24 +2, SHAFIX25 +2, SHAFIX26 +1, SHAFIX27 +2; README8-era SHAFIX3-22 fixed 39 harnesses, README7-era SHAFIX3-20 fixed 36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed
```

Obsolete tokens absent from current `README.md`: `36+1+2=39`,
`SHAFIX21 +1`, `SHAFIX22 +2` (grep verified, groundtruth log).

r09rev: no `r09rev` / `Mu-a71-boot-r09rev.img` in `README.md` and no
r09rev assert in `scripts/test-readme8.py` (grep verified) — row omitted
per README9 STOP NEGATIVE omit mode; no assert to adjust, none added.

## Edits (`logs/phase-readmefix3-diff.log`, token updates only)

| Area | Before | After |
|---|---|---|
| New fixed count | `NEW_COUNT = "SHAFIX3-22 fixed 39 harnesses"` | `NEW_COUNT = "SHAFIX3-27 fixed 48 harnesses"` (39 wording kept as new `README8-era count kept` token) |
| Count arithmetic (failing) | `("count arithmetic 36+1+2=39", "36+1+2=39")` | `("count arithmetic 39+2+2+2+1+2=48", "39+2+2+2+1+2=48")` |
| Per-batch (failing) | `("SHAFIX21 +1", ...)`, `("SHAFIX22 +2", ...)` | `SHAFIX23 +2`, `SHAFIX24 +2`, `SHAFIX25 +2`, `SHAFIX26 +1`, `SHAFIX27 +2` (as written in README) |

Docstring updated to match (48 count, README8-era 39 kept). No logic
changes: `run_checks`, seed handling and exit codes unchanged. All
other tokens (snapshot 00:31 prior-v8 set, stock, seclog/memmaprev/
r08rev/r11rev shas, oversize, regressions) untouched.

## Harness results

| Run | Result | Log |
|---|---|---|
| repro pre-edit | **FAIL rc1** (3 asserts above) | `logs/phase-readmefix3-repro.log` |
| `python3 scripts/test-readme8.py` post-edit | **PASS rc0** | `logs/phase-readmefix3-harness.log` |
| `--seed` (seed mode present; strips r11rev sha token in its hardcoded `tmp/phase-readme8/seed/` copy, self-cleans seed subdir) | **FAIL rc1**, expected (`RESULT FAIL (seed, expected)`) | `logs/phase-readmefix3-seed.log` |
| post-cleanup PASS | **PASS rc0** | `logs/phase-readmefix3-harness-postclean.log` |

## Cleanup

- `tmp/phase-readmefix3/` deleted; verified absent
  (`SCRATCH_ABSENT_OK`, `logs/phase-readmefix3-cleanup.log`).
- Seed mode uses hardcoded `tmp/phase-readme8/seed/` (pre-existing
  harness path, not this lane's scratch): seed subdir self-cleaned by
  the harness; the empty parent `tmp/phase-readme8/` left by
  `mkdir(parents=True)` was removed by this lane and verified absent
  in the same cleanup log.
- Logs: `logs/phase-readmefix3-{repro,groundtruth,harness,seed,diff,cleanup,harness-postclean}.log`.
- Deliverables only: `scripts/test-readme8.py` (edited), this audit,
  `logs/phase-readmefix3-*.log`. No QEMU, no builds.
