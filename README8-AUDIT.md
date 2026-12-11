# README8 audit — README.md status refresh v8 (lane README8)

Host-only docs edit, no QEMU/emulation, no builds, no device ops. Only
existing project file edited: `README.md` (surgical status refresh;
headings/structure/order preserved, no new section). New files: this
audit, `scripts/test-readme8.py`, `logs/phase-readme8-*.log`. Scratch
only `tmp/phase-readme8/` (deleted at end, verified absent). Git ops
read-only only: `git rev-parse HEAD` / `git status --porcelain` for
snapshot facts; no network check, no push-state claim beyond the
snapshot wording below.
Full unified diff: `logs/phase-readme8-diff.log` (README 398 -> 413
lines). Pre-edit sha256
`03e4a8afa96e40428a3bbd5ef7d1990f76ad0c67b30a80fb7e307992f34a08f1`
(= README7 post-edit sha); post-edit sha256
`5712cce9465f3208cf64d0b9ccbb6bff58db35f1622b2f2bd77dc4bf51039567`.

## Git snapshot facts (lane start, `logs/phase-readme8-snapshot.log`)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-12T00:31+0200` (first lane-start capture, since deleted), README line: `snapshot 00:31` |
| Local HEAD (`git rev-parse HEAD`) | `cfb1c885ba6c5656ffa72f89949d4736fdfb9f8b` — start HEAD recorded; `PUSH58` may land mid-lane, so README uses snapshot wording only |
| Snapshot basis | PUSH57 commit `cfb1c885…` per `PUSH57-AUDIT.md` (subject `work: TEST-GUIDE r08rev+r11rev asset rows, readme6 harness fix, push51 scoping, push56 record`); no network check this lane |
| Dirty total at lane start (`git status --porcelain`, first capture) | 100 uncommitted lane files at lane start (17 modified, 83 untracked); sibling lanes may move this mid-lane — README claims only the lane-start snapshot |
| Prior v7 snapshot retained | Labelled `Prior v7 snapshot: snapshot 00:21, 90 uncommitted lane files`, HEAD `99327f32d3b22ee8fb933e1d7406d0814140bbd0` per `PUSH53-AUDIT.md` |
| Prior v6/v5/v4 snapshots retained | v6 `snapshot 00:11`, 69 files, HEAD `cfeacfc83f6a43bb1a49687581e8466df8a38c45` per `PUSH50-AUDIT.md`; v5 `snapshot 23:45`, 43 files, HEAD `797086d3226352dc66c4d9ce2e0663a824d25669` per `PUSH47-AUDIT.md`; v4 `snapshot 23:26`, 34 files, HEAD `ca593b019faab9592979869b2de293ddab2fc382` |

## Stale claims list -> edit mapping

| # | Stale / missing claim | Evidence | Edit |
|---|---|---|---|
| 1 | Git snapshot paragraph pinned v7 HEAD `99327f32…` / `00:21` / 90 files as current | Lane-start snapshot facts above; `PUSH57-AUDIT.md` commit `cfb1c885…` | Lead snapshot now `snapshot 00:31, 100 uncommitted lane files at lane start`, HEAD `cfb1c885…` with snapshot-only/`PUSH58`-may-land wording per `PUSH57-AUDIT.md`; v7 snapshot retained below it labelled `Prior v7 snapshot:`; v6/v5/v4 retained unchanged |
| 2 | Harness line said SHAFIX3-20 fixed 36 since the 117/187 sweep, no later batches | Recount from audits (below) | One clause: `SHAFIX3-22 fixed 39 harnesses since (36+1+2=39: SHAFIX21 +1, SHAFIX22 +2; README7-era SHAFIX3-20 fixed 36 harnesses, README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed`; `117/187` + `HARNSWEEP-AUDIT.md` + `drift noted` kept, no new sweep/pass count claimed |
| 3 | r11rev asset absent from README Release assets (grep `r11rev`/`cacbb7ad`: absent pre-edit) | `R11FD2-AUDIT.md`: `out/Mu-a71-boot-r11rev.img` present host-side 1564672 B sha256 `cacbb7ad…0aab4b`, embedded FD `001cf95b…5753e`, B1-split V-R11only, flash gated on photo Stage 3 B1, NOT a fix; live sha256 re-verified this lane matches (`logs/phase-readme8-snapshot.log`). `TEST-GUIDE.md` r11rev row present (line 626) and pushed in PUSH57 | Added r11rev sub-row after r08rev, format mirroring r08rev row: size/full img+FD shas, ⚠ oversize >1533952 B fit-not-claimed + `TEST-GUIDE.md` Boot image assets, `B1-split R11-only asset, present host-side (R11FD2-AUDIT.md), flash gated on photo (BISECT-PROTOCOL Stage 3 B1) — NOT a fix`, plus closing clause `TEST-GUIDE.md r11rev row landed per GUIDE13-AUDIT.md (pushed in PUSH57, HEAD cfb1c885… snapshot)` |
| 4 | r08rev closing clause said `GUIDE13 audit absent — not claimed landed` (now false) | `GUIDE13-AUDIT.md` present; PUSH57 commit `cfb1c885…` includes GUIDE13 + `TEST-GUIDE.md` r08rev row (`PUSH57-AUDIT.md` whitelist/subject) | Closing clause now `TEST-GUIDE.md r08rev row landed per GUIDE13-AUDIT.md (pushed in PUSH57, HEAD cfb1c885… snapshot)` |
| 5 | `PHONE-READY.md` line carried no pointer-status claim | `RUNBOOK4-AUDIT.md` present at edit time (landed): PHOTO-INTAKE pointer added to `PHONE-READY.md` §2 step 4 | Added snapshot sentence after the runbook line: `` `PHONE-READY.md` PHOTO-INTAKE pointer landed per `RUNBOOK4-AUDIT.md` (snapshot at lane start: audit present — not claimed pushed).`` No snapshot-or-absent wording needed (audit landed, not absent) |

