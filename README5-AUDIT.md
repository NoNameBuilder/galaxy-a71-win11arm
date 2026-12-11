# README5 audit — README.md status refresh v5 (lane README5)

Host-only docs edit, no device ops. Only existing project file edited:
`README.md` (surgical status refresh; headings/structure/order preserved).
New files: this audit, `scripts/test-readme5.py`,
`logs/phase-readme5-*.log`. Scratch only `tmp/phase-readme5/`
(deleted at end, see Cleanup). Git ops read-only only:
`git rev-parse HEAD` / `git status --porcelain` for snapshot facts; no
network check, no push-state claim beyond the snapshot wording below.
Full unified diff: `logs/phase-readme5-diff.log` (5 hunks;
README 357 -> 374 lines).
Pre-edit sha256
`fd4ae1ba8a4fd68fbbb1d0514b84835482306b95f98544024eb4d6c28782a98d`
(= README4 post-edit sha); post-edit sha256
`1af50000c8fa1382b37125642191bbbc68fa7dd3727e86d85bd6737cf86d9fa5`.

## Git snapshot facts (lane start, `logs/phase-readme5-snapshot.log`)

| Fact | Value |
|---|---|
| Snapshot time | `2026-12-11T23:45+02:00` (first lane-start capture, status-file mtime 23:45:10), README line: `snapshot 23:45` |
| Local HEAD (`git rev-parse HEAD`) | `797086d3226352dc66c4d9ce2e0663a824d25669` — start HEAD recorded; `PUSH48` may land mid-lane, so README uses snapshot wording only |
| Snapshot basis | Same sha as `PUSH47-AUDIT.md` commit/remote HEAD (`797086d3…`, parent `08268619…`); no network check this lane |
| Dirty total at lane start (`git status --porcelain`, first capture) | 43 uncommitted lane files at lane start (12 modified, 31 untracked); count moved during lane from sibling lanes (46 on an immediate recheck in the snapshot log) — README claims only the lane-start snapshot |
| Prior v4 snapshot retained | Labelled `Prior v4 snapshot: snapshot 23:26, 34 uncommitted lane files`, HEAD `ca593b019faab9592979869b2de293ddab2fc382`, last known pushed per `PUSH41-AUDIT.md` |
| Live re-checks | `out/Mu-a71-boot-seclog.img` 1542144 B sha256 `75bfa64c…979e3`; `out/Mu-a71-boot-memmaprev.img` 1564672 B sha256 `731d8033…01d4`; `scripts/stage-drivers.py` sha256 `7b45ef9c…54db39`; `WINDOWS-HOST-GUIDE.md` sha256 `24f3d589…262d` (matches `HOSTGUIDE2-AUDIT.md` post-edit) |

## Stale claims list -> edit mapping

Pre-edit line numbers refer to the pre-edit README (357 lines).

| # | Stale / missing claim | Evidence | Edit |
|---|---|---|---|
| 1 | Release-assets list (pre L127-128) had no seclog branch image | `SECLOGFD-AUDIT.md`: `out/Mu-a71-boot-seclog.img` 1542144 B, sha256 `75bfa64c…979e3`, embedded FD `79db0073…95818ed`, inner FrameBuffer glyph 0 vs canonical 43; A1-branch asset, flash gated on photo evidence (FD2 class A1), kills FB diagnostics, not a fix | Added seclog asset sub-row: size/full img+FD shas, glyph 0 vs canonical 43, `A1-branch`, photo gate, `not a fix` |
| 2 | Release-assets list had no memmap-revert branch image | `MEMMAPFD-AUDIT.md`: `out/Mu-a71-boot-memmaprev.img` 1564672 B, sha256 `731d8033…01d4`, embedded FD `266fd748…3702`, 82 descriptors; outcome-B branch asset, flash gated on photo, NOT a fix | Added memmaprev asset sub-row: size/full img+FD shas, 82 descriptors, `B-branch` / `outcome-B`, photo gate, `NOT a fix` |
| 3 | `stage-drivers.py` sha `7b45ef9c…54db39` labelled `(uncommitted)` at all 3 sites (pre L102, L165, closing `7b45ef9c…`) — now wrong | `PUSH43-AUDIT.md`: stage-drivers modified+committed in whitelist (HEAD blob `7b45ef9c…54db39`, push rc0 `6488def..c82cfe4`); re-confirmed HEAD blob at `797086d3…` in `PUSH47-AUDIT.md` and live worktree re-sha this lane | All 3 sites relabelled `(pushed in PUSH43, HEAD blob; README4-era \`(uncommitted)\`)`; `PUSH43-AUDIT.md` cited beside `SHAFIX2-AUDIT.md`. `(uncommitted)` survives only as an explicitly README4-era historical mention on the same line |
| 4 | `db6c118e…645831` labelled plain current `committed HEAD blob` (pre L103, L166) — no longer HEAD | `README4-AUDIT.md` #2 / `PUSH41-AUDIT.md`: was HEAD blob before DSDTFIX; superseded by `7b45ef9c…` in PUSH43 | Kept full sha, relabelled `historical former committed HEAD blob` at both sites (phrase still contains the `test-readme4.py` token truthfully) |
| 5 | Harness line (pre L105) said SHAFIX fixes since the 117/187 sweep were unre-swept with no count | `SHAFIX3-AUDIT.md` (amssrecover, audstack) + `SHAFIX4` (pilextrecover, pilpgmrecover) + `SHAFIX5` (push18, push19) + `SHAFIX6` (push20, push21) + `SHAFIX7` (push22, push23) + `SHAFIX8` (push24, push25, `logs/phase-shafix8-*.log`) = 2 per batch x 6 batches | One clause: `SHAFIX3-8 fixed 12 harnesses since (2 per batch), not re-swept — no new pass count claimed`; `117/187` + `HARNSWEEP-AUDIT.md` + `drift noted` kept, no new sweep/pass count claimed |
| 6 | Git snapshot paragraph (pre L8-10) pinned v4 HEAD/`23:26`/34 files as current | Lane-start snapshot facts above | Lead snapshot now `snapshot 23:45, 43 uncommitted lane files at lane start`, HEAD `797086d3…` with snapshot-only/`PUSH48`-may-land wording per `PUSH47-AUDIT.md`; v4 snapshot retained below it labelled `Prior v4 snapshot:` (truthful history, also keeps `test-readme4.py` snapshot tokens) |
| 7 | Checked: `WINDOWS-HOST-GUIDE.md` pointer sha | `HOSTGUIDE2-AUDIT.md`: guide post-edit sha256 `24f3d589…262d` (live re-sha matches); `grep` shows README names the guide (3 sites) but pins no sha for it | No edit needed — no pinned guide sha in README to refresh; pointer text unchanged and still true |

