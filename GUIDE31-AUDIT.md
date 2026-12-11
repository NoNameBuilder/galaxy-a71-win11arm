# GUIDE31 audit — ≤BOOT gates for the 2 remaining STOCK-READY ambiguities

Lane GUIDE31. **NO EMULATION/QEMU, NO builds, NO heimdall execution.**
Python harness only (`nice -n 10`, ≤60s runs). Scratch only
`tmp/phase-guide31/` (seed copy, self-cleaned; removed, verified
absent). No git ops. Only edited file: `STOCK-READY.md`.
Logs: `logs/phase-guide31-*.log`. Harness: `scripts/test-guide31.py`.

Sources read: `SHAFIX30-AUDIT.md` (census 190, AMBIGUOUS 2 at
STOCK-READY.md:10,36), `STOCK-READY.md` current (re-censused
independently, `logs/phase-guide31-census.log`: 40 lines, 5 token
lines, zero `≤ BOOT` gates — no drift from SHAFIX30 line refs),
`SAFETY1-AUDIT.md` A-9/A-10, `GUIDE26-AUDIT.md` gate form (mirrored:
`Gate: … must be ≤ BOOT size else STOP — do not flash
(same-session print-pit/pit-parse).`), `scripts/test-safety1.py`,
`scripts/test-stockready*.py`.

## Dispositions (one gate line directly above each flash line)

### 1. Former L10 → gate L10, flash L11 (SAFETY1 A-9) — GATED

Verbatim flash line (unchanged, now L11):
`   Only: \`heimdall flash --BOOT out/Mu-a71-boot-bisect.img\` (agent-run).`

Reasoning: real agent-run `heimdall flash --BOOT` command (SAFETY1
typed HEIMDALL-FLASH-BOOT-CMD), not Odin/stock-restore context, so
the BOOT-size gate applies directly. Bisect size 1517568 B is the
GUIDE26 A-1 measured size.

Inserted gate (new L10, inside list item 2):
`   Gate: bisect img 1517568 B must be ≤ BOOT size else STOP — do not flash (same-session print-pit/pit-parse).`

### 2. Former L36 → gate L37, flash L38 (SAFETY1 A-10) — GATED

Verbatim flash-bearing line (unchanged, now L38, truncated):
`Heimdall fact: no \`--AP\` token / AP slot; STOCKAP proven pattern is boot-only: \`heimdall flash --BOOT out/stock-boot-DXB1.img\`. … decompress \`boot.img.lz4\` externally first for the boot-only pattern above, or full stock AP restore via Odin on Windows …`

Reasoning: the cited pattern **is** a heimdall `--BOOT` flash (of the
externally decompressed stock `boot.img`); the Odin clause is a
separate alternative in the same line and the inserted gate is
worded for the heimdall pattern only, so it stays truthful for both
clauses. No size number claimed: 17972985 B in the line is the
compressed `boot.img.lz4` size, not the decompressed image size —
gate is generic per the GUIDE26 short form (SAFETY1 A-10 proposal).

Inserted gate (new L37):
`Gate: decompressed stock boot.img size must be ≤ BOOT size else STOP — do not flash (after external decompression; same-session print-pit/pit-parse).`

Post-edit census (`logs/phase-guide31-postcensus.log`): 42 lines;
flash lines L11, L38; gates L10, L37 directly above (≤±3 satisfied);
STOCK token lines 5→7 (each gate line carries `flash`).

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide31.py` (stdlib): STOCK flash census ==2; every
flash line gated within ±3; both gate tokens above verbatim.
`--doc PATH` supported (default `STOCK-READY.md`).

- Normal: PASS rc0, 5/5 (`logs/phase-guide31-harness.log`).
- Seed `--seed`: strips the bisect gate line in tmp copy
  `tmp/phase-guide31/seed-STOCK-READY.md`: FAIL rc1 as required,
  4 passes / 2 fails (`logs/phase-guide31-seed.log`); production
  untouched, seed self-cleans.
- `test-safety1.py` rc1 (`logs/phase-guide31-safety1.log`),
  9 fails / 45 checks, verbatim:
  `FAIL census total 190 :: total=195`,
  `FAIL census per-file 81/14/80/5/10 :: per_file={'TEST-GUIDE.md': 81, 'PHONE-READY.md': 14, 'BISECT-PROTOCOL.md': 83, 'STOCK-READY.md': 7, 'PHOTO-INTAKE.md': 10}`,
  `FAIL SHAFIX30 census token 'Census total: 195 lines'`,
  `FAIL SHAFIX30 census token 'SAFE-CONSISTENT: 193'`,
  `FAIL SHAFIX30 census token '**NONE.** Coverage: all 195 censused lines'`,
  `FAIL SHAFIX30 census token 'BISECT-PROTOCOL.md: 83 token lines'`,
  `FAIL SHAFIX30 census token 'STOCK-READY.md: 7 token lines'`,
  `FAIL expected verdict split 188/2/0 :: safe=193 amb=2`,
  `FAIL ±3 ≤BOOT gate: ungated flash lines == STOCK-READY.md:10,36 :: ungated=[]`.
  Breakdown: total 195 = SHAFIX30 190 + 2 gate lines (this lane,
  STOCK 5→7) + 3 BISECT-PROTOCOL drift (80→83, file not edited by
  this lane); the `ungated=[]` fail is the stale AMBIG set — real
  ungated flash lines are now **0**. No prohibition, `--BOOT`-flag,
  or `.lz4` failure. Per lane rule `test-safety1.py` was NOT edited;
  SHAFIX32 to sync census/AMBIG.
- `ls scripts/test-stock*`: test-stockap.py, test-stockboot.py,
  test-stockhunt.py, test-stockready.py, test-stockready2.py,
  test-stockready3.py, test-stockready4.py. The four
  `test-stockready*.py` (the only ones reading STOCK-READY.md) run
  post-edit: `test-stockready.py` rc1
  (`logs/phase-guide31-old-test-stockready.log`), solely
  `FAIL lines > 40` (42 lines; all token checks pass) — stale cap,
  not edited by this lane; `test-stockready2.py` rc0,
  `test-stockready3.py` rc0, `test-stockready4.py` rc0 (each
  `<= 44 (42)`, PASS in logs).
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide31-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide31-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide31-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `STOCK-READY.md`, this audit,
`scripts/test-guide31.py`, `logs/phase-guide31-*.log`.
