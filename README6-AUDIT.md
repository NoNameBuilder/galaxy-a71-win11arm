# README6 audit — README.md status refresh v6 (lane README6)

Host-only docs edit, no device ops, no QEMU, no builds. Only existing
project file edited: `README.md` (surgical status refresh;
headings/structure/order preserved, no new section). New files: this
audit, `scripts/test-readme6.py`, `logs/phase-readme6-*.log`. Scratch
only `tmp/phase-readme6/` (deleted at end, see Cleanup). Git ops
read-only only: `git rev-parse HEAD` / `git status --porcelain` /
`git log --oneline` for snapshot facts; no network check, no
push-state claim beyond the snapshot wording below.
Full unified diff: `logs/phase-readme6-diff.log` (5 hunks;
README 374 -> 381 lines).
Pre-edit sha256
`1af50000c8fa1382b37125642191bbbc68fa7dd3727e86d85bd6737cf86d9fa5`
(= README5 post-edit sha); post-edit sha256
`04072b9ccc16392c45cc291a977d60487d42829a417d918b64a1bdc0fe4682af`.

## Git snapshot facts (lane start, `logs/phase-readme6-snapshot.log`)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-12T00:11+02:00` (first lane-start capture, `tmp/phase-readme6/git-start.txt` mtime 00:11:46), README line: `snapshot 00:11` |
| Local HEAD (`git rev-parse HEAD`) | `cfeacfc83f6a43bb1a49687581e8466df8a38c45` — start HEAD recorded; `PUSH51` may land mid-lane, so README uses snapshot wording only |
| Snapshot basis | PUSH50 commit `cfeacfc8…` per `PUSH50-AUDIT.md` (subject `work: FD12 preflight PASS 7/7, README v5, push28/29 harness scoping, push49 record`); no network check this lane |
| Dirty total at lane start (`git status --porcelain`, first capture) | 69 uncommitted lane files at lane start (16 modified, 53 untracked); count moved during lane from sibling lanes (70 on recheck, sibling `test-push36.py` appeared) — README claims only the lane-start snapshot |
| Prior v5 snapshot retained | Labelled `Prior v5 snapshot: snapshot 23:45, 43 uncommitted lane files`, HEAD `797086d3226352dc66c4d9ce2e0663a824d25669` per `PUSH47-AUDIT.md` |
| Prior v4 snapshot retained | Labelled `Prior v4 snapshot: snapshot 23:26, 34 uncommitted lane files`, HEAD `ca593b019faab9592979869b2de293ddab2fc382`, last known pushed per `PUSH41-AUDIT.md` |
| HEAD moved mid-lane | `132016bfa5b0817cb228c2609276178027286b3a` (`work: push50 retro record, bootmgr audit, aborted R08/R09/R11 variant records`, `logs/phase-readme6-head-moved.log`) — snapshot wording only, README does not chase the moved HEAD |
| Live re-checks | `out/Mu-a71-boot-seclog.img` 1542144 B sha256 `75bfa64c…979e3`; `out/Mu-a71-boot-memmaprev.img` 1564672 B sha256 `731d8033…01d4`; `scripts/stage-drivers.py` sha256 `7b45ef9c…54db39` (all match README) |

## Stale claims list -> edit mapping

| # | Stale / missing claim | Evidence | Edit |
|---|---|---|---|
| 1 | Git snapshot paragraph pinned v5 HEAD `797086d3…` / `23:45` / 43 files as current | Lane-start snapshot facts above; `PUSH50-AUDIT.md` commit `cfeacfc8…` | Lead snapshot now `snapshot 00:11, 69 uncommitted lane files at lane start`, HEAD `cfeacfc83…` with snapshot-only/`PUSH51`-may-land wording per `PUSH50-AUDIT.md`; v5 snapshot retained below it labelled `Prior v5 snapshot:` (truthful history, also keeps `test-readme5.py` snapshot tokens); v4 snapshot retained unchanged |
| 2 | Harness line said SHAFIX3-8 fixed 12 since the 117/187 sweep, unre-swept with no later batches | Recount from audits (below) | One clause: `SHAFIX3-13 fixed 22 harnesses since (2 per batch; README5-era SHAFIX3-8 fixed 12 harnesses), not re-swept — no new pass count claimed`; `117/187` + `HARNSWEEP-AUDIT.md` + `drift noted` kept, no new sweep/pass count claimed |
| 3 | Seclog/memmaprev asset rows had no oversize fit flag | `GUIDE11-AUDIT.md` / `TEST-GUIDE.md` `## Boot image assets` (10-row table, ⚠ oversize >1533952 B boot10 class, `fit not claimed`); `ASSETS-AUDIT.md` live table; `acpi/HANGSYNTH4-AUDIT.md` D4-05 oversize flags | Added `⚠ oversize >1533952 B boot10 class, fit not claimed, TEST-GUIDE.md Boot image assets` to both seclog and memmaprev sub-rows; size/full img+FD shas, glyph/descriptor, A1/B-branch gates and not-a-fix wording unchanged |
| 4 | r08rev asset could be claimed from spec audits | `acpi/HANGSYNTH4-AUDIT.md` D4-08: R08FD build rc0 but FD discarded unverified, `out/Mu-a71-boot-r08rev.img` ABSENT; live `out/` listing this lane (start and final check): no `*r08*` file, no `*R08FD2*` audit/file | **No r08rev claim added** (snapshot-or-absent: absent at snapshot). README contains no `Mu-a71-boot-r08rev.img`; new harness asserts this negative token. Revisit only if an R08FD2 sibling asset actually lands |
| 5 | No `PHONE-READY.md` pointer in README | `PHONE-READY.md` present (one-page phone-steps runbook, FD2 first); README has no heading literally titled Runbook — its operative phone-steps/recovery section is `## Device test status …` | Added exactly 1 line at the end of that section (after the Recovery paragraph, before `## Release …`): `Phone-steps runbook (FD2 first, one page): PHONE-READY.md.` No new section created |

