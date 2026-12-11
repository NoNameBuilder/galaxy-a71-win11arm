# GUIDE17 audit — r08rev+r11rev (+boot12) rows in BISECT-PROTOCOL artifacts table

Lane GUIDE17. **NO emulation/QEMU, NO builds, no git ops.** Python harness
only (`nice -n 10`). Scratch only `tmp/phase-guide17/` (seed copy,
self-cleaned; removed at end, verified absent). Only edited file:
`BISECT-PROTOCOL.md` (Artifacts table only; Stage sections untouched).
Logs: `logs/phase-guide17-*.log`. Harness: `scripts/test-guide17.py`.

Sources read: `SPECX-AUDIT.md` §3 (A1/A2/A3 paste-ready specs),
`BISECT-PROTOCOL.md` artifacts table (pre-edit lines 17–22),
`R08FD2-AUDIT.md` (r08rev 1564672 B `7518706f…1868bb`,
embedded FD `676167cc…680a1a3`), `R11FD2-AUDIT.md` (r11rev 1564672 B
`cacbb7ad…0aab4b`, embedded FD `001cf95b…25753e`),
`ASSETS2-AUDIT.md` §3 (live values, both match audits).

## Edits (BISECT-PROTOCOL.md Artifacts table, post-edit sha256 `f6bd9e11…`)

SPECX §3 A1/A2/A3 rows are verbatim ASSETS2 5-column rows; the protocol
table is 4-column (`Stage | File | Size | sha256`, existing seclog/
memmaprev branch rows). Tokens transplanted into protocol format —
name, `1564672 B`, full sha256 (contains prefix), branch-gate label;
ASSETS-only `⚠ oversize` flag and embedded-FD column dropped to match
existing protocol branch rows (plain size, no embedded column).

- **r08rev row added** (line 23, after memmaprev 2-B):
  `2-B1a — r08rev B1-split R08-only (only after memmaprev (B1) pass
  photo; **asset only, not a fix**; flash gated on B1 photo only, first
  single-revert)` | `out/Mu-a71-boot-r08rev.img` | 1564672 B |
  `7518706f2aa0f37b9c621c200c73b690012f67a622a68dd500bfb5793f1868bb`
  (OUTCOME R22: flash-gated-on-B1-photo only, first revert R08/V-R08only).
- **r11rev row added** (line 24, after r08rev):
  `2-B1b — r11rev B1-split R11-only (only on B1 photo sequence after
  r08rev split; **asset only, not a fix**; flash gated on B1 photo
  sequence only, sequence-gated after r08rev/V-R09only, not immediate
  next flash)` | `out/Mu-a71-boot-r11rev.img` | 1564672 B |
  `cacbb7ada8c5fc520590552e9ce1ca9a6bf5fc97223b200af189038e110aab4b`
  (OUTCOME R25: flash-gated-on-B1-photo-sequence only, sequence-gated).
- **boot12 row added** (line 21, after boot11): SPECX §3 A3 gives exact
  row text, so the add-condition is met. Transplanted as context row:
  `2-C — boot12 context (Stage 2 boot12 per ASSETS2 catalog; **not a
  fix**; context only — Stage 2 flash asset in this protocol remains
  boot11 above)` | `out/Mu-a71-boot12.img` | 1564672 B |
  `81fbd008fac58be1043b2341cadedaba874f5ffa4cd1ff581fcb6a274982e3e5`
  (SPECX §3 divergence preserved: no token swap with boot11 row).

Stage sections untouched. No other file edited.

## Harness / seed / old-harness rc / cleanup

`scripts/test-guide17.py` (stdlib): doc tokens (`7518706f`,
`cacbb7ad`, `81fbd008` prefixes + full shas, paths, `1564672 B`,
`B1-split R08-only`/`R11-only`, gated-on-B1-photo/sequence wording,
`asset only, not a fix`); source tokens vs R08FD2/R11FD2/ASSETS2/SPECX;
exactly-one 4-column table row per new img (5 pipes, row sha);
live `out/` sha+size for all three imgs.

- Normal: PASS rc0, 41 passes (`logs/phase-guide17-harness.log`).
- Seed `--seed`: strips r11rev token `cacbb7ad→00000000` in tmp copy
  `tmp/phase-guide17/doc-seed.md`: FAIL rc1 as required, 3 fails
  (`logs/phase-guide17-seed.log`); production untouched, seed self-cleans.
- Old harnesses post-edit (no adjustment needed — no rc1):
  `test-bisectproto.py` rc0 (52 passes,
  `logs/phase-guide17-old-bisectproto.log`), `test-guide9.py` rc0 (69,
  `logs/phase-guide17-old-guide9.log`), `test-guide10.py` rc0 (23,
  `logs/phase-guide17-old-guide10.log`).
- Post-cleanup rerun: PASS rc0 (`logs/phase-guide17-harness-postclean.log`),
  seed FAIL rc1 (`logs/phase-guide17-seed-postclean.log`), scratch
  absent verified (`logs/phase-guide17-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: edited `BISECT-PROTOCOL.md`, this audit,
`scripts/test-guide17.py`, `logs/phase-guide17-*.log`.
