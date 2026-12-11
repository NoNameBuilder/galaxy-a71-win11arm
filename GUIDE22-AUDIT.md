# GUIDE22 audit — r09rev pending-build row in BISECT-PROTOCOL artifacts table

Lane GUIDE22. **NO EMULATION/QEMU, NO builds, no git ops.** Python
harness only (`nice -n 10`, ≤60s runs; NO img hashing — asset absent).
Scratch only `tmp/phase-guide22/` (seed copy, self-cleaned; removed at
end, verified absent). Only edited file: `BISECT-PROTOCOL.md`
(Artifacts table only; no other sections).
Logs: `logs/phase-guide22-*.log`. Harness: `scripts/test-guide22.py`.

Sources read: `BISECT-PROTOCOL.md` artifacts table (GUIDE17 r08rev
`2-B1a` line 23 + r11rev `2-B1b` line 24 row formats verbatim),
`OUTCOME-AUDIT.md` R26 row verbatim (pending-build wording),
`OUTCOME4-AUDIT.md` (r09rev asset ABSENT, R09FD3 STOP),
`R09FD3-AUDIT.md` (STOP NEGATIVE headline + feed-blocked cause), and
`GUIDE17-AUDIT.md` (row-format method).

## Edit (BISECT-PROTOCOL.md Artifacts table only)

- **r09rev row added** (line 25, immediately after r11rev `2-B1b` row,
  before Stage 0 context row):
  `2-B1c — r09rev B1-split R09-only (only on B1 photo sequence after
  r11rev split; **asset only, not a fix**; pending-build/feed-blocked
  — R09FD3 STOP NEGATIVE, no FD/img, no size/sha claimed; flash gated
  on B1 photo sequence only, flash-gated-on-B1-photo-sequence
  (R08→R11→R09), sequence-gated after r11rev, not immediate next
  flash)` | `out/Mu-a71-boot-r09rev.img` | pending-build |
  pending-build (no sha claimed)
- **Lettering used: `2-B1c`** — table already letters r08rev `2-B1a`
  then r11rev `2-B1b`, so the next B1-split row is `c` (R09-only).
- Same 4-column format as r08rev/r11rev rows (5 pipes). Size and
  sha256 cells carry `pending-build` wording only: `out/Mu-a71-boot-r09rev.img`
  is ABSENT (OUTCOME4 / R09FD3 STOP snapshot; live `ls` absent this
  lane), so no size/sha tokens invented — row contains no `1564672`
  and no 64-hex token (asserted by harness).
- Gate wording mirrors OUTCOME R26: pending-build (R09FD3 STOP
  NEGATIVE, no FD/img, no size/sha claimed) + feed-blocked +
  flash-gated-on-B1-photo-sequence (R08→R11→R09).

No other sections touched. No other file edited.

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide22.py` (stdlib): doc tokens (`r09rev`,
`Mu-a71-boot-r09rev.img`, `2-B1c`, `B1-split R09-only`,
`pending-build`, `feed-blocked`, `STOP NEGATIVE`,
`flash gated on B1 photo sequence only`,
`flash-gated-on-B1-photo-sequence`, `R08→R11→R09`,
`asset only, not a fix`, `no size/sha claimed`); source tokens vs
OUTCOME-AUDIT R26 / R09FD3-AUDIT / OUTCOME4-AUDIT; exactly-one
4-column r09rev row immediately after r11rev row, no invented
size/sha in row; r09rev asset absent (no img hash).

- Normal: PASS rc0, 26 passes (`logs/phase-guide22-harness.log`).
- Seed `--seed`: strips `r09rev` token in tmp copy
  `tmp/phase-guide22/doc-seed.md`: FAIL rc1 as required, 3 fails
  (`logs/phase-guide22-seed.log`); production untouched, seed
  self-cleans.
- Old harnesses post-edit (no adjustment needed):
  `test-bisectproto.py` rc0 (52 passes,
  `logs/phase-guide22-old-bisectproto.log`), `test-guide9.py` rc0
  (69, `logs/phase-guide22-old-guide9.log`), `test-guide10.py` rc0
  (23, `logs/phase-guide22-old-guide10.log`), `test-guide17.py` rc0
  (41, `logs/phase-guide22-old-guide17.log`), `test-guide18.py` rc0
  (15, `logs/phase-guide22-old-guide18.log`).
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide22-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide22-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide22-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `BISECT-PROTOCOL.md`, this audit,
`scripts/test-guide22.py`, `logs/phase-guide22-*.log`.
