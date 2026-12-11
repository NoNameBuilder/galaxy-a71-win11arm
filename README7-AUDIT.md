# README7 audit — README.md status refresh v7 (lane README7)

Host-only docs edit, no device ops, no QEMU, no builds. Only existing
project file edited: `README.md` (surgical status refresh;
headings/structure/order preserved, no new section). New files: this
audit, `scripts/test-readme7.py`, `logs/phase-readme7-*.log`. Scratch
only `tmp/phase-readme7/` (deleted at end, see Cleanup). Git ops
read-only only: `git rev-parse HEAD` / `git status --porcelain` for
snapshot facts; no network check, no push-state claim beyond the
snapshot wording below.
Full unified diff: `logs/phase-readme7-diff.log` (4 hunks;
README 381 -> 398 lines).
Pre-edit sha256
`04072b9ccc16392c45cc291a977d60487d42829a417d918b64a1bdc0fe4682af`
(= README6 post-edit sha); post-edit sha256
`03e4a8afa96e40428a3bbd5ef7d1990f76ad0c67b30a80fb7e307992f34a08f1`.

## Git snapshot facts (lane start, `logs/phase-readme7-snapshot.log`)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-12T00:21+0200` (first lane-start capture, `tmp/phase-readme7/git-start.txt`, since deleted), README line: `snapshot 00:21` |
| Local HEAD (`git rev-parse HEAD`) | `99327f32d3b22ee8fb933e1d7406d0814140bbd0` — start HEAD recorded; `PUSH54` may land mid-lane, so README uses snapshot wording only |
| Snapshot basis | PUSH53 commit `99327f32…` per `PUSH53-AUDIT.md` (subject `work: guide12 assets verify, push36-39 harness scoping, push52 record`); no network check this lane |
| Dirty total at lane start (`git status --porcelain`, first capture) | 90 uncommitted lane files at lane start (32 modified, 58 untracked); sibling lanes may move this mid-lane — README claims only the lane-start snapshot |
| Prior v6 snapshot retained | Labelled `Prior v6 snapshot: snapshot 00:11, 69 uncommitted lane files`, HEAD `cfeacfc83f6a43bb1a49687581e8466df8a38c45` per `PUSH50-AUDIT.md` |
| Prior v5/v4 snapshots retained | v5 `snapshot 23:45`, 43 files, HEAD `797086d3226352dc66c4d9ce2e0663a824d25669` per `PUSH47-AUDIT.md`; v4 `snapshot 23:26`, 34 files, HEAD `ca593b019faab9592979869b2de293ddab2fc382` |

## Stale claims list -> edit mapping

| # | Stale / missing claim | Evidence | Edit |
|---|---|---|---|
| 1 | Git snapshot paragraph pinned v6 HEAD `cfeacfc8…` / `00:11` / 69 files as current | Lane-start snapshot facts above; `PUSH53-AUDIT.md` commit `99327f32…` | Lead snapshot now `snapshot 00:21, 90 uncommitted lane files at lane start`, HEAD `99327f32d…` with snapshot-only/`PUSH54`-may-land wording per `PUSH53-AUDIT.md`; v6 snapshot retained below it labelled `Prior v6 snapshot:` (truthful history, also keeps `test-readme6.py` snapshot tokens); v5/v4 snapshots retained unchanged |
| 2 | Harness line said SHAFIX3-13 fixed 22 since the 117/187 sweep, unre-swept with no later batches | Recount from audits (below) | One clause: `SHAFIX3-20 fixed 36 harnesses since (2 per batch; README6-era SHAFIX3-13 fixed 22 harnesses, README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed`; `117/187` + `HARNSWEEP-AUDIT.md` + `drift noted` kept, no new sweep/pass count claimed |
| 3 | No stock AP pointer in README (recovery paragraph named exact-variant stock firmware generically) | `STOCK-READY.md` (40 lines): exact AP file on disk in `~/Downloads/` (5853721210 B fs-stat), AP sha256 pending APVERIFY, boot.img inside AP not claimed; `STOCKREADY-AUDIT.md`: APVERIFY absent at its snapshot | Added 3 lines after the Recovery paragraph (before the `PHONE-READY.md` line): `Stock restore: exact-variant AP+BL files now on disk in ~/Downloads/ per STOCK-READY.md (AP sha256 pending APVERIFY — no sha claimed; boot.img inside AP not claimed).` No AP sha, no AP size, no boot.img-inside-AP claim added |
| 4 | r08rev asset absent from README Release assets (v6 negative-token era) | `R08FD2-AUDIT.md`: `out/Mu-a71-boot-r08rev.img` present host-side 1564672 B sha256 `7518706f…1868bb`, embedded FD `676167cc…680a1a3`, B1-split V-R08only, flash gated on photo Stage 3 B1, NOT a fix; live sha256 re-verified this lane matches. GUIDE13 snapshot-or-absent: `TEST-GUIDE.md` r08rev row present in worktree at snapshot check (line 625), `scripts/test-guide13.py` present, but `GUIDE13-AUDIT.md` ABSENT at snapshot (glob `GUIDE13*`/`*GUIDE13*` no audit) — row in flight, not claimed landed | Added r08rev sub-row after memmaprev (README has asset sub-rows): size/full img+FD shas, ⚠ oversize >1533952 B fit-not-claimed + `TEST-GUIDE.md` Boot image assets, `B1-split R08-only asset, present host-side (R08FD2-AUDIT.md), flash gated on photo (BISECT-PROTOCOL Stage 3 B1) — NOT a fix`, plus closing clause `TEST-GUIDE.md r08rev row in flight at snapshot (GUIDE13 audit absent — not claimed landed)` |

