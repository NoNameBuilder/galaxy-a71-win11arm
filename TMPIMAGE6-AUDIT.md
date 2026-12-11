# TMPIMAGE6 audit — `tmp/phase-*` census #6 (REPORT ONLY)

Lane TMPIMAGE6. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage6/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage6-*.log`. Harness:
`scripts/test-tmpimage6.py`.

Sources read: `TMPIMAGE5-AUDIT.md` (29 dirs excl. own, 7 nonzero
7654524 B depth≤2, 22 zero, stale 0, fd10/drivers2/pack10/ipa
ACTIVE-UNKNOWN then), `TMPIMAGE4-AUDIT.md` (unknowns baseline
fd10 1668659, drivers2 11997, pack10 5816676, ipa 117808 B
depth≤2), `FD12BUILD-AUDIT.md` (scratch `tmp/phase-fd12build`
cleaned absent), `R09FD4-AUDIT.md` (scratch `tmp/phase-r09fd4`
cleaned absent), live `tmp/` listdir in census log. Primary
evidence: `logs/phase-tmpimage6-census.log` (probe
2026-12-12T01:47:49+02:00, cutoff 2026-12-11T01:47:49+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status13 audit present logs 5 scratch absent; pitgate1 audit
present logs 5 scratch absent; push89 audit present logs 8
scratch absent; health21 audit present logs 22 scratch absent;
hangsynth15 audit ABSENT logs 2 scratch PRESENT (empty, today);
health22 audit present logs 21 scratch absent. Own
`phase-tmpimage6` excluded from counts. FD12BUILD scratch
absent, R09FD4 scratch absent (both owner-cleaned, confirmed).

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7617834
- NONZERO_TOTAL_BYTES_DU 1366764858
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-5 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE `phase-hangsynth15` empty).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage6` excluded.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status13/pitgate1/push89/health21/
hangsynth15/health22 + own — only hangsynth15 present as a
phase-* dir at probe); STALE-CANDIDATE = not active/keeper AND
mtime older than 24h at probe (cutoff above; both dir mtime and
newest depth≤2 mtime checked, exact mtimes in table); KEEPER =
`tmp/stockxbl/xbl.elf` (below, never candidate); ZERO =
depth≤2 size 0. All other <24h dirs are ACTIVE-UNKNOWN,
conservatively not candidates this lane.

## Delta vs TMPIMAGE5

TMPIMAGE5 unknowns unchanged at depth≤2 and du (exact):
`tmp/phase-fd10` 1668659 du 929689528, `tmp/phase-drivers2`
11997 du 430722241, `tmp/phase-pack10` 5816676 du 6232587,
`tmp/phase-ipa` 117808 du 117808 — all PRESENT-UNCHANGED,
still ACTIVE-UNKNOWN (<24h). Gone since TMPIMAGE5 (owner-
cleaned): `phase-r09fd4` 23916, `phase-guide33` 11370,
`phase-status7` 4098, zero `phase-push81`. New since: zero
`phase-hangsynth15` (briefed ACTIVE), `phase-push90` 215,
`phase-shafix43` 2479 (both today-mtime ACTIVE-UNKNOWN at
probe; churn during census minute — push90/shafix43 mtimes
01:47, volatile snapshot). Depth≤2 nonzero total
7654524 → 7617834 (−36690 = −23916 −11370 −4098 +215 +2479).
FD10/drivers2 du ≫ depth2 from deep trees below depth2.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 01:47:49.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 1 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | ACTIVE-UNKNOWN (<24h, 5.35h) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 12 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | ACTIVE-UNKNOWN (<24h, 5.36h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 6.08h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 8 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | ACTIVE-UNKNOWN (<24h, 6.71h dir / 3.85h newest) |
| tmp/phase-shafix43 | 2479 | 2479 | 1 | 0 | 2026-12-12T01:47:23+02:00 | 2026-12-12T01:47:36+02:00 | ACTIVE-UNKNOWN (today, 0.01h) |
| tmp/phase-push90 | 215 | 215 | 1 | 0 | 2026-12-12T01:47:46+02:00 | 2026-12-12T01:47:46+02:00 | ACTIVE-UNKNOWN (today, 0.00h) |
| tmp/phase-hangsynth15 | 0 | 0 | 0 | 0 | 2026-12-12T01:46:50+02:00 | 2026-12-12T01:46:50+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.53h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 1 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 5.96h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.76h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2, incl. 1 briefed-ACTIVE zero).
Nonzero depth≤2 total 7617834 B; nonzero `du -sb` total
1366764858 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367087689 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (6.71h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T01:47:49+02:00.

## KEEPER

`tmp/stockxbl` PRESENT (isdir), `tmp/stockxbl/xbl.elf`
PRESENT, 4194304 B, mtime 2024-02-29T09:57:41+02:00
(preserved stock mtime, not activity). STOCKXBL_PRESENT True,
STOCKXBL_XBL_ELF_PRESENT True. KEEPER — LIVE build input,
NEVER a candidate, excluded from all phase-* counts/totals.

## Stale-candidate spec list (coordinator decides — NONE)

No dir meets STALE-CANDIDATE (not-active/keeper AND >24h):
every non-active dir is <24h old by dir mtime and by newest
depth≤2 mtime (exact mtimes in table). Spec list empty:

| Path | Size B (du / depth≤2) |
|---|---:|
| (none) | 0 |

STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0
(0 B on either measure). Note for a future census: the
2026-12-11-evening dirs (drivers2/ipa/touch 19:05–19:50,
pack10/fd10 20:26) cross 24h on 2026-12-12 evening if owners
do not clean them first — re-census then before any deletion
decision. Nothing deleted this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage6.py` (stdlib, `nice -n 10`): audit
tokens (PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7617834,
NONZERO_TOTAL_BYTES_DU 1366764858, STALE_CANDIDATE_COUNT 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True,
fd10/drivers2/pack10/ipa/hangsynth15 dirname tokens),
live assert (`tmp/stockxbl/xbl.elf` present as file).

- Normal: PASS rc0 (`logs/phase-tmpimage6-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage6/seed-audit.md`,
  stale count token flipped 0→999): FAIL rc1 expected
  (`logs/phase-tmpimage6-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage6-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage6-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage6-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage6.py`,
`logs/phase-tmpimage6-*.log`.
