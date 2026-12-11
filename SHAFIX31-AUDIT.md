# SHAFIX31 audit — fix `scripts/test-tmpimage.py` stale post-TMPRM1 deletion

Lane SHAFIX31. NO EMULATION/QEMU, NO builds/compiles. Python harness
only (`nice -n 10`, ≤60s per run). Scratch only `tmp/phase-shafix31/`
(seed audit copy, removed at end, verified absent). Logs:
`logs/phase-shafix31-*.log`. Only edited file:
`scripts/test-tmpimage.py`.

Sources read: `TMPRM1-AUDIT.md` (`tmp/phase-image` deleted 540104008 B,
disk delta +540119040, `tmp/stockxbl` untouched), `TMPIMAGE-AUDIT.md`
(STALE-RESIDUE verdict, original presence asserts, candidate spec),
`HEALTH7-AUDIT.md` (tmpimage FAIL rc1).

## Repro (pre-fix)

`logs/phase-shafix31-repro.log`: rc1, `RESULT FAIL 11/13`. Verbatim
fails: `FAIL tmp/phase-image present in tmp listdir`;
`CENSUS depth<=2 total=-1 expected=540104008`;
`FAIL live depth<=2 total == 540104008 :: live=-1`.

Ground truth (`logs/phase-shafix31-groundtruth.log`, python
`os.path.exists`): `tmp/phase-image` exists False; `tmp/stockxbl`
exists True, is_dir True.

## Fix

Inverted presence asserts to post-deletion contract in
`scripts/test-tmpimage.py` (removed obsolete `depthle2_total`/`TOTAL`):

- Live: `tmp/phase-image` absent — `os.path.exists(TARGET) == False`
  and `phase-image` not in tmp listdir; census line
  `exists=False expected=False deleted_size=540104008`.
- Live: `tmp/stockxbl` present (untouched, TMPRM1 guard).
- History tokens kept in `TMPIMAGE-AUDIT.md`: deletion-size
  `540104008`, verdict `STALE-RESIDUE`, owner `IMAGE-REHEARSAL`,
  `esp.fat` 536870912, cleanup promise `is removed at lane end; both
  scripts recreate it on demand`, candidate path.
- Kept: ASSETS3/build.sh/Makefile/config/a71.env have no
  `phase-image` token.
- Seed choice: tmp-copy flip (safer — never resurrects deleted
  `tmp/phase-image` in tree root `tmp/`). `--seed` flips
  `540104008`→`540104009` in `tmp/phase-shafix31/seed-audit.md`
  copy; SCRATCH updated `phase-tmpimage`→`phase-shafix31`.

## Harness / seed / cleanup

- Normal: PASS rc0, `RESULT PASS 14/14`
  (`logs/phase-shafix31-harness.log`).
- Seed `--seed`: FAIL rc1 expected, `RESULT FAIL 13/14` on flipped
  deletion-size token (`logs/phase-shafix31-seed.log`); seed
  self-cleans its copy and scratch dir; `tmp/phase-image` still
  absent after seed.
- Cleanup: `tmp/phase-shafix31/` removed, verified absent
  (`logs/phase-shafix31-cleanup.log`: `scratch_absent True`,
  `phase-image_absent True`, `stockxbl_present True`); cleanup did
  NOT recreate `tmp/phase-image`.
- Post-cleanup rerun: PASS rc0, `RESULT PASS 14/14`, appended
  confirms `phase-image exists after postclean False`, scratch
  absent, `stockxbl exists True`
  (`logs/phase-shafix31-harness-postclean.log`).

Deliverables only: `scripts/test-tmpimage.py` (edited),
`SHAFIX31-AUDIT.md`, `logs/phase-shafix31-*.log`.
