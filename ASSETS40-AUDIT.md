# ASSETS40 audit — disk + out/ assets snapshot #40 (report only)

Lane ASSETS40. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets40/` (removed at end, verified absent).
Logs: `logs/phase-assets40-*.log`. Harness: `scripts/test-assets40.py`.

Sources read: `ASSETS39-AUDIT.md` (DF 9044590592→9044385792 start→end,
margin +1602670592 start / +1602465792 end, HEAD b8e4ece8 at its
snapshot, live 3e1bd6fa PUSH123/124-era at its post-snapshot note,
15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present
HOLD), `TMPIMAGE29-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane, 17885 B; HOLD crossings TODAY
2026-12-12 20:26/21:56 +02:00, conditional 1366644356 B, stale-0),
`STATUS42-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane, 58610 B; live DF 9041825792 margin +1599905792
at its snapshot, HEAD 3e1bd6fa at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets40-snapshot.log`, rc0, scratch
`tmp/phase-assets40/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets40-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets40-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:03:43+02:00 start,
2026-12-12T03:03:51+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS39; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets40-snapshot.log`):
DF_FREE 9040007168

Arithmetic: 9040007168-9044590592=-4583424
Arithmetic: 9040007168-9044385792=-4378624
Arithmetic: 9040007168-9055846400=-15839232
Arithmetic: 9040007168-9055375360=-15368192
Arithmetic: 9040007168-9041825792=-1818624
Arithmetic: 9040007168-9059377152=-19369984
Arithmetic: 9040007168-9041657856=-1650688
Arithmetic: 9040007168-9045127168=-5120000
Arithmetic: 9040007168-7441920000=1598087168
Arithmetic: 9038876672-9040007168=-1130496
Arithmetic: 9038876672-9044590592=-5713920
Arithmetic: 9038876672-9044385792=-5509120
Arithmetic: 9038876672-9041825792=-2949120
Arithmetic: 9038876672-9041657856=-2781184
Arithmetic: 9038876672-7441920000=1596956672
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS40 now (start snapshot) | 9040007168 | — |
| ASSETS39 start baseline | 9044590592 | -4583424 |
| ASSETS39 end baseline | 9044385792 | -4378624 |
| ASSETS38 start baseline | 9055846400 | -15839232 |
| ASSETS38 end baseline | 9055375360 | -15368192 |
| STATUS42 live baseline | 9041825792 | -1818624 |
| STATUS41 live baseline | 9059377152 | -19369984 |
| TMPIMAGE29 probe baseline | 9041657856 | -1650688 |
| TMPIMAGE28 probe baseline | 9045127168 | -5120000 |
| Build gate | 7441920000 | +1598087168 margin now |

Gate verdict: live free 9040007168 B ≥ 7441920000 B build gate — PASS,
margin +1598087168 B. Vs ASSETS39 start 9044590592: -4583424 B
(margin +1602670592 at its start); vs ASSETS39 end 9044385792:
-4378624 B (margin +1602465792 at its end); vs ASSETS38 start
9055846400: -15839232 B (margin +1613926400 at its start); vs
STATUS42 live 9041825792: -1818624 B (margin +1599905792 at its
snapshot); vs STATUS41 live 9059377152: -19369984 B (margin
+1617457152 at its snapshot).

