# SHAFIX29 audit — test-winpeploy.py stale guide-token fix (host-only)

Lane SHAFIX29 (light). Host-only harness edits, ONLY 1 chosen
`scripts/test-*.py` edited; no QEMU/emulation, no builds/compiles,
no mutating git ops (read-only `git show`/`rev-parse` only).
Scratch only `tmp/phase-shafix29/`, deleted at end, verified absent
(`logs/phase-shafix29-cleanup.log`); harness scratch
`tmp/phase-{winpeploy,winpebuild,wlanwin}/` also removed, verified
absent. No websearch needed (all tokens grounded locally).

Selection: `test-winpeploy.py` is the named SHAFIX28 leftover
(exact filename confirmed via `ls scripts/` grep winpeploy; next
after `test-winpechk.py` in HARNSWEEP-AUDIT.md / rc-log order).
Candidate 2 search = first FAIL-STATE after `test-winpechk.py`
in sweep order, run-confirmed (max 6 candidates;
`logs/phase-shafix29-candidates.log`):

| candidate | rc | class |
|---|---|---|
| test-winpebuild.py | 0 | PASS-now (1×120s run-confirm per clause; was rc124 timeout in sweep + SHAFIX28 — no longer timeout class this lane, not edited) |
| test-winpechk.py | — | fixed SHAFIX28 (excluded) |
| test-winpeint.py | SKIP | build-sim (no run) |
| test-winpeploy.py | 1 | stale-token (named pick; repro below) |
| test-winpesynth.py | SKIP | build-sim (no run) |
| test-wlanwin.py | 0 | PASS-now (no edit) |

First FAIL-STATE after winpechk is winpeploy itself (pick 1);
following candidates winpesynth (build-sim skip) and wlanwin
(PASS-now) contain no second stale FAIL, and the remaining
window leftover winpebuild (between verifydrv and winpechk) is
PASS-now on its single run-confirm. Segment exhausted, so only
1 harness edited here (SHAFIX21 precedent for a 1-pick window).
Excluded as instructed: all SHAFIX21–28-fixed harnesses,
push57/push58 (SHAFIX26 obsolete-by-design, untouched),
build-sim/clone-live, `test-prodreh.py`, env-fixture class.

HEAD start=`78a3132d3d6293d75abafd00be13c21b53386f35`,
mid=`fab1f9ebcef8130e69492f1f30967b2d0c7d1fbd`,
end=`00db29474a8c2257831dd97934a9c2c3b7bdbad0` (moved twice
mid-lane via sibling landings incl. PUSH65-class; relevant
blobs re-verified unchanged at every HEAD, blob-pin pattern
applies) (`logs/phase-shafix29-head-{start,mid,end,final}.log`).

## Ground truth (`logs/phase-shafix29-groundtruth.log`,
## `logs/phase-shafix29-head-final.log`)

- `TEST-GUIDE.md` worktree = HEAD blob at start/mid/end HEADs:
  live Step-2 lines are `:211 mkpart pe fat32 <U0e-1638331> <U0e>`
  (`; 1638332 sectors exactly`) and `:177 --size-mib 1600
  --esp-mib 800` (concrete build command). Old tokens
  `mkpart pe fat32 <End - 4GB> <End>` and `--size-mib <N>` occur
  0 times in the live guide; new tokens occur 1 time each.
