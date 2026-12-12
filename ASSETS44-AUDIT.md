# ASSETS44 audit — disk + out/ assets snapshot #44 (report only)

Lane ASSETS44. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets44/` (removed at end, verified absent).
Logs: `logs/phase-assets44-*.log`. Harness: `scripts/test-assets44.py`.

Sources read: `ASSETS43-AUDIT.md` (DF 9020731392→9020936192,
margin +1578811392 start / +1579016192 end, HEAD 18c2c157
PUSH128 pending at its snapshot, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE33-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 18670 B; HOLD crossings TODAY
2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B, stale-0,
probe DF_FREE_LIVE 9017929728 at 2026-12-12T03:12:26+02:00),
`STATUS44-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 35904 B; live DF 9022808064 at
its snapshot 2026-12-12T03:10:38+02:00, end DF 9022689280,
HEAD 66d94f14 at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets44-snapshot.log`, rc0, scratch
`tmp/phase-assets44/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets44-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets44-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:12:57+02:00 start,
2026-12-12T03:13:02+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS43; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets44-snapshot.log`):
DF_FREE 9015201792

Arithmetic: 9015201792-9020731392=-5529600
Arithmetic: 9015201792-9020936192=-5734400
Arithmetic: 9015201792-9017929728=-2727936
Arithmetic: 9015201792-9020645376=-5443584
Arithmetic: 9015201792-9029259264=-14057472
Arithmetic: 9015201792-9035304960=-20103168
Arithmetic: 9015201792-9041657856=-26456064
Arithmetic: 9015201792-9022808064=-7606272
Arithmetic: 9015201792-9022689280=-7487488
Arithmetic: 9015201792-9029619712=-14417920
Arithmetic: 9015201792-9029537792=-14336000
Arithmetic: 9015201792-9041825792=-26624000
Arithmetic: 9015201792-9059377152=-44175360
Arithmetic: 9015201792-9031389184=-16187392
Arithmetic: 9015201792-9030287360=-15085568
Arithmetic: 9015201792-9031012352=-15810560
Arithmetic: 9015201792-9033625600=-18423808
Arithmetic: 9015201792-9040007168=-24805376
Arithmetic: 9015201792-9038876672=-23674880
Arithmetic: 9015201792-9044590592=-29388800
Arithmetic: 9015201792-9044385792=-29184000
Arithmetic: 9015201792-9055846400=-40644608
Arithmetic: 9015201792-7441920000=1573281792
Arithmetic: 9014599680-9015201792=-602112
Arithmetic: 9014599680-9020731392=-6131712
Arithmetic: 9014599680-9020936192=-6336512
Arithmetic: 9014599680-9017929728=-3330048
Arithmetic: 9014599680-7441920000=1572679680
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS44 now (start snapshot) | 9015201792 | — |
| ASSETS43 start baseline | 9020731392 | -5529600 |
| ASSETS43 end baseline | 9020936192 | -5734400 |
| TMPIMAGE33 probe baseline | 9017929728 | -2727936 |
| TMPIMAGE32 probe baseline | 9020645376 | -5443584 |
| TMPIMAGE31 probe baseline | 9029259264 | -14057472 |
| TMPIMAGE30 probe baseline | 9035304960 | -20103168 |
| TMPIMAGE29 probe baseline | 9041657856 | -26456064 |
| STATUS44 live baseline | 9022808064 | -7606272 |
| STATUS44 end baseline | 9022689280 | -7487488 |
| STATUS43 live baseline | 9029619712 | -14417920 |
| STATUS43 end baseline | 9029537792 | -14336000 |
| STATUS42 live baseline | 9041825792 | -26624000 |
| STATUS41 live baseline | 9059377152 | -44175360 |
| ASSETS42 start baseline | 9031389184 | -16187392 |
| ASSETS42 end baseline | 9030287360 | -15085568 |
| ASSETS41 start baseline | 9031012352 | -15810560 |
| ASSETS41 end baseline | 9033625600 | -18423808 |
| ASSETS40 start baseline | 9040007168 | -24805376 |
| ASSETS40 end baseline | 9038876672 | -23674880 |
| ASSETS39 start baseline | 9044590592 | -29388800 |
| ASSETS39 end baseline | 9044385792 | -29184000 |
| ASSETS38 start baseline | 9055846400 | -40644608 |
| Build gate | 7441920000 | +1573281792 margin now |

Gate verdict: live free 9015201792 B ≥ 7441920000 B build gate — PASS,
margin +1573281792 B. Vs ASSETS43 start 9020731392: -5529600 B
(margin +1578811392 at its start); vs ASSETS43 end 9020936192:
-5734400 B (margin +1579016192 at its end); vs TMPIMAGE33 probe
9017929728: -2727936 B (margin +1576009728 at its probe); vs
TMPIMAGE32 probe 9020645376: -5443584 B (margin +1578725376 at its
probe); vs TMPIMAGE31 probe 9029259264: -14057472 B (margin
+1587339264 at its probe); vs TMPIMAGE30 probe 9035304960: -20103168 B
(margin +1593384960 at its probe); vs STATUS44 live 9022808064: -7606272 B
(margin +1580888064 at its snapshot); vs STATUS44 end 9022689280:
-7487488 B (margin +1580769280 at its end); vs STATUS43 live
9029619712: -14417920 B (margin +1587699712 at its snapshot); vs
STATUS43 end 9029537792: -14336000 B (margin +1587617792 at its end); vs
STATUS42 live 9041825792: -26624000 B (margin +1599905792 at its
snapshot); vs STATUS41 live 9059377152: -44175360 B (margin
+1617457152 at its snapshot); vs ASSETS42 start 9031389184:
-16187392 B (margin +1589469184 at its start); vs ASSETS38 start
9055846400: -40644608 B (margin +1613926400 at its start).

Volatile note: start free is below ASSETS43 start 9020731392 by
5529600 B and below ASSETS43 end 9020936192 by 5734400 B; numbers
only, volatile, concurrent lanes; no per-lane attribution beyond
recorded snapshots.
End snapshot (`logs/phase-assets44-snapshot-end.log`): DF_FREE
9014599680 (start→end -602112 B, still PASS margin +1572679680 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets44-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS43 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS43 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS43 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE33/STATUS44 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS43).

Live names at start snapshot (exact, `logs/phase-assets44-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS43/STATUS44. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets44-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS43 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE33,
now (2026-12-12T03:12+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE33, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE29 probe those were 17.396/18.900/17.400h remaining;
at ASSETS40 lane they were 17.382/18.886/17.386h remaining;
at TMPIMAGE30 probe they were 17.357/18.861/17.361h remaining;
at ASSETS41 lane they were 17.331/18.835/17.335h remaining;
at TMPIMAGE31 probe they were 17.309/18.813/17.313h remaining;
at ASSETS42 lane they were 17.291/18.795/17.295h remaining;
at ASSETS43 lane they were 17.262/18.767/17.266h remaining;
at TMPIMAGE32 probe they were 17.262/18.766/17.266h remaining;
at TMPIMAGE33 probe they were 17.236/18.740/17.240h remaining;
at this lane start 17.228/18.732/17.232h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE33 sibling (this lane — present at snapshots):
`TMPIMAGE33-AUDIT.md` PRESENT at start+end snapshots (18670 B).
Tokens from TMPIMAGE33: HOLD reclaim 1366644356 B conditional
total (unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 9017929728 margin +1576009728 at
2026-12-12T03:12:26+02:00, hours 17.236/18.740/17.240 remaining.

TMPIMAGE32 sibling:
`TMPIMAGE32-AUDIT.md` PRESENT at start+end snapshots (18312 B).

TMPIMAGE31 sibling:
`TMPIMAGE31-AUDIT.md` PRESENT at start+end snapshots (17574 B).

TMPIMAGE30 sibling:
`TMPIMAGE30-AUDIT.md` PRESENT at start+end snapshots (17948 B).

TMPIMAGE29 sibling:
`TMPIMAGE29-AUDIT.md` PRESENT at start+end snapshots (17885 B).

STATUS44 sibling (this lane — present at snapshots;
was ABSENT at ASSETS43 snapshots):
`STATUS44-AUDIT.md` PRESENT at start+end snapshots (35904 B).
Tokens from STATUS44: live DF 9022808064 margin +1580888064,
end DF 9022689280 margin +1580769280, HEAD 66d94f14 at its
freeze (2026-12-12T03:10:38+02:00).

STATUS43 sibling:
`STATUS43-AUDIT.md` PRESENT at start+end snapshots (40773 B).
STATUS42 sibling:
`STATUS42-AUDIT.md` PRESENT at start+end snapshots (58610 B).
STATUS41 sibling:
`STATUS41-AUDIT.md` PRESENT at start+end snapshots (52561 B).

`ASSETS43-AUDIT.md` PRESENT at start+end snapshots (18167 B).
`ASSETS42-AUDIT.md` PRESENT at start+end snapshots (17018 B).
`ASSETS41-AUDIT.md` PRESENT at start+end snapshots (16331 B).
`ASSETS40-AUDIT.md` PRESENT at start+end snapshots (15518 B).
`ASSETS39-AUDIT.md` PRESENT at start+end snapshots (18853 B).
`PUSH129-AUDIT.md` ABSENT at start snapshot, `PUSH129-AUDIT.md` ABSENT at end snapshot.
`PUSH128-AUDIT.md` PRESENT at start+end snapshots (3628 B).
`PUSH127-AUDIT.md` PRESENT at start+end snapshots (3592 B).
`PUSH126-AUDIT.md` PRESENT at start+end snapshots (3686 B).
`PUSH125-AUDIT.md` PRESENT at start+end snapshots (3934 B).
`PUSH124-AUDIT.md` PRESENT at start+end snapshots (3641 B).
`PUSH123-AUDIT.md` PRESENT at start+end snapshots (3493 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS43 recorded `18c2c157`
  (token 18c2c157), PUSH128 pending at its snapshot.
- Recorded start snapshot (`logs/phase-assets44-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT ff56483, token ff56483,
  HEAD_FULL
  `ff56483d7290681bc24d6e169fa31a1ce10124b4` (token ff56483),
  parent
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (token 18c2c157),
  grandparent
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` (token 66d94f14),
  also tokens a74fa3aa + `a74fa3aac9b4ef19c61e4896070187029e179c22`,
  99f10af5 + `99f10af58291a209d548079b0be723a8c8e86e9a`,
  subject
  `work: push128 record, status43, release34, health61 clean, assets40/41`.
  Attribution verified via log subject: subject contains
  `push128 record`, so ff56483 is the PUSH128 bundle; parent
  18c2c157 subject is push127 record. HEAD advanced vs ASSETS43
  snapshot (18c2c157 token as found; ff56483 token actual).
- Recorded end snapshot (`logs/phase-assets44-snapshot-end.log`):
  HEAD_SHORT ff56483, HEAD_FULL
  `ff56483d7290681bc24d6e169fa31a1ce10124b4`, parent
  `18c2c157e88fc3a32bead2d06fbc8dc8801627df` (token 18c2c157),
  subject as above.
- HEAD actual: ff56483 at start and end snapshots —
  verified ff56483… full above;
  `PUSH129-AUDIT.md` ABSENT at start snapshot and
  `PUSH129-AUDIT.md` ABSENT at end snapshot (bundle not yet HEAD);
  `PUSH128-AUDIT.md` PRESENT at snapshots and in HEAD;
  `TMPIMAGE33-AUDIT.md` PRESENT at start snapshot and
  `STATUS44-AUDIT.md` PRESENT at start snapshot.
- PUSH129 may land note: PUSH129 bundle may land during/after this lane
  and advance HEAD beyond ff56483. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (99f10af5, a74fa3aa,
  66d94f14, 18c2c157, ff56483
  + full forms).
  PUSH128 may land note + PUSH127 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets44.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9015201792`, ASSETS43 start
9020731392 delta -5529600 + arithmetic 9015201792-9020731392=-5529600,
ASSETS43 end 9020936192 delta -5734400 + arithmetic
9015201792-9020936192=-5734400,
TMPIMAGE33 probe 9017929728 delta -2727936 + arithmetic
9015201792-9017929728=-2727936 + margin 1576009728,
TMPIMAGE32 probe 9020645376 delta -5443584 + arithmetic
9015201792-9020645376=-5443584 + margin 1578725376,
TMPIMAGE31 probe 9029259264 delta -14057472 + arithmetic
9015201792-9029259264=-14057472 + margin 1587339264,
STATUS44 live 9022808064 delta -7606272 + arithmetic
9015201792-9022808064=-7606272 + margin 1580888064,
STATUS44 end 9022689280 delta -7487488 + arithmetic
9015201792-9022689280=-7487488 + margin 1580769280,
STATUS43 live 9029619712 delta -14417920 + arithmetic
9015201792-9029619712=-14417920 + margin 1587699712,
STATUS42 live 9041825792 delta -26624000 + arithmetic
9015201792-9041825792=-26624000 + margin 1599905792,
STATUS41 live 9059377152 delta -44175360 + arithmetic
9015201792-9059377152=-44175360 + margin 1617457152,
ASSETS42 start 9031389184 delta -16187392 + arithmetic
9015201792-9031389184=-16187392,
ASSETS38 start 9055846400 delta -40644608 + arithmetic
9015201792-9055846400=-40644608,
gate 7441920000 + margin 1573281792 + arithmetic
9015201792-7441920000=1573281792 + PASS, end DF 9014599680 delta
-602112 + arithmetic 9014599680-9015201792=-602112 + end margin
1572679680 + arithmetic 9014599680-7441920000=1572679680,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 18c2c157 HEAD-parent token +
18c2c157e88fc3a32bead2d06fbc8dc8801627df full parent token +
ff56483 token + ff56483d7290681bc24d6e169fa31a1ce10124b4 full token +
66d94f14 grandparent token +
66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd grandparent full token +
a74fa3aa token + 99f10af5 token +
PUSH129 may land note + PUSH128 may land note + PUSH127 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE33-AUDIT.md` PRESENT token,
`TMPIMAGE32-AUDIT.md` PRESENT token,
`TMPIMAGE31-AUDIT.md` PRESENT token,
`TMPIMAGE30-AUDIT.md` PRESENT token,
`TMPIMAGE29-AUDIT.md` PRESENT token,
`STATUS44-AUDIT.md` PRESENT token,
`STATUS43-AUDIT.md` PRESENT token,
`STATUS42-AUDIT.md` PRESENT token, `STATUS41-AUDIT.md` PRESENT token,
`ASSETS43-AUDIT.md` PRESENT token + `ASSETS42-AUDIT.md` PRESENT token +
`ASSETS41-AUDIT.md` PRESENT token +
`ASSETS40-AUDIT.md` PRESENT token +
`ASSETS39-AUDIT.md` PRESENT token,
`PUSH129-AUDIT.md` ABSENT at start token +
`PUSH129-AUDIT.md` ABSENT at end token,
`PUSH128-AUDIT.md` PRESENT token,
`PUSH127-AUDIT.md` PRESENT token,
`PUSH126-AUDIT.md` PRESENT token,
`PUSH125-AUDIT.md` PRESENT token,
`PUSH124-AUDIT.md` PRESENT token, `PUSH123-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.396/18.900/17.400 + 17.382/18.886/17.386 +
17.357/18.861/17.361 + 17.331/18.835/17.335 + 17.309/18.813/17.313 +
17.291/18.795/17.295 + 17.262/18.767/17.266 + 17.262/18.766/17.266 +
17.236/18.740/17.240 + 17.228/18.732/17.232,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE33/STATUS44/
PUSH129/PUSH128 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets44-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets44/seed-audit.md`, df
  token flipped `DF_FREE 9015201792`->`DF_FREE 9015201793`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets44-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets44-harness-postclean.log`), seed FAIL
  (`logs/phase-assets44-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets44-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets44.py`,
`logs/phase-assets44-*.log`.
