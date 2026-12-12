# TMPIMAGE336 audit — `tmp/phase-*` census #336 (REPORT ONLY)
Lane TMPIMAGE336. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage336/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage336-*.log`.
Harness: `scripts/test-tmpimage336.py`.
Sources read: `TMPIMAGE335-AUDIT.md` (6 dirs excl. own 73772 B,
trio ABSENT, stockxbl keeper + pit 389 B —
335 snapshot: 5 nonzero 73772 B depth≤2, 1 ZERO, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage336-census.log` (probe
  2026-12-12T14:38:37+02:00, cutoff 2026-12-11T14:38:37+02:00;
  end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth220):
status232 audit PRESENT-root 53388 logs 2 scratch True;
release293 audit PRESENT-root 32265 logs 1 scratch True;
hangsynth220 audit ABSENT logs 0 scratch True;
health297 audit PRESENT-root 21618 logs 21 scratch False;
assets315 audit PRESENT-root 32240 logs 4 scratch True;
fuzzfix3 audit ABSENT logs 1 scratch True;
push333 audit ABSENT logs 0 scratch True;
tmpimage336 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status232 phase-release293 phase-hangsynth220 phase-health297 phase-assets315 phase-fuzzfix3 phase-push333 phase-tmpimage336.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
6 of 7 briefed slots excl. own (phase-assets315 phase-fuzzfix3 phase-hangsynth220 phase-push333 phase-release293 phase-status232 present).
Briefed-ACTIVE absent excl. own at scan: phase-health297 (audit PRESENT-root 21618, scratch False at probe).
Own `phase-tmpimage336` excluded from counts.
End churn in census log: none (6 -> 6 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 48679030784 at probe
 (census log). TMPIMAGE335 probe token 48703234048.
DF_FREE_END 48678793216 at census end.
Arithmetic: 90435-73772=16663
Arithmetic: 73772-90435=-16663
Arithmetic: 604440-73772=530668
Arithmetic: 73772-604440=-530668
Arithmetic: 6-6=0
Arithmetic: 4-5=-1
Arithmetic: 5-4=1
Arithmetic: 2-1=1
Arithmetic: 1-2=-1
Arithmetic: 48679030784-48703234048=-24203264
Arithmetic: 48703234048-48679030784=24203264
Arithmetic: 48679030784-48678793216=237568
Arithmetic: 48678793216-48679030784=-237568
Arithmetic: 90435-90435=0
Live free vs TMPIMAGE335 probe by -24203264 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
48679030784 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 6
- NONZERO_PHASE_DIRS_LIVE 4
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 90435
- NONZERO_TOTAL_BYTES_DU 604440
- ALL_PHASE_DU_TOTAL 604440
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 48679030784
- DF_FREE_END 48678793216

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-335 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage336` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status232/release293/hangsynth220/health297/assets315/fuzzfix3/push333 + own — tmp/phase-status232 tmp/phase-release293 tmp/phase-hangsynth220 tmp/phase-health297 tmp/phase-assets315 tmp/phase-fuzzfix3 tmp/phase-push333 tmp/phase-tmpimage336 — 6 of 7 briefed present at snapshot scan: phase-assets315 phase-fuzzfix3 phase-hangsynth220 phase-push333 phase-release293 phase-status232);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING. Not-briefed present at scan: none (all 6 present dirs are briefed ACTIVE; phase-release293 and phase-hangsynth220 ZERO briefed ACTIVE <24h).

Derived ACTIVE live at probe: status232 audit PRESENT-root 53388 logs 2 scratch True; release293 audit PRESENT-root 32265 logs 1 scratch True; hangsynth220 audit ABSENT logs 0 scratch True; health297 audit PRESENT-root 21618 logs 21 scratch False; assets315 audit PRESENT-root 32240 logs 4 scratch True; fuzzfix3 audit ABSENT logs 1 scratch True; push333 audit ABSENT logs 0 scratch True; tmpimage336 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE335

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT (no longer
govern, dirs gone). tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 6 -> 6 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; health297 absent at scan, no unexpected stale dirs; no not-briefed dirs present at scan).
Depth≤2 nonzero total 73772 -> 90435 (+16663; nonzero dirs 5 -> 4, zero dirs 1 -> 2).
DU nonzero total 73772 -> 604440 (+530668). All-phase du
total 73772 -> 604440 (+530668). Zero count 1 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (6 -> 6).
Briefed set change vs TMPIMAGE335: status232 unchanged, release293 replaces release292, hangsynth220 replaces hangsynth219, health297 unchanged, assets315 replaces assets314, fuzzfix3 unchanged, push333 unchanged, tmpimage336 replaces tmpimage335; no not-briefed dirs present at scan.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:38:37+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-assets315 | 21592 | 21592 | 2 | 2026-12-12T14:38:36+02:00 | 2026-12-12T14:38:36+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |
| tmp/phase-fuzzfix3 | 560229 | 46224 | 13 | 2026-12-12T14:37:58+02:00 | 2026-12-12T14:37:59+02:00 | ACTIVE (briefed, nonzero <24h, 0.010h) |
| tmp/phase-hangsynth220 | 0 | 0 | 0 | 2026-12-12T14:38:33+02:00 | 2026-12-12T14:38:33+02:00 | ZERO ACTIVE (briefed, depth≤2 size 0, 0.001h) |
| tmp/phase-push333 | 18347 | 18347 | 3 | 2026-12-12T14:38:31+02:00 | 2026-12-12T14:38:31+02:00 | ACTIVE (briefed, nonzero <24h, 0.002h) |
| tmp/phase-release293 | 0 | 0 | 0 | 2026-12-12T14:38:04+02:00 | 2026-12-12T14:38:04+02:00 | ZERO ACTIVE (briefed, depth≤2 size 0, 0.009h) |
| tmp/phase-status232 | 4272 | 4272 | 1 | 2026-12-12T14:36:56+02:00 | 2026-12-12T14:36:56+02:00 | ACTIVE (briefed, nonzero <24h, 0.028h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-assets315, tmp/phase-fuzzfix3, tmp/phase-hangsynth220, tmp/phase-push333, tmp/phase-release293, tmp/phase-status232.
Briefed-ACTIVE absent dirs at scan: tmp/phase-health297 (excl. own).
Endprobe churn: scan 6 -> census end 6 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 6 (NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
6 of 7 briefed slots excl. own at snapshot scan; census end 6 excl. own).
Nonzero depth≤2 total 90435 B; nonzero `du -sb` total
604440 B (depth≤2 differs from du: phase-fuzzfix3 560229 du vs 46224 depth≤2, below-depth2 bytes 514005).
Oldest dir is phase-status232 2026-12-12T14:36:56+02:00 (by dir mtime);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:38:37+02:00. All `du -sb` rc0, no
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
every live phase-* dir is briefed ACTIVE, ZERO briefed ACTIVE <24h, or briefed ACTIVE by dir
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
reclaimable NOW 0 B. Remaining expected live only: 6 phase-* dirs present above (incl. 2 ZERO dirs; briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage336.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 6, NONZERO_PHASE_DIRS_LIVE 4,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 90435,
NONZERO_TOTAL_BYTES_DU 604440, ALL_PHASE_DU_TOTAL 604440,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status232
tmp/phase-release293
tmp/phase-hangsynth220
tmp/phase-health297 tmp/phase-assets315
tmp/phase-fuzzfix3 tmp/phase-push333
tmp/phase-tmpimage336
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 90435-73772=16663,
73772-90435=-16663,
604440-73772=530668,
73772-604440=-530668,
6-6=0,
4-5=-1,
5-4=1,
2-1=1,
1-2=-1,
48679030784-48703234048=-24203264,
48703234048-48679030784=24203264,
48679030784, 48703234048, 48678793216,
-24203264, 24203264, 237568,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage336-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage336/seed-audit.md`,
  size token flipped 90435→90436, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage336-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage336-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage336-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage336-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage336.py`,
`logs/phase-tmpimage336-*.log`.
