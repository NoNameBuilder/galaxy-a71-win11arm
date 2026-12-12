# TMPIMAGE318 audit — `tmp/phase-*` census #318 (REPORT ONLY)
Lane TMPIMAGE318. REPORT ONLY — delete NOTHING this lane,
auto-delete NOT authorized here (coordinator decides on any
spec below). NO EMULATION/QEMU, NO builds, no git ops. Python
harness only (`nice -n 10` ≤90s; `du -sb` per dir ≤60s budget,
all completed rc0 no timeout/partial, DU_PARTIALS [];
depth≤2 listing, names/sizes/mtimes only, no content reads
inside `tmp/` dirs; `du -sb` captures below-depth2 bytes).
Scratch only `tmp/phase-tmpimage318/` (census scripts, removed
at end, verified absent).
Logs: `logs/phase-tmpimage318-*.log`.
Harness: `scripts/test-tmpimage318.py`.
Sources read: `TMPIMAGE317-AUDIT.md` (3 phase dirs excl. own, 1 nonzero
5522 B depth≤2 / 5522 B du, 2 zero, stale 0,
stockxbl keeper 4194304 B; trio ABSENT DELETED-BY-USER-ORDER,
conditional 0B crossings MOOT, pit file 389 B — pre-cleanup
317 snapshot after user-ordered extreme cleanup).
USER-ORDERED EXTREME CLEANUP (main agent 2026-12-12 ~13:41+02:00,
BEFORE TMPIMAGE315 lane): DELETED tmp/phase-fd10+drivers2+pack10+ipa+muperfect+all empty phase-* dirs + stray root txt/log files
(err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt).
Trio ABSENT at this probe — reclaim conditional 0B, crossings MOOT, trio NOT listed as HOLD.
Primary evidence: `logs/phase-tmpimage318-census.log` (probe
  2026-12-12T13:54:00+02:00, cutoff 2026-12-11T13:54:00+02:00;
end listdir re-check in same log, names only).
Sibling briefed in-flight snapshot at probe (census SIBLING,
logs = `logs/phase-<stem>-*.log` count, audit root path `<STEM>-AUDIT.md`):
status223 audit PRESENT 57043 logs 1 scratch True;
release278 audit PRESENT 32426 logs 5 scratch False;
hangsynth212 audit ABSENT logs 0 scratch False;
health286 audit PRESENT 18320 logs 19 scratch True;
assets300 audit PRESENT 28144 logs 10 scratch False;
fuzz1 audit ABSENT logs 0 scratch False;
push323 audit PRESENT 4464 logs 7 scratch False;
tmpimage318 audit ABSENT logs 1 scratch True.
ACTIVE_NAMES phase-status223 phase-release278 phase-hangsynth212 phase-health286 phase-assets300 phase-fuzz1 phase-push323 phase-tmpimage318.
Briefed-ACTIVE present as `phase-*` dir at census snapshot scan:
2 of 7 briefed slots excl. own (phase-health286, phase-status223 present).
Briefed-ACTIVE absent excl. own at scan: phase-release278 (audit PRESENT 32426, scratch False at probe), phase-hangsynth212 (audit ABSENT, logs 0, scratch False), phase-assets300 (audit PRESENT 28144, scratch False), phase-fuzz1 (audit ABSENT, logs 0, scratch False), phase-push323 (audit PRESENT 4464, scratch False).
Own `phase-tmpimage318` excluded from counts.
End churn in census log: none (2 -> 2 excl. own, no added/gone at end re-check) — snapshot only, probe tokens above govern.
Disk watch: census-live DF_FREE_LIVE 49162252288 at probe
 (census log). TMPIMAGE317 probe token 49264680960.
DF_FREE_END 49140101120 at census end.
Arithmetic: 29724-5522=24202
Arithmetic: 5522-29724=-24202
Arithmetic: 2-3=-1
Arithmetic: 49162252288-49264680960=-102428672
Arithmetic: 49162252288-6454370304=42707881984
Arithmetic: 49140101120-49162252288=-22151168
Live free vs TMPIMAGE317 probe by -102428672 B (DF volatile, sibling activity/cleanup, re-measure live before any build). Notable:
49162252288 token carried for next census.
## Tokens as found (census snapshot)

