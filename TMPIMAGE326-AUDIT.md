# TMPIMAGE326 audit — `tmp/phase-*` census #326 (REPORT ONLY)
Lane TMPIMAGE326. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage326/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage326-*.log`.
Harness: `scripts/test-tmpimage326.py`.
Sources read: `TMPIMAGE325-AUDIT.md` (4 dirs excl. own 25226407 B
fuzz2 scratch, trio ABSENT, stockxbl keeper + pit 389 B —
325 snapshot: 3 nonzero, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage326-census.log` (probe
  2026-12-12T14:16:53+02:00, cutoff 2026-12-11T14:16:53+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth216):
status228 audit PRESENT-root 65312 logs 2 scratch True;
release285 audit PRESENT-root 32066 logs 5 scratch False;
hangsynth216 audit ABSENT logs 0 scratch False;
health292 audit PRESENT-root 18106 logs 16 scratch True;
assets306 audit PRESENT-root 29333 logs 10 scratch False;
fuzz2 audit ABSENT logs 2 scratch True;
push328 audit PRESENT-root 3892 logs 3 scratch False;
assets307 (derive-live successor, see below) audit ABSENT logs 4 scratch True;
tmpimage326 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets307 phase-fuzz2 phase-health292 phase-status228 phase-tmpimage326.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
3 of 7 briefed slots excl. own (phase-fuzz2 phase-health292 phase-status228 present), plus derive-live successor phase-assets307 present.
Briefed-ACTIVE absent excl. own at scan: phase-release285 (audit PRESENT-root 32066, scratch False at probe), phase-hangsynth216 (audit ABSENT in root and acpi/, scratch False at probe), phase-assets306 (audit PRESENT-root 29333, scratch False at probe), phase-push328 (audit PRESENT-root 3892, scratch False at probe).
Own `phase-tmpimage326` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern. Note phase-fuzz2 live-growing during probe (du-depth2 57350 B); totals snapshot only. Rollover churn around probe (outside census scan): tmp/phase-push328 present at 14:16:08 ls, absent at 14:16:53 probe; tmp/phase-assets306 absent at both, tmp/phase-assets307 created 2026-12-12T14:16:51+02:00 with `logs/phase-assets307-*.log` present — assets307 classified ACTIVE derive-live (fresh <24h successor lane in flight; briefed assets306 done). tmp/phase-health292 scratch absent in post-probe ls 14:17:01 — post-snapshot churn only, table below is probe snapshot.
Disk watch: census-live DF_FREE_LIVE 48759386112 at probe
 (census log). TMPIMAGE325 probe token 48160034816.
