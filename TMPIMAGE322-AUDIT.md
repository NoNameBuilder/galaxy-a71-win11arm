# TMPIMAGE322 audit — `tmp/phase-*` census #322 (REPORT ONLY)
Lane TMPIMAGE322. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage322/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage322-*.log`.
Harness: `scripts/test-tmpimage322.py`.
Sources read: `TMPIMAGE321-AUDIT.md` (1 dir excl. own 11712 B,
1 nonzero 11712 B depth≤2 / 11712 B du, 0 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0 B crossings MOOT, pit file 389 B — 321 snapshot).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage322-census.log` (probe
  2026-12-12T14:02:38+02:00, cutoff 2026-12-11T14:02:38+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status225 audit ABSENT logs 2 scratch True;
release281 audit PRESENT 32648 logs 3 scratch False;
hangsynth213 audit ABSENT logs 1 scratch True;
health289 audit PRESENT 20902 logs 20 scratch False;
assets302 audit PRESENT 28222 logs 10 scratch False;
fuzzfix1 audit ABSENT logs 6 scratch True;
push325 audit ABSENT logs 2 scratch True;
tmpimage322 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status225 phase-release281 phase-hangsynth213 phase-health289 phase-assets302 phase-fuzzfix1 phase-push325 phase-tmpimage322.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-fuzzfix1 phase-hangsynth213 phase-push325 phase-status225 present).
Briefed-ACTIVE absent excl. own at scan: phase-release281 (audit PRESENT 32648, scratch False at probe), phase-health289 (audit PRESENT 20902, scratch False at probe), phase-assets302 (audit PRESENT 28222, scratch False at probe).
Own `phase-tmpimage322` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48839106560 at probe
 (census log). TMPIMAGE321 probe token 48895975424.
DF_FREE_END 48868155392 at census end.
Arithmetic: 231431-11712=219719
Arithmetic: 11712-231431=-219719
Arithmetic: 4-1=3
Arithmetic: 1-4=-3
Arithmetic: 48839106560-48895975424=-56868864
Arithmetic: 48839106560-6454370304=42384736256
Arithmetic: 48868155392-48839106560=29048832
Live free vs TMPIMAGE321 probe by -56868864 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48839106560 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 0
- NONZERO_TOTAL_BYTES_DEPTH2 231431
- NONZERO_TOTAL_BYTES_DU 231431
- ALL_PHASE_DU_TOTAL 231431
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48839106560
- DF_FREE_END 48868155392

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-321 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (0).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage322` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status225/release281/hangsynth213/health289/assets302/fuzzfix1/push325 + own — tmp/phase-status225 tmp/phase-release281 tmp/phase-hangsynth213 tmp/phase-health289 tmp/phase-assets302 tmp/phase-fuzzfix1 tmp/phase-push325 tmp/phase-tmpimage322 — 4 of 7 briefed present at snapshot scan: phase-fuzzfix1 phase-hangsynth213 phase-push325 phase-status225);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status225 audit ABSENT logs 2 scratch True; release281 audit PRESENT 32648 logs 3 scratch False; hangsynth213 audit ABSENT logs 1 scratch True; health289 audit PRESENT 20902 logs 20 scratch False; assets302 audit PRESENT 28222 logs 10 scratch False; fuzzfix1 audit ABSENT logs 6 scratch True; push325 audit ABSENT logs 2 scratch True; tmpimage322 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE321

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 1 -> 4 (+3; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe).
Depth≤2 nonzero total 11712 -> 231431 (+219719; nonzero dirs 1 -> 4).
DU nonzero total 11712 -> 231431 (+219719). All-phase du
total 11712 -> 231431 (+219719). Zero count 0 -> 0
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE321: status225 replaces status224, release281 replaces release280, health289 replaces health288, push325 replaces push324, tmpimage322 replaces tmpimage321; hangsynth213/assets302/fuzzfix1 unchanged.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:02:38+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fuzzfix1 | 9972 | 9972 | 4 | 2026-12-12T14:02:12+02:00 | 2026-12-12T14:02:29+02:00 | ACTIVE (briefed, nonzero <24h, 0.003h) |
| tmp/phase-hangsynth213 | 215327 | 215327 | 5 | 2026-12-12T14:01:49+02:00 | 2026-12-12T14:01:49+02:00 | ACTIVE (briefed, nonzero <24h, 0.014h) |
| tmp/phase-push325 | 2647 | 2647 | 2 | 2026-12-12T14:00:57+02:00 | 2026-12-12T14:00:57+02:00 | ACTIVE (briefed, nonzero <24h, 0.028h) |
| tmp/phase-status225 | 3485 | 3485 | 1 | 2026-12-12T14:01:53+02:00 | 2026-12-12T14:01:53+02:00 | ACTIVE (briefed, nonzero <24h, 0.012h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-fuzzfix1, tmp/phase-hangsynth213, tmp/phase-push325, tmp/phase-status225.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release281, tmp/phase-health289, tmp/phase-assets302 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 0 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 231431 B; nonzero `du -sb` total
231431 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-push325 2026-12-12T14:00:57+02:00 (0.028h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:02:38+02:00. All `du -sb` rc0, no
timeout/partial (DU_PARTIALS [] in census log).

## KEEPER and FILE

`tmp/stockxbl` PRESENT (isdir), `tmp/stockxbl/xbl.elf`
PRESENT, 4194304 B, mtime 2024-02-29T09:57:41+02:00
(preserved stock mtime, not activity). STOCKXBL_PRESENT True,
STOCKXBL_XBL_ELF_PRESENT True. KEEPER — LIVE build input,
NEVER a candidate, excluded from all phase-* counts/totals.

FILE: `tmp/phase-flash-pit.txt` PRESENT file, 389 B, mtime 2026-12-11T20:10:06+02:00. Pit dump file, excluded from phase-* dir counts/totals, not a stale candidate this lane.

## Stale-candidate spec list (coordinator decides — NONE)

No dir meets STALE-CANDIDATE (not-active/keeper AND >24h):
every live phase-* dir is briefed ACTIVE and <24h old by dir
mtime and by newest depth≤2 mtime (exact mtimes in table).
Spec list empty:

| Path | Size B (du / depth≤2) |
|---|---:|
| (none) | 0 |

STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0
(0 B on either measure
). Nothing deleted this lane.
Unexpected nonzero stale dirs: NONE (exact list empty).

## Cleanup note (no deletion by this lane)

Trio fd10/drivers2/pack10 + ipa + muperfect ABSENT before this
lane via user-ordered extreme cleanup (main agent 2026-12-12
~13:41+02:00) — not deleted by this lane. Reclaim conditional
now 0 B, crossings MOOT (no longer
govern, dirs gone). Total conditional reclaimable 0 B —
reclaimable NOW 0 B. Remaining expected live only: 4 ACTIVE
lane scratch dirs present above (briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage322.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 0 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 231431,
NONZERO_TOTAL_BYTES_DU 231431, ALL_PHASE_DU_TOTAL 231431,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status225
tmp/phase-release281 tmp/phase-hangsynth213
tmp/phase-health289 tmp/phase-assets302
tmp/phase-fuzzfix1 tmp/phase-push325
tmp/phase-tmpimage322
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 231431-11712=219719,
11712-231431=-219719,
4-1=3,
48839106560, 48895975424, 48868155392, 6454370304,
-56868864, 42384736256,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage322-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage322/seed-audit.md`,
  size token flipped 231431→231432, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage322-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage322-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage322-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage322-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage322.py`,
`logs/phase-tmpimage322-*.log`.