- PHASE_DIRS_EXCL_OWN 2
- NONZERO_PHASE_DIRS_LIVE 2
- ZERO_PHASE_DIRS_LIVE 0
- NONZERO_TOTAL_BYTES_DEPTH2 29724
- NONZERO_TOTAL_BYTES_DU 29724
- ALL_PHASE_DU_TOTAL 29724
- STALE_CANDIDATE_COUNT 0
- STALE_CANDIDATE_TOTAL_BYTES 0
- STALE_CANDIDATE_TOTAL_BYTES_DEPTH2 0
- STALE_CANDIDATE_TOTAL_BYTES_DU 0
- STOCKXBL_PRESENT True
- STOCKXBL_XBL_ELF_PRESENT True
- TRIO_ABSENT True
- DF_FREE_LIVE 49162252288
- DF_FREE_END 49140101120

Sizes reported two ways where they differ materially:
depth≤2 (getsize-sum of depth1 files + depth2 files in
immediate subdirs, TMPIMAGE1-317 method, comparable across
censuses) and `du -sb` (full tree apparent size). Zero count
is depth≤2 zero (0).
`phase-*.txt`
files and other non-dir `tmp/` entries excluded from phase-*
dir counts. Own scratch `phase-tmpimage318` excluded.
Trio token form as found: tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT, tmp/phase-pack10 ABSENT, TRIO_ABSENT True. Also tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.

Classification rule applied exactly as briefed: ACTIVE =
briefed in-flight lanes (status223/release278/hangsynth212/health286/assets300/fuzz1/push323 + own — tmp/phase-status223 tmp/phase-release278 tmp/phase-hangsynth212 tmp/phase-health286 tmp/phase-assets300 tmp/phase-fuzz1 tmp/phase-push323 tmp/phase-tmpimage318 — 2 of 7 briefed present at snapshot scan: phase-health286, phase-status223);
STALE-CANDIDATE = not active/keeper AND mtime older than 24h
at probe (cutoff above; both dir mtime and newest depth≤2
mtime checked, exact mtimes in table; >24h rule applied
exactly, newest<cutoff = stale); KEEPER = `tmp/stockxbl/xbl.elf`
(below, never candidate); ZERO = depth≤2 size 0. FILE = `tmp/phase-flash-pit.txt` pit dump 389 B (below, excluded from phase-* dir counts). All other unexpected nonzero stale dirs: none — list exact would go here, delete NOTHING.

Derived ACTIVE live at probe: status223 audit PRESENT 57043 logs 1 scratch True; release278 audit PRESENT 32426 logs 5 scratch False; hangsynth212 audit ABSENT logs 0 scratch False; health286 audit PRESENT 18320 logs 19 scratch True; assets300 audit PRESENT 28144 logs 10 scratch False; fuzz1 audit ABSENT logs 0 scratch False; push323 audit PRESENT 4464 logs 7 scratch False; tmpimage318 audit ABSENT logs 1 scratch True.

## Delta vs TMPIMAGE317

User-ordered extreme cleanup before TMPIMAGE315 lane (main agent
2026-12-12 ~13:41+02:00): trio + ipa + muperfect + all empty
phase-* dirs + stray root files deleted. Trio ABSENT
at probe (tmp/phase-fd10 ABSENT, tmp/phase-drivers2 ABSENT,
tmp/phase-pack10 ABSENT, TRIO_ABSENT True); reclaim conditional
0 B, crossings MOOT, trio not
HOLD. tmp/phase-ipa ABSENT, tmp/phase-muperfect ABSENT.
Stray root files err.txt, gap529-*.log, phase-mcfgint-validate.txt, phase-push42-tree.txt, pushlist*.txt ABSENT (census STRAYCHECK hits=[] each).
Phase dirs excl. own 3 -> 2 (-1; snapshot/volatility, briefed absent slots above).
Depth≤2 nonzero total 5522 -> 29724 (+24202; nonzero dirs 1 -> 2).
DU nonzero total 5522 -> 29724 (+24202). All-phase du
total 5522 -> 29724 (+24202). Zero count 2 -> 0
(depth≤2; see arithmetic above). Conditional trio reclaim 0 -> 0.
Churn during census minutes is volatile — snapshot only.
Endprobe churn 0 (2 -> 2).
Briefed set change vs TMPIMAGE317: hangsynth212 replaces hangsynth211, health286 replaces health285, assets300 replaces assets299, fuzz1 added, phoneready57 dropped, status223+release278+push323 unchanged, tmpimage318 replaces tmpimage317.

## Census table (all phase-* dirs excl. own scratch)

