# ASSETS59 audit — disk + out/ assets snapshot #59 (report only)

Lane ASSETS59. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets59/` (removed at end, verified absent).
Logs: `logs/phase-assets59-*.log`. Harness: `scripts/test-assets59.py`.

Sources read: `ASSETS58-AUDIT.md` (DF 8520306688 start / 8520482816 end,
margin +1078386688 start / +1078562816 end,
HEAD a1ac6c99 at its start+end snapshots, parent 8544b4bd,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH143 absent then,
PUSH142 PRESENT then),
`TMPIMAGE51-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried, probe DF 8518135808),
`STATUS55-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane),
`PUSH142-AUDIT.md` sibling (PRESENT at start+end snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets59-snapshot.log`, rc0, scratch
`tmp/phase-assets59/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets59-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets59-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:55:02+02:00 start,
2026-12-12T03:55:10+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS58; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets59-snapshot.log`):
DF_FREE 8516841472

Arithmetic: 8516841472-8520306688=-3465216
Arithmetic: 8516841472-8520482816=-3641344
Arithmetic: 8516841472-8529702912=-12861440
Arithmetic: 8516841472-8526704640=-9863168
Arithmetic: 8516841472-8537591808=-20753336
Arithmetic: 8516841472-8518135808=-1294336
Arithmetic: 8516841472-8523255808=-6414336
Arithmetic: 8516841472-8520462336=-3620864
Arithmetic: 8516841472-8523534336=-6692864
Arithmetic: 8516841472-8533143552=-16301880
Arithmetic: 8516841472-7441920000=1074921472
Arithmetic: 8519208960-8516841472=2367488
Arithmetic: 8519208960-7441920000=1077288960
Arithmetic: 8519208960-8520306688=-1097728
Arithmetic: 8519208960-8520482816=-1273856
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS59 now (start snapshot) | 8516841472 | — |
| ASSETS58 start baseline | 8520306688 | -3465216 |
| ASSETS58 end baseline | 8520482816 | -3641344 |
| ASSETS57 start baseline | 8529702912 | -12861440 |
| ASSETS57 end baseline | 8526704640 | -9863168 |
| ASSETS56 start baseline | 8537591808 | -20753336 |
| TMPIMAGE51 probe baseline | 8518135808 | -1294336 |
| STATUS55 live baseline | 8523255808 | -6414336 |
| STATUS55 end baseline | 8520462336 | -3620864 |
| TMPIMAGE50 probe baseline | 8523534336 | -6692864 |
| STATUS54 live baseline | 8533143552 | -16301880 |
| Build gate | 7441920000 | +1074921472 margin now |

Gate verdict: live free 8516841472 B ≥ 7441920000 B build gate — PASS,
margin +1074921472 B. Vs ASSETS58 start 8520306688: -3465216 B
(margin +1078386688 at its start); vs ASSETS58 end 8520482816:
-3641344 B (margin +1078562816 at its end); vs ASSETS57 start
8529702912: -12861440 B (margin +1087782912 at its start); vs
ASSETS57 end 8526704640: -9863168 B (margin +1084784640 at its end); vs
TMPIMAGE51 probe 8518135808: -1294336 B (margin +1076215808 at its probe);
vs STATUS55 live 8523255808: -6414336 B (margin +1081335808 at its live); vs
STATUS55 end 8520462336: -3620864 B (margin +1078542336 at its end);
vs TMPIMAGE50 probe 8523534336: -6692864 B (margin +1081614336 at its probe);
vs STATUS54 live 8533143552: -16301880 B (margin +1091223552 at its live).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8516841472 -> 8519208960 +2367488 B, still PASS
margin +1077288960 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets59-snapshot.log`: `IMG_COUNT 15`).

Img names (sorted, start snapshot, 15 = 13 orig + r09rev +
boot12-fd12):
`Mu-a71-boot-bisect.img`, `Mu-a71-boot-memmaprev.img`,
`Mu-a71-boot-pristine.img`, `Mu-a71-boot-r08rev.img`,
`Mu-a71-boot-r09rev.img`, `Mu-a71-boot-r11rev.img`,
`Mu-a71-boot-seclog.img`, `Mu-a71-boot.img`, `Mu-a71-boot10.img`,
`Mu-a71-boot11.img`, `Mu-a71-boot12-fd12.img`, `Mu-a71-boot12.img`,
`Mu-a71-boot9.img`, `a71-esp-rehearsal.img`, `a71-winpe.img`.

- 13 orig: bisect, memmaprev, pristine, r08rev, r11rev, seclog,
  boot, boot10, boot11, boot12, boot9, a71-esp-rehearsal, a71-winpe.
- `Mu-a71-boot-r09rev.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256
  `10cd638f06e752286a80b03b6876df42b1b00ee26a00d0da84fec43b7699dd0d`
  carried from R09FD4/ASSETS58 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS58 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS58 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE51/STATUS55 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS58).