- `scripts/stage-drivers.py` worktree sha256 =
  `git show HEAD:scripts/stage-drivers.py` sha256 =
  `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (start, mid and end HEADs; checked per pattern, not pinned by
  this harness).
- `scripts/make-winpe-image.py` worktree = HEAD blob =
  `594a157e34da860a002205067ece6080a909e66c99667ef5e4264053f32b4e49`;
  builder tokens `total - 34 - 1` / `max(16, total_mib // 2)`
  present.
- `out/a71-winpe.img`: size 1677721600, sha256
  `b4147c3cbcd5e5c1099f14823a85ca30ff80771f41951b1df29c448302ff99e7`
  (matches harness EXPECTED_SHA; GPT layout exact in repro).
- PIT tokens (`67108864`, `4096 MiB`, `USERDATA`) all present.

## Repro (pre-fix, `nice -n 10 timeout 120`, rc=1, verbatim FAILs)

`logs/phase-shafix29-repro-test-winpeploy.log`:
```
FAIL  token-guide:mkpart pe fat32 <End - 4GB> <End>
FAIL  token-guide:--size-mib <N>
FAILURES: token-guide:mkpart pe fat32 <End - 4GB> <End>, token-guide:--size-mib <N>
```
(all other artifact/GPT/PIT/builder/audit and internal-seed
checks PASS.)

## Fix (minimal, ground-truth landed state;
## `logs/phase-shafix29-diff.log`)

- `test-winpeploy.py`: stale guide tokens replaced with the
  live TEST-GUIDE tokens actually written (`mkpart pe fat32
  <U0e-1638331> <U0e>`, `--size-mib 1600`, +ponytail comment).
  No other asserts touched.

Untouched: all other asserts, live guide/builder scripts,
patches, vendor trees, winpebuild/wlanwin harnesses (PASS-now,
no edit), push57/58 harnesses.

## Verification (nice -n 10, timeout 120)

| Run | winpeploy | Logs |
|---|---|---|
| default post-fix | PASS rc0 (`ALL PASS`) | `logs/phase-shafix29-harness-test-winpeploy.log` |
| seed | `--seed-only` PASS rc0 by design (internal seed sub-checks detect the pe LastLBA flip, `SEED-DETECTED`); flip under scratch `tmp/phase-shafix29/flip-winpeploy/` (flipped `seed-copy-clean` expectation `errs == []`→`errs != []`, real img symlinked) FAIL rc1 `FAILURES: seed-copy-clean` | `logs/phase-shafix29-seed-test-winpeploy.log`, `logs/phase-shafix29-seedflip-winpeploy.log` |
| default post-cleanup | PASS rc0 | `logs/phase-shafix29-harness-test-winpeploy-postclean.log` |
| seed post-cleanup | flip FAIL rc1 expected | `logs/phase-shafix29-seedflip-winpeploy-postclean.log` |
| default post-move (HEAD `00db2947…`) | PASS rc0 | `logs/phase-shafix29-harness-test-winpeploy-postmove.log` |

Internal seed sub-checks in default runs also PASS
(`seed-copy-clean`, `seed-pe-size-flip-fails`).

## Cleanup / NO-QEMU

- `tmp/phase-shafix29/` deleted, verified absent; harness
  scratch `tmp/phase-{winpeploy,winpebuild,wlanwin}/`
  self-removed by the harnesses / lane — all verified absent,
  `SCRATCH_ABSENT_OK` (`logs/phase-shafix29-cleanup.log`).
  Post-cleanup/post-move runs above ran after first deletion;
  flip dir recreated under lane scratch for the post-cleanup
  seed run, then deleted again; final deletion after them, no
  scratch recreated since.
- Harnesses invoke only read-only parses of the live img,
  read-only guide/PIT/builder reads, and tmp parse-copies;
  no QEMU/build invoked by this lane.
- Remaining pool (honest, segment only): the after-winpechk
  sweep segment is now exhausted (winpeploy fixed here;
  winpebuild PASS-now rc0 on run-confirm, was timeout-class in
  sweep/SHAFIX28; wlanwin PASS-now rc0; winpeint/winpesynth/
  winpe-image build-sim skipped by design). No global estimate
  claimed beyond the sweep's 58 stale total.
- Deliverables: edited `scripts/test-winpeploy.py`, this audit,
  `logs/phase-shafix29-*.log` (head-start/mid/end/final,
  groundtruth, candidates, candidate-test-{winpebuild,wlanwin},
  repro, diff, harness, seed, seedflip,
  harness-postclean, seedflip-postclean, harness-postmove,
  cleanup).
