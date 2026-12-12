# ASSETS42 audit — disk + out/ assets snapshot #42 (report only)

Lane ASSETS42. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets42/` (removed at end, verified absent).
Logs: `logs/phase-assets42-*.log`. Harness: `scripts/test-assets42.py`.

Sources read: `ASSETS41-AUDIT.md` (DF 9031012352→9033625600 rebound
start→end, margin +1589092352 start / +1591705600 end, HEAD 99f10af5
at its snapshot, live a74fa3aa PUSH126 at its post-snapshot note,
15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present
HOLD), `TMPIMAGE31-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 17574 B; HOLD crossings TODAY
2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B, stale-0,
probe DF 9029259264), `STATUS43-AUDIT.md` sibling snapshot-or-absent
(PRESENT at start+end snapshots this lane, 40773 B).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets42-snapshot.log`, rc0, scratch
`tmp/phase-assets42/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets42-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets42-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:09:08+02:00 start,
2026-12-12T03:09:11+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS41; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets42-snapshot.log`):
DF_FREE 9031389184

Arithmetic: 9031389184-9031012352=376832
Arithmetic: 9031389184-9033625600=-2236416
Arithmetic: 9031389184-9040007168=-8617984
Arithmetic: 9031389184-9038876672=-7487488
Arithmetic: 9031389184-9029259264=2129920
Arithmetic: 9031389184-9035304960=-3915776
Arithmetic: 9031389184-9041657856=-10268672
Arithmetic: 9031389184-9029619712=1769472
Arithmetic: 9031389184-9029537792=1851392
Arithmetic: 9031389184-9041825792=-10436608
Arithmetic: 9031389184-9059377152=-27987968
Arithmetic: 9031389184-9044590592=-13201408
Arithmetic: 9031389184-9044385792=-12996608
Arithmetic: 9031389184-9055846400=-24457216
Arithmetic: 9031389184-7441920000=1589469184
Arithmetic: 9030287360-9031389184=-1101824
Arithmetic: 9030287360-9031012352=-724992
Arithmetic: 9030287360-9033625600=-3338240
Arithmetic: 9030287360-9029259264=1028096
Arithmetic: 9030287360-7441920000=1588367360
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS42 now (start snapshot) | 9031389184 | — |
| ASSETS41 start baseline | 9031012352 | +376832 |
| ASSETS41 end baseline | 9033625600 | -2236416 |
| ASSETS40 start baseline | 9040007168 | -8617984 |
| ASSETS40 end baseline | 9038876672 | -7487488 |
| TMPIMAGE31 probe baseline | 9029259264 | +2129920 |
| TMPIMAGE30 probe baseline | 9035304960 | -3915776 |
| TMPIMAGE29 probe baseline | 9041657856 | -10268672 |
| STATUS43 live baseline | 9029619712 | +1769472 |
| STATUS43 end baseline | 9029537792 | +1851392 |
| STATUS42 live baseline | 9041825792 | -10436608 |
| STATUS41 live baseline | 9059377152 | -27987968 |
| ASSETS39 start baseline | 9044590592 | -13201408 |
| ASSETS39 end baseline | 9044385792 | -12996608 |
| ASSETS38 start baseline | 9055846400 | -24457216 |
| Build gate | 7441920000 | +1589469184 margin now |

Gate verdict: live free 9031389184 B ≥ 7441920000 B build gate — PASS,
margin +1589469184 B. Vs ASSETS41 start 9031012352: +376832 B
(margin +1589092352 at its start); vs ASSETS41 end 9033625600:
-2236416 B (margin +1591705600 at its end); vs ASSETS40 start
9040007168: -8617984 B (margin +1598087168 at its start); vs
TMPIMAGE31 probe 9029259264: +2129920 B (margin +1587339264 at its
probe); vs ASSETS39 start 9044590592: -13201408 B (margin +1602670592 at its start); vs TMPIMAGE30 probe 9035304960: -3915776 B (margin +1593384960
at its probe); vs ASSETS38 start 9055846400: -24457216 B (margin +1613926400
at its start); vs STATUS43 live 9029619712: +1769472 B (margin +1587699712
at its snapshot); vs STATUS42 live 9041825792: -10436608 B (margin +1599905792
at its snapshot); vs STATUS41 live 9059377152: -27987968 B (margin
+1617457152 at its snapshot).

Volatile note: start free is above ASSETS41 start 9031012352 by
376832 B and below ASSETS41 end 9033625600 by 2236416 B; numbers
only, volatile, concurrent lanes; no per-lane attribution beyond
recorded snapshots.
End snapshot (`logs/phase-assets42-snapshot-end.log`): DF_FREE
9030287360 (start→end -1101824 B, still PASS margin +1588367360 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets42-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS41 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS41 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS41 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE31/STATUS43 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS41).

Live names at start snapshot (exact, `logs/phase-assets42-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS41/STATUS43. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets42-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS41 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE31,
now (2026-12-12T03:09+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE31, not re-measured this lane).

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
at this lane start 17.291/18.795/17.295h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE31 sibling (this lane — present at snapshots):
`TMPIMAGE31-AUDIT.md` PRESENT at start+end snapshots (17574 B,
snapshot log DOC token). Snapshot-or-absent stated; carried tokens
from TMPIMAGE31: HOLD reclaim 1366644356 B conditional total
(unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 9029259264 margin +1587339264.

TMPIMAGE30 sibling:
`TMPIMAGE30-AUDIT.md` PRESENT at start+end snapshots (17948 B).

TMPIMAGE29 sibling:
`TMPIMAGE29-AUDIT.md` PRESENT at start+end snapshots (17885 B).

STATUS43 sibling (this lane — present at snapshots):
`STATUS43-AUDIT.md` PRESENT at start+end snapshots (40773 B).
Snapshot-or-absent stated; carried tokens from STATUS43: live
DF 9029619712 margin +1587699712, end DF 9029537792 margin +1587617792,
HEAD a74fa3aa at its freeze (2026-12-12T03:08:01+02:00).

STATUS42 sibling:
`STATUS42-AUDIT.md` PRESENT at start+end snapshots (58610 B).
STATUS42 disk token carried: 9041825792 live, margin +1599905792
vs gate at its snapshot (2026-12-12T03:01:58+02:00, HEAD 3e1bd6fa
at its freeze).

STATUS41 sibling:
`STATUS41-AUDIT.md` PRESENT at start+end snapshots (52561 B).
STATUS41 disk token carried: 9059377152 live, margin +1617457152
vs gate at its snapshot (2026-12-12T02:58:12+02:00, HEAD 7e0be3d9
at its freeze).

`ASSETS41-AUDIT.md` PRESENT at start+end snapshots (16331 B).
`ASSETS40-AUDIT.md` PRESENT at start+end snapshots (15518 B).
`ASSETS39-AUDIT.md` PRESENT at start+end snapshots (18853 B).
`PUSH127-AUDIT.md` ABSENT at start snapshot, `PUSH127-AUDIT.md` PRESENT at end snapshot (3592 B).
`PUSH126-AUDIT.md` PRESENT at start+end snapshots (3686 B).
`PUSH125-AUDIT.md` PRESENT at start+end snapshots (3934 B).
`PUSH124-AUDIT.md` PRESENT at start+end snapshots (3641 B).
`PUSH123-AUDIT.md` PRESENT at start+end snapshots (3493 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS41 recorded start `99f10af5`
  (token 99f10af5), live a74fa3aa PUSH126 at its post-snapshot note.
- Recorded start snapshot (`logs/phase-assets42-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 66d94f14, token 66d94f14,
  HEAD_FULL
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd` (token 66d94f14),
  parent
  `a74fa3aac9b4ef19c61e4896070187029e179c22` (token a74fa3aa),
  grandparent
  `99f10af58291a209d548079b0be723a8c8e86e9a` (token 99f10af5),
  also tokens 3e1bd6fa + `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`,
  b8e4ece8 + `b8e4ece84c0993c56f4427569741788a10cbe5e0`,
  57fc992a + `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`,
  7e0be3d9 + `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`,
  d588535f + `d588535fab70649c2aecb8de506a7b6cf8a80d44`,
  subject
  `work: push126 record, status41/42, release33, hangsynth37, assets39`.
  Attribution verified via log subject: subject contains
  `push126 record`, so 66d94f14 is the PUSH126 bundle; parent
  a74fa3aa subject is push125 record. HEAD advanced vs ASSETS41
  snapshot (66d94f14 token as found; a74fa3aa parent token).
- Recorded end snapshot (`logs/phase-assets42-snapshot-end.log`):
  HEAD_SHORT 66d94f14, HEAD_FULL
  `66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd`, parent
  `a74fa3aac9b4ef19c61e4896070187029e179c22` (token a74fa3aa),
  subject as above.
- HEAD actual: 66d94f14 at start and end snapshots —
  verified 66d94f14… full above;
  `PUSH127-AUDIT.md` ABSENT at start snapshot and
  `PUSH127-AUDIT.md` PRESENT at end snapshot (3592 B, bundle not yet HEAD);
  `PUSH126-AUDIT.md` PRESENT at snapshots and in HEAD;
  `TMPIMAGE31-AUDIT.md` PRESENT at snapshots and
  `STATUS43-AUDIT.md` PRESENT at snapshots.
- PUSH127 may land note: PUSH127 bundle may land during/after this lane
  and advance HEAD beyond 66d94f14. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (d588535f, 7e0be3d9,
  57fc992a, b8e4ece8, 3e1bd6fa, 99f10af5, a74fa3aa, 66d94f14
  + full forms).
  PUSH126 may land note + PUSH125 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets42.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9031389184`, ASSETS41 start
9031012352 delta +376832 + arithmetic 9031389184-9031012352=376832,
ASSETS41 end 9033625600 delta -2236416 + arithmetic
9031389184-9033625600=-2236416,
ASSETS40 start 9040007168 delta -8617984 + arithmetic
9031389184-9040007168=-8617984,
TMPIMAGE31 probe 9029259264 delta +2129920 + arithmetic
9031389184-9029259264=2129920 + margin 1587339264,
TMPIMAGE30 probe 9035304960 delta -3915776 + arithmetic
9031389184-9035304960=-3915776 + margin 1593384960,
STATUS43 live 9029619712 delta +1769472 + arithmetic
9031389184-9029619712=1769472 + margin 1587699712,
STATUS42 live 9041825792 delta -10436608 + arithmetic
9031389184-9041825792=-10436608 + margin 1599905792,
STATUS41 live 9059377152 delta -27987968 + arithmetic
9031389184-9059377152=-27987968 + margin 1617457152,
ASSETS40 end 9038876672 delta -7487488 + arithmetic
9031389184-9038876672=-7487488,
TMPIMAGE29 probe 9041657856 delta -10268672 + arithmetic
9031389184-9041657856=-10268672,
ASSETS39 start 9044590592 delta -13201408 + arithmetic
9031389184-9044590592=-13201408,
gate 7441920000 + margin 1589469184 + arithmetic
9031389184-7441920000=1589469184 + PASS, end DF 9030287360 delta
-1101824 + arithmetic 9030287360-9031389184=-1101824 + end margin
1588367360 + arithmetic 9030287360-7441920000=1588367360,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 66d94f14 HEAD token +
66d94f14dcb3d9d8533bd7d8d1f95c1981aa91fd HEAD full token +
a74fa3aa parent token +
a74fa3aac9b4ef19c61e4896070187029e179c22 parent full token +
99f10af5 token + 3e1bd6fa token + b8e4ece8 token + 57fc992a token +
7e0be3d9 token + d588535f token +
PUSH127 may land note + PUSH126 may land note + PUSH125 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE31-AUDIT.md` PRESENT token,
`TMPIMAGE30-AUDIT.md` PRESENT token,
`TMPIMAGE29-AUDIT.md` PRESENT token,
`STATUS43-AUDIT.md` PRESENT token,
`STATUS42-AUDIT.md` PRESENT token, `STATUS41-AUDIT.md` PRESENT token,
`ASSETS41-AUDIT.md` PRESENT token + `ASSETS40-AUDIT.md` PRESENT token +
`ASSETS39-AUDIT.md` PRESENT token,
`PUSH127-AUDIT.md` ABSENT at start token +
`PUSH127-AUDIT.md` PRESENT at end token,
`PUSH126-AUDIT.md` PRESENT token,
`PUSH125-AUDIT.md` PRESENT token,
`PUSH124-AUDIT.md` PRESENT token,
`PUSH123-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.396/18.900/17.400 + 17.382/18.886/17.386 +
17.357/18.861/17.361 + 17.331/18.835/17.335 + 17.309/18.813/17.313 +
17.291/18.795/17.295,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE31/STATUS43/
PUSH127/PUSH126 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets42-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets42/seed-audit.md`, df
  token flipped `DF_FREE 9031389184`->`DF_FREE 9031389185`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets42-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets42-harness-postclean.log`), seed FAIL
  (`logs/phase-assets42-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets42-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets42.py`,
`logs/phase-assets42-*.log`.
