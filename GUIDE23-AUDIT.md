# GUIDE23 audit — r09rev pending-build row in TEST-GUIDE assets table

Lane GUIDE23. **NO EMULATION/QEMU, NO builds, no git ops.** Python
harness only (`nice -n 10`, ≤60s runs; NO img hashing — asset absent).
Scratch only `tmp/phase-guide23/` (seed copy, self-cleaned; removed at
end, verified absent). Only edited file: `TEST-GUIDE.md`
(Boot image assets table only; no other sections).
Logs: `logs/phase-guide23-*.log`. Harness: `scripts/test-guide23.py`.

Sources read: `TEST-GUIDE.md` assets table (r08rev GUIDE13 line 630 +
r11rev GUIDE14 line 631 row formats verbatim),
`OUTCOME-AUDIT.md` R26 row verbatim (pending-build wording),
`GUIDE22-AUDIT.md` + `BISECT-PROTOCOL.md` line 25 (sibling `2-B1c`
pending row — wording consistency check only), and
`ASSETS3-AUDIT.md` (r09rev ABSENT confirmed, 13/13 match).

## Census + edit (TEST-GUIDE.md assets table only)

- **Census before edit: `r09rev` 0 mentions, no lines**
  (`logs/phase-guide23-census.log`); row absent. Live
  `out/Mu-a71-boot-r09rev.img` absent (no hash taken).
- **r09rev row added** (line 632, immediately after r11rev row,
  before `a71-winpe.img` carrier row):
  `` `out/Mu-a71-boot-r09rev.img` | pending-build |
  pending-build (no sha claimed) | pending-build (no FD claimed) |
  B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09)
  (V-R09only, NOT a fix); pending-build/feed-blocked — R09FD3
  STOP NEGATIVE, no FD/img, no size/sha claimed;
  flash-gated-on-B1-photo-sequence only ``
- Same 5-column format as r08rev/r11rev rows (6 pipes). Size and
  sha256 cells carry `pending-build` wording only: asset ABSENT
  (ASSETS3 / R09FD3 STOP), so no size/sha tokens invented — row
  contains no `1564672` and no 64-hex token (asserted by harness).
- Gate wording mirrors OUTCOME R26 + GUIDE22 protocol row:
  B1-split R09-only gated-on-B1-photo-sequence (R08→R11→R09) +
  feed-blocked short note, pending-build (R09FD3 STOP NEGATIVE,
  no FD/img, no size/sha claimed).

No other sections touched. No other file edited.

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide23.py` (stdlib): doc tokens (`r09rev`,
`Mu-a71-boot-r09rev.img`, `B1-split R09-only`,
`gated-on-B1-photo-sequence`, `flash-gated-on-B1-photo-sequence`,
`R08→R11→R09`, `pending-build`, `feed-blocked`, `STOP NEGATIVE`,
`no size/sha claimed`, `pending-build (no sha claimed)`,
`NOT a fix`); source tokens vs OUTCOME-AUDIT R26 /
BISECT-PROTOCOL GUIDE22 row / R09FD3-AUDIT / ASSETS3-AUDIT;
exactly-one 5-column r09rev row in Boot image assets immediately
after r11rev row, no invented size/sha in row; r09rev asset
absent (no img hash).

- Normal: PASS rc0, 35 passes (`logs/phase-guide23-harness.log`).
- Seed `--seed`: strips `r09rev` token in tmp copy
  `tmp/phase-guide23/seed-TEST-GUIDE.md`: FAIL rc1 as required, 3 fails
  (`logs/phase-guide23-seed.log`); production untouched, seed
  self-cleans.
- Old harnesses post-edit (no adjustment needed):
  `test-guide12.py` rc0 (64/64, `logs/phase-guide23-old-guide12.log`;
  numeric-row regex does not parse pending-build row, asset absent
  so no unlisted-live fail), `test-guide13.py` rc0 (15/15,
  `logs/phase-guide23-old-guide13.log`), `test-guide14.py` rc0
  (15/15, `logs/phase-guide23-old-guide14.log`),
  `test-guide16.py` rc0 (5/5, `logs/phase-guide23-old-guide16.log`),
  `test-guide19.py` rc0 (14/14, `logs/phase-guide23-old-guide19.log`),
  `test-guide20.py` rc0 (10/10, `logs/phase-guide23-old-guide20.log`).
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide23-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide23-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide23-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `TEST-GUIDE.md`, this audit,
`scripts/test-guide23.py`, `logs/phase-guide23-*.log`.
