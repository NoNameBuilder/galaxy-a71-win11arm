# READMEFIX2 audit — test-readme7 obsolete asserts fixed after README8

Host-only Python harness fix, no QEMU/emulation, no builds, no device
ops. Only existing project file edited: `scripts/test-readme7.py`
(token updates only, no logic changes). New files: this audit,
`logs/phase-readmefix2-*.log`. Scratch only `tmp/phase-readmefix2/`
(deleted, verified absent; see Cleanup for the seed subdir note).
Git read-only only.

## Repro (pre-edit, `logs/phase-readmefix2-repro.log`)

`timeout 60 nice -n 10 python3 scripts/test-readme7.py` -> `RESULT FAIL`, `RC=1`.
Exactly 2 failing asserts, verbatim:

```text
[FAIL] README contains 2 per batch '2 per batch' -- missing '2 per batch'
[FAIL] README contains guide13 row not claimed landed 'GUIDE13 audit absent' -- missing 'GUIDE13 audit absent'
```

Failing token lines in the pre-edit file:

```python
37:     ("2 per batch", "2 per batch"),
69:     ("guide13 row not claimed landed", "GUIDE13 audit absent"),
```

Matches `README8-AUDIT.md` § Harness results: `test-readme7.py`
post-edit FAIL rc1 — obsolete `2 per batch` token (replaced by
verified `36+1+2=39` arithmetic; SHAFIX21 fixed only 1) and obsolete
`GUIDE13 audit absent` token (GUIDE13 landed/pushed in PUSH57).

## Ground truth (`logs/phase-readmefix2-groundtruth.log`)

39-count line, `README.md:125`:

```text
SHAFIX3-22 fixed 39 harnesses since (36+1+2=39: SHAFIX21 +1, SHAFIX22 +2; README7-era SHAFIX3-20 fixed 36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed
```

PHONE-READY pointer landed, `README.md:100-101`:

```text
`PHONE-READY.md` PHOTO-INTAKE pointer landed per `RUNBOOK4-AUDIT.md`
(snapshot at lane start: audit present — not claimed pushed).
```

r08rev GUIDE13 landed, `README.md:172-174`:

```text
r08rev row landed per `GUIDE13-AUDIT.md` (pushed in PUSH57, HEAD `cfb1c885…` snapshot).
```

r11rev row `cacbb7ad`, `README.md:175-184`:

```text
`Mu-a71-boot-r11rev.img` (1564672 B, sha256 `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`, embedded FD sha256 `001cf95bd2ed1cbc4c4d69ad8ae94a3b0e1aa736720daad37a90a4346d25753e`; ⚠ oversize >1533952 B boot10 class, fit not claimed, `TEST-GUIDE.md` Boot image assets): B1-split R11-only asset, present host-side (`R11FD2-AUDIT.md`), flash gated on photo (BISECT-PROTOCOL Stage 3 B1) — **NOT a fix**. `TEST-GUIDE.md` r11rev row landed per `GUIDE13-AUDIT.md` (pushed in PUSH57, HEAD `cfb1c885…` snapshot).
```

Obsolete tokens absent from current `README.md`: `2 per batch`,
`GUIDE13 audit absent` (grep verified, groundtruth log).

## Edits (`logs/phase-readmefix2-diff.log`, token updates only)

| Area | Before | After |
|---|---|---|
| New fixed count | `NEW_COUNT = "SHAFIX3-20 fixed 36 harnesses"` | `NEW_COUNT = "SHAFIX3-22 fixed 39 harnesses"` (36 wording kept as new `README7-era count kept` token, per README:125 prior-era clause) |
| Per-batch (failing) | `("2 per batch", "2 per batch")` | `("count arithmetic 39", "36+1+2=39")` |
| GUIDE13 absent (failing) | `("guide13 row not claimed landed", "GUIDE13 audit absent")` | `("guide13 row landed pushed PUSH57", "GUIDE13-AUDIT.md` (pushed in PUSH57")` |
| r11rev present-truth | — | `("r11rev full sha", "cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b")`, `("r11rev artifact", "Mu-a71-boot-r11rev.img")` |
| PHONE-READY landed | `PHONE-READY.md` pointer only | added `("PHONE-READY PHOTO-INTAKE pointer landed", "PHOTO-INTAKE pointer landed per `RUNBOOK4-AUDIT.md`")` |

Docstring updated to match (39 count, r11rev, GUIDE13 landed,
PHOTO-INTAKE pointer landed). No logic changes: `run_checks`, seed
handling and exit codes unchanged (seed strips `NEW_COUNT`, now the
39 token). All other tokens (snapshot 00:21 prior-v7 set, stock,
seclog/memmaprev/r08rev shas, oversize, regressions) untouched.

## Harness results

| Run | Result | Log |
|---|---|---|
| repro pre-edit | **FAIL rc1** (2 asserts above) | `logs/phase-readmefix2-repro.log` |
| `python3 scripts/test-readme7.py` post-edit | **PASS rc0** | `logs/phase-readmefix2-harness.log` |
| `--seed` (present in harness; strips `SHAFIX3-22 fixed 39 harnesses` in its hardcoded `tmp/phase-readme7/seed/` copy, self-cleans seed subdir) | **FAIL rc1**, expected (`RESULT FAIL (seed, expected)`) | `logs/phase-readmefix2-seed.log` |
| post-cleanup PASS | **PASS rc0** | `logs/phase-readmefix2-harness-postclean.log` |

## Cleanup

- `tmp/phase-readmefix2/` deleted; verified absent
  (`SCRATCH_ABSENT_OK`, `logs/phase-readmefix2-cleanup.log`).
- Seed mode uses hardcoded `tmp/phase-readme7/seed/` (pre-existing
  harness path, not this lane's scratch): seed subdir self-cleaned
  by the harness; the empty parent `tmp/phase-readme7/` left by
  `mkdir(parents=True)` was removed by this lane and verified
  absent in the same cleanup log. No other scratch used.
- Logs: `logs/phase-readmefix2-{repro,groundtruth,diff,harness,seed,cleanup,harness-postclean}.log`.
- Deliverables: `scripts/test-readme7.py` (edited), this audit,
  `logs/phase-readmefix2-*.log`. No QEMU, no builds.
