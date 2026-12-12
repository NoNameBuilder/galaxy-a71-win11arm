# SHAFIX3 audit — test-amssrecover.py + test-audstack.py stale-token fixes (host-only)

Lane SHAFIX3. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no git ops.
Own scratch only `tmp/phase-shafix3/` (ground script), deleted at end;
harness-internal scratch dirs (`tmp/phase-amssrecover/`, `tmp/phase-audstack/`,
empty parents left by harness runs) also removed at cleanup, verified absent
(`logs/phase-shafix3-cleanup.log`).

Selection: HARNSWEEP-AUDIT prioritized stale list #4/#5 (fixed set boot11/
fd11iasl/audint from SHAFIX1/2 excluded) = next two stale-token FAILs in both
the prioritized list and the FAIL table (build-sim/clone-live skips and
test-prodreh.py excluded per task): `test-audstack.py`, `test-amssrecover.py`.
Both re-confirmed FAIL rc1 stale-token pre-fix (below) before editing.

## 1. Repro (pre-fix, verbatim)

`python3 scripts/test-amssrecover.py` rc=1 (`logs/phase-shafix3-repro-amssrecover.log`), sole fail:

```
FAIL historical manifest 10 patched INFs/17 SEC lines: 13/20
RESULT: FAIL (1)
```

`python3 scripts/test-audstack.py` rc=1 (`logs/phase-shafix3-repro-audstack.log`), 3 fails:

```
FAIL live stage-drivers sha 7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39 != baseline 070ccd46f3af7bd1695320f2f11d23d7493fad68747a72ad298c2365cd54949d nor patched
FAIL tmp git apply rc=1: error: patch failed: tmp/phase-audstack/harness-apply/scripts/stage-drivers.py:9
FAIL vendor baseline changed: INFs=110 SEC=20 want 110/17 (pre-integration)
RESULT FAIL (3)
```

## 2. Ground truth (live, `logs/phase-shafix3-groundtruth.log`)

- `scripts/stage-drivers.py` sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (SHAFIX2 snapshot; chain 070ccd46 baseline → 269a2ea5 AUDINT → db6c118e MCFGINT
  → 7b45ef9c DSDTFIX merged8). Live contains step5 `AUD_PATCH` token +
  mcfg/merged8 tokens, so already-patched path applies.
- `out/driver-manifest.json` sha256 `6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2`:
  summary patched_inf_count=13, sec07150_subsys_lines=20, inf_total=109;
  patches[] = a71, amss, pil-pgm, pil-ext, audio, mcfg. Amss entry retained:
  sha `9ad0c807…6203`, targets `[Drivers/Subsystems/CombinedSubsystem/qcsubsys7150.inf]`
  (matches live patch sha, AMSSRECOVER §2). Historical 10/17 was the 4-patch
  era (AMSSRECOVER §3); AUDINT audio →12/19, MCFGINT mcfg +1/+1 →13/20
  (MCFGINT-AUDIT §2, MANIFEST-AUDIT §138 supersession note).
- `vendor/drivers`: 110 INFs, `&SUBSYS_SEC07150` = 20 (live decode count;
  17 pre-integration + 2 audio + 1 mcfg, per SHAFIX2/MCFGINT). Fingertips trio
  shas match harness constants verbatim; `uke_ufs/` present.

## 3. Token fixes (minimal, harness-only; intent preserved)

### `scripts/test-amssrecover.py` — live manifest assert pinning live truth

- Summary assert 10/17 → **13/20**; label `historical manifest …` →
  `live manifest 13 patched INFs/20 SEC lines (supersedes historical 10/17)`,
  +3-line supersession comment (AUDINT→MCFGINT chain). SKIP-branch wording
  `historical`→`live`.
- Untouched (historical/amss-specific intent): recovered patch sha256
  `9ad0c807…`, 1 INF/2 SEC lines/DEV_141E shape, a71 4/5, manifest amss
  patches[] entry sha+targets (still PASSes in refreshed manifest), order,
  merged8 tokens, live BSP stacked apply.

### `scripts/test-audstack.py` — live stage/vendor asserts pinning live truth

- `PATCHED_SHA` `269a2ea5…` → **`7b45ef9c…`** (+3-line supersession comment:
  AUDINT→MCFGINT→DSDTFIX/SHAFIX2). Live == PATCHED takes existing
  already-patched path: step5 tokens checked directly, stale audstack-patch
  git-apply (context line 9) no longer attempted. `LIVE_SHA` 070ccd46 kept as
  historical pre-audstack baseline (comment only).
- Vendor assert SEC 17 → **20** (`110/20`), message/comment cite AUDINT+MCFGINT
  restage supersession. Docstring vendor line updated likewise.
- Untouched: stack patch targets/tokens, per-patch +SEC counts (5+2+3+7+2=19
  from patch files), fingertips trio shas, `uke_ufs/`, and embedded historical
  dry-run counts (109/12/19) for the audstack-lane manifest artifact
  (SKIPped post-cleanup when absent — historical assert pins historical truth).

No other files edited. Sibling recover harnesses (test-pilextrecover.py,
test-pilpgmrecover.py) carry the same 10/17 token — out of scope this lane.

## 4. Post-fix verification

| Run | test-amssrecover.py | test-audstack.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix3-harness-amssrecover.log`, `…-harness-audstack.log` |
| seed post-fix | FAIL rc1 expected (`--seed-only`: flipped SEC07151 copy fails token check) | FAIL rc1 expected (`--seed`: step5 name flip detected) | `logs/phase-shafix3-seed-amssrecover.log`, `…-seed-audstack.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix3-harness-amssrecover-postclean.log`, `…-harness-audstack-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix3-seed-amssrecover-postclean.log`, `…-seed-audstack-postclean.log` |

Post-cleanup rc lines recorded in `logs/phase-shafix3-cleanup.log`
(amss-postclean rc=0, aud-postclean rc=0, amss-seed-postclean rc=1,
aud-seed-postclean rc=1; stage sha still `7b45ef9c…`).

## 5. Cleanup / deliverables

- `tmp/phase-shafix3/` (ground script), `tmp/phase-amssrecover/`,
  `tmp/phase-audstack/` deleted, verified absent (`logs/phase-shafix3-cleanup.log`).
- Deliverables: edited `scripts/test-amssrecover.py`, `scripts/test-audstack.py`,
  this audit, `logs/phase-shafix3-*.log` (repro ×2, groundtruth, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
