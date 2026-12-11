# TMPIMAGE audit — `tmp/phase-image` residue owner (REPORT ONLY)

Lane TMPIMAGE. REPORT ONLY — delete NOTHING this lane, nothing in
`tmp/phase-image/` opened for content (names/sizes/dates only, no file
>1MB opened). NO EMULATION/QEMU, NO builds, no git ops. Python harness
only (`nice -n 10`, ≤60s per run). Scratch only `tmp/phase-tmpimage/`
(census scripts, removed at end, verified absent). Logs:
`logs/phase-tmpimage-*.log`. Harness: `scripts/test-tmpimage.py`.

Sources read: `DISKGUARD-AUDIT.md` (`tmp/phase-image` 540104008 B biggest
scratch residue, owner unknown, class `SCRATCH-RESIDUE??`; `tmp/stockxbl`
NEVER — not touched, not a candidate here), `IMAGE-REHEARSAL-AUDIT.md`,
`ASSETS3-AUDIT.md`, `PRODREHEARSE-AUDIT.md` (cleanup section only).

Verdict: STALE-RESIDUE

## 1. Census (names/sizes/mtime dates only, depth≤2)

Live total depth≤2: 540104008 B, 4 files, complete (no dirs beyond
depth2; matches `logs/phase-diskguard-census.log` line 58:
`TMP_SUB phase-image depth<=2 total=540104008 files=4 skipped_dirs_beyond=0`).
All entries mtime date 2026-12-11 (newest date = oldest date =
2026-12-11; probe date 2026-12-12). Top-level count 2.

| Path (under tmp/phase-image/) | Size B | mtime date |
|---|---:|---|
| esp.fat (file) | 536870912 | 2026-12-11 |
| test-extract/ (dir, 3 files) | — | 2026-12-11 |
| test-extract/README.txt | 1672 | 2026-12-11 |
| test-extract/SILICIUM_UEFI.fd | 3145728 | 2026-12-11 |
| test-extract/driver-manifest.json | 85696 | 2026-12-11 |

Arithmetic: 536870912+3145728+85696+1672 = 540104008.
Absent at census: `seed-image.img`, `input/` subdir (names only).
Full log: `logs/phase-tmpimage-census.log`.

## 2. Owner hunt (grep `phase-image` in *.md, root + acpi/, ≤512KB each)

436 md files scanned, 10 hits in 3 files, 0 skipped oversize
(`logs/phase-tmpimage-census.log` §OWNER_HUNT_MD):

- `DISKGUARD-AUDIT.md:130,212,235` — residue rows, e.g.
  `| tmp/phase-image | 540104008 | SCRATCH-RESIDUE?? |` and
  `candidate by measured size: tmp/phase-image 540104008 B.`
- `IMAGE-REHEARSAL-AUDIT.md:11,140,145,153,157,175` — owner lane.
  Logs-token hits at lines 11/140/145/157 elided; load-bearing:
  line 153: `image to tmp/phase-image/seed-image.img, flips one byte inside the`
  (seed copy path); line 175 (wrapped 175-176):
  `` `tmp/phase-image/` (staged inputs, ESP file, harness extracts, seed copy) is removed at lane end; both scripts recreate it on demand. ``
- `PRODREHEARSE-AUDIT.md:167`: `Other lanes' tmp/phase-image/ and tmp/phase-prodimg2/test-prodimg2/`

No WINPE* audit hit; the only IMAGE* hit naming the scratch dir is
IMAGE-REHEARSAL. Owner: Lane AU / IMAGE-REHEARSAL
(`IMAGE-REHEARSAL-AUDIT.md` line 3 `Lane AU.`, harness `ALL PASS`
line 144 — lane finished and audited). Its cleanup verdict line is the
175-176 quote above: removal at lane end promised, scratch still
present at live size 540104008 B — cleanup absent (or a later harness
rerun recreated it: `scripts/test-image-rehearsal.py` writes `esp.fat`
+ `test-extract/` into the same work dir, lines 91-97/239, and neither
owner script self-cleans — no `rmtree` hit, §3 logs). Either way the
content is regenerable owner scratch, not a live input.

