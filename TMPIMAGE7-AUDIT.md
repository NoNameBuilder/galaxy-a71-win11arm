# TMPIMAGE7 audit — `tmp/phase-*` census #7 (REPORT ONLY)

Lane TMPIMAGE7. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed no timeout/partial; depth≤2 listing, names/sizes/
mtimes only, no content reads inside `tmp/` dirs). Scratch only
`tmp/phase-tmpimage7/` (census script, removed at end, verified
absent). Logs: `logs/phase-tmpimage7-*.log`. Harness:
`scripts/test-tmpimage7.py`.

Sources read: `TMPIMAGE6-AUDIT.md` (28 dirs excl. own, 6 nonzero
7617834 B depth≤2, 22 zero, stale 0, stockxbl keeper 4194304 B),
live `tmp/` listdir + census log. Primary evidence:
`logs/phase-tmpimage7-census.log` (probe
2026-12-12T01:51:09+02:00, cutoff 2026-12-11T01:51:09+02:00).

Sibling briefed in-flight snapshot at probe (census SIBLING):
status15 audit ABSENT logs 2 scratch PRESENT;
hangsynth16 audit present (`acpi/HANGSYNTH16-AUDIT.md`) logs 1
scratch PRESENT; release13 audit ABSENT logs 2 scratch absent;
guide38 audit present logs 8 scratch absent (landed confirmed);
shafix45 audit present logs 6 scratch absent at probe (present
in initial listdir, cleaned mid-census);
health25 audit ABSENT logs 17 scratch PRESENT;
push92 audit present logs 9 scratch absent at probe (present
in initial listdir, cleaned mid-census);
assets9 audit present logs 9 scratch absent (landed confirmed).
Own `phase-tmpimage7` excluded from counts.

## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 28
- NONZERO_PHASE_DIRS_LIVE 6
- ZERO_PHASE_DIRS_LIVE 22
- NONZERO_TOTAL_BYTES_DEPTH2 7656110
- NONZERO_TOTAL_BYTES_DU 1366803134
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-6 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (22; incl. `phase-muperfect` du 322831 below
depth2, and briefed-ACTIVE `phase-health25` empty).
`phase-*.txt` files and other non-dir `tmp/` entries excluded
from phase-* dir counts. Own scratch `phase-tmpimage7` excluded.
Deep = walk entry count below depth≤2 dirs (indicator only,
not comparable to #6 definition).

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status15/hangsynth16/release13/
shafix45/health25/push92 + own — only hangsynth16/status15/
health25 present as phase-* dirs at census snapshot;
guide38/assets9 landed, no dirs present); STALE-CANDIDATE =
not active/keeper AND mtime older than 24h at probe (cutoff
above; both dir mtime and newest depth≤2 mtime checked, exact
mtimes in table); KEEPER = `tmp/stockxbl/xbl.elf` (below,
never candidate); ZERO = depth≤2 size 0. All other <24h dirs
are ACTIVE-UNKNOWN, conservatively not candidates this lane.

## Delta vs TMPIMAGE6

TMPIMAGE6 unknowns unchanged at depth≤2 and du (exact):
`tmp/phase-fd10` 1668659 du 929689528, `tmp/phase-drivers2`
11997 du 430722241, `tmp/phase-pack10` 5816676 du 6232587,
`tmp/phase-ipa` 117808 du 117808 — all PRESENT-UNCHANGED,
still ACTIVE-UNKNOWN (<24h). Gone since TMPIMAGE6 (owner-
cleaned/landed): `phase-hangsynth15` 0, `phase-shafix43` 2479,
`phase-push90` 215. New at census snapshot: `phase-hangsynth16`
36831 (briefed ACTIVE), `phase-status15` 4139 (briefed ACTIVE),
zero `phase-health25` (briefed ACTIVE). `phase-shafix45` /
`phase-push92` present in initial listdir, absent at census
snapshot (cleaned mid-census, audits present). Depth≤2 nonzero
total 7617834 → 7656110 (+38276 = −2479 −215 +36831 +4139).
FD10/drivers2 du ≫ depth2 from deep trees below depth2.
Churn during census minute is volatile — snapshot only.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 01:51:09.