### Harness fixed-count recount (through SHAFIX20, from audits)

Baseline kept identical to README6: fixes since the `117/187`
HARNSWEEP snapshot, 2 harnesses per batch, `not re-swept`.

| Batch | Harnesses | Count |
|---|---|---:|
| SHAFIX3-13 (11 batches, per `README6-AUDIT.md` recount) | 2 per batch (`test-amssrecover`/`test-audstack` … `test-push34`/`test-push35`) | 22 |
| SHAFIX14 | `test-push36.py`, `test-push37.py` | 2 |
| SHAFIX15 | `test-push38.py`, `test-push39.py` | 2 |
| SHAFIX16 | `test-push40.py`, `test-push41.py` | 2 |
| SHAFIX17 | `test-push42.py`, `test-push43.py` | 2 |
| SHAFIX18 | `test-push44.py`, `test-push45.py` | 2 |
| SHAFIX19 | `test-push46.py`, `test-push47.py` | 2 |
| SHAFIX20 | `test-push48.py`, `test-push49.py` | 2 |
| **Total SHAFIX3-20** | 18 batches × 2 (11×2=22, SHAFIX14-20 7×2=14) | **36** |

Preserved untouched: all headings/structure/order (no new section),
Safety, Verdict, Exact target, Boot model, Phase 2/3 dated history
(incl. Phase 3 BL-proven paragraph), Layout, Host-side quick check
body, Device-test status (FD9/FD10/FD11/boot12/FD2/pristine `d6fb941a…`
gate, Hang cause unknown / GCD NEGATIVE wording, `PHONE-READY.md`
line), seclog/memmaprev full shas + oversize flags, stage-drivers
`7b45ef9c…` pushed-in-PUSH43 label, validator 74/0, vendor counts
(109 staged / 110 on disk / 13 patched / SEC07150=20), `validate.py`
sole FAIL `iso-present`, WINDOWS-HOST-GUIDE pointers.

## Harness results

New `scripts/test-readme7.py` (stdlib only; tokens: new fixed count
`SHAFIX3-20 fixed 36 harnesses` + README6-era 22 + README5-era 12 kept
+ 2-per-batch + no-new-pass-count; snapshot 00:21 + 90 files + HEAD
`99327f32…` + PUSH53 + PUSH54-may-land + prior v6/v5/v4 snapshots;
`STOCK-READY.md` + AP+BL-on-disk + `~/Downloads/` + APVERIFY-pending +
no-sha-claimed; seclog/memmaprev/r08rev full shas + oversize/
fit-not-claimed + Boot image assets + r08rev B1-split/present-host-side/
GUIDE13-audit-absent; `PHONE-READY.md` + Phone-steps runbook; stage
pushed label; regressions pristine `d6fb941a`, DXE Heap, Hang cause
unknown):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme7.py` | **PASS rc0** | `logs/phase-readme7-harness.log` |
| `--seed` (new-count token stripped in `tmp/phase-readme7/seed/` copy, self-cleaned) | **FAIL rc1**, new-count assert | `logs/phase-readme7-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme7-harness-postclean.log`, `logs/phase-readme7-seed-postclean.log` |
| final PASS (after scratch removal) | **PASS rc0** | `logs/phase-readme7-harness-final.log` |

Existing harness (unmodified, report-only):

| Run | Result | Log |
|---|---|---|
| `test-readme6.py` pre-edit | **PASS rc0** | `logs/phase-readme7-existing-readme6-pre.log` |
| `test-readme6.py` post-edit | **FAIL rc1 — sole failure: obsolete negative token `no r08rev asset claim`** (r08rev img now present host-side per `R08FD2-AUDIT.md`, edit #4; all snapshot/count/stock-era tokens still pass via retained prior-era clauses) | `logs/phase-readme7-existing-readme6.log` |

No harness edited; snapshot/count tokens survive only in explicitly
prior-era clauses. The one post-edit old-harness failure is the
intended truth change (r08rev absent -> present), superseded by
`test-readme7.py`.

## Cleanup

- `tmp/phase-readme7/` (lane-start status/head capture, pre-edit
  README copy, seed subdir) deleted; verified absent
  (`logs/phase-readme7-cleanup.log`, `logs/phase-readme7-cleanup-final.log`).
  Post-cleanup, seed-postclean (recreates then self-cleans its seed
  subdir; recreated parent deleted again), and final runs above
  re-verified after deletion.
- Logs: `logs/phase-readme7-{snapshot,existing-readme6-pre,harness,seed,existing-readme6,diff,harness-postclean,seed-postclean,cleanup,cleanup-final,harness-final}.log`.
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme7.py`, `logs/phase-readme7-*.log`. No device
  ops; git read-only snapshot only (`git rev-parse HEAD` /
  `git status --porcelain`).