### Harness fixed-count recount (through SHAFIX13, from audits)

Baseline kept identical to README5: fixes since the `117/187`
HARNSWEEP snapshot, 2 harnesses per batch, `not re-swept`.

| Batch | Harnesses | Count |
|---|---|---:|
| SHAFIX3 | `test-amssrecover.py`, `test-audstack.py` | 2 |
| SHAFIX4 | `test-pilextrecover.py`, `test-pilpgmrecover.py` | 2 |
| SHAFIX5 | `test-push18.py`, `test-push19.py` | 2 |
| SHAFIX6 | `test-push20.py`, `test-push21.py` | 2 |
| SHAFIX7 | `test-push22.py`, `test-push23.py` | 2 |
| SHAFIX8 | `test-push24.py`, `test-push25.py` | 2 |
| SHAFIX9 | `test-push26.py`, `test-push27.py` | 2 |
| SHAFIX10 | `test-push28.py`, `test-push29.py` | 2 |
| SHAFIX11FINISH | `test-push30.py`, `test-push31.py` (completes aborted SHAFIX11 partial edits to the same 2 files — not double-counted) | 2 |
| SHAFIX12 | `test-push32.py`, `test-push33.py` | 2 |
| SHAFIX13 | `test-push34.py`, `test-push35.py` | 2 |
| **Total SHAFIX3-13** | 11 batches × 2 | **22** |

Preserved untouched: all headings/structure/order (no new section),
Safety, Verdict, Exact target, Boot model, Phase 2/3 dated history,
Layout, Host-side quick check body, Device-test status
(FD9/FD10/FD11/boot12/FD2/pristine `d6fb941a…` gate, Hang cause
unknown / GCD NEGATIVE wording), seclog/memmaprev full shas,
stage-drivers `7b45ef9c…` pushed-in-PUSH43 label, validator 74/0,
vendor counts (109 staged / 110 on disk / 13 patched / SEC07150=20),
`validate.py` sole FAIL `iso-present`, WINDOWS-HOST-GUIDE pointers.
No `acpi/HANGSYNTH4-AUDIT.md` residual rewording in README: v4
residuals (4 ranked, unmodelled > EL3 > corruption > joint memmap)
are not cited in README today and Task 2 scopes edits to
count/snapshot/assets/pointer; D4-08 r08-absent fact is honoured
by edit #4 above.

## Harness results

New `scripts/test-readme6.py` (stdlib only; tokens: new fixed count
`SHAFIX3-13 fixed 22 harnesses` + README5-era 12 kept + 2-per-batch +
no-new-pass-count; snapshot 00:11 + 69 files + HEAD `cfeacfc8…` +
PUSH50 + PUSH51-may-land + prior v5/v4 snapshots; seclog/memmaprev
full shas + oversize/fit-not-claimed + Boot image assets;
`PHONE-READY.md` + Phone-steps runbook; stage pushed label;
regressions pristine `d6fb941a`, DXE Heap, Hang cause unknown;
negative: no `Mu-a71-boot-r08rev.img` claim; line rules: every
`7b45ef9c` line carries `pushed in PUSH43`, every `(uncommitted)` is
README4-era historical):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme6.py` | **PASS rc0** | `logs/phase-readme6-harness.log` |
| `--seed` (new-count token stripped in `tmp/phase-readme6/seed/` copy, self-cleaned) | **FAIL rc1**, new-count assert | `logs/phase-readme6-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme6-harness-postclean.log`, `logs/phase-readme6-seed-postclean.log` |
| final PASS (after scratch removal) | **PASS rc0** | `logs/phase-readme6-harness-final.log` |

Existing harnesses (unmodified, report-only):

| Run | Result | Log |
|---|---|---|
| `test-readme5.py` pre-edit | **PASS rc0** | `logs/phase-readme6-existing-readme5-pre.log` |
| `test-readme4.py` pre-edit | **PASS rc0** | `logs/phase-readme6-existing-readme4-pre.log` |
| `test-readme-status.py` pre-edit | **PASS rc0** | `logs/phase-readme6-existing-status-pre.log` |
| `test-readme5.py` post-edit | **PASS rc0** (v5 snapshot/count kept only as labelled prior-era history) | `logs/phase-readme6-existing-readme5.log` |
| `test-readme4.py` post-edit | **PASS rc0** | `logs/phase-readme6-existing-readme4.log` |
| `test-readme-status.py` post-edit | **PASS rc0** | `logs/phase-readme6-existing-status.log` |

No old harness broke; no harness edited; no wording compromise —
old tokens survive only in explicitly prior-era clauses.

## Cleanup

- `tmp/phase-readme6/` (lane-start status/head captures, snapshot,
  pre-edit README copy, seed subdir) deleted; verified absent
  (`logs/phase-readme6-cleanup.log`). Post-cleanup and final runs
  above re-verified after deletion.
- Logs: `logs/phase-readme6-{snapshot,head-moved,existing-readme5-pre,existing-readme4-pre,existing-status-pre,diff,existing-readme5,existing-readme4,existing-status,harness,seed,harness-postclean,seed-postclean,cleanup,harness-final}.log`.
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme6.py`, `logs/phase-readme6-*.log`. No device
  ops; git read-only snapshot only (`git rev-parse HEAD` /
  `git status --porcelain` / `git log --oneline`).