Content identity confirms owner: `esp.fat` 536870912 B = 512 MiB ESP
(IMAGE-REHEARSAL line 26); `test-extract/` sizes 1672 / 3145728 /
85696 = ESP contents table lines 43-45 exactly.

## 3. Overlap check (ASSETS3 names / build inputs)

- `ASSETS3-AUDIT.md`: `phase-image` hits = 0 (ABSENT). Its 13 live imgs
  are `out/*.img` names (DISKGUARD §3 table); none equals an internal
  name here (`esp.fat`, `test-extract/*`). The lane's product
  `out/a71-esp-rehearsal.img` 805340672 B is in ASSETS3 under `out/` —
  a different path, untouched.
- `build.sh` / `Makefile` / `config/a71.env`: `phase-image` hits = 0
  each (ABSENT) — `logs/phase-tmpimage-census.log` §BUILD_INPUT_CHECK.
- Owner scripts reference it only as recreatable work/output dir
  (`logs/phase-tmpimage-owner-scripts.log`,
  `logs/phase-tmpimage-script-context.log`,
  `logs/phase-tmpimage-make-context.log`):
  `scripts/make-image-rehearsal.py:151` `--work-dir default="tmp/phase-image"`,
  inputs are `out/SILICIUM_UEFI-windows3.fd` + `out/driver-manifest.json`
  (lines 147-148, snapshotted lines 182-183), `esp.fat` created by
  truncate+`mkfs.fat` (lines 227-230);
  `scripts/test-image-rehearsal.py:146,91-97,239` same default work
  dir, extracts ESP slice from `out/a71-esp-rehearsal.img` to `esp.fat`
  + `test-extract/`.

So: not a build input. BUILD-INPUT verdict rejected.

## 4. Live-use check

- `listdir tmp/` only: 44 entries, 37 `phase-*` names (incl. 3
  `phase-*.txt` files and this lane `phase-tmpimage`); `phase-image`
  present among them (census log §TMP_LISTDIR). Presence alone is not
  active use — every finished lane leaves its scratch dir listed.
- DISKGUARD classified it `SCRATCH-RESIDUE??` owner-unknown with size
  540104008 B; live depth≤2 total is still exactly 540104008 B
  (4 files) — unchanged since that census.
- PRODREHEARSE line 167 treats it as another lane's leftover, left
  untouched. No md audit assigns a CURRENT lane to `phase-image`;
  the only owner is the finished IMAGE-REHEARSAL lane (§2), whose
  scripts recreate the dir on demand.

## Verdict + deletion candidate spec (NOT performed)

STALE-RESIDUE: owner lane IMAGE-REHEARSAL (AU) finished; cleanup
promised at `IMAGE-REHEARSAL-AUDIT.md:175-176` ("is removed at lane end;
both scripts recreate it on demand") and absent at live census.

Candidate spec for coordinator/user decision (exact):
`/home/signalss/galaxy-a71-win11arm/tmp/phase-image` — 540104008 B
(depth≤2 complete, 4 files: esp.fat 536870912, test-extract/
SILICIUM_UEFI.fd 3145728, test-extract/driver-manifest.json 85696,
test-extract/README.txt 1672). Deletion NOT performed this lane.
`tmp/stockxbl` NEVER — untouched, not part of this candidate.

## Harness / seed / cleanup

`scripts/test-tmpimage.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(`540104008`, verdict `STALE-RESIDUE`, owner `IMAGE-REHEARSAL`,
`esp.fat` 536870912, cleanup quote `is removed at lane end; both scripts recreate it on demand`),
live checks (depth≤2 total == 540104008 via getsize only, no content
reads; `phase-image` in tmp listdir; ASSETS3/build.sh/Makefile/
config/a71.env contain no `phase-image`).

- Normal: PASS rc0 (`logs/phase-tmpimage-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-tmpimage/seed-audit.md`,
  size token flip 540104008→540104009): FAIL rc1 expected
  (`logs/phase-tmpimage-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0 (`logs/phase-tmpimage-harness-postclean.log`),
  seed FAIL (`logs/phase-tmpimage-seed-postclean.log`), scratch absent
  verified (`logs/phase-tmpimage-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-tmpimage.py`,
`logs/phase-tmpimage-*.log`.
