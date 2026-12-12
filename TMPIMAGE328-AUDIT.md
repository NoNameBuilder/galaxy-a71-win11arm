# TMPIMAGE328 audit — `tmp/phase-*` census #328 (REPORT ONLY)
Lane TMPIMAGE328. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage328/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage328-*.log`.
Harness: `scripts/test-tmpimage328.py`.
Sources read: `TMPIMAGE327-AUDIT.md` (4 dirs excl. own 2756 B,
trio ABSENT, stockxbl keeper + pit 389 B —
327 snapshot: 1 nonzero 2756 B, stale 0).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage328-census.log` (probe
  2026-12-12T14:22:38+02:00, cutoff 2026-12-11T14:22:38+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`, acpi/ counted for hangsynth216):
status229 audit ABSENT logs 2 scratch True;
release288 audit PRESENT-root 31541 logs 1 scratch True;
hangsynth216 audit PRESENT-acpi 89212 logs 5 scratch False;
health294 audit ABSENT logs 16 scratch True;
assets308 audit PRESENT-root 30221 logs 10 scratch False;
fuzzfix2 audit ABSENT logs 4 scratch True;
push330 audit ABSENT logs 0 scratch False;
tmpimage328 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-assets308 phase-fuzzfix2 phase-hangsynth216 phase-health294 phase-push330 phase-release288 phase-status229 phase-tmpimage328.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
4 of 7 briefed slots excl. own (phase-fuzzfix2 phase-health294 phase-release288 phase-status229 present).
Briefed-ACTIVE absent excl. own at scan: phase-hangsynth216 (audit PRESENT-acpi 89212, scratch False at probe), phase-assets308 (audit PRESENT-root 30221, scratch False at probe), phase-push330 (audit ABSENT, scratch False at probe).
Own `phase-tmpimage328` excluded from counts.
End churn in census log: none (4 -> 4 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern. Rollover churn between pre-census quick probe and census probe (outside census scan): hangsynth216 scratch present -> absent (audit PRESENT-acpi 89212 logs 5 scratch False), release288 absent -> present ZERO scratch True — probe snapshot table below governs. Successor probe (assets309/push331/release289/health295/status230/hangsynth217/fuzzfix3): all audit ABSENT logs 0 scratch False at probe, none present.
Disk watch: census-live DF_FREE_LIVE 49012817920 at probe
 (census log). TMPIMAGE327 probe token 48691466240.
DF_FREE_END 49008553984 at census end.
Arithmetic: 24114980-2756=24112224
Arithmetic: 2756-24114980=-24112224
Arithmetic: 24114980-2756=24112224
Arithmetic: 24586733-2756=24583977
Arithmetic: 2756-24586733=-24583977
Arithmetic: 4-4=0
Arithmetic: 2-1=1
Arithmetic: 1-2=-1
Arithmetic: 2-3=-1
Arithmetic: 3-2=1
Arithmetic: 49012817920-48691466240=321351680
Arithmetic: 48691466240-49012817920=-321351680
Arithmetic: 49008553984-49012817920=-4263936
Arithmetic: 49012817920-49008553984=4263936
Arithmetic: 49012817920-6454370304=42558447616
Arithmetic: 49008553984-48691466240=317087744
Live free vs TMPIMAGE327 probe by 321351680 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
49012817920 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 4
- NONZERO_PHASE_DIRS_LIVE 2
- ZERO_PHASE_DIRS_LIVE 2
- NONZERO_TOTAL_BYTES_DEPTH2 24114980
- NONZERO_TOTAL_BYTES_DU 24586733
- ALL_PHASE_DU_TOTAL 24586733
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 49012817920
- DF_FREE_END 49008553984

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-327 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (2).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage328` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status229/release288/hangsynth216/health294/assets308/fuzzfix2/push330 + own — tmp/phase-status229 tmp/phase-release288 tmp/phase-hangsynth216 tmp/phase-health294 tmp/phase-assets308 tmp/phase-fuzzfix2 tmp/phase-push330 tmp/phase-tmpimage328 — 4 of 7 briefed present at snapshot scan: phase-fuzzfix2 phase-health294 phase-release288 phase-status229; no derive-live successor present);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status229 audit ABSENT logs 2 scratch True; release288 audit PRESENT-root 31541 logs 1 scratch True; hangsynth216 audit PRESENT-acpi 89212 logs 5 scratch False; health294 audit ABSENT logs 16 scratch True; assets308 audit PRESENT-root 30221 logs 10 scratch False; fuzzfix2 audit ABSENT logs 4 scratch True; push330 audit ABSENT logs 0 scratch False; tmpimage328 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE327

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Phase dirs excl. own 4 -> 4 (+0; snapshot/volatility, briefed absent slots above may appear/disappear — lanes in flight at probe; hangsynth216/assets308/push330 absent at scan, no unexpected stale dirs).
Depth≤2 nonzero total 2756 -> 24114980 (+24112224; nonzero dirs 1 -> 2, zero dirs 3 -> 2).
DU nonzero total 2756 -> 24586733 (+24583977). All-phase du
total 2756 -> 24586733 (+24583977). Zero count 3 -> 2
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (4 -> 4).
Briefed set change vs TMPIMAGE327: status229 replaces status228, release288 replaces release287, hangsynth216 unchanged, health294 replaces health293, assets308 replaces assets308 (unchanged number, new rollover), fuzzfix2 replaces fuzz2/fuzzfix2 (unchanged), push330 replaces push329, tmpimage328 replaces tmpimage327; no derive-live successor present at probe.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T14:22:38+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-fuzzfix2 | 24582376 | 24110623 | 21 | 2026-12-12T14:22:31+02:00 | 2026-12-12T14:22:31+02:00 | ACTIVE (briefed, nonzero <24h, 0.002h) |
| tmp/phase-health294 | 0 | 0 | 0 | 2026-12-12T14:20:01+02:00 | 2026-12-12T14:20:01+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.044h) |
| tmp/phase-release288 | 0 | 0 | 0 | 2026-12-12T14:22:01+02:00 | 2026-12-12T14:22:01+02:00 | ACTIVE (briefed, ZERO depth≤2 <24h, 0.010h) |
| tmp/phase-status229 | 4357 | 4357 | 1 | 2026-12-12T14:20:07+02:00 | 2026-12-12T14:20:07+02:00 | ACTIVE (briefed, nonzero <24h, 0.042h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-fuzzfix2, tmp/phase-health294, tmp/phase-release288, tmp/phase-status229.
Briefed-ACTIVE absent dirs at scan: tmp/phase-hangsynth216, tmp/phase-assets308, tmp/phase-push330 (excl. own).
Endprobe churn: scan 4 -> census end 4 (no added/gone at end re-check; snapshot table above is scan counts).
Not-briefed present: none.

Totals: PHASE_DIRS_EXCL_OWN 4 (NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 2 depth≤2; briefed-ACTIVE dirs present
4 of 7 briefed slots excl. own at snapshot scan; census end 4 excl. own).
Nonzero depth≤2 total 24114980 B; nonzero `du -sb` total
24586733 B (depth≤2 differs from du: fuzzfix2 below-depth2 bytes 471753).
Oldest dir is phase-health294 2026-12-12T14:20:01+02:00 (0.044h old by newest);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T14:22:38+02:00. All `du -sb` rc0, no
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

`scripts/test-tmpimage328.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 4, NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 2 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 24114980,
NONZERO_TOTAL_BYTES_DU 24586733, ALL_PHASE_DU_TOTAL 24586733,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status229
tmp/phase-release288
tmp/phase-hangsynth216
tmp/phase-health294 tmp/phase-assets308
tmp/phase-fuzzfix2 tmp/phase-push330
tmp/phase-tmpimage328
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 24114980-2756=24112224,
2756-24114980=-24112224,
24586733-2756=24583977,
2756-24586733=-24583977,
4-4=0,
2-1=1,
1-2=-1,
2-3=-1,
3-2=1,
49012817920, 48691466240, 6454370304,
321351680, -321351680, 42558447616,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage328-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage328/seed-audit.md`,
  size token flipped 24114980→24114981, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage328-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage328-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage328-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage328-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage328.py`,
`logs/phase-tmpimage328-*.log`.
