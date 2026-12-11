# TMPRM3 audit — delete 2 proven-stale scratch dirs

Lane TMPRM3. COORDINATOR APPROVED deletion of proven stale scratch
`/home/signalss/galaxy-a71-win11arm/tmp/phase-sectouch`,
`/home/signalss/galaxy-a71-win11arm/tmp/phase-fvsize`. NO EMULATION/QEMU,
NO builds, no git ops. Python harness only (`nice -n 10`, ≤60s per run).
Scratch only `tmp/phase-tmprm3/` (guard/delete script + seed, removed at
end, verified absent). Logs: `logs/phase-tmprm3-*.log`.
Harness: `scripts/test-tmprm3.py`.

Sources read: `TMPIMAGE3-AUDIT.md` (STALE-FOUND rows verbatim below),
`logs/phase-tmpimage3-census.log` (per-dir names/sizes/mtimes depth≤2),
`TMPRM2-AUDIT.md` (parallel deletion lane, sibling snapshot).

## TMPIMAGE3 STALE-FOUND rows (verbatim)

| Path | Size B (depth≤2) | Files | Newest mtime | Deep skipped | Class |
|---|---:|---:|---|---:|---|
| tmp/phase-sectouch | 155793 | 1 | 2026-12-11T23:02:57+02:00 | 0 | OWNER-FOUND-STALE |
| tmp/phase-fvsize | 15792 | 1 | 2026-12-11T22:59:39+02:00 | 0 | OWNER-FOUND-STALE |

Candidate specs (TMPIMAGE3):

| Path | Size B (depth≤2, complete; re-guard before any deletion) |
|---|---:|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-sectouch | 155793 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fvsize | 15792 |

Stale total: 171585 B.

Caveats incl. sectouch clones-cleaned snapshot note (TMPIMAGE3 verbatim
essence): sectouch — `acpi/SECTOUCH-AUDIT.md:6: Clones lived in
\`tmp/phase-sectouch/\` (kernel-a71@1ba7a90, exynos9810-woa@6e2cacf1,
cleaned at end)`; lines 162-163 state RECORDED fallbacks apply "when
clones/local DT absent post-cleanup"; "Live dir no longer holds the
clones — only the harness snapshot file remains"
(`snapshot-base.dsl` 155793, written by `scripts/test-sectouch.py:59,219-221`;
only `rmtree` at line 457 removes temp merge dir, never snapshot) ->
OWNER-FOUND-STALE with clones-vs-whole-dir wording caveat. fvsize —
`acpi/FVSIZE-AUDIT.md:213: Scratch \`tmp/phase-fvsize/\` removed at lane
end (harness recreates \`tmp/phase-fvsize/merged6-harness/\` only when
recompiling a present ...)`; live content exactly that harness-recreated
path `merged6-harness/DSDT.aml` 15792 -> OWNER-FOUND-STALE.

TMPRM2 sibling snapshot-or-absent: at TMPIMAGE3 census
`TMPRM2-AUDIT.md` absent (`TMPRM2_AUDIT_ABSENT`), its 3 dirs then present
(`phase-prodimg2` 161718, `phase-vendrv` 77821, `phase-fd9` 15792).
At TMPRM3 guard: `TMPRM2-AUDIT.md exists=True` (parallel lane delivered);
its 3 targets `phase-prodimg2`/`phase-vendrv`/`phase-fd9` all
`exists=False`. Those 3 excluded here regardless, untouched this lane.

## Pre-deletion guard (STOP whole lane, delete NOTHING on any fail — PASS)

`logs/phase-tmprm3-guard-delete.log`: depth≤2 getsize-sum (TMPIMAGE3
method: depth1 files + depth2 files in immediate subdirs), top-level
listdir names, newest mtime date-only compare vs audit row
(`2026-12-11` both):

- `tmp/phase-sectouch` exists=True; top `['snapshot-base.dsl']`, size
  155793, files 1, deep 0, newest 2026-12-11T23:02:57+02:00 — exact MATCH.
- `tmp/phase-fvsize` exists=True; top `['merged6-harness']`, size 15792,
  files 1, deep 0, newest 2026-12-11T22:59:39+02:00 — exact MATCH.
- Total depth≤2 171585 (155793+15792).
- ACTIVE neighbors before: phase-fd10 True, phase-drivers2 True,
  phase-pack10 True, phase-ipa True.
- GUARD_VERDICT PASS — delete script re-guarded both dirs in-process
  before any `rmtree`.

## Deletion (python shutil.rmtree ONLY)

`logs/phase-tmprm3-guard-delete.log`: `shutil.rmtree` on each guarded
dir only. Deleted depth≤2 sizes: phase-sectouch 155793, phase-fvsize
15792; total 171585.

- Verify absent: `os.path.exists` False for both after deletion.
- ACTIVE neighbors after: phase-fd10 True, phase-drivers2 True,
  phase-pack10 True, phase-ipa True (unchanged, present-if-present-before).

## Disk (shutil.disk_usage, delete-script instant)

- Free before delete: 8426156032
- Free after delete: 8426344448
- Delta (after − before): 188416 vs 171585 depth≤2 expected (fs block
  rounding / concurrent other-lane fs activity).

## Harness / seed / cleanup

`scripts/test-tmprm3.py` (stdlib): audit tokens (`171585`, 155793, 15792,
the 2 full candidate paths), live checks (both paths absent asserts via
`os.path.exists` False, phase-fd10/phase-drivers2/phase-pack10/phase-ipa
exist).

- Normal: PASS rc0 (`logs/phase-tmprm3-harness.log`).
- Seed `--seed`: creates `tmp/phase-tmprm3/seedfile`, then
  asserts-absent-path on seedfile fails rc1 expected
  (`logs/phase-tmprm3-seed.log`); seed cleans own seedfile.
- Cleanup: `tmp/phase-tmprm3/` removed, verified absent
  (`logs/phase-tmprm3-cleanup.log`); post-cleanup harness PASS rc0
  (`logs/phase-tmprm3-harness-postclean.log`) + seed FAIL rc1
  (`logs/phase-tmprm3-seed-postclean.log`); 2 targets KEPT deleted,
  scratch absent at final check.

Deliverables only: this audit, `scripts/test-tmprm3.py`,
`logs/phase-tmprm3-*.log`.
