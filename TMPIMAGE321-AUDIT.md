# TMPIMAGE321 audit — `tmp/phase-*` census #321 (REPORT ONLY)
Lane TMPIMAGE321. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage321/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage321-*.log`.
Harness: `scripts/test-tmpimage321.py`.
Sources read: `TMPIMAGE320-AUDIT.md` (4 dirs excl. own 68240 B,
4 nonzero 68240 B depth≤2 / 68240 B du, 0 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0B crossings MOOT, pit file 389 B — pre-cleanup
320 snapshot after user-ordered extreme cleanup).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage321-census.log` (probe
  2026-12-12T14:00:00+02:00, cutoff 2026-12-11T14:00:00+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status224 audit PRESENT 61818 logs 3 scratch True;
release280 audit PRESENT 32371 logs 6 scratch False;
hangsynth213 audit ABSENT logs 1 scratch False;
health288 audit PRESENT 19050 logs 21 scratch False;
assets302 audit ABSENT logs 0 scratch False;
fuzzfix1 audit ABSENT logs 0 scratch False;
push324 audit PRESENT 4577 logs 8 scratch False;
tmpimage321 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status224 phase-release280 phase-hangsynth213 phase-health288 phase-assets302 phase-fuzzfix1 phase-push324 phase-tmpimage321.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
1 of 7 briefed slots excl. own (phase-status224 present).
Briefed-ACTIVE absent excl. own at scan: phase-release280 (audit PRESENT 32371, scratch False at probe), phase-hangsynth213 (audit ABSENT logs 1, scratch False at probe), phase-health288 (audit PRESENT 19050, scratch False at probe), phase-assets302 (audit ABSENT logs 0, scratch False at probe), phase-fuzzfix1 (audit ABSENT logs 0, scratch False at probe), phase-push324 (audit PRESENT 4577, scratch False at probe).
Own `phase-tmpimage321` excluded from counts.
End churn in census log: none (1 -> 1 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48895975424 at probe
 (census log). TMPIMAGE320 probe token 49161068544.
DF_FREE_END 48883335168 at census end.
Arithmetic: 11712-68240=-56528
Arithmetic: 68240-11712=56528
Arithmetic: 1-4=-3
Arithmetic: 4-1=3
Arithmetic: 48895975424-49161068544=-265093120
Arithmetic: 48895975424-6454370304=42441605120
Arithmetic: 48883335168-48895975424=-12640256
Live free vs TMPIMAGE320 probe by -265093120 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48895975424 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 1
- NONZERO_PHASE_DIRS_LIVE 1
- ZERO_PHASE_DIRS_LIVE 0
- NONZERO_TOTAL_BYTES_DEPTH2 11712
- NONZERO_TOTAL_BYTES_DU 11712
- ALL_PHASE_DU_TOTAL 11712
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48895975424
- DF_FREE_END 48883335168

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-320 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (0).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage321` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status224/release280/hangsynth213/health288/assets302/fuzzfix1/push324 + own — tmp/phase-status224 tmp/phase-release280 tmp/phase-hangsynth213 tmp/phase-health288 tmp/phase-assets302 tmp/phase-fuzzfix1 tmp/phase-push324 tmp/phase-tmpimage321 — 1 of 7 briefed present at snapshot scan: phase-status224);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status224 audit PRESENT 61818 logs 3 scratch True; release280 audit PRESENT 32371 logs 6 scratch False; hangsynth213 audit ABSENT logs 1 scratch False; health288 audit PRESENT 19050 logs 21 scratch False; assets302 audit ABSENT logs 0 scratch False; fuzzfix1 audit ABSENT logs 0 scratch False; push324 audit PRESENT 4577 logs 8 scratch False; tmpimage321 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE320

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 1 (-3; snapshot/volatility, briefed absent slots above — health288/push324 scratch present at lane start, gone by probe, lanes finished/cleaned).
Depth≤2 nonzero total 68240 -> 11712 (-56528; nonzero dirs 4 -> 1).
DU nonzero total 68240 -> 11712 (-56528). All-phase du
total 68240 -> 11712 (-56528). Zero count 0 -> 0
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (1 -> 1).
Briefed set change vs TMPIMAGE320: hangsynth213 replaces hangsynth212, health288 replaces health287, assets302 replaces assets301, fuzzfix1 replaces fuzz1, status224/release280/push324 unchanged, tmpimage321 replaces tmpimage320.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:00:00+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-status224 | 11712 | 11712 | 2 | 2026-12-12T13:58:39+02:00 | 2026-12-12T13:58:39+02:00 | ACTIVE (briefed, nonzero <24h, 0.023h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-status224.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release280, tmp/phase-hangsynth213, tmp/phase-health288, tmp/phase-assets302, tmp/phase-fuzzfix1, tmp/phase-push324 (excl. own).
Endprobe churn: scan 1 -> census end 1 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 1 (NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 0 depth≤2; briefed-ACTIVE dirs present
1 of 7 briefed slots excl. own at snapshot scan; census end 1 excl. own).
Nonzero depth≤2 total 11712 B; nonzero `du -sb` total
11712 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-status224 2026-12-12T13:58:39+02:00 (0.023h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:00:00+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 1 ACTIVE
lane scratch dir present above (briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage321.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 1, NONZERO_PHASE_DIRS_LIVE 1,
ZERO_PHASE_DIRS_LIVE 0 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 11712,
NONZERO_TOTAL_BYTES_DU 11712, ALL_PHASE_DU_TOTAL 11712,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status224
tmp/phase-release280 tmp/phase-hangsynth213
tmp/phase-health288 tmp/phase-assets302
tmp/phase-fuzzfix1 tmp/phase-push324
tmp/phase-tmpimage321
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 11712-68240=-56528,
68240-11712=56528,
1-4=-3,
48895975424, 49161068544, 48883335168, 6454370304,
-265093120, 42441605120,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage321-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage321/seed-audit.md`,
  size token flipped 11712→11713, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage321-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage321-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage321-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage321-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage321.py`,
`logs/phase-tmpimage321-*.log`.
