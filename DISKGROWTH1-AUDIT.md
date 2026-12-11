# DISKGROWTH1 audit — why free disk fell ~370MB ASSETS9→ASSETS10 (report only)

Lane DISKGROWTH1. Report only — delete NOTHING this lane,
NO EMULATION/QEMU, NO builds, no git ops. Python harness only
(`nice -n 10`, probe elapsed 30.1s + 3.9s + 1.7s, ≤120s total;
`du -sb` per-dir timeout 6–18s, all completed rc0, no partial;
depth≤2 listings/sums, recent scan depth≤3 capped 250k entries).
Scratch only `tmp/phase-diskgrowth1/` (probes, removed at end,
verified absent). Logs: `logs/phase-diskgrowth1-*.log`.
Harness: `scripts/test-diskgrowth1.py`.

Sources read: `ASSETS10-AUDIT.md` (DF 8556138496, margin
+1114218496, end DF 8554717184), `ASSETS9-AUDIT.md` (DF
8933163008), `ASSETS8-AUDIT.md` (DF 8948649984),
`STATUS16-AUDIT.md` (DF 8564023296 snapshot-or-absent: PRESENT
this lane, snapshot 2026-12-12T01:51:35+02:00 token carried),
`TMPIMAGE7-AUDIT.md` (tmp nonzero du 1366803134 B, stale 0,
`STALE_CANDIDATE_COUNT 0`).

## 1. df now — drop already rebounded

Recorded primary token (ASSETS10 start snapshot, carried):
DF_FREE 8556138496

Live probe1 start 2026-12-12T01:53:59+02:00
(`logs/phase-diskgrowth1-probe.log`):
DF_FREE_NOW 8914292736, DF end 8912592896.
Probe2 start DF 8911560704, probe3 DF 8881659904–8911425536
(volatile band ±~30MB across concurrent lanes; re-measure
live before any build).

Arithmetic: 8933163008-8556138496=377024512
Arithmetic: 8914292736-8556138496=358154240
Arithmetic: 377024512-358154240=18870272
Arithmetic: 8914292736-8564023296=350269440
Arithmetic: 8556138496-7441920000=1114218496
Arithmetic: 8914292736-7441920000=1472372736

| Reading | Bytes | Note |
|---|---:|---|
| ASSETS8 | 8948649984 | audit mtime 2026-12-12T01:46:20+02:00 |
| ASSETS9 | 8933163008 | audit mtime 2026-12-12T01:49:57+02:00 |
| Δ 8→9 | -15486976 | small volatile band |
| ASSETS10 start | 8556138496 | audit mtime 2026-12-12T01:52:38+02:00 |
| Δ 9→10 | -377024512 | the drop under diagnosis |
| STATUS16 snapshot | 8564023296 | 01:51:35, consistent w/ ASSETS10 cluster |
| DISKGROWTH1 probe1 | 8914292736 | 01:53:59, +358154240 rebound |
| Build gate | 7441920000 | margin now +1472372736 PASS |

Verdict: the ~377024512 B fall was TRANSIENT. By probe1
(~1–3 min after ASSETS10 end snapshot 8554717184) free disk
rebounded +358154240 B; residual vs ASSETS9 only 18870272 B
(377024512-358154240=18870272). No persistent ~370MB growth
exists in any measured tree at probe time (§2–4). Identity of
the transient allocation is NOT present to name: it was freed
before the first probe. Precedent for this exact pattern:
ASSETS7 free fell with `tmp/phase-fd12build` scratch
934130335 B present; by ASSETS8 that scratch was ABSENT and
free rebounded +989868032 B vs ASSETS7 end. A concurrent
lane's build/scratch allocation (~360–377MB here) created
and cleaned inside the ASSETS9→10 window fits all tokens;
concurrent-lane scratch outside the sampled depth≤3 project
walk or outside the project cannot be excluded (§4).

## 2. Home depth-1 candidates — `du -sb` (probe1, timeout 18s each, all rc0)

