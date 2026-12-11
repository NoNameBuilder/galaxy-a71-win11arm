# SHAFIX4 audit — test-pilextrecover.py + test-pilpgmrecover.py stale-token fixes (host-only)

Lane SHAFIX4. Host-only harness edits, ONLY the 2 chosen `scripts/test-*.py`
edited; no device ops, no artifact/source-script edits, no git ops.
Own scratch only `tmp/phase-shafix4/`, deleted at end; harness-internal
scratch parents (`tmp/phase-pilextrecover/`, `tmp/phase-pilpgmrecover/`)
also removed at cleanup, verified absent (`logs/phase-shafix4-cleanup.log`).

Selection: HARNSWEEP top stale list #4 `test-audstack.py` (SHAFIX3), next
#5 group `test-amssrecover.py / test-pilextrecover.py / test-pilpgmrecover.py`
→ historical manifest 10 patched/17 SEC ≠ live 13/20. SHAFIX3 fixed
amssrecover; remaining two un-fixed #5 members = this lane's picks.
Both re-confirmed FAIL rc1 stale-token pre-fix (below). No
missing-fixture/env skips needed; excluded fixed set untouched.

## 1. Repro (pre-fix, verbatim)

`python3 scripts/test-pilextrecover.py` rc=1 (`logs/phase-shafix4-repro-pilextrecover.log`), sole fail:

```
FAIL historical manifest 10 patched/17 SEC/109 INF APPLIED: {'inf_total': 109, 'pil_ext_patch': 'APPLIED', 'aud_patch': 'APPLIED', 'mcfg_patch': 'APPLIED', 'patched_inf_count': 13, 'sec07150_subsys_lines': 20, 'checklist_total': 59, 'ready_count': 55, 'gap_count': 1, 'no_inf_count': 3}
RESULT: FAIL (1)
```

`python3 scripts/test-pilpgmrecover.py` rc=1 (`logs/phase-shafix4-repro-pilpgmrecover.log`), sole fail:

```
FAIL historical manifest 10 patched INFs/17 SEC lines: 13/20
RESULT: FAIL (1)
```

## 2. Ground truth (live, `logs/phase-shafix4-groundtruth.log`)

- `scripts/stage-drivers.py` sha256 `7b45ef9cee6bdc290f7e42a365f45e3199893825e4be8d88f97c81ad8e54db39`
  (DSDTFIX merged8, per SHAFIX2/3). Neither harness pins a stage-drivers
  sha; order/token asserts pass on live `7b45ef9c…`, no sha token to update.
- `out/driver-manifest.json` sha256 `6a8325ed8b9bd1fa4296fc480263bb9c6f9c3162e2d2efd34c1fca0da2b143e2`:
  summary patched_inf_count=13, sec07150_subsys_lines=20, inf_total=109,
  pil_ext/aud/mcfg APPLIED. patches[] entries retained:
  pil-pgm `d476fad2…9555`, pil-ext `6db013cd…7422` (match live patch files
  + harness EXPECTED_SHA256). Historical 10/17 was 4-patch era;
  AUDINT audio →12/19, MCFGINT mcfg →13/20 (SHAFIX3 §2, MANIFEST-AUDIT §138).
- `vendor/drivers`: 110 INFs on disk, `&SUBSYS_SEC07150` = 20 (corroborates).

## 3. Token fixes (minimal, harness-only; intent preserved)

### `scripts/test-pilextrecover.py` — live manifest assert pinning live truth

- Manifest assert `patched_inf_count==DRYRUN_PATCHED(10) / sec==DRYRUN_SEC07150(17)`
  → `13/20` (inf_total still `DRYRUN_INF`=109, pil_ext APPLIED retained);
  label `historical manifest 10/17…` → `live manifest 13/20… (supersedes
  historical 10/17)`, +4-line supersession comment. SKIP wording `historical`→`live`.
- Untouched (historical dry-run intent): `DRYRUN_PATCHED=10/DRYRUN_SEC07150=17`
  constants, delta arithmetic 7→10 (+3) / 10→17 (+7), embedded 109 INFs/
  checklist 59, patch sha `6db013cd…`/3 targets/7 SEC, predecessor counts,
  audit-embeds `10 patched` token, manifest pil-ext entry sha+targets.

### `scripts/test-pilpgmrecover.py` — live manifest assert pinning live truth

- Manifest assert `10/17` → **13/20**; label `historical manifest …` →
  `live manifest 13 patched INFs/20 SEC lines (supersedes historical 10/17)`,
  +3-line supersession comment. SKIP-branch wording `historical`→`live`.
- Untouched: patch sha `d476fad2…`/2 targets/3 SEC/PGCM+MODEM tokens,
  a71 4/5 + amss 1/2 predecessor counts, manifest pil-pgm entry sha+targets,
  NEXT_BLOCKER/WARNING stage tokens, audit next-blocker tokens, merged8 tokens.

No other files edited.

## 4. Post-fix verification

| Run | test-pilextrecover.py | test-pilpgmrecover.py | Logs |
|---|---|---|---|
| default post-fix | PASS rc0 | PASS rc0 | `logs/phase-shafix4-harness-pilextrecover.log`, `…-harness-pilpgmrecover.log` |
| seed post-fix (`--seed-only`) | FAIL rc1 expected (flipped DEV_141D→DEV_9999) | FAIL rc1 expected (flipped qcpil7150→qcpil9999) | `logs/phase-shafix4-seed-pilextrecover.log`, `…-seed-pilpgmrecover.log` |
| default post-cleanup | PASS rc0 | PASS rc0 | `logs/phase-shafix4-harness-pilextrecover-postclean.log`, `…-harness-pilpgmrecover-postclean.log` |
| seed post-cleanup | FAIL rc1 expected | FAIL rc1 expected | `logs/phase-shafix4-seed-pilextrecover-postclean.log`, `…-seed-pilpgmrecover-postclean.log` |

## 5. Cleanup / deliverables

- `tmp/phase-shafix4/`, `tmp/phase-pilextrecover/`, `tmp/phase-pilpgmrecover/`
  deleted, verified absent (`logs/phase-shafix4-cleanup.log`, stage sha still `7b45ef9c…`).
- Deliverables: edited `scripts/test-pilextrecover.py`, `scripts/test-pilpgmrecover.py`,
  this audit, `logs/phase-shafix4-*.log` (groundtruth, repro ×2, harness ×2,
  seed ×2, postclean harness/seed ×4, cleanup).