Live names at start snapshot (exact, `logs/phase-assets59-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS58/STATUS55. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets59-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS58 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE51,
now (2026-12-12T03:55+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE51/ASSETS58, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE50 probe those were 16.570/18.074/16.574h remaining;
at ASSETS58 lane start 16.551/18.056/16.555h remaining;
at TMPIMAGE51 probe 16.534/18.038/16.538h remaining;
at this lane start 16.526/18.030/16.530h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE51 sibling (this lane — present at start+end):
`TMPIMAGE51-AUDIT.md` PRESENT at start+end snapshots (18291 B stat).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8518135808 margin +1076215808,
hours 16.534/18.038/16.538 at its probe.

STATUS55 sibling (this lane — present at start+end):
`STATUS55-AUDIT.md` PRESENT at start snapshot and
`STATUS55-AUDIT.md` PRESENT at end snapshot (46622 B stat).
Tokens carried: live DF 8523255808 margin +1081335808,
end DF 8520462336 margin +1078542336,
HEAD a1ac6c99 at its freeze (carried below).

TMPIMAGE50 sibling:
`TMPIMAGE50-AUDIT.md` PRESENT at start+end snapshots (19309 B).
Tokens from TMPIMAGE50: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8523534336 margin +1081614336.

STATUS54 sibling:
`STATUS54-AUDIT.md` PRESENT at start+end snapshots (50870 B).
Tokens from STATUS54: live DF 8533143552 margin +1091223552.

`ASSETS58-AUDIT.md` PRESENT at start+end snapshots (19315 B).
`ASSETS57-AUDIT.md` PRESENT at start+end snapshots (18164 B).
`ASSETS56-AUDIT.md` PRESENT at start+end snapshots (16926 B).
`ASSETS55-AUDIT.md` PRESENT at start+end snapshots (16844 B).
`ASSETS54-AUDIT.md` PRESENT at start+end snapshots (19927 B).
`PUSH143-AUDIT.md` ABSENT at start+end snapshots.
`PUSH142-AUDIT.md` PRESENT at start+end snapshots (3808 B).
`PUSH141-AUDIT.md` PRESENT at start+end snapshots (3766 B).
`PUSH140-AUDIT.md` PRESENT at start+end snapshots (3617 B).
`PUSH139-AUDIT.md` PRESENT at start+end snapshots (3861 B).
`PUSH138-AUDIT.md` PRESENT at start+end snapshots (3868 B).
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS58 recorded HEAD a1ac6c99 at its
  start+end snapshots (token a1ac6c99, full
  a1ac6c99b64872cabd0f8de4dc9bfa31a1553161, parent 8544b4bd).
- Recorded start snapshot (`logs/phase-assets59-snapshot.log`):
  HEAD_SHORT a1ac6c9, token a1ac6c99, HEAD_FULL
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  parent
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  grandparent
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  great-grandparent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  subject
  `work: push141 record, status52, release43, health72, assets54, tmpimage45`.
- Recorded end snapshot (`logs/phase-assets59-snapshot-end.log`):
  HEAD_SHORT 4b9aa4e, token 4b9aa4e6, HEAD_FULL
  `4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26` (token 4b9aa4e6),
  parent
  `a1ac6c99b64872cabd0f8de4dc9bfa31a1553161` (token a1ac6c99),
  grandparent
  `8544b4bd45734b124bad122a0ddce7279c72b3f9` (token 8544b4bd),
  subject
  `work: push142 record, status53, release44, health73, assets55, tmpimage46`.
  HEAD changed during lane snapshots (a1ac6c99 start -> 4b9aa4e6 end):
  one commit landed between start and end snapshots (push142-record
  commit, attribution by subject + `git show --stat` bundle incl.
  `PUSH142-AUDIT.md`).
- HEAD actual: a1ac6c99 at start snapshot and 4b9aa4e6 at end snapshot —
  start full a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 verified above;
  end full 4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 verified above;
  briefed token a1ac6c99 is HEAD at start (token a1ac6c99,
  HEADshort-as-found token a1ac6c9), now parent at end;
  tokens 4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26, 4b9aa4e6, 4b9aa4e carried;
  `PUSH143-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH142-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE51-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS55-AUDIT.md` PRESENT at start snapshot /
  `STATUS55-AUDIT.md` PRESENT at end snapshot.
- PUSH143 may land note: HEAD moved once between start and end
  snapshots (a1ac6c99 -> 4b9aa4e6, push142-record subject);
  PUSH143 may land note — a PUSH143 bundle recording 4b9aa4e6 may land
  during/after this lane and advance HEAD beyond 4b9aa4e6. Live HEAD is
  printed snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (a1ac6c99, a1ac6c9,
  4b9aa4e6, 4b9aa4e, 8544b4bd, e3180cbc, 81c8971, 64d04a4d + full forms).
  PUSH142 may land note carried for continuity (landed as 4b9aa4e6 here).
  PUSH141 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets59.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8516841472`, ASSETS58 start
8520306688 delta -3465216 + arithmetic 8516841472-8520306688=-3465216,
ASSETS58 end 8520482816 delta -3641344 + arithmetic
8516841472-8520482816=-3641344,
gate 7441920000 + margin 1074921472 + arithmetic
8516841472-7441920000=1074921472 + PASS, end DF 8519208960 delta
+2367488 + arithmetic 8519208960-8516841472=2367488 + end margin
1077288960 + arithmetic 8519208960-7441920000=1077288960,
TMPIMAGE51 probe 8518135808 delta -1294336 + margin 1076215808,
STATUS55 live 8523255808 delta -6414336 + margin 1081335808,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, a1ac6c99b64872cabd0f8de4dc9bfa31a1553161 full
HEAD token + a1ac6c99 token + a1ac6c9 token +
4b9aa4e6db3279c5b8bb3e5cb08f52ed2a922e26 full end-HEAD token +
4b9aa4e6 token + 4b9aa4e token + 8544b4bd45734b124bad122a0ddce7279c72b3f9 full
parent token + 8544b4bd token + e3180cbc token +
PUSH143 may land note + PUSH142 may land note + PUSH141 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE51-AUDIT.md` PRESENT token,
`STATUS55-AUDIT.md` PRESENT token,
`TMPIMAGE50-AUDIT.md` PRESENT token,
`ASSETS58-AUDIT.md` PRESENT token,
`PUSH143-AUDIT.md` ABSENT token,
`PUSH142-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.570/18.074/16.574 +
16.551/18.056/16.555 + 16.534/18.038/16.538 + 16.526/18.030/16.530,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE51/STATUS55/
PUSH142/PUSH143 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets59-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets59/seed-audit.md`, df
  token flipped `DF_FREE 8516841472`->`DF_FREE 8516841473`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets59-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets59-harness-postclean.log`), seed FAIL
  (`logs/phase-assets59-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets59-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets59.py`,
`logs/phase-assets59-*.log`.
