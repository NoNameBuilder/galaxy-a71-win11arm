# TMPIMAGE315 audit — `tmp/phase-*` census #315 (REPORT ONLY)
Lane TMPIMAGE315. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage315/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage315-*.log`.
Harness: `scripts/test-tmpimage315.py`.
Sources read: `TMPIMAGE314-AUDIT.md` (28 dirs excl. own, 4 nonzero
7615140 B depth≤2 / 1366762164 B du, 24 zero, stale 0,
stockxbl keeper 4194304 B; trio fd10/drivers2/pack10 HOLD then,
crossings 2026-12-12T20:26:37+02:00 / 2026-12-12T21:56:52+02:00 /
2026-12-12T20:26:51+02:00, conditional 1366644356 B — PRE-CLEANUP
snapshot, superseded by user-ordered extreme cleanup below).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE this lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage315-census.log` (probe
  2026-12-12T13:44:28+02:00, cutoff 2026-12-11T13:44:28+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status222 audit ABSENT logs 1 scratch True;
release276 audit PRESENT 31121 logs 2 scratch True;
hangsynth210 audit ABSENT logs 2 scratch True;
shafix108 audit ABSENT logs 1 scratch True;
assets298 audit PRESENT 26774 logs 9 scratch True;
photorec55 audit PRESENT 12478 logs 2 scratch True;
push322 audit ABSENT logs 5 scratch True;
tmpimage315 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status222 phase-release276 phase-hangsynth210 phase-shafix108 phase-assets298 phase-photorec55 phase-push322 phase-tmpimage315.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
7 of 7 briefed slots excl. own (phase-assets298, phase-hangsynth210, phase-photorec55, phase-push322, phase-release276, phase-shafix108, phase-status222 present).
Own `phase-tmpimage315` excluded from counts.
End churn in census log: none (7 -> 7 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 17368248320 at probe
 (census log). TMPIMAGE314 probe token 6454370304.
DF_FREE_END 17368248320 at census end.
Arithmetic: 7615140-58504=7556636
Arithmetic: 1366762164-58504=1366703660
Arithmetic: 1367084995-58504=1367026491
Arithmetic: 28-7=21
Arithmetic: 7-28=-21
Arithmetic: 4-3=1
Arithmetic: 24-4=20
Arithmetic: 50991+2275+5238=58504
Arithmetic: 50991+2275=53266
Arithmetic: 1366644356-0=1366644356
Arithmetic: 17368248320-6454370304=10913878016
Arithmetic: 17368248320-6454329344=10913918976
Live free vs TMPIMAGE314 probe by 10913878016 B (trio+ipa+muperfect+empty/stray deletion reclaim, DF volatile, sibling activity);
re-measure live before any build. Notable:
17368248320 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 7
- NONZERO_PHASE_DIRS_LIVE 3
- ZERO_PHASE_DIRS_LIVE 4
- NONZERO_TOTAL_BYTES_DEPTH2 58504
- NONZERO_TOTAL_BYTES_DU 58504
- ALL_PHASE_DU_TOTAL 58504
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 17368248320
- DF_FREE_END 17368248320

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-314 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (4).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage315` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status222/release276/hangsynth210/shafix108/assets298/photorec55/push322 + own — tmp/phase-status222 tmp/phase-release276 tmp/phase-hangsynth210 tmp/phase-shafix108 tmp/phase-assets298 tmp/phase-photorec55 tmp/phase-push322 tmp/phase-tmpimage315 — 7 of 7 briefed present at snapshot scan: phase-assets298, phase-hangsynth210, phase-photorec55, phase-push322, phase-release276, phase-shafix108, phase-status222);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status222 audit ABSENT logs 1 scratch True; release276 audit PRESENT 31121 logs 2 scratch True; hangsynth210 audit ABSENT logs 2 scratch True; shafix108 audit ABSENT logs 1 scratch True; assets298 audit PRESENT 26774 logs 9 scratch True; photorec55 audit PRESENT 12478 logs 2 scratch True; push322 audit ABSENT logs 5 scratch True; tmpimage315 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE314

User-ordered extreme cleanup before this lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root txt/log files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
1366644356 B at TMPIMAGE314 now 0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Stray root files err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt ABSENT (census STRAYCHECK hits=[] each).
Phase dirs excl. own 28 -> 7 (-21; cleanup deletions, live active dirs only).
Depth≤2 nonzero total 7615140 -> 58504 (-7556636; nonzero dirs 4 -> 3).
DU nonzero total 1366762164 -> 58504 (-1366703660). All-phase du
total 1367084995 -> 58504 (-1367026491). Zero count 24 -> 4
(depth≤2; see arithmetic above). Conditional trio reclaim 1366644356 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (7 -> 7).
Briefed set change vs TMPIMAGE314: status222 replaces status221, shafix108 + assets298 replaces health283/assets297/devsess57, photorec55 + push322 replaces push321, tmpimage315 replaces tmpimage314; release276, hangsynth210 unchanged.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:44:28+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets298 | 0 | 0 | 0 | 2026-12-12T13:44:22+02:00 | 2026-12-12T13:44:22+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.002h) |
| tmp/phase-hangsynth210 | 50991 | 50991 | 1 | 2026-12-12T13:43:04+02:00 | 2026-12-12T13:43:15+02:00 | ACTIVE (briefed, nonzero <24h, 0.020h) |
| tmp/phase-photorec55 | 2275 | 2275 | 1 | 2026-12-12T13:43:39+02:00 | 2026-12-12T13:43:39+02:00 | ACTIVE (briefed, nonzero <24h, 0.014h) |
| tmp/phase-push322 | 0 | 0 | 0 | 2026-12-12T13:43:41+02:00 | 2026-12-12T13:43:41+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.013h) |
| tmp/phase-release276 | 0 | 0 | 0 | 2026-12-12T13:42:02+02:00 | 2026-12-12T13:42:02+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.041h) |
| tmp/phase-shafix108 | 0 | 0 | 0 | 2026-12-12T13:44:04+02:00 | 2026-12-12T13:44:04+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.007h) |
| tmp/phase-status222 | 5238 | 5238 | 1 | 2026-12-12T13:43:29+02:00 | 2026-12-12T13:43:29+02:00 | ACTIVE (briefed, nonzero <24h, 0.016h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets298, tmp/phase-hangsynth210, tmp/phase-photorec55, tmp/phase-push322, tmp/phase-release276, tmp/phase-shafix108, tmp/phase-status222.
Briefed-ACTIVE absent dirs at scan: none excl. own.
Endprobe churn: scan 7 -> census end 7 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 7 (NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 4 depth≤2; briefed-ACTIVE dirs present
7 of 7 briefed slots excl. own at snapshot scan; census end 7 excl. own).
Nonzero depth≤2 total 58504 B; nonzero `du -sb` total
58504 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-release276 2026-12-12T13:42:02+02:00 (0.041h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:44:28+02:00. All `du -sb` rc0, no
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
now 0 B, crossings MOOT (2026-12-12T20:26:37+02:00 /
2026-12-12T21:56:52+02:00 / 2026-12-12T20:26:51+02:00 no longer
govern, dirs gone). Total conditional reclaimable 0 B —
reclaimable NOW 0 B. Remaining expected live only: 7 ACTIVE
lane scratch dirs + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage315.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 7, NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 4 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 58504,
NONZERO_TOTAL_BYTES_DU 58504, ALL_PHASE_DU_TOTAL 58504,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status222
tmp/phase-release276 tmp/phase-hangsynth210
tmp/phase-shafix108 tmp/phase-assets298
tmp/phase-photorec55 tmp/phase-push322
tmp/phase-tmpimage315
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 7615140-58504=7556636,
delta arithmetic 1366762164-58504=1366703660,
delta arithmetic 1367084995-58504=1367026491,
28-7=21,
50991+2275+5238=58504,
17368248320, 6454370304,
10913878016,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage315-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage315/seed-audit.md`,
  size token flipped 58504→58505, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage315-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage315-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage315-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage315-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage315.py`,
`logs/phase-tmpimage315-*.log`.