| Path | du -sb B | Elapsed |
|---|---:|---:|
| /home/signalss/Downloads | 53885472187 | 0.1s |
| /home/signalss/a71 | 36384176445 | 14.0s |
| /home/signalss/.local | 35975558964 | 6.1s |
| /home/signalss/galaxy-a71-win11arm | 4272880273 | 0.9s |
| /home/signalss/.cache | 4587862927 | 2.7s |
| /home/signalss/a71-mainline | 4299290986 | 3.1s |
| /home/signalss/a71-work | 2570701596 | 1.5s |
| /home/signalss/tmp | 310262531 | 0.0s |

No timeout/partial (`DU_PARTIAL` count 0). No baseline du for
these trees exists in ASSETS8/9/10 (they measured only the mu
feed, unchanged 356787644→356787664 incl. symlink dir entry,
+20 B), so a persistent growth claim for any of them is
unprovable from du alone; the checks that can timestamp
growth say no:

- Downloads depth-1 files >10MB or mtime ≥ ASSETS9 audit:
  newest is `COMBINATION_FAC_FAQ0_A715FXXU6AUH1_BITB_HYBRID_BL-BDXB1.tar.md5`
  3659765854 B mtime 2026-12-12T00:36:56+02:00 — before the
  ASSETS8 (01:46) snapshot, so already inside the ASSETS8→9
  small-delta band; next newest 2026-12-11T23:59:47. Nothing
  landed 01:47–01:52.
- `.cache` depth-1 mtimes (probe3): newest
  kwinsession.kcache 2026-12-12T01:52:31, ksvg-elements
  01:50:52, plasma_theme_default.kcache 01:50:46 — KDE session
  files, du 5488744 / 45532 / 16875624 B resp. (probe2, all
  rc0). `.cache/opencode` mtime 2026-12-10T19:30:08, its
  depth-1 `npm` 1399070618 B (mtime 2026-11-28) + `bin`
  10746072 B — untouched in window.
- `a71/tmp` depth-1 mtimes all ≤2026-12-12T01:33:06+02:00
  (before ASSETS9 audit 01:49:57, and ASSETS8→9 delta was
  only -15486976). `/home/signalss/tmp` total du only
  310262531 B < the 377024512 drop itself.

## 3. Repo internals — per-lane growth quantified (probes 1–2)

| Tree | du -sb B | Depth≤2 / count | Δ vs last census |
|---|---:|---|---|
| logs/ | 34384318 | 4549 files (du) / 34384810 B depth-1 stat sum | +334856 B since ASSETS9 audit mtime (143 files, probe2, incl. post-window lanes) |
| tmp/ | 1371323827 | depth≤2 sum 4255005 B (16 files) | +4520693 vs TMPIMAGE7 nonzero du 1366803134; +4197862 vs TMPIMAGE7 all-phase du 1367125965 |
| out/ | 2537876209 | 27 files depth-1 stat sum 2537876209 | unchanged census 15 imgs vs ASSETS9/10 |
| vendor/ | 308843209 | depth≤2 sum 11997 B (5 files); drivers 308702588 + dwc3-host 140621 | mtimes all 2026-12-11 evening, untouched in window |
| .git/ | 9672834 | — | no growth claim |
| scripts/ | 4507511 | — | — |

Arithmetic: 1371323827-1366803134=4520693
Arithmetic: 308702588+140621=308843209

Per-lane attribution:

- logs/: 4549 files, 34384318 B du, avg ~7560 B/file
  (34384810/4549). Last-2h bucket (probe2): 2581 files
  15133567 B. In the ASSETS9→10 audit-mtime window (161s,
  01:49:57→01:52:38): 143 files 334856 B total across ALL
  lanes incl. post-window — ~52KB/lane at ~9 log files/lane
  (ASSETS10 sibling logs count 9). Logs CANNOT explain
  377024512 B: the entire logs/ tree is 34384318 B.
- tmp/: phase-* du per dir (probe1, timeout 10s, all rc0):
  `tmp/phase-fd10` 929689528 and `tmp/phase-drivers2`
  430722241 are BYTE-IDENTICAL to TMPIMAGE7 (01:51:09);
  `tmp/phase-pack10` 6232587, `tmp/phase-ipa` 117808,
  `tmp/phase-muperfect` 322831 also unchanged. New since
  TMPIMAGE7: phase-hangsynth17 1066, phase-release14 3117,
  phase-webpit1 2317, phase-status18 0; cleaned: status15/
  health25 dirs gone. Net tmp Δ +4520693 B. tmp did NOT grow
  ~370MB in the window.
