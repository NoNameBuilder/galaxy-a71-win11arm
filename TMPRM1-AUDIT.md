# TMPRM1 audit — delete proven stale scratch `tmp/phase-image`

Lane TMPRM1. COORDINATOR APPROVED deletion of proven stale scratch
`/home/signalss/galaxy-a71-win11arm/tmp/phase-image`. NO EMULATION/QEMU,
NO builds, no git ops. Python harness only (`nice -n 10`, ≤60s per run).
Scratch only `tmp/phase-tmprm1/` (seed + guard copy, removed at end,
verified absent). Logs: `logs/phase-tmprm1-*.log`.
Harness: `scripts/test-tmprm1.py`.

Sources read: `TMPIMAGE-AUDIT.md` (verdict STALE-RESIDUE, deletion
candidate spec, `tmp/stockxbl` NEVER), `IMAGE-REHEARSAL-AUDIT.md:175-176`
(`tmp/phase-image/` (staged inputs, ESP file, harness extracts, seed
copy) is removed at lane end; both scripts recreate it on demand).

## Pre-deletion guard (STOP NEGATIVE on any fail — PASS)

`logs/phase-tmprm1-guard.log`:

- Path `/home/signalss/galaxy-a71-win11arm/tmp/phase-image` exists, is dir.
- Names census (depth≤2) == audit: top-level `esp.fat` + `test-extract/`
  only; `test-extract/` = 3 files (`README.txt`, `SILICIUM_UEFI.fd`,
  `driver-manifest.json`); no dirs beyond depth2.
- Sizes (getsize-sum, no content reads): `esp.fat` 536870912,
  `test-extract/SILICIUM_UEFI.fd` 3145728,
  `test-extract/driver-manifest.json` 85696,
  `test-extract/README.txt` 1672. Total 540104008 exact expected match
  (536870912+3145728+85696+1672 = 540104008), ±0, no mismatch.
- `tmp/stockxbl` exists before deletion, not in candidate.
- GUARD_VERDICT PASS — delete proceeded. No other `tmp/phase-*` touched
  by this lane (post-delete list differs only by `phase-image` absent;
  `phase-feedweb4` appearing between guard and delete is a concurrent
  other lane, not this lane).

Verdict token: STALE-RESIDUE (owner IMAGE-REHEARSAL finished, removal
promised at IMAGE-REHEARSAL-AUDIT.md:175-176, content regenerable).

## Deletion (python shutil.rmtree ONLY)

`logs/phase-tmprm1-delete.log`: `shutil.rmtree(/home/signalss/galaxy-a71-win11arm/tmp/phase-image)`
only target. Deleted size (getsize-sum) 540104008.

- Verify absent: `os.path.exists(/home/signalss/galaxy-a71-win11arm/tmp/phase-image)` is False.
- `tmp/stockxbl` untouched check: exists=True, is_dir=True after deletion.

## Disk (shutil.disk_usage)

- Free before delete (delete-script instant): 8889135104
- Free after delete: 9429254144
- Delta (after − before): 540119040 ≈ 540104008 expected; actual diff
  +15032 vs file-sum (fs metadata/rounding + concurrent other-lane
  activity on same fs; guard-time free was 9099042816).

## Harness / seed / cleanup

`scripts/test-tmprm1.py` (stdlib): audit tokens (`540104008`,
`STALE-RESIDUE`, candidate path, `esp.fat` 536870912), live checks
(path absent assert via `os.path.exists` False, `tmp/stockxbl` exists).

- Normal: PASS rc0 (`logs/phase-tmprm1-harness.log`).
- Seed `--seed`: creates `tmp/phase-tmprm1/seedfile`, then
  asserts-absent-path on seedfile fails rc1 expected
  (`logs/phase-tmprm1-seed.log`); seed cleans own seedfile.
- Cleanup: `tmp/phase-tmprm1/` removed, verified absent
  (`logs/phase-tmprm1-cleanup.log`); `tmp/phase-image` KEPT deleted.

Deliverables only: this audit, `scripts/test-tmprm1.py`,
`logs/phase-tmprm1-*.log`.