DF_FREE_END 48759414784 at census end.
Arithmetic: 25199643-25226407=-26764
Arithmetic: 25226407-25199643=26764
Arithmetic: 25256993-25289901=-32908
Arithmetic: 25289901-25256993=32908
Arithmetic: 4-4=0
Arithmetic: 3-3=0
Arithmetic: 48759386112-48160034816=599351296
Arithmetic: 48759386112-6454370304=42305015808
Arithmetic: 48759414784-48759386112=28672
Live free vs TMPIMAGE325 probe by +599351296 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48759386112 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 3
- ZERO_PHASE_DIRS_LIVE 1
- NONZERO_TOTAL_BYTES_DEPTH2 25199643
- NONZERO_TOTAL_BYTES_DU 25256993
- ALL_PHASE_DU_TOTAL 25256993
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48759386112
- DF_FREE_END 48759414784

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-325 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (1).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage326` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status228/release285/hangsynth216/health292/assets306/fuzz2/push328 + own — tmp/phase-status228 tmp/phase-release285 tmp/phase-hangsynth216 tmp/phase-health292 tmp/phase-assets306 tmp/phase-fuzz2 tmp/phase-push328 tmp/phase-tmpimage326 — 3 of 7 briefed present at snapshot scan: phase-fuzz2 phase-health292 phase-status228; plus derive-live successor tmp/phase-assets307 present, ACTIVE, fresh with phase-assets307 logs);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status228 audit PRESENT-root 65312 logs 2 scratch True; release285 audit PRESENT-root 32066 logs 5 scratch False; hangsynth216 audit ABSENT logs 0 scratch False; health292 audit PRESENT-root 18106 logs 16 scratch True; assets306 audit PRESENT-root 29333 logs 10 scratch False; fuzz2 audit ABSENT logs 2 scratch True; push328 audit PRESENT-root 3892 logs 3 scratch False; assets307 audit ABSENT logs 4 scratch True; tmpimage326 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE325

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 4 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; assets306/push328 finished, assets307 successor started; no unexpected stale dirs).
Depth≤2 nonzero total 25226407 -> 25199643 (-26764; nonzero dirs 3 -> 3, zero dirs 1 -> 1).
DU nonzero total 25289901 -> 25256993 (-32908). All-phase du
total 25289901 -> 25256993 (-32908). Zero count 1 -> 1
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE325: status228 unchanged, release285 unchanged, hangsynth216 replaces hangsynth215, health292 unchanged, assets306 unchanged, fuzz2 unchanged, push328 replaces push327, tmpimage326 replaces tmpimage325; derive-live assets307 successor added at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:16:53+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets307 | 2512 | 2512 | 1 | 2026-12-12T14:16:51+02:00 | 2026-12-12T14:16:51+02:00 | ACTIVE (derive-live successor of assets306, nonzero <24h, 0.001h) |
| tmp/phase-fuzz2 | 25248324 | 25190974 | 8 | 2026-12-12T14:09:48+02:00 | 2026-12-12T14:16:37+02:00 | ACTIVE (briefed, nonzero <24h, 0.005h; live-growing during probe, du-depth2 57350) |
| tmp/phase-health292 | 0 | 0 | 0 | 2026-12-12T14:14:52+02:00 | 2026-12-12T14:14:52+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.034h) |
| tmp/phase-status228 | 6157 | 6157 | 1 | 2026-12-12T14:13:05+02:00 | 2026-12-12T14:13:05+02:00 | ACTIVE (briefed, nonzero <24h, 0.063h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-fuzz2, tmp/phase-health292, tmp/phase-status228, plus derive-live tmp/phase-assets307.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release285, tmp/phase-hangsynth216, tmp/phase-assets306, tmp/phase-push328 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none stale; tmp/phase-assets307 is briefed-successor ACTIVE above, not unexpected-stale.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 depth≤2; briefed-ACTIVE dirs present
3 of 7 briefed slots excl. own at snapshot scan + 1 derive-live successor; census end 4 excl. own).
Nonzero depth≤2 total 25199643 B; nonzero `du -sb` total
25256993 B (depth≤2 != du for phase-fuzz2 live-growing this census, diff 57350).
Oldest dir is phase-fuzz2 2026-12-12T14:09:48+02:00 (0.005h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:16:53+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed/derive-live ACTIVE or ZERO <24h by dir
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
reclaimable NOW 0 B. Remaining expected live only: 4 phase-* dirs present above (incl. 1 ZERO dir; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage326.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 3,
ZERO_PHASE_DIRS_LIVE 1 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 25199643,
NONZERO_TOTAL_BYTES_DU 25256993, ALL_PHASE_DU_TOTAL 25256993,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status228
tmp/phase-release285 tmp/phase-hangsynth216
tmp/phase-health292 tmp/phase-assets306
tmp/phase-assets307 tmp/phase-fuzz2 tmp/phase-push328
tmp/phase-tmpimage326
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 25199643-25226407=-26764,
25226407-25199643=26764,
25256993-25289901=-32908,
25289901-25256993=32908,
4-4=0,
3-3=0,
48759386112, 48160034816, 48759414784, 6454370304,
599351296, 42305015808, 28672,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage326-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage326/seed-audit.md`,
  size token flipped 25199643→25199644, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage326-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage326-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage326-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage326-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage326.py`,
`logs/phase-tmpimage326-*.log`.
