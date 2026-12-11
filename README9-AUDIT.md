# README9 audit — README.md status refresh v9 (lane README9)

Host-only docs edit, no QEMU/emulation, no builds. Only existing project
file edited: `README.md` (snapshot + count lines only; headings/structure
preserved). New files: this audit, `scripts/test-readme9.py`,
`logs/phase-readme9-*.log`. Scratch only `tmp/phase-readme9/` (deleted,
verified absent). Git read-only (`rev-parse`/`status`/`log -1`/`diff`)
for snapshot facts only; no push-state claim beyond snapshot wording.
Full diff: `logs/phase-readme9-diff.log` (README 413 -> 416 lines).
Pre-edit sha256 `5712cce9465f3208cf64d0b9ccbb6bff58db35f1622b2f2bd77dc4bf51039567`
(= README8 post-edit); post-edit sha256
`192877f366617450381a9d6aedcd22f8a45a3e734a167282c5fffd2bc581c36c`.

## Git snapshot (lane start, `logs/phase-readme9-snapshot.log`)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-12T00:53+02:00`; README `snapshot 00:53` |
| Local HEAD at capture/edit | `18a124567a8a9a280763d909247298d36da66da6` (`18a1245 work: health2 snapshot, Aloha surya memmap record, HANGSYNTH5, guide19 pit check, GenFw feed diagnosis, push62 record`); README snapshot wording only per `PUSH62-AUDIT.md`, `PUSH63` may land mid-lane |
| Dirty at capture | 124 uncommitted lane files (`git status --porcelain | wc -l`, first capture; siblings moved it during lane — snapshot claim only) |
| PUSH63 sibling | `PUSH63-AUDIT.md` absent at capture and at edit time — no claim beyond snapshot wording |
| Prior snapshots retained | v8 `snapshot 00:31`, 100 files, HEAD `cfb1c885…` per `PUSH57-AUDIT.md` (now labelled `Prior v8 snapshot:`); v7/v6/v5/v4 unchanged |

## Count recount (per audits, actual)

Baseline kept: fixes since 117/187 HARNSWEEP snapshot, not re-swept.

| Batch | Harnesses | Count |
|---|---|---:|
| SHAFIX3-22 (per `README8-AUDIT.md`) | 36+1+2 | 39 |
| SHAFIX23 (`SHAFIX23-AUDIT.md`) | `test-taswimint.py`, `test-touchhunt.py` | 2 |
| SHAFIX24 (`SHAFIX24-AUDIT.md`) | `test-touchint.py`, `test-ukeint.py` | 2 |
| SHAFIX25 (`SHAFIX25-AUDIT.md`) | `test-val6035.py`, `test-vendorpop.py` | 2 |
| SHAFIX26 (`SHAFIX26-AUDIT.md`) | `test-readme6.py` only (push57/58 obsolete-by-design, not counted) | 1 |
| SHAFIX27 (`SHAFIX27-AUDIT.md`) | `test-verify3.py`, `test-verifydrv.py` | 2 |
| **Total SHAFIX3-27** | 39+2+2+2+1+2 | **48** |

README line now: `SHAFIX3-27 fixed 48 harnesses since (39+2+2+2+1+2=48:
SHAFIX23 +2, SHAFIX24 +2, SHAFIX25 +2, SHAFIX26 +1, SHAFIX27 +2;
README8-era SHAFIX3-22 fixed 39 harnesses, README7-era SHAFIX3-20 fixed
36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era
SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed`.
Expected arithmetic confirmed against audits (no audit differed).

## r09rev mode — omit (present, STOP NEGATIVE, not PASS)

`R09FD3-AUDIT.md` absent at lane start/first captures; present by edit
time but verdict **STOP NEGATIVE — no FD/img produced**
(`out/Mu-a71-boot-r09rev.img` ABSENT before and after). PASS-asset
condition false → **no r09rev row added** (omit mode, no snapshot
sentence in README). `test-readme9.py` asserts `Mu-a71-boot-r09rev.img`
absent from README. No outcome claim beyond audit wording.

## Harness results

New `scripts/test-readme9.py` (tokens: `SHAFIX3-27 fixed 48 harnesses`,
`39+2+2+2+1+2=48`, SHAFIX23-27 batch tokens, prior-era 39/36/22/12,
snapshot 00:53/124/`18a1245…`/PUSH62/PUSH63-may-land, prior v8-v4,
stock/seclog/memmaprev/r08rev/r11rev/phone/runbook4/stage/regressions,
r09rev-absent check):

| Run | Result | Log |
|---|---|---|
| `test-readme9.py` | **PASS rc0** | `logs/phase-readme9-harness.log` |
| `--seed` (count token stripped in `tmp/phase-readme9/seed/`, self-cleaned) | **FAIL rc1** expected | `logs/phase-readme9-seed.log` |
| post-cleanup harness / seed | **PASS rc0 / FAIL rc1** | `logs/phase-readme9-harness-postclean.log`, `logs/phase-readme9-seed-postclean.log` |
| final (after final scratch removal) | **PASS rc0** | `logs/phase-readme9-harness-final.log` |
| `test-readme8.py` post-edit (unmodified, report-only) | **FAIL rc1** — obsolete tokens verbatim: `[FAIL] README contains count arithmetic 36+1+2=39 '36+1+2=39'`, `[FAIL] README contains SHAFIX21 +1`, `[FAIL] README contains SHAFIX22 +2`, `RESULT FAIL` (superseded by expanded 39+2+2+2+1+2=48 arithmetic; 39 kept as README8-era clause) | `logs/phase-readme9-existing-readme8.log` |

## Cleanup

- `tmp/phase-readme9/` deleted; verified absent (`SCRATCH_ABSENT_OK`,
  `logs/phase-readme9-cleanup.log`); post-cleanup seed recreated its
  seed subdir (self-cleaned), parent deleted again, final PASS after.
- Logs: `logs/phase-readme9-{snapshot,harness,seed,existing-readme8,diff,cleanup,harness-postclean,seed-postclean,harness-final}.log`.
- Deliverables only: `README.md` (edited), this audit,
  `scripts/test-readme9.py`, `logs/phase-readme9-*.log`. No QEMU, no builds.
