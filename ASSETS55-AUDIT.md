# ASSETS55 audit — disk + out/ assets snapshot #55 (report only)

Lane ASSETS55. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets55/` (removed at end, verified absent).
Logs: `logs/phase-assets55-*.log`. Harness: `scripts/test-assets55.py`.

Sources read: `ASSETS54-AUDIT.md` (DF 8525123584 start / 8547790848 end,
margin +1083203584 start / +1105870848 end,
HEAD e3180cbc at its end snapshot, parent 81c8971,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD, PUSH140 absent then),
`TMPIMAGE47-AUDIT.md` sibling snapshot-or-absent (ABSENT at start
snapshot, PRESENT at end snapshot this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried),
`STATUS52-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets55-snapshot.log`, rc0, scratch
`tmp/phase-assets55/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets55-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets55-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:47:14+02:00 start,
2026-12-12T03:47:18+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS54; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets55-snapshot.log`):
DF_FREE 8545660928

Arithmetic: 8545660928-8525123584=20537344
Arithmetic: 8545660928-8547790848=-2129920
Arithmetic: 8545660928-8957648896=-411987968
Arithmetic: 8545660928-8957431808=-411770880
Arithmetic: 8545660928-8547127296=-1466368
Arithmetic: 8545660928-8546234368=-573440
Arithmetic: 8545660928-8548651008=-2990080
Arithmetic: 8545660928-8544321536=1339392
Arithmetic: 8545660928-8959873024=-414212096
Arithmetic: 8545660928-7441920000=1103740928
Arithmetic: 8543604736-8545660928=-2056192
Arithmetic: 8543604736-7441920000=1101684736
Arithmetic: 8543604736-8525123584=18481152
Arithmetic: 8543604736-8547790848=-4186112
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS55 now (start snapshot) | 8545660928 | — |
| ASSETS54 start baseline | 8525123584 | +20537344 |
| ASSETS54 end baseline | 8547790848 | -2129920 |
| ASSETS53 start baseline | 8957648896 | -411987968 |
| ASSETS53 end baseline | 8957431808 | -411770880 |
| STATUS52 start baseline | 8547127296 | -1466368 |
| STATUS52 end baseline | 8546234368 | -573440 |
| TMPIMAGE46 probe baseline | 8548651008 | -2990080 |
| TMPIMAGE47 probe baseline | 8544321536 | +1339392 |
| STATUS51 live baseline | 8959873024 | -414212096 |
| Build gate | 7441920000 | +1103740928 margin now |

Gate verdict: live free 8545660928 B ≥ 7441920000 B build gate — PASS,
margin +1103740928 B. Vs ASSETS54 start 8525123584: +20537344 B
(margin +1083203584 at its start); vs ASSETS54 end 8547790848:
-2129920 B (margin +1105870848 at its end); vs ASSETS53 start
8957648896: -411987968 B (margin +1515728896 at its start); vs
ASSETS53 end 8957431808: -411770880 B (margin +1515511808 at its end); vs
STATUS52 start 8547127296: -1466368 B (margin +1105207296 at its
snapshot); vs STATUS52 end 8546234368: -573440 B (margin +1104314368
at its snapshot); vs TMPIMAGE46 probe 8548651008: -2990080 B
(margin +1106731008 at its probe); vs TMPIMAGE47 probe 8544321536:
+1339392 B (margin +1102401536 at its probe); vs STATUS51 live
8959873024: -414212096 B (margin +1517953024 at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
ASSETS54 dip 8525123584->8547790848 vs ASSETS53 is same volatile band;
this lane sits in rebound band near ASSETS54 end.
Start→end within lane: 8545660928 -> 8543604736 -2056192 B, still PASS
margin +1101684736 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
this lane snapshots sit in same band — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets55-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS54 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS54 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS54 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE47/STATUS52 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS54).

Live names at start snapshot (exact, `logs/phase-assets55-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS54/STATUS52. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets55-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS54 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE47,
now (2026-12-12T03:47+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE47/ASSETS54, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At ASSETS54 lane start those were 16.698/18.202/16.702h remaining;
at TMPIMAGE46 probe 16.704/18.209/16.708h remaining;
at this lane start 16.656/18.161/16.660h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE47 sibling (this lane — absent at start, present at end):
`TMPIMAGE47-AUDIT.md` ABSENT at start snapshot and
`TMPIMAGE47-AUDIT.md` PRESENT at end snapshot (17991 B).
Tokens carried: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings TODAY 2026-12-12 20:26/21:56 +02:00 above,
`STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8544321536 margin +1102401536 at
2026-12-12T03:46:20+02:00.

TMPIMAGE46 sibling:
`TMPIMAGE46-AUDIT.md` PRESENT at start+end snapshots (17883 B).
Tokens from TMPIMAGE46: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 8548651008 margin +1106731008 at
2026-12-12T03:44:21+02:00.

STATUS52 sibling (this lane — present at recorded snapshots):
`STATUS52-AUDIT.md` PRESENT at start snapshot and
`STATUS52-AUDIT.md` PRESENT at end snapshot (45033 B).
Tokens from STATUS52: live DF 8547127296 margin +1105207296 at
2026-12-12T03:45:00+02:00, end DF 8546234368 margin +1104314368,
HEAD e3180cbc at its freeze (carried below).

STATUS51 sibling:
`STATUS51-AUDIT.md` PRESENT at start+end snapshots (45293 B).
Tokens from STATUS51: live DF 8959873024 margin +1517953024,
HEAD 81c8971 at its freeze (carried below).

`ASSETS54-AUDIT.md` PRESENT at start+end snapshots (19927 B).
`ASSETS53-AUDIT.md` PRESENT at start+end snapshots (17735 B).
`ASSETS52-AUDIT.md` PRESENT at start+end snapshots (17155 B).
`ASSETS51-AUDIT.md` PRESENT at start+end snapshots (19037 B).
`PUSH141-AUDIT.md` ABSENT at start+end snapshots.
`PUSH140-AUDIT.md` PRESENT at start+end snapshots (3617 B).
`PUSH139-AUDIT.md` PRESENT at start+end snapshots (3861 B).
`PUSH138-AUDIT.md` PRESENT at start+end snapshots (3868 B).
`PUSH137-AUDIT.md` PRESENT at start+end snapshots (3762 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS54 recorded HEAD e3180cbc at its end
  snapshot (token e3180cbc, full
  e3180cbcbdeb660c7423fb1886c77937876f5751, parent 81c8971).
- Recorded start snapshot (`logs/phase-assets55-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT e3180cb, token e3180cb,
  HEAD_FULL
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  parent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  grandparent
  `64d04a4d8df5554e151c28472936edb837608dfd` (token 64d04a4d),
  subject
  `work: push139 record, status50, release41, assets51/52, tmpimage43`.
  Attribution verified via log subject: subject contains
  `push139 record`, so e3180cbc is the push139-record commit;
  parent 81c8971 subject is
  `work: push138 record, status49, release40, health69/70, phoneready5 current`
  (token 81c8971, carried from ASSETS54), so HEAD unchanged vs
  ASSETS54 end snapshot (e3180cbc token then and now).
- Recorded end snapshot (`logs/phase-assets55-snapshot-end.log`):
  HEAD_SHORT e3180cb, token e3180cb, HEAD_FULL
  `e3180cbcbdeb660c7423fb1886c77937876f5751` (token e3180cbc),
  parent
  `81c8971ca81dbc9c36ba66bb6abccfe7f995abc1` (token 81c8971),
  grandparent
  `64d04a4d8df5554e151c28472936edb837608dfd` (token 64d04a4d),
  subject
  `work: push139 record, status50, release41, assets51/52, tmpimage43`.
  HEAD unchanged during lane snapshots (e3180cbc start -> e3180cbc end):
  no new commit landed between start and end snapshots.
- HEAD actual: e3180cbc at start snapshot and e3180cbc at end snapshot —
  verified e3180cbcbdeb660c7423fb1886c77937876f5751 full above at start
  and e3180cbcbdeb660c7423fb1886c77937876f5751 full above at end;
  briefed e3180cbcbdeb660c7423fb1886c77937876f5751 full verified as HEAD at start+end;
  `PUSH141-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH140-AUDIT.md` PRESENT at start snapshot and
  `PUSH140-AUDIT.md` PRESENT at end snapshot;
  `PUSH139-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE47-AUDIT.md` ABSENT at start snapshot /
  `TMPIMAGE47-AUDIT.md` PRESENT at end snapshot;
  `STATUS52-AUDIT.md` PRESENT at start snapshot /
  `STATUS52-AUDIT.md` PRESENT at end snapshot.
- PUSH141 may land note: no commit landed between start and end
  snapshots (HEAD e3180cbc at start+end snapshots, parent 81c8971);
  PUSH141 may land note — a PUSH141 bundle may land during/after this
  lane and advance HEAD beyond e3180cbc. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (e3180cbc, 81c8971,
  64d04a4d, d49afff7 +
  full forms, 64d04a4 + full form).
  PUSH140 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets55.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8545660928`, ASSETS54 start
8525123584 delta +20537344 + arithmetic 8545660928-8525123584=20537344,
ASSETS54 end 8547790848 delta -2129920 + arithmetic
8545660928-8547790848=-2129920,
ASSETS53 start 8957648896 delta -411987968 + arithmetic
8545660928-8957648896=-411987968,
STATUS52 start 8547127296 delta -1466368 + arithmetic
8545660928-8547127296=-1466368 + margin 1105207296,
STATUS52 end 8546234368 delta -573440 + arithmetic
8545660928-8546234368=-573440 + margin 1104314368,
TMPIMAGE46 probe 8548651008 delta -2990080 + arithmetic
8545660928-8548651008=-2990080 + margin 1106731008,
TMPIMAGE47 probe 8544321536 delta +1339392 + arithmetic
8545660928-8544321536=1339392 + margin 1102401536,
STATUS51 live 8959873024 delta -414212096 + arithmetic
8545660928-8959873024=-414212096 + margin 1517953024,
gate 7441920000 + margin 1103740928 + arithmetic
8545660928-7441920000=1103740928 + PASS, end DF 8543604736 delta
-2056192 + arithmetic 8543604736-8545660928=-2056192 + end margin
1101684736 + arithmetic 8543604736-7441920000=1101684736,
end vs ASSETS54 start arithmetic 8543604736-8525123584=18481152,
end vs ASSETS54 end arithmetic 8543604736-8547790848=-4186112,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, e3180cbcbdeb660c7423fb1886c77937876f5751 full
HEAD token + e3180cb token + e3180cbc token + 81c8971ca81dbc9c36ba66bb6abccfe7f995abc1 full
parent token + 81c8971 token + 64d04a4d token + 64d04a4 token +
64d04a4d8df5554e151c28472936edb837608dfd full grandparent token +
d49afff77607e5071d812178de04157ae1e52f20 full grandparent-carried token +
d49afff7 token +
PUSH141 may land note + PUSH140 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE47-AUDIT.md` ABSENT at start token,
`TMPIMAGE47-AUDIT.md` PRESENT at end token,
`TMPIMAGE46-AUDIT.md` PRESENT token,
`STATUS52-AUDIT.md` PRESENT at start token,
`STATUS52-AUDIT.md` PRESENT at end token,
`STATUS51-AUDIT.md` PRESENT token,
`ASSETS54-AUDIT.md` PRESENT token,
`ASSETS53-AUDIT.md` PRESENT token,
`ASSETS52-AUDIT.md` PRESENT token,
`ASSETS51-AUDIT.md` PRESENT token,
`PUSH141-AUDIT.md` ABSENT token,
`PUSH140-AUDIT.md` PRESENT token,
`PUSH139-AUDIT.md` PRESENT token,
`PUSH138-AUDIT.md` PRESENT token,
`PUSH137-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.698/18.202/16.702 +
16.704/18.209/16.708 + 16.656/18.161/16.660,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE47/STATUS52/
PUSH140/PUSH141 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets55-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets55/seed-audit.md`, df
  token flipped `DF_FREE 8545660928`->`DF_FREE 8545660929`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets55-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets55-harness-postclean.log`), seed FAIL
  (`logs/phase-assets55-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets55-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets55.py`,
`logs/phase-assets55-*.log`.