### Harness fixed-count recount (through SHAFIX22, from audits)

Baseline kept identical to README7: fixes since the `117/187`
HARNSWEEP snapshot, `not re-swept`.

| Batch | Harnesses | Count |
|---|---|---:|
| SHAFIX3-20 (per `README7-AUDIT.md` recount) | 18 batches × 2 | 36 |
| SHAFIX21 (`SHAFIX21-AUDIT.md`: only 1 stale FAIL in exhausted push50–53 window) | `test-push51.py` | 1 |
| SHAFIX22 (`SHAFIX22-AUDIT.md`: next two stale-token FAILs) | `test-scriptdiff.py`, `test-taswimfix.py` | 2 |
| **Total SHAFIX3-22** | 36+1+2 | **39** |

Preserved untouched: all headings/structure/order (no new section),
Safety, Verdict, Exact target, Boot model, Phase 2/3 dated history,
Layout, Host-side quick check body, Device-test status
(FD9/FD10/FD11/boot12/FD2/pristine `d6fb941a…` gate, Hang cause
unknown / GCD NEGATIVE wording), seclog/memmaprev/r08rev full shas +
oversize flags, stock pointer, stage-drivers `7b45ef9c…`
pushed-in-PUSH43 label, validator 74/0, vendor counts (109 staged /
110 on disk / 13 patched / SEC07150=20), `validate.py` sole FAIL
`iso-present`, WINDOWS-HOST-GUIDE pointers.

## Harness results

New `scripts/test-readme8.py` (stdlib only; tokens: new fixed count
`SHAFIX3-22 fixed 39 harnesses` + arithmetic `36+1+2=39` + SHAFIX21
+1 / SHAFIX22 +2 + prior-era 36/22/12 + no-new-pass-count; snapshot
00:31 + 100 files + HEAD `cfb1c885…` + PUSH57 + PUSH58-may-land +
prior v7/v6/v5/v4 snapshots; `STOCK-READY.md` kept; seclog/memmaprev/
r08rev/r11rev full shas + `cacbb7ad` prefix + r11rev size/B1-split/
present-host-side/NOT-a-fix + GUIDE13-landed-pushed-PUSH57; oversize/
fit-not-claimed + Boot image assets; `PHONE-READY.md` + RUNBOOK4
landed pointer; stage pushed label; regressions pristine `d6fb941a`,
DXE Heap, Hang cause unknown):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme8.py` | **PASS rc0** | `logs/phase-readme8-harness.log` |
| `--seed` (r11rev sha token stripped in `tmp/phase-readme8/seed/` copy, self-cleaned) | **FAIL rc1**, r11rev-token asserts | `logs/phase-readme8-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme8-harness-postclean.log`, `logs/phase-readme8-seed-postclean.log` |

Existing harness (unmodified, report-only):

| Run | Result | Log |
|---|---|---|
| `test-readme7.py` pre-edit | **PASS rc0** | `logs/phase-readme8-existing-readme7-pre.log` |
| `test-readme7.py` post-edit | **FAIL rc1 — 2 intended failures: obsolete `2 per batch` token (replaced by verified `36+1+2=39` arithmetic; SHAFIX21 fixed only 1) and obsolete `GUIDE13 audit absent` token (GUIDE13 landed/pushed in PUSH57)** | `logs/phase-readme8-existing-readme7.log` |

No harness edited; snapshot/count/stock tokens survive only in
explicitly prior-era clauses. The two post-edit old-harness failures
are intended truth changes, superseded by `test-readme8.py`.

## Cleanup

- `tmp/phase-readme8/` (lane-start status/head capture, pre-edit
  README copy, seed subdir) deleted; verified absent
  (`logs/phase-readme8-cleanup.log`: `SCRATCH_ABSENT_OK`).
  Post-cleanup and seed-postclean (recreates then self-cleans its
  seed subdir; recreated parent deleted again) re-verified after
  deletion.
- Logs: `logs/phase-readme8-{snapshot,existing-readme7-pre,harness,seed,existing-readme7,diff,harness-postclean,seed-postclean,cleanup,harness-final}.log` (final PASS rc0 after scratch removal).
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme8.py`, `logs/phase-readme8-*.log`. No device
  ops; git read-only snapshot only (`git rev-parse HEAD` /
  `git status --porcelain`). No QEMU, no builds.