Preserved untouched: all headings/structure/order, Safety, Verdict,
Exact target, Boot model, Phase 2/3 dated history, Layout,
Host-side quick check body, Device-test status (FD9/FD10/FD11/boot12/
FD2/pristine `d6fb941a…` gate, Hang cause unknown / GCD NEGATIVE
wording), Release-asset `Mu-a71-boot.img` sha line, validator 74/0,
vendor counts (109 staged / 110 on disk / 13 patched / SEC07150=20),
`validate.py` sole FAIL `iso-present`, WINDOWS-HOST-GUIDE pointers.
No restructuring.

## Harness results

New `scripts/test-readme5.py` (stdlib only; tokens: seclog prefix/full
+ artifact + 1542144 B + FD prefix/full + glyph 0 vs canonical 43 +
SECLOGFD + A1-branch; memmaprev prefix/full + artifact + 1564672 B +
FD prefix/full + 82 descriptors + MEMMAPFD + B-branch/outcome-B +
not-a-fix; stage prefix/full + `pushed in PUSH43` + HEAD blob +
historical-former-blob full sha; snapshot 23:45 + 43 files + HEAD full
+ PUSH47; sweep 117/187 + HARNSWEEP + drift noted + SHAFIX3-8 fixed
12 + no new pass count; regressions pristine `d6fb941a`, DXE Heap,
Hang cause unknown; line rules: every `7b45ef9c` line carries
`pushed in PUSH43`, every `(uncommitted)` is README4-era historical,
every `db6c118e` line carries `historical former committed HEAD blob`):

| Run | Result | Log |
|---|---|---|
| `python3 scripts/test-readme5.py` | **PASS rc0** | `logs/phase-readme5-harness.log` |
| `--seed` (seclog full sha stripped in `tmp/phase-readme5/seed/` copy, self-cleaned) | **FAIL rc1**, seclog-full-sha assert | `logs/phase-readme5-seed.log` |
| post-cleanup PASS / seed | **PASS rc0 / FAIL rc1** (same) | `logs/phase-readme5-harness-postclean.log`, `logs/phase-readme5-seed-postclean.log` |
| final PASS (after scratch parent removal) | **PASS rc0** | `logs/phase-readme5-harness-final.log` |

Existing harnesses (unmodified, report-only):

| Run | Result | Log |
|---|---|---|
| `test-readme4.py` pre-edit | **PASS rc0** | `logs/phase-readme5-existing-readme4-pre.log` |
| `test-readme-status.py` pre-edit | **PASS rc0** | `logs/phase-readme5-existing-status-pre.log` |
| `test-readme4.py` post-edit | **PASS rc0** (truthful fixes #3/#4/#6 above: pushed label primary, `(uncommitted)`/`committed HEAD blob`/v4 snapshot kept only as labelled history) | `logs/phase-readme5-existing-readme4.log` |
| `test-readme-status.py` post-edit | **PASS rc0** | `logs/phase-readme5-existing-status.log` |

No old harness broke; no harness edited; no wording compromise —
old tokens survive only in explicitly historical clauses.

## Cleanup

- `tmp/phase-readme5/` (lane-start status/head captures, snapshot,
  pre-edit README copy, seed subdir) deleted; verified absent
  (`logs/phase-readme5-cleanup.log`). Post-cleanup and final runs
  above re-verified after deletion.
- Logs: `logs/phase-readme5-{snapshot,existing-readme4-pre,existing-status-pre,diff,harness,seed,existing-readme4,existing-status,harness-postclean,seed-postclean,cleanup,harness-final}.log`.
- Deliverables: `README.md` (edited), this audit,
  `scripts/test-readme5.py`, `logs/phase-readme5-*.log`. No device
  ops; git read-only snapshot only (`git rev-parse HEAD` /
  `git status --porcelain`).