Volatile note: start free is below ASSETS39 start 9044590592 by
4583424 B and below ASSETS39 end 9044385792 by 4378624 B; small
give-back band (numbers only, volatile, concurrent lanes; no
per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets40-snapshot-end.log`): DF_FREE
9038876672 (start→end -1130496 B, still PASS margin +1596956672 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets40-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS39 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS39 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS39 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE29/STATUS42 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS39).

Live names at start snapshot (exact, `logs/phase-assets40-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS39/STATUS42. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets40-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS39 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE29,
now (2026-12-12T03:03+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE29, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE28 probe those were 17.417/18.921/17.420h remaining;
at ASSETS39 lane they were 17.416/18.920/17.420h remaining;
at TMPIMAGE29 probe they were 17.396/18.900/17.400h remaining;
at this lane start 17.382/18.886/17.386h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE29 sibling (this lane — present at snapshots):
`TMPIMAGE29-AUDIT.md` PRESENT at start+end snapshots (17885 B,
snapshot log DOC token). Snapshot-or-absent stated; carried tokens
from TMPIMAGE29: HOLD reclaim 1366644356 B conditional total
(unchanged), crossings above, `STALE_CANDIDATE_COUNT 0` stale-0,
probe DF_FREE_LIVE 9041657856.

TMPIMAGE28 sibling:
`TMPIMAGE28-AUDIT.md` PRESENT at start+end snapshots (17807 B).

TMPIMAGE27 sibling:
`TMPIMAGE27-AUDIT.md` PRESENT at start+end snapshots (17547 B).

STATUS42 sibling (this lane — present at snapshots):
`STATUS42-AUDIT.md` PRESENT at start+end snapshots (58610 B,
snapshot log DOC token). Snapshot-or-absent stated; carried token:
live 9041825792 margin +1599905792 vs gate at its snapshot
(2026-12-12T03:01:58+02:00, HEAD 3e1bd6fa at its freeze).

STATUS41 sibling:
`STATUS41-AUDIT.md` PRESENT at start+end snapshots (52561 B).
STATUS41 disk token carried: 9059377152 live, margin +1617457152
vs gate at its snapshot (2026-12-12T02:58:12+02:00, HEAD 7e0be3d9
at its freeze).

`ASSETS39-AUDIT.md` PRESENT at start+end snapshots (18853 B).
`ASSETS38-AUDIT.md` PRESENT at start+end snapshots (18003 B).
`PUSH125-AUDIT.md` ABSENT at start+end snapshots.
`PUSH124-AUDIT.md` PRESENT at start+end snapshots (3641 B).
`PUSH123-AUDIT.md` PRESENT at start+end snapshots (3493 B).
`PUSH122-AUDIT.md` PRESENT at start+end snapshots (3504 B).
`PUSH121-AUDIT.md` PRESENT at start+end snapshots (3240 B).
`PUSH120-AUDIT.md` PRESENT at start+end snapshots (3808 B).
`PUSH119-AUDIT.md` PRESENT at start+end snapshots (3239 B).
`PUSH118-AUDIT.md` PRESENT at start+end snapshots (5826 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS39 recorded start `b8e4ece8`
  (token b8e4ece8), live 3e1bd6fa PUSH123/124-era at its
  post-snapshot note.
- Recorded start snapshot (`logs/phase-assets40-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 3e1bd6f, token 3e1bd6fa,
  HEAD_FULL
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce` (token 3e1bd6fa),
  parent
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (token b8e4ece8),
  grandparent
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (token 57fc992a),
  great-grandparent
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (token 7e0be3d9),
  also token d588535f + `d588535fab70649c2aecb8de506a7b6cf8a80d44`,
  token 7c05f151 + `7c05f151f2e9d278df7400ed230eb3ccae8faa78`,
  token 6623a28d + `6623a28dc3429570888c9027a68548c1d25acddb`,
  token 3d2d196c + `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`,
  token d70d53af + `d70d53af101727418b31ff8ac7774d4b31f17714`,
  subject
  `work: guide45 BISECT AP fold, push123 record, health59 clean, assets37, status40`.
  Attribution verified via log subject: subject contains
  `push123 record`, so 3e1bd6fa is the PUSH123 bundle (GUIDE45 fold
  landing in same commit); parent b8e4ece8 subject is push122
  record. HEAD advanced vs ASSETS39 snapshot (3e1bd6fa token as
  found; b8e4ece8 parent token).
- Recorded end snapshot (`logs/phase-assets40-snapshot-end.log`):
  HEAD_SHORT 3e1bd6f, HEAD_FULL
  `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`, parent
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (token b8e4ece8),
  subject as above.
- HEAD actual: 3e1bd6fa at start and end snapshots —
  verified 3e1bd6fa… full above;
  `PUSH124-AUDIT.md` PRESENT at snapshots (3641 B, bundle not yet HEAD);
  `PUSH125-AUDIT.md` ABSENT at snapshots;
  `TMPIMAGE29-AUDIT.md` PRESENT at snapshots and
  `STATUS42-AUDIT.md` PRESENT at snapshots.
  Post-snapshot live (harness run): HEAD `99f10af58291a209d548079b0be723a8c8e86e9a`
  (token 99f10af, PUSH124 bundle, subject contains `push124 record`) — landed
  during lane after end snapshot, snapshot tokens above unchanged.
- PUSH125 may land note: PUSH125 bundle may land during/after this lane
  and advance HEAD beyond 3e1bd6fa. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (d70d53af, 3d2d196c,
  6623a28d, 7c05f151, d588535f, 7e0be3d9, 57fc992a, b8e4ece8,
  3e1bd6fa + full forms).
  PUSH124 may land note + PUSH123 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets40.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9040007168`, ASSETS39 start
9044590592 delta -4583424 + arithmetic 9040007168-9044590592=-4583424,
ASSETS39 end 9044385792 delta -4378624 + arithmetic
9040007168-9044385792=-4378624,
ASSETS38 start 9055846400 delta -15839232 + arithmetic
9040007168-9055846400=-15839232,
STATUS42 live 9041825792 delta -1818624 + arithmetic
9040007168-9041825792=-1818624 + margin 1599905792,
STATUS41 live 9059377152 delta -19369984 + arithmetic
9040007168-9059377152=-19369984 + margin 1617457152,
TMPIMAGE29 probe 9041657856 delta -1650688 + arithmetic
9040007168-9041657856=-1650688,
gate 7441920000 + margin 1598087168 + arithmetic
9040007168-7441920000=1598087168 + PASS, end DF 9038876672 delta
-1130496 + arithmetic 9038876672-9040007168=-1130496 + end margin
1596956672 + arithmetic 9038876672-7441920000=1596956672,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 3e1bd6fa HEAD token +
3e1bd6fa3311565dfdea996cb86f5771c17e11ce HEAD full token +
b8e4ece8 parent token +
b8e4ece84c0993c56f4427569741788a10cbe5e0 parent full token +
57fc992a token + 7e0be3d9 token + d588535f token + 7c05f151 token +
6623a28d token + 3d2d196c token + d70d53af token +
PUSH125 may land note + PUSH124 may land note + PUSH123 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE29-AUDIT.md` PRESENT token, `TMPIMAGE28-AUDIT.md` PRESENT token,
`STATUS42-AUDIT.md` PRESENT token, `STATUS41-AUDIT.md` PRESENT token,
`ASSETS39-AUDIT.md` PRESENT token + `ASSETS38-AUDIT.md` PRESENT token,
`PUSH125-AUDIT.md` ABSENT token, `PUSH124-AUDIT.md` PRESENT token,
`PUSH123-AUDIT.md` PRESENT token, `PUSH122-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.417/18.921/17.420 + 17.416/18.920/17.420 +
17.396/18.900/17.400 + 17.382/18.886/17.386,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE29/STATUS42/
PUSH125/PUSH124 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets40-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets40/seed-audit.md`, df
  token flipped `DF_FREE 9040007168`->`DF_FREE 9040007169`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets40-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets40-harness-postclean.log`), seed FAIL
  (`logs/phase-assets40-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets40-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets40.py`,
`logs/phase-assets40-*.log`.