- out/: 15 imgs, same names/sizes as ASSETS9/10 (winpe
  1677721600 B mtime 2026-12-11T21:18:51, esp-rehearsal
  805340672 B mtime 2026-12-11T18:55:23 — both pre-window).
  Zero growth.
- vendor/: gitignored real drivers, du 308843209 B but
  depth≤2 only 11997 B (deep trees under
  `vendor/drivers/Drivers|Extensions|Libraries|...`).
  Newest depth-2 entries: `drivers/fingertips556a` mtime
  2026-12-11T21:44:52, `drivers/uke_ufs` 21:40:13 — hours
  before the window. No per-lane vendor growth in window.

## 4. Recent mtime scan — depth≤3, last 6h, files >10MB (probe1)

Cutoff 2026-12-11T19:54:29+02:00; scanned 5839 entries,
capped=False (cap 250000), hits=1:

- `RECENT_HIT size=1677721600 mtime=2026-12-11T21:18:51+0200 path=/home/signalss/galaxy-a71-win11arm/out/a71-winpe.img`
  RECENT_HITS_TOTAL_BYTES 1677721600 — sole hit, pre-existing
  asset (above), not window growth.

No project file >10MB at depth≤3 was created/modified in the
last 6h besides that pre-window asset. Caveat: depth≤3
excludes deep trees (fd10 27643 deep entries); those are
covered by du byte-identity vs TMPIMAGE7 in §3. The transient
377024512 B was already freed at probe time, so no scan at
01:54 can name its path — negative evidence is the finding:
persistent sources sum to ≤~5MB of window growth, not 370MB.

## 5. Ranked sources (present size ≠ proven growth)

| Rank | Source | Size B | Verdict |
|---|---|---:|---|
| 1 | Transient allocation ASSETS9→10 window (freed by 01:53:59) | 377024512 dropped, 358154240 rebounded | ONE-OFF, identity absent at probe; fd12build-scratch precedent 934130335 B |
| 2 | `tmp/phase-fd10` | 929689528 | unchanged vs TMPIMAGE7 byte-identical; largest reclaim candidate (§7) |
| 3 | `tmp/phase-drivers2` | 430722241 | unchanged vs TMPIMAGE7 |
| 4 | `out/a71-winpe.img` | 1677721600 | pre-existing asset, mtime 2026-12-11T21:18:51 |
| 5 | `out/a71-esp-rehearsal.img` | 805340672 | pre-existing asset, mtime 2026-12-11T18:55:23 |
| 6 | logs/ total | 34384318 (4549 files) | per-lane ~52KB; window total 334856 B |
| 7 | vendor/drivers | 308702588 | mtimes 2026-12-11 evening; untouched in window |
| 8 | tmp net window | +4520693 | new small phase dirs minus cleaned |

Growth attributable: per-lane steady ≈ logs 334856 B in
window + tmp small-dir churn ≤4520693 B → <5MB/step.
One-off transient ≈ 377024512 B (99% of the drop). These are
different risk classes: steady lanes cannot breach the gate
in any realistic step count; a single transient build
scratch (precedent up to 934130335 B) can.

## 6. Projection vs gate 7441920000 (arithmetic shown)

Arithmetic: 8556138496-7441920000=1114218496
Arithmetic: 8914292736-7441920000=1472372736
Arithmetic: 8556138496-2*377024512=7801089472
Arithmetic: 8556138496-3*377024512=7425064960
Arithmetic: 7425064960-7441920000=-16855040
Arithmetic: 8914292736-3*377024512=7783219200
Arithmetic: 8914292736-4*377024512=7406194688
Arithmetic: 7441920000-7406194688=35725312

- At the one-off rate repeated, from ASSETS10 margin
  1114218496: ratio 1114218496/377024512 ≈ 2.955 — 2 repeats
  PASS (7801089472 ≥ gate), 3rd repeat breaches
  (7425064960 < 7441920000 by 16855040).
- At the one-off rate repeated, from probe1 margin
  1472372736: ratio ≈ 3.905 — 3 repeats PASS (7783219200),
  4th breaches (7406194688, short by 35725312).