Dir mtime = `tmp/<dir>` mtime; Newest = newest mtime among
dir + depth≤2 entries. Age at probe 2026-12-12T13:54:00+02:00. Files = depth≤2
file count this lane.

| Dir | du -sb B | Depth≤2 B | Files | Dir mtime | Newest mtime | Class |
|---|---:|---:|---:|---|---|---|
| tmp/phase-health286 | 21357 | 21357 | 2 | 2026-12-12T13:53:57+02:00 | 2026-12-12T13:53:57+02:00 | ACTIVE (briefed, nonzero <24h, 0.001h) |
| tmp/phase-status223 | 8367 | 8367 | 2 | 2026-12-12T13:54:00+02:00 | 2026-12-12T13:54:00+02:00 | ACTIVE (briefed, nonzero <24h, 0.000h) |

Briefed-ACTIVE present dirs at scan: tmp/phase-health286, tmp/phase-status223.
Briefed-ACTIVE absent dirs at scan: tmp/phase-release278, tmp/phase-hangsynth212, tmp/phase-assets300, tmp/phase-fuzz1, tmp/phase-push323 (excl. own).
Endprobe churn: scan 2 -> census end 2 (no added/gone at end re-check; snapshot table above is scan counts).

Totals: PHASE_DIRS_EXCL_OWN 2 (NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 0 depth≤2; briefed-ACTIVE dirs present
2 of 7 briefed slots excl. own at snapshot scan; census end 2 excl. own).
Nonzero depth≤2 total 29724 B; nonzero `du -sb` total
29724 B (depth≤2 == du for all live dirs this census).
Oldest dir is phase-health286 2026-12-12T13:53:57+02:00 (0.001h old);
every dir is <24h
by both dir and newest measures, none crosses
cutoff 2026-12-11T13:54:00+02:00. All `du -sb` rc0, no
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
reclaimable NOW 0 B. Remaining expected live only: 2 ACTIVE
lane scratch dirs present above (briefed absent slots may appear later) + stockxbl/ keeper + phase-flash-pit.txt
389 B file, all present above. No deletion by this lane.

## Harness / seed / cleanup

`scripts/test-tmpimage318.py` (stdlib, `nice -n 10`): audit
tokens (stockxbl present, trio-absent token form as found,
plus totals above:
PHASE_DIRS_EXCL_OWN 2, NONZERO_PHASE_DIRS_LIVE 2,
ZERO_PHASE_DIRS_LIVE 0 with regex guards,
NONZERO_TOTAL_BYTES_DEPTH2 29724,
NONZERO_TOTAL_BYTES_DU 29724, ALL_PHASE_DU_TOTAL 29724,
STALE_CANDIDATE_COUNT 0, STALE_CANDIDATE_TOTAL_BYTES 0,
TRIO_ABSENT True, tmp/phase-fd10 ABSENT, RECLAIM conditional 0,
STOCKXBL_PRESENT True, STOCKXBL_XBL_ELF_PRESENT True, 4194304(B),
389(B) pit file,
ACTIVE dirname tokens tmp/phase-status223
tmp/phase-release278 tmp/phase-hangsynth212
tmp/phase-health286 tmp/phase-assets300
tmp/phase-fuzz1 tmp/phase-push323
tmp/phase-tmpimage318
tmp/phase-fd10 tmp/phase-drivers2 tmp/phase-pack10
tmp/phase-ipa tmp/phase-muperfect
tmp/stockxbl/xbl.elf tmp/phase-flash-pit.txt,
delta arithmetic 29724-5522=24202,
5522-29724=-24202,
2-3=-1,
49162252288, 49264680960, 49140101120, 6454370304,
-102428672, 42707881984,
REPORT ONLY); live assert
(`tmp/stockxbl/xbl.elf` present as file, size 4194304;
trio dirs absent live).

- Normal: PASS rc0 (`logs/phase-tmpimage318-harness.log`).
- Seed `--seed` (copy in `tmp/phase-tmpimage318/seed-audit.md`,
  size token flipped 29724→29725, all occurrences
  in copy): FAIL rc1 expected (`logs/phase-tmpimage318-seed.log`);
  seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-tmpimage318-harness-postclean.log`), seed FAIL
  rc1 (`logs/phase-tmpimage318-seed-postclean.log`), scratch
  absent verified (`logs/phase-tmpimage318-cleanup.log`).

Deliverables only: this audit, `scripts/test-tmpimage318.py`,
`logs/phase-tmpimage318-*.log`.
