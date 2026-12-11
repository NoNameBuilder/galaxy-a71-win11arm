# TMPIMAGE4 audit — `tmp/phase-*` census post TMPRM1/2/3 deletions (REPORT ONLY)

Lane TMPIMAGE4. REPORT ONLY — delete NOTHING this lane. NO
EMULATION/QEMU, NO builds, no git ops. Python harness only
(`nice -n 10`, ≤60s; depth≤2, names/sizes/mtimes only, no content
reads inside `tmp/` dirs). Scratch only `tmp/phase-tmpimage4/`
(census script, removed at end, verified absent). Logs:
`logs/phase-tmpimage4-*.log`. Harness: `scripts/test-tmpimage4.py`.

Sources read: `TMPIMAGE3-AUDIT.md` (6 UNKNOWN dispositions: stale2
phase-sectouch/phase-fvsize, active2 phase-fd10/phase-drivers2,
unknown2 phase-pack10/phase-ipa; zero 22), `TMPRM2-AUDIT.md`
(3 deleted 255331 B), `TMPRM1-AUDIT.md` (phase-image 540104008),
live `tmp/` listdir. Primary evidence:
`logs/phase-tmpimage4-census.log` (probe 2026-12-12T01:19:29+02:00).

TMPRM3 sibling snapshot-or-absent: `TMPRM3-AUDIT.md` absent at this
lane's first check (~01:19:06), present at census
(TMPRM3_AUDIT_EXISTS True, glob `TMPRM3*` = [TMPRM3-AUDIT.md]);
`logs/phase-tmprm3-guard-delete.log` present. Deletion DONE, not in
flight, at census: per-dir snapshot — `tmp/phase-sectouch` ABSENT
live, `tmp/phase-fvsize` ABSENT live (TMPRM3 deleted 155793+15792 =
171585 depth≤2, verify-absent PASS in its log).

## Tokens as found (census snapshot)

- ZERO_PHASE_DIRS_LIVE 23
- NONZERO_PHASE_DIRS_LIVE 6
- NONZERO_TOTAL_BYTES 7622662
- NONZERO_EXCL_TODAY_ACTIVE 4 (7615140 B; excl. today-mtime phase-feedhash + phase-tmprm3)
- STOCKXBL_PRESENT True (`tmp/stockxbl` isdir, depth≤2 4195023 B — not a phase-* dir, excluded from phase counts, NEVER)
- TMPRM3_AUDIT_EXISTS True
- TMPRM2_TARGETS_ABSENT 3 (phase-prodimg2, phase-vendrv, phase-fd9 all exists=False)

Live `tmp/` listdir: 40 names (census log TMP_LISTDIR, verbatim):
err.txt, gap529-chksum.log, gap529-gcd.log, gap529-memprot.log,
phase-amssrecover, phase-audiostk, phase-checkfix, phase-dispdxe,
phase-drivers2, phase-fd10, phase-fd10prep, phase-fd11prep,
phase-feedhash, phase-flash-pit.txt, phase-hang, phase-heap2int,
phase-ipa, phase-mcfgint-validate.txt, phase-merge7, phase-merge8,
phase-muperfect, phase-pack10, phase-preinj, phase-prodimg,
phase-push42-tree.txt, phase-push73, phase-release4, phase-rtcflash,
phase-seclog, phase-spkamp, phase-taswin, phase-tmpimage4 (own
scratch, excluded from counts), phase-tmprm3, phase-touch,
phase-wimstage, phase-winhostspec, phase-winpechk, pushlist.txt,
pushlist2.txt, stockxbl. `phase-image` (TMPRM1 target) absent from
listdir. `phase-*.txt` entries are files, not dirs — excluded from
phase-* dir counts.

## Delta table vs TMPIMAGE3 (per-dir verdicts)

| Dir | TMPIMAGE3 size B / class | Live now | Verdict |
|---|---:|---|---|
| tmp/phase-sectouch | 155793 OWNER-FOUND-STALE | ABSENT | DELETED-TMPRM3 (171585 pair total) |
| tmp/phase-fvsize | 15792 OWNER-FOUND-STALE | ABSENT | DELETED-TMPRM3 (171585 pair total) |
| tmp/phase-fd10 | 1668659 OWNER-FOUND-ACTIVE | present 1668659, files 12, deep 12, newest 2026-12-11T20:26:13+02:00 | PRESENT-UNCHANGED |
| tmp/phase-drivers2 | 11997 OWNER-FOUND-ACTIVE (partial, deep 8) | present 11997, files 5, deep 8, newest 2026-12-11T21:56:52+02:00 | PRESENT-UNCHANGED |
| tmp/phase-pack10 | 5816676 STILL-UNKNOWN | present 5816676, files 3, deep 1, newest 2026-12-11T20:26:51+02:00 | PRESENT-UNCHANGED |
| tmp/phase-ipa | 117808 STILL-UNKNOWN | present 117808, files 2, deep 0, newest 2026-12-11T19:42:46+02:00 | PRESENT-UNCHANGED |

