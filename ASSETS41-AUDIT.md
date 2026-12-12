# ASSETS41 audit — disk + out/ assets snapshot #41 (report only)

Lane ASSETS41. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets41/` (removed at end, verified absent).
Logs: `logs/phase-assets41-*.log`. Harness: `scripts/test-assets41.py`.

Sources read: `ASSETS40-AUDIT.md` (DF 9040007168→9038876672 start→end,
margin +1598087168 start / +1596956672 end, HEAD 3e1bd6fa at its
snapshot, live 99f10af PUSH124 at its post-snapshot note,
15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present
HOLD), `TMPIMAGE30-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 17948 B; HOLD crossings TODAY
2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B, stale-0,
probe DF 9035304960), `STATUS43-AUDIT.md` sibling snapshot-or-absent
(ABSENT at start+end snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets41-snapshot.log`, rc0, scratch
`tmp/phase-assets41/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets41-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets41-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:06:45+02:00 start,
2026-12-12T03:06:48+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS40; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets41-snapshot.log`):
DF_FREE 9031012352

Arithmetic: 9031012352-9040007168=-8994816
Arithmetic: 9031012352-9038876672=-7864320
Arithmetic: 9031012352-9044590592=-13578240
Arithmetic: 9031012352-9044385792=-13373440
Arithmetic: 9031012352-9035304960=-4292608
Arithmetic: 9031012352-9041657856=-10645504
Arithmetic: 9031012352-9041825792=-10813440
Arithmetic: 9031012352-9059377152=-28364800
Arithmetic: 9031012352-9055846400=-24834048
Arithmetic: 9031012352-7441920000=1589092352
Arithmetic: 9033625600-9031012352=2613248
Arithmetic: 9033625600-9040007168=-6381568
Arithmetic: 9033625600-9038876672=-5251072
Arithmetic: 9033625600-9044590592=-10964992
Arithmetic: 9033625600-9044385792=-10760192
Arithmetic: 9033625600-9035304960=-1679360
Arithmetic: 9033625600-9041657856=-8032256
Arithmetic: 9033625600-9041825792=-8200192
Arithmetic: 9033625600-9059377152=-25751552
Arithmetic: 9033625600-9055846400=-22220800
Arithmetic: 9033625600-7441920000=1591705600
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS41 now (start snapshot) | 9031012352 | — |
| ASSETS40 start baseline | 9040007168 | -8994816 |
| ASSETS40 end baseline | 9038876672 | -7864320 |
| ASSETS39 start baseline | 9044590592 | -13578240 |
| ASSETS39 end baseline | 9044385792 | -13373440 |
| TMPIMAGE30 probe baseline | 9035304960 | -4292608 |
| TMPIMAGE29 probe baseline | 9041657856 | -10645504 |
| STATUS42 live baseline | 9041825792 | -10813440 |
| STATUS41 live baseline | 9059377152 | -28364800 |
| ASSETS38 start baseline | 9055846400 | -24834048 |
| Build gate | 7441920000 | +1589092352 margin now |

Gate verdict: live free 9031012352 B ≥ 7441920000 B build gate — PASS,
margin +1589092352 B. Vs ASSETS40 start 9040007168: -8994816 B
(margin +1598087168 at its start); vs ASSETS40 end 9038876672:
-7864320 B (margin +1596956672 at its end); vs ASSETS39 start
9044590592: -13578240 B (margin +1602670592 at its start); vs
TMPIMAGE30 probe 9035304960: -4292608 B (margin +1593384960 at its
probe); vs ASSETS38 start 9055846400: -24834048 B (margin +1613926400
at its start); vs STATUS42 live 9041825792: -10813440 B (margin +1599905792
at its snapshot); vs STATUS41 live 9059377152: -28364800 B (margin
+1617457152 at its snapshot).

Volatile note: start free is below ASSETS40 start 9040007168 by
8994816 B and below ASSETS40 end 9038876672 by 7864320 B; numbers
only, volatile, concurrent lanes; no per-lane attribution beyond
recorded snapshots.
End snapshot (`logs/phase-assets41-snapshot-end.log`): DF_FREE
9033625600 (start→end +2613248 B, still PASS margin +1591705600 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets41-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS40 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS40 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS40 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE30/STATUS43 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS40).

Live names at start snapshot (exact, `logs/phase-assets41-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS40/STATUS42. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets41-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS40 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE30,
now (2026-12-12T03:06+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE30, not re-measured this lane).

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
at this lane start 17.331/18.835/17.335h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE30 sibling (this lane — present at snapshots):
`TMPIMAGE30-AUDIT.md` PRESENT at start+end snapshots (17948 B,
snapshot log DOC token). Snapshot-or-absent stated; carried tokens
from TMPIMAGE30: HOLD reclaim 1366644356 B conditional total
(unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 9035304960 margin +1593384960.

TMPIMAGE29 sibling:
`TMPIMAGE29-AUDIT.md` PRESENT at start+end snapshots (17885 B).

TMPIMAGE28 sibling:
`TMPIMAGE28-AUDIT.md` PRESENT at start+end snapshots (17807 B).

STATUS43 sibling (this lane — absent at snapshots):
`STATUS43-AUDIT.md` ABSENT at start+end snapshots.
Snapshot-or-absent stated; no STATUS43 token carried (absent).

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

`ASSETS40-AUDIT.md` PRESENT at start+end snapshots (15518 B).
`ASSETS39-AUDIT.md` PRESENT at start+end snapshots (18853 B).
`PUSH125-AUDIT.md` PRESENT at start+end snapshots (3934 B).
`PUSH124-AUDIT.md` PRESENT at start+end snapshots (3641 B).
`PUSH123-AUDIT.md` PRESENT at start+end snapshots (3493 B).
`PUSH122-AUDIT.md` PRESENT at start+end snapshots (3504 B).
`PUSH121-AUDIT.md` PRESENT at start+end snapshots (3240 B).
`PUSH120-AUDIT.md` PRESENT at start+end snapshots (3808 B).
`PUSH119-AUDIT.md` PRESENT at start+end snapshots (3239 B).
`PUSH118-AUDIT.md` PRESENT at start+end snapshots (5826 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS40 recorded start `3e1bd6fa`
  (token 3e1bd6fa), live 99f10af PUSH124 at its post-snapshot note.
- Recorded start snapshot (`logs/phase-assets41-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 99f10af, token 99f10af,
  token 99f10af5, HEAD_FULL
  `99f10af58291a209d548079b0be723a8c8e86e9a` (token 99f10af),
  parent
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (token 3e1bd6fa),
  grandparent
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (token b8e4ece8),
  also tokens 57fc992a + `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9`,
  7e0be3d9 + `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`,
  d588535f + `d588535fab70649c2aecb8de506a7b6cf8a80d44`,
  7c05f151 + `7c05f151f2e9d278df7400ed230eb3ccae8faa78`,
  6623a28d + `6623a28dc3429570888c9027a68548c1d25acddb`,
  3d2d196c + `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`,
  d70d53af + `d70d53af101727418b31ff8ac7774d4b31f17714`,
  subject
  `work: push124 record, shafix52 bisectproto guard, status41, hangsynth35/36, release31`.
  Attribution verified via log subject: subject contains
  `push124 record`, so 99f10af is the PUSH124 bundle; parent
  3e1bd6fa subject is push123 record. HEAD advanced vs ASSETS40
  snapshot (99f10af token as found; 3e1bd6fa parent token).
- Recorded end snapshot (`logs/phase-assets41-snapshot-end.log`):
  HEAD_SHORT 99f10af, HEAD_FULL
  `99f10af58291a209d548079b0be723a8c8e86e9a`, parent
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (token 3e1bd6fa),
  subject as above.
- HEAD actual: 99f10af at start and end snapshots —
  verified 99f10af… full above;
  `PUSH125-AUDIT.md` PRESENT at snapshots (3934 B, bundle not yet HEAD);
  `PUSH124-AUDIT.md` PRESENT at snapshots and in HEAD;
  `TMPIMAGE30-AUDIT.md` PRESENT at snapshots and
  `STATUS43-AUDIT.md` ABSENT at snapshots.
  Post-snapshot live (harness-prep check): HEAD `a74fa3aac9b4ef19c61e4896070187029e179c22`
  (token a74fa3aa, PUSH125 bundle, subject contains `push125 record`) — landed
  during lane after end snapshot, snapshot tokens above unchanged.
- PUSH125 may land note: PUSH125 bundle may land during/after this lane
  and advance HEAD beyond 99f10af. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (d70d53af, 3d2d196c,
  6623a28d, 7c05f151, d588535f, 7e0be3d9, 57fc992a, b8e4ece8,
  3e1bd6fa, 99f10af + full forms).
  PUSH124 may land note + PUSH123 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets41.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9031012352`, ASSETS40 start
9040007168 delta -8994816 + arithmetic 9031012352-9040007168=-8994816,
ASSETS40 end 9038876672 delta -7864320 + arithmetic
9031012352-9038876672=-7864320,
ASSETS39 start 9044590592 delta -13578240 + arithmetic
9031012352-9044590592=-13578240,
TMPIMAGE30 probe 9035304960 delta -4292608 + arithmetic
9031012352-9035304960=-4292608 + margin 1593384960,
TMPIMAGE29 probe 9041657856 delta -10645504 + arithmetic
9031012352-9041657856=-10645504,
STATUS42 live 9041825792 delta -10813440 + arithmetic
9031012352-9041825792=-10813440 + margin 1599905792,
STATUS41 live 9059377152 delta -28364800 + arithmetic
9031012352-9059377152=-28364800 + margin 1617457152,
ASSETS38 start 9055846400 delta -24834048 + arithmetic
9031012352-9055846400=-24834048,
gate 7441920000 + margin 1589092352 + arithmetic
9031012352-7441920000=1589092352 + PASS, end DF 9033625600 delta
+2613248 + arithmetic 9033625600-9031012352=2613248 + end margin
1591705600 + arithmetic 9033625600-7441920000=1591705600,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 99f10af HEAD token +
99f10af58291a209d548079b0be723a8c8e86e9a HEAD full token +
3e1bd6fa parent token +
3e1bd6fa3311565dfdea996cb86f5771c17e11ce parent full token +
b8e4ece8 token + 57fc992a token + 7e0be3d9 token + d588535f token + 7c05f151 token +
6623a28d token + 3d2d196c token + d70d53af token + a74fa3aa post-snapshot token +
PUSH125 may land note + PUSH124 may land note + PUSH123 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE30-AUDIT.md` PRESENT token, `TMPIMAGE29-AUDIT.md` PRESENT token,
`TMPIMAGE28-AUDIT.md` PRESENT token,
`STATUS43-AUDIT.md` ABSENT token,
`STATUS42-AUDIT.md` PRESENT token, `STATUS41-AUDIT.md` PRESENT token,
`ASSETS40-AUDIT.md` PRESENT token + `ASSETS39-AUDIT.md` PRESENT token,
`PUSH125-AUDIT.md` PRESENT token,
`PUSH124-AUDIT.md` PRESENT token,
`PUSH123-AUDIT.md` PRESENT token, `PUSH122-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.396/18.900/17.400 + 17.382/18.886/17.386 +
17.357/18.861/17.361 + 17.331/18.835/17.335,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE30/STATUS43/
PUSH125/PUSH124 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets41-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets41/seed-audit.md`, df
  token flipped `DF_FREE 9031012352`->`DF_FREE 9031012353`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets41-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets41-harness-postclean.log`), seed FAIL
  (`logs/phase-assets41-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets41-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets41.py`,
`logs/phase-assets41-*.log`.