- At the fd12build-precedent transient 934130335 B: probe1
  margin covers 1472372736/934130335 ≈ 1.58 such scratches.
- At steady per-lane rate <5000000 B/step: 1472372736/5000000
  ≈ 294 steps to gate — no realistic breach; re-measure df
  live before any build regardless (volatile ±30MB observed
  within probe3 alone).

## 7. Reclaim candidates — EXACT paths+sizes (coordinator decides; NOTHING deleted here; stockxbl keeper excluded)

In-project scratch (owner-cleanup presumed; re-census age
before any deletion — TMPIMAGE7 classed all ACTIVE-UNKNOWN
<24h at 2026-12-12T01:51:09+02:00, `STALE_CANDIDATE_COUNT 0`;
they cross 24h on 2026-12-12 evening if owners do not clean):

| Path | Size B (du -sb, probe1) | 24h crossing |
|---|---:|---|
| /home/signalss/galaxy-a71-win11arm/tmp/phase-fd10 | 929689528 | 2026-12-12T20:26:08+02:00 (dir mtime) |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-drivers2 | 430722241 | 2026-12-12T19:05:26+02:00 (dir mtime) |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-pack10 | 6232587 | 2026-12-12T20:26:51+02:00 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-muperfect | 322831 | 2026-12-12T23:00:02+02:00 |
| /home/signalss/galaxy-a71-win11arm/tmp/phase-ipa | 117808 | 2026-12-12T19:42:46+02:00 |

Assets, NOT scratch (list only so coordinator sees the
out/ weight; deletion would break the 15-img census —
presumed keepers):

| Path | Size B |
|---|---:|
| /home/signalss/galaxy-a71-win11arm/out/a71-winpe.img | 1677721600 |
| /home/signalss/galaxy-a71-win11arm/out/a71-esp-rehearsal.img | 805340672 |

External caches (outside project; coordinator/user decides):

| Path | Size B |
|---|---:|
| /home/signalss/.cache/opencode/npm | 1399070618 |
| /home/signalss/.cache/beamng-earth | 1102394327 |
| /home/signalss/.cache/mozilla | 695987311 |
| /home/signalss/Downloads/COMBINATION_FAC_FAQ0_A715FXXU6AUH1_BITB_HYBRID_BL-BDXB1.tar.md5 | 3659765854 |

Excluded keeper: `/home/signalss/galaxy-a71-win11arm/tmp/stockxbl/xbl.elf`
4194304 B — NEVER a candidate (TMPIMAGE7 KEEPER), not listed
in tables above beyond this exclusion.

## Harness / seed / cleanup

`scripts/test-diskgrowth1.py` (stdlib, `nice -n 10`): audit
tokens (DF_FREE 8556138496, drop 377024512 + arithmetic
8933163008-8556138496=377024512 via abs form
8933163008-8556138496, gate 7441920000 + margin 1114218496 +
arithmetic 8556138496-7441920000=1114218496, ASSETS8
8948649984, STATUS16 8564023296, probe DF 8914292736 +
rebound 358154240 + arithmetic 8914292736-8556138496=358154240,
residual 18870272, tmp du 1366803134 + delta 4520693,
logs 34384318 + count 4549 + window 334856, out 2537876209,
vendor 308843209, fd10 929689528, drivers2 430722241, winpe
1677721600 path token, projections 7425064960/-16855040/
7783219200/7406194688, stockxbl exclusion token). Live:
stockxbl keeper present asserted; live DF printed
snapshot-only (`DF_FREE_LIVE`), not hard-asserted (volatile).

- Normal: PASS rc0 (`logs/phase-diskgrowth1-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-diskgrowth1/seed-audit.md`,
  df token flipped `DF_FREE 8556138496`->`DF_FREE 8556138497`,
  all occurrences in copy): FAIL rc1 expected
  (`logs/phase-diskgrowth1-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-diskgrowth1-harness-postclean.log`), seed FAIL
  (`logs/phase-diskgrowth1-seed-postclean.log`), scratch absent verified
  (`logs/phase-diskgrowth1-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-diskgrowth1.py`,
`logs/phase-diskgrowth1-*.log`.