| Dir | du -sb B | Depth≤2 B | Files | Deep | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---:|---|---|---|
| tmp/phase-pack10 | 6232587 | 5816676 | 3 | 5 | 2026-12-11T20:26:51+02:00 | 2026-12-11T20:26:51+02:00 | ACTIVE-UNKNOWN (<24h, 5.40h) |
| tmp/phase-fd10 | 929689528 | 1668659 | 12 | 27643 | 2026-12-11T20:26:08+02:00 | 2026-12-11T20:26:13+02:00 | ACTIVE-UNKNOWN (<24h, 5.42h) |
| tmp/phase-ipa | 117808 | 117808 | 2 | 0 | 2026-12-11T19:42:46+02:00 | 2026-12-11T19:42:46+02:00 | ACTIVE-UNKNOWN (<24h, 6.14h) |
| tmp/phase-drivers2 | 430722241 | 11997 | 5 | 941 | 2026-12-11T19:05:26+02:00 | 2026-12-11T21:56:52+02:00 | ACTIVE-UNKNOWN (<24h, 6.76h dir / 3.90h newest) |
| tmp/phase-hangsynth16 | 36831 | 36831 | 2 | 0 | 2026-12-12T01:51:04+02:00 | 2026-12-12T01:51:04+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-status15 | 4139 | 4139 | 1 | 0 | 2026-12-12T01:50:55+02:00 | 2026-12-12T01:50:55+02:00 | ACTIVE (briefed in-flight) |
| tmp/phase-health25 | 0 | 0 | 0 | 0 | 2026-12-12T01:50:51+02:00 | 2026-12-12T01:50:51+02:00 | ACTIVE (briefed in-flight; ZERO size) |
| tmp/phase-amssrecover | 0 | 0 | 0 | 0 | 2026-12-12T01:16:07+02:00 | 2026-12-12T01:16:07+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.58h) |
| tmp/phase-audiostk | 0 | 0 | 0 | 0 | 2026-12-11T22:53:57+02:00 | 2026-12-11T22:53:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-checkfix | 0 | 0 | 0 | 0 | 2026-12-11T20:39:06+02:00 | 2026-12-11T20:39:06+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-dispdxe | 0 | 0 | 0 | 0 | 2026-12-11T22:57:47+02:00 | 2026-12-11T22:57:47+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd10prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:36+02:00 | 2026-12-11T22:59:36+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-fd11prep | 0 | 0 | 0 | 0 | 2026-12-11T22:59:37+02:00 | 2026-12-11T22:59:37+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-hang | 0 | 0 | 0 | 0 | 2026-12-11T22:59:40+02:00 | 2026-12-11T22:59:40+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-heap2int | 0 | 0 | 0 | 0 | 2026-12-11T22:59:41+02:00 | 2026-12-11T22:59:41+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge7 | 0 | 0 | 0 | 0 | 2026-12-11T23:00:01+02:00 | 2026-12-11T23:00:01+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-merge8 | 0 | 0 | 0 | 0 | 2026-12-11T22:59:57+02:00 | 2026-12-11T22:59:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-muperfect | 322831 | 0 | 0 | 45 | 2026-12-11T23:00:02+02:00 | 2026-12-11T23:00:03+02:00 | ZERO depth≤2 (ACTIVE-UNKNOWN <24h; du nonzero below depth2) |
| tmp/phase-preinj | 0 | 0 | 0 | 0 | 2026-12-11T23:20:51+02:00 | 2026-12-11T23:20:51+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-prodimg | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-rtcflash | 0 | 0 | 0 | 0 | 2026-12-11T23:02:55+02:00 | 2026-12-11T23:02:55+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-seclog | 0 | 0 | 0 | 0 | 2026-12-11T23:02:56+02:00 | 2026-12-11T23:02:56+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-spkamp | 0 | 0 | 0 | 0 | 2026-12-11T23:02:57+02:00 | 2026-12-11T23:02:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-taswin | 0 | 0 | 0 | 0 | 2026-12-11T23:02:59+02:00 | 2026-12-11T23:02:59+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-touch | 0 | 0 | 0 | 0 | 2026-12-11T19:50:13+02:00 | 2026-12-11T19:50:13+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 6.02h) |
| tmp/phase-wimstage | 0 | 0 | 0 | 0 | 2026-12-11T23:26:58+02:00 | 2026-12-11T23:26:58+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winhostspec | 0 | 0 | 0 | 0 | 2026-12-11T21:20:57+02:00 | 2026-12-11T21:20:57+02:00 | ZERO (ACTIVE-UNKNOWN <24h) |
| tmp/phase-winpechk | 0 | 0 | 0 | 0 | 2026-12-12T01:02:22+02:00 | 2026-12-12T01:02:22+02:00 | ZERO (ACTIVE-UNKNOWN <24h, 0.81h) |

Totals: PHASE_DIRS_EXCL_OWN 28 (NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 depth≤2, incl. 1 briefed-ACTIVE zero).
Nonzero depth≤2 total 7656110 B; nonzero `du -sb` total
1366803134 B (fd10 + drivers2 deep trees dominate; muperfect
du 322831 below depth2 excluded from nonzero-depth2 total —
incl. it all-phase du total 1367125965 B). Oldest dir mtime
is phase-drivers2 2026-12-11T19:05:26+02:00 (6.76h old);
every dir is <24h by both dir and newest measures, none
crosses cutoff 2026-12-11T01:51:09+02:00.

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

`scripts/test-tmpimage7.py` (stdlib, `nice -n 10`): audit
tokens (PHASE_DIRS_EXCL_OWN 28, NONZERO_PHASE_DIRS_LIVE 6,
ZERO_PHASE_DIRS_LIVE 22 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 7656110,
NONZERO_TOTAL_BYTES_DU 1366803134, STALE_CANDIDATE_COUNT 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True,
fd10/drivers2/pack10/ipa/hangsynth16/status15 dirname tokens),
live assert (`tmp/stockxbl/xbl.elf` present as file).

- Normal: PASS rc0 (`logs/phase-tmpimage7-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage7/seed-audit.md`,
  stale count token flipped 0→999): FAIL rc1 expected
  (`logs/phase-tmpimage7-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage7-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage7-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage7-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage7.py`,
`logs/phase-tmpimage7-*.log`.
