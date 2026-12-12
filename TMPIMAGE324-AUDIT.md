# TMPIMAGE324 audit — `tmp/phase-*` census #324 (REPORT ONLY)
Lane TMPIMAGE324. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage324/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage324-*.log`.
Harness: `scripts/test-tmpimage324.py`.
Sources read: `TMPIMAGE323-AUDIT.md` (3 dirs excl. own 22718 B,
1 nonzero 22718 B depth≤2 / 22718 B du, 2 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0 B crossings MOOT, pit file 389 B — 323 snapshot).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage324-census.log` (probe
  2026-12-12T14:11:01+02:00, cutoff 2026-12-11T14:11:01+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth215):
status227 audit ABSENT logs 2 scratch True;
release284 audit PRESENT-root 31704 logs 1 scratch True;
hangsynth215 audit PRESENT-acpi 79175 logs 0 scratch False;
health291 audit PRESENT-root 17466 logs 21 scratch False;
assets305 audit PRESENT-root 29067 logs 10 scratch False;
fuzz2 audit ABSENT logs 1 scratch True;
push326 audit PRESENT-root 4706 logs 9 scratch False;
tmpimage324 audit ABSENT logs 1 scratch True;
fuzzfix1 audit PRESENT-root 5378 logs 7 scratch False.
ACTIVE_NAMES phase-assets305 phase-fuzz2 phase-hangsynth215 phase-health291 phase-push326 phase-release284 phase-status227 phase-tmpimage324.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-fuzz2 phase-release284 phase-status227 present).
Briefed-ACTIVE absent excl. own at scan: phase-hangsynth215 (audit PRESENT-acpi 79175, scratch False at probe), phase-health291 (audit PRESENT-root 17466, scratch False at probe), phase-assets305 (audit PRESENT-root 29067, scratch False at probe), phase-push326 (audit PRESENT-root 4706, scratch False at probe).
Own `phase-tmpimage324` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern. Note phase-fuzz2 live-growing during probe (du-depth2 27935 B); totals snapshot only.
Disk watch: census-live DF_FREE_LIVE 48433418240 at probe
 (census log). TMPIMAGE323 probe token 48756670464.
DF_FREE_END 48433438720 at census end.
Arithmetic: 16807377-22718=16784659
Arithmetic: 22718-16807377=-16784659
Arithmetic: 16835312-22718=16812594
Arithmetic: 22718-16835312=-16812594
Arithmetic: 4-3=1
Arithmetic: 3-4=-1
Arithmetic: 48433418240-48756670464=-323252224
Arithmetic: 48433418240-6454370304=41979047936
Arithmetic: 48433438720-48433418240=20480
Live free vs TMPIMAGE323 probe by -323252224 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48433418240 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 2
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 16807377
- NONZERO_TOTAL_BYTES_DU 16835312
- ALL_PHASE_DU_TOTAL 16835312
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48433418240
- DF_FREE_END 48433438720

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-323 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage324` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status227/release284/hangsynth215/health291/assets305/fuzz2/push326 + own — tmp/phase-status227 tmp/phase-release284 tmp/phase-hangsynth215 tmp/phase-health291 tmp/phase-assets305 tmp/phase-fuzz2 tmp/phase-push326 tmp/phase-tmpimage324 — 3 of 7 briefed present at snapshot scan: phase-fuzz2 phase-release284 phase-status227);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.
Prior-lane alias note: phase-fuzzfix1 (TMPIMAGE323 briefed stem alias) audit PRESENT-root 5378 logs 7 scratch False at probe, dir absent, not counted; briefed shorthand fuzz2 governs ACTIVE_NAMES above.
Unexpected present dir: tmp/phase-push327 (not in briefed ACTIVE set; ZERO, <24h, not stale at probe — listed in table, delete NOTHING).

Derived ACTIVE live at probe: status227 audit ABSENT logs 2 scratch True; release284 audit PRESENT-root 31704 logs 1 scratch True; hangsynth215 audit PRESENT-acpi 79175 logs 0 scratch False; health291 audit PRESENT-root 17466 logs 21 scratch False; assets305 audit PRESENT-root 29067 logs 10 scratch False; fuzz2 audit ABSENT logs 1 scratch True; push326 audit PRESENT-root 4706 logs 9 scratch False; tmpimage324 audit ABSENT logs 1 scratch True; fuzzfix1 audit PRESENT-root 5378 logs 7 scratch False.

## Delta vs TMPIMAGE323

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 3 -> 4 (+1; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; tmp/phase-push327 present not briefed).
Depth≤2 nonzero total 22718 -> 16807377 (+16784659; nonzero dirs 1 -> 2, zero dirs 2 -> 2).
DU nonzero total 22718 -> 16835312 (+16812594). All-phase du
total 22718 -> 16835312 (+16812594). Zero count 2 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE323: status227 replaces status226, release284 replaces release283, hangsynth215 replaces hangsynth214, health291 unchanged, assets305 replaces assets304, fuzz2 unchanged, push326 replaces push325, tmpimage324 replaces tmpimage323.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:11:01+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fuzz2 | 16829116 | 16801181 | 7 | 2026-12-12T14:09:48+02:00 | 2026-12-12T14:11:01+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h; live-growing during probe, du-depth2 27935) |
| tmp/phase-push327 | 0 | 0 | 0 | 2026-12-12T14:10:19+02:00 | 2026-12-12T14:10:19+02:00 | ZERO (not briefed, <24h, 0.012h, not stale) |
| tmp/phase-release284 | 0 | 0 | 0 | 2026-12-12T14:09:52+02:00 | 2026-12-12T14:09:52+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.019h) |
| tmp/phase-status227 | 6196 | 6196 | 1 | 2026-12-12T14:08:59+02:00 | 2026-12-12T14:08:59+02:00 | ACTIVE (briefed, nonzero <24h, 0.034h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-fuzz2, tmp/phase-release284, tmp/phase-status227.
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth215, tmp/phase-health291, tmp/phase-assets305, tmp/phase-push326 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: tmp/phase-push327 (ZERO).

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 16807377 B; nonzero `du -sb` total
16835312 B (depth≤2 != du for phase-fuzz2 live-growing this census, diff 27935).
Oldest dir is phase-status227 2026-12-12T14:08:59+02:00 (0.034h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:11:01+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE or ZERO <24h by dir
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 2 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage324.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 16807377,
NONZERO_TOTAL_BYTES_DU 16835312, ALL_PHASE_DU_TOTAL 16835312,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status227
tmp/phase-release284 tmp/phase-hangsynth215
tmp/phase-health291 tmp/phase-assets305
tmp/phase-fuzz2 tmp/phase-push326
tmp/phase-tmpimage324 tmp/phase-fuzzfix1
tmp/phase-push327
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 16807377-22718=16784659,
22718-16807377=-16784659,
16835312-22718=16812594,
4-3=1,
48433418240, 48756670464, 48433438720, 6454370304,
-323252224, 41979047936, 20480,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage324-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage324/seed-audit.md`,
  size token flipped 16807377→16807378, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage324-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage324-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage324-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage324-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage324.py`,
`logs/phase-tmpimage324-*.log`.
