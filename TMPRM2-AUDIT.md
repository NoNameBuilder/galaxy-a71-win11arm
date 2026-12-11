# TMPRM2 audit — delete 3 proven stale scratch dirs

Lane TMPRM2. COORDINATOR APPROVED deletion of proven stale scratch
`/home/signalss/galaxy-a71-win11arm/tmp/phase-prodimg2`,
`/home/signalss/galaxy-a71-win11arm/tmp/phase-vendrv`,
`/home/signalss/galaxy-a71-win11arm/tmp/phase-fd9`. NO EMULATION/QEMU,
NO builds, no git ops. Python harness only (`nice -n 10`, ≤60s per run).
Scratch only `tmp/phase-tmprm2/` (guard/delete scripts + seed, removed at
end, verified absent). Logs: `logs/phase-tmprm2-*.log`.
Harness: `scripts/test-tmprm2.py`.

Sources read: `TMPIMAGE2-AUDIT.md` (STALE-CANDIDATE rows + candidate spec
list, `tmp/stockxbl` NEVER), `logs/phase-tmpimage2-census.log`
(per-dir entries/size/files/deep), `TMPRM1-AUDIT.md` (guard method).

## Pre-deletion guard (STOP NEGATIVE on any fail — PASS)

`logs/phase-tmprm2-guard.log`: depth≤2 getsize-sum (TMPIMAGE2 method),
top-level entries == census entries, files == census files,
deep_skipped_dirs == census deep:

- `tmp/phase-prodimg2` exists; entries `['test-prodimg2']`, size 161718,
  files 5, deep 0 — exact MATCH.
- `tmp/phase-vendrv` exists; entries `['test-vendrv']`, size 77821,
  files 4, deep 1 — exact MATCH.
- `tmp/phase-fd9` exists; entries `['DSDT.aml', 'gic-harness',
  'memmap-harness']`, size 15792, files 1, deep 2 — exact MATCH.
- Total depth≤2 255331 (161718+77821+15792).
- `tmp/stockxbl` exists before deletion, not in candidate.
- GUARD_VERDICT PASS — delete proceeded; delete script re-guarded all 3
  in-process before any `rmtree`.

## Deletion (python shutil.rmtree ONLY)

`logs/phase-tmprm2-delete.log`: `shutil.rmtree` on each of the 3 guarded
paths only. Deleted depth≤2 sizes: phase-prodimg2 161718,
phase-vendrv 77821, phase-fd9 15792; total 255331.

- Verify absent: `os.path.exists` is False for all 3 after deletion.
- `tmp/stockxbl` untouched check: exists=True, is_dir=True after deletion.

## Disk (shutil.disk_usage, delete-script instant)

- Free before delete: 8432979968
- Free after delete: 8433643520
- Delta (after − before): 663552 vs 255331 depth≤2 expected. Actual is
  larger: `rmtree` also removed below-depth2 trees not counted in the
  audit size (phase-vendrv deep 1, phase-fd9 deep 2), plus concurrent
  other-lane fs activity (guard-time free was 7898148864).

## Harness / seed / cleanup

`scripts/test-tmprm2.py` (stdlib): audit tokens (`255331`, 161718,
77821, 15792, the 3 full candidate paths), live checks (all 3 paths
absent asserts via `os.path.exists` False, `tmp/stockxbl` exists).

- Normal: PASS rc0 (`logs/phase-tmprm2-harness.log`).
- Seed `--seed`: creates `tmp/phase-tmprm2/seedfile`, then
  asserts-absent-path on seedfile fails rc1 expected
  (`logs/phase-tmprm2-seed.log`); seed cleans own seedfile.
- Cleanup: `tmp/phase-tmprm2/` removed, verified absent
  (`logs/phase-tmprm2-cleanup.log`); post-cleanup harness PASS rc0
  (`logs/phase-tmprm2-harness-postclean.log`) + seed FAIL rc1
  (`logs/phase-tmprm2-seed-postclean.log`); 3 targets KEPT deleted,
  scratch absent at final check.

Deliverables only: this audit, `scripts/test-tmprm2.py`,
`logs/phase-tmprm2-*.log`.