TMPRM2 targets absent confirm (TMPRM2 deleted 255331 B =
161718+77821+15792): `tmp/phase-prodimg2` exists=False,
`tmp/phase-vendrv` exists=False, `tmp/phase-fd9` exists=False.
Both stale2 deletions from TMPIMAGE3 confirmed done; active2 +
unknown2 all present with sizes exactly unchanged.

## Remaining-nonzero table (depth≤2, excl. own scratch)

All listed; every row classified ACTIVE-UNKNOWN conservatively
(today-mtime rows = active-lane scratch, excluded from any
candidate consideration; older rows not judged stale this lane).

| Dir | Size B (depth≤2) | Files | Deep skipped | Newest date | Class |
|---|---:|---:|---:|---|---|
| tmp/phase-pack10 | 5816676 | 3 | 1 | 2026-12-11 | ACTIVE-UNKNOWN |
| tmp/phase-fd10 | 1668659 | 12 | 12 | 2026-12-11 | ACTIVE-UNKNOWN |
| tmp/phase-ipa | 117808 | 2 | 0 | 2026-12-11 | ACTIVE-UNKNOWN |
| tmp/phase-drivers2 | 11997 | 5 | 8 | 2026-12-11 | ACTIVE-UNKNOWN |
| tmp/phase-feedhash | 3766 | 1 | 0 | 2026-12-12 | ACTIVE-UNKNOWN (today-mtime active lane) |
| tmp/phase-tmprm3 | 3756 | 1 | 0 | 2026-12-12 | ACTIVE-UNKNOWN (today-mtime sibling lane scratch) |

NONZERO_PHASE_DIRS_LIVE 6, NONZERO_TOTAL_BYTES 7622662.
Excluding the 2 today-mtime active-lane dirs:
NONZERO_EXCL_TODAY_ACTIVE 4, 7615140 B.

## Zero-size count

ZERO_PHASE_DIRS_LIVE 23 (TMPIMAGE3 said 22; count-only, membership
churned — new today-mtime empties phase-amssrecover/phase-push73/
phase-release4/phase-winpechk present). Depth≤2 size 0 names:
phase-amssrecover, phase-audiostk, phase-checkfix, phase-dispdxe,
phase-fd10prep, phase-fd11prep, phase-hang, phase-heap2int,
phase-merge7, phase-merge8, phase-muperfect (depth≤2 0, deep 1 —
size PARTIAL/below-depth2 only), phase-preinj, phase-prodimg,
phase-push73, phase-release4, phase-rtcflash, phase-seclog,
phase-spkamp, phase-taswin, phase-touch, phase-wimstage,
phase-winhostspec, phase-winpechk.

## Harness / seed / cleanup

`scripts/test-tmpimage4.py` (stdlib, `nice -n 10`): audit tokens
(ZERO_PHASE_DIRS_LIVE 23 with regex guard, NONZERO_PHASE_DIRS_LIVE 6,
NONZERO_TOTAL_BYTES 7622662, STOCKXBL_PRESENT True,
TMPRM3_AUDIT_EXISTS True, REPORT ONLY, each TMPIMAGE3-unknown +
TMPRM2-target dirname token), live asserts (TMPRM2 targets
phase-prodimg2/phase-vendrv/phase-fd9 absent via `os.path.exists`
False, `tmp/stockxbl` present).

- Normal: PASS rc0 (`logs/phase-tmpimage4-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage4/seed-audit.md`, zero
  count token flipped 23→999): FAIL rc1 expected
  (`logs/phase-tmpimage4-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage4-harness-postclean.log`), seed FAIL rc1
  (`logs/phase-tmpimage4-seed-postclean.log`), scratch absent
  verified (`logs/phase-tmpimage4-cleanup.log` + final check).

Deliverables only: this audit, `scripts/test-tmpimage4.py`,
`logs/phase-tmpimage4-*.log`.
