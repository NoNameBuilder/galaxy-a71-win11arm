# ASSETS35 audit — disk + out/ assets snapshot #35 (report only)

Lane ASSETS35. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets35/` (removed at end, verified absent).
Logs: `logs/phase-assets35-*.log`. Harness: `scripts/test-assets35.py`.

Sources read: `ASSETS34-AUDIT.md` (DF 8778539008→8777629696 start→end,
margin +1336619008 start / +1335709696 end, HEAD 3d2d196 PUSH117 bundle
at its snapshot, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE23-AUDIT.md` sibling snapshot-or-absent (ABSENT this lane;
HOLD crossings TODAY 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00 pack10
carried below; 20:26/21:56 +02:00 short form),
`STATUS38-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane;
see §3).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets35-snapshot.log`, rc0, scratch
`tmp/phase-assets35/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets35-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets35-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T02:52:52+02:00 start,
2026-12-12T02:52:56+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS34; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets35-snapshot.log`):
DF_FREE 8766464000

Arithmetic: 8766464000-8778539008=-12075008
Arithmetic: 8766464000-8777629696=-11165696
Arithmetic: 8766464000-8775995392=-9531392
Arithmetic: 8766464000-8775974912=-9510912
Arithmetic: 8766464000-8777355264=-10891264
Arithmetic: 8766464000-8786837504=-20373504
Arithmetic: 8766464000-8794652672=-28188672
Arithmetic: 8766464000-8488845312=277618688
Arithmetic: 8766464000-7441920000=1324544000
Arithmetic: 8766185472-8766464000=-278528
Arithmetic: 8766185472-8778539008=-12353536
Arithmetic: 8766185472-8777629696=-11444224
Arithmetic: 8766185472-8775995392=-9809920
Arithmetic: 8766185472-7441920000=1324265472
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS35 now (start snapshot) | 8766464000 | — |
| ASSETS34 start baseline | 8778539008 | -12075008 |
| ASSETS34 end baseline | 8777629696 | -11165696 |
| STATUS38 start baseline | 8775995392 | -9531392 |
| STATUS38 end baseline | 8775974912 | -9510912 |
| STATUS37 baseline | 8777355264 | -10891264 |
| STATUS36 baseline | 8786837504 | -20373504 |
| STATUS35 baseline | 8794652672 | -28188672 |
| STATUS34 baseline | 8488845312 | +277618688 |
| Build gate | 7441920000 | +1324544000 margin now |

Gate verdict: live free 8766464000 B ≥ 7441920000 B build gate — PASS,
margin +1324544000 B. Vs ASSETS34 start 8778539008: -12075008 B;
vs ASSETS34 end 8777629696: -11165696 B (margin +1335709696 at its
end snapshot); vs STATUS38 start 8775995392: -9531392 B (margin
+1334075392 at its snapshot); vs STATUS38 end 8775974912: -9510912 B
(margin +1334054912 at its snapshot); vs STATUS37 8777355264:
-10891264 B (margin +1335435264 at its snapshot); vs STATUS36
8786837504: -20373504 B (margin +1344917504 at its snapshot);
vs STATUS35 8794652672: -28188672 B (margin +1352732672 at its
snapshot); vs STATUS34 8488845312: +277618688 B (margin +1046925312
at its snapshot).

Volatile note: start free is below ASSETS34 start 8778539008 by
12075008 B and below STATUS38 start 8775995392 by 9531392 B;
end free is below ASSETS34 start by 12353536 B and below STATUS38
start by 9809920 B (numbers only, volatile band, concurrent lanes
continuing volatile pattern; no per-lane attribution beyond recorded
snapshots).
End snapshot (`logs/phase-assets35-snapshot-end.log`): DF_FREE
8766185472 (start→end -278528 B, still PASS margin +1324265472 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets35-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS34 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS34 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS34 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE23/STATUS38 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS34).

Live names at start snapshot (exact, `logs/phase-assets35-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS34/STATUS38. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets35-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS34 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE22,
now (2026-12-12T02:52+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE22, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE17 probe those were 17.780h / 19.284h / 17.784h future;
at ASSETS29 lane they were 17.794h / 19.298h / 17.798h future;
at TMPIMAGE16 probe they were 17.814h / 19.318h / 17.818h future;
at ASSETS30 lane they were 17.746h / 19.250h / 17.750h future;
at ASSETS31 lane they were 17.717h / 19.221h / 17.720h future;
at TMPIMAGE19 probe they were 17.718h / 19.222h / 17.722h future;
at ASSETS32 lane they were 17.692h / 19.196h / 17.696h future;
at ASSETS33 lane they were 17.649h / 19.153h / 17.653h future;
at ASSETS34 lane they were 17.612h / 19.117h / 17.616h future;
at this lane start 17.562h / 19.067h / 17.566h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE23 sibling (snapshot-or-absent, this lane — absent):
`TMPIMAGE23-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; may land during/after this lane — see §4).
Carried tokens: HOLD reclaim 1366644356 B conditional total from
TMPIMAGE22, crossings above TODAY 2026-12-12 20:26/21:56 +02:00.

TMPIMAGE22 sibling:
`TMPIMAGE22-AUDIT.md` PRESENT at start+end snapshots (16864 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above.

TMPIMAGE21 sibling:
`TMPIMAGE21-AUDIT.md` PRESENT at start+end snapshots (16587 B).
Carried tokens: HOLD reclaim 1366644356 B conditional total,
crossings above.

TMPIMAGE20 sibling:
`TMPIMAGE20-AUDIT.md` PRESENT at start+end snapshots (16676 B).
Carried tokens: HOLD reclaim 1366644356 B conditional total,
crossings above.

TMPIMAGE19 sibling:
`TMPIMAGE19-AUDIT.md` PRESENT at start+end snapshots (16232 B).
Carried tokens: HOLD reclaim 1366644356 B conditional total,
crossings above, hours 17.718/19.222/17.722 at its probe,
`STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE18 sibling:
`TMPIMAGE18-AUDIT.md` PRESENT at start+end snapshots (16354 B).

TMPIMAGE17 sibling:
`TMPIMAGE17-AUDIT.md` PRESENT at start+end snapshots (16210 B).

TMPIMAGE16 sibling:
`TMPIMAGE16-AUDIT.md` PRESENT at start+end snapshots (15121 B).

STATUS38 sibling (this lane — present):
`STATUS38-AUDIT.md` PRESENT at start+end snapshots (44125 B,
snapshot log DOC token).
STATUS38 disk token carried: 8775995392 start / 8775974912 end
(margin +1334075392 / +1334054912 vs gate at its snapshot, HEAD
3d2d196 at its freeze). No STATUS38 re-census this lane beyond
listing/stat/readlink tokens above.

STATUS37 sibling:
`STATUS37-AUDIT.md` PRESENT at start+end snapshots (43151 B).
STATUS37 disk token carried: 8777355264 (margin +1335435264 vs gate at
its snapshot, HEAD d70d53af at its freeze).
STATUS36 sibling:
`STATUS36-AUDIT.md` PRESENT at start+end snapshots (41305 B).
STATUS36 disk token carried: 8786837504 (margin +1344917504 vs gate at
its snapshot, HEAD 77aab120 at its freeze).
STATUS35 sibling:
`STATUS35-AUDIT.md` PRESENT at start+end snapshots (36865 B).
STATUS35 disk token carried: 8794652672 (margin +1352732672 vs gate at
its snapshot, HEAD 8985352 at its freeze).
STATUS34 sibling:
`STATUS34-AUDIT.md` PRESENT at start+end snapshots (39606 B).
Its disk token carried: 8488845312 (margin +1046925312 vs gate at its snapshot).
STATUS33 sibling:
`STATUS33-AUDIT.md` PRESENT at start+end snapshots (35978 B).
`ASSETS34-AUDIT.md` PRESENT at start+end snapshots (20302 B).
`ASSETS33-AUDIT.md` PRESENT at start+end snapshots (18823 B).
`ASSETS32-AUDIT.md` PRESENT at start+end snapshots (20189 B).
`ASSETS31-AUDIT.md` PRESENT at start+end snapshots (19054 B).
`ASSETS30-AUDIT.md` PRESENT at start+end snapshots (17885 B).
`ASSETS29-AUDIT.md` PRESENT at start+end snapshots (18089 B).
`ASSETS28-AUDIT.md` PRESENT at start+end snapshots (20371 B).
`STATUS32-AUDIT.md` PRESENT at start+end snapshots (34982 B).
`STATUS31-AUDIT.md` PRESENT at start+end snapshots (35427 B).
`STATUS30-AUDIT.md` PRESENT at start+end snapshots (31524 B).
`STATUS29-AUDIT.md` PRESENT at start+end snapshots (42577 B).
`STATUS28-AUDIT.md` PRESENT at start+end snapshots (35132 B).
`STATUS27-AUDIT.md` PRESENT at start+end snapshots (34483 B).
`STATUS26-AUDIT.md` PRESENT at start+end snapshots (32013 B).
`TMPIMAGE15-AUDIT.md` PRESENT at start+end snapshots (15451 B).
`TMPIMAGE14-AUDIT.md` PRESENT at start+end snapshots (15282 B).
`TMPIMAGE13-AUDIT.md` PRESENT at start+end snapshots (15224 B).
`TMPIMAGE12-AUDIT.md` PRESENT at start+end snapshots (15546 B).
`TMPIMAGE11-AUDIT.md` PRESENT at start+end snapshots (15724 B).
`TMPIMAGE10-AUDIT.md` PRESENT at start+end snapshots (14699 B).
`PUSH118-AUDIT.md` PRESENT at start+end snapshots (5826 B,
snapshot log DOC token; HEAD actual 6623a28 — see §4).
`PUSH117-AUDIT.md` PRESENT at start+end snapshots (6258 B).
`PUSH116-AUDIT.md` PRESENT at start+end snapshots (6243 B).
`PUSH115-AUDIT.md` PRESENT at start+end snapshots (6310 B).
`PUSH114-AUDIT.md` PRESENT at start+end snapshots (6630 B).
`PUSH113-AUDIT.md` PRESENT at start+end snapshots (6639 B).
`PUSH112-AUDIT.md` PRESENT at start+end snapshots (6500 B).
`PUSH111-AUDIT.md` PRESENT at start+end snapshots (6275 B).
`PUSH110-AUDIT.md` PRESENT at start+end snapshots (5932 B).
`PUSH109-AUDIT.md` PRESENT at start+end snapshots (6038 B).
`PUSH108-AUDIT.md` PRESENT at start+end snapshots (6028 B).
`PUSH107-AUDIT.md` PRESENT at start+end snapshots (6085 B).
`PUSH106-AUDIT.md` PRESENT at start+end snapshots (6421 B).
`PUSH105-AUDIT.md` PRESENT at start+end snapshots (5906 B).
`PUSH104-AUDIT.md` PRESENT at start+end snapshots (6267 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS34 recorded `3d2d196`
  (token 3d2d196c; `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` full,
  short 3d2d196), snapshot live 6623a28 PUSH118 bundle.
- Recorded start snapshot (`logs/phase-assets35-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 6623a28, HEAD_FULL
  `6623a28dc3429570888c9027a68548c1d25acddb` (token 6623a28),
  parent
  `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` (token 3d2d196c,
  token 3d2d196, token 3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263),
  grandparent
  `d70d53af101727418b31ff8ac7774d4b31f17714` (token d70d53af,
  token d70d53a, token d70d53af101727418b31ff8ac7774d4b31f17714),
  great-grandparent
  `77aab12020539101096e68872dcdd302ceebc2d6` (token 77aab120,
  token 77aab12, token 77aab12020539101096e68872dcdd302ceebc2d6),
  also token 8985352 + `89853522153b77d73100e099cfa066f9b43da329`
  + token 89853522, token 379080ff + 379080f +
  `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`, token b6042383 +
  2bc972ca + `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`,
  subject
  `work: push117 record, status36, shafix50 hangsynth30 fix, health52 race noted, assets31, tmpimage19`.
  HEAD advanced vs ASSETS34 snapshot (6623a28 token as found;
  3d2d196c parent token).
- Recorded end snapshot (`logs/phase-assets35-snapshot-end.log`):
  HEAD_SHORT 6623a28, HEAD_FULL
  `6623a28dc3429570888c9027a68548c1d25acddb`, parent
  `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` (token 3d2d196c),
  subject as above.
- HEAD actual: 6623a28 at start and end snapshots —
  verified 6623a28… full above;
  `PUSH118-AUDIT.md` itself PRESENT at snapshots, while
  `TMPIMAGE23-AUDIT.md` ABSENT at snapshots and
  `STATUS38-AUDIT.md` PRESENT at snapshots.
- PUSH119 may land note: PUSH119 may land during/after this lane
  and advance HEAD beyond 6623a28. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens 379080ff + 379080f +
  379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 +
  8985352 + 89853522 + 89853522153b77d73100e099cfa066f9b43da329 +
  77aab12 + 77aab120 + 77aab12020539101096e68872dcdd302ceebc2d6 +
  d70d53a + d70d53af + d70d53af101727418b31ff8ac7774d4b31f17714 +
  3d2d196 + 3d2d196c + 3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263 +
  2bc972ca + 2bc972ca1fc2d0df02424020ba29d56ebafee0e0 +
  b6042383 + 6623a28 + 6623a28dc3429570888c9027a68548c1d25acddb
  carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond 6623a28
  if PUSH119 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (TMPIMAGE23-AUDIT.md ABSENT, STATUS38-AUDIT.md PRESENT at
  snapshots); live HEAD printed, not hard-asserted.
  PUSH118 may land note + PUSH117 may land note + PUSH116 may land note
  + PUSH115 may land note + PUSH114 may land note + PUSH113 may land
  note + PUSH112 may land note + PUSH111 may land note + PUSH110 may
  land note + PUSH109 may land note + PUSH108 may land note carried
  for continuity.

## Harness / seed / cleanup

`scripts/test-assets35.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8766464000`, ASSETS34 start
8778539008 delta -12075008 + arithmetic 8766464000-8778539008=-12075008,
ASSETS34 end 8777629696 delta -11165696 + arithmetic
8766464000-8777629696=-11165696,
STATUS38 start 8775995392 delta -9531392 + arithmetic
8766464000-8775995392=-9531392 + margin 1334075392,
STATUS38 end 8775974912 delta -9510912 + arithmetic
8766464000-8775974912=-9510912 + margin 1334054912,
STATUS37 8777355264 delta -10891264 + arithmetic
8766464000-8777355264=-10891264 + margin 1335435264,
STATUS36 8786837504 delta -20373504 + arithmetic
8766464000-8786837504=-20373504 + margin 1344917504,
STATUS35 8794652672 delta -28188672 + arithmetic
8766464000-8794652672=-28188672 + margin 1352732672,
STATUS34 8488845312 delta +277618688 + arithmetic
8766464000-8488845312=277618688 + margin 1046925312,
gate 7441920000 + margin 1324544000 + gate arithmetic
8766464000-7441920000=1324544000 + PASS, end DF 8766185472 delta
-278528 + arithmetic 8766185472-8766464000=-278528 + end margin
1324265472 + arithmetic 8766185472-7441920000=1324265472 + end vs
ASSETS34 start -12353536 + arithmetic 8766185472-8778539008=-12353536 +
end vs ASSETS34 end -11444224 + arithmetic 8766185472-8777629696=-11444224,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 6623a28 HEAD token +
6623a28dc3429570888c9027a68548c1d25acddb HEAD full token +
3d2d196c parent token +
3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263 parent full token +
d70d53af token + 77aab120 token + 89853522 token + 379080ff token +
2bc972ca token + b6042383 token +
PUSH108 may land note + PUSH109 may land note + PUSH110 may land note
+ PUSH111 may land note + PUSH112 may land note + PUSH113 may land note
+ PUSH114 may land note + PUSH115 may land note + PUSH116 may land note
+ PUSH117 may land note + PUSH118 may land note + PUSH119 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE23-AUDIT.md` ABSENT token, `TMPIMAGE22-AUDIT.md` PRESENT token,
`STATUS38-AUDIT.md` PRESENT token,
`STATUS37-AUDIT.md` PRESENT token,
`STATUS36-AUDIT.md` PRESENT token,
`STATUS35-AUDIT.md` PRESENT token,
`STATUS34-AUDIT.md` PRESENT token + `STATUS33-AUDIT.md` PRESENT token
+ `TMPIMAGE21-AUDIT.md` PRESENT token + `TMPIMAGE20-AUDIT.md` PRESENT token + `TMPIMAGE19-AUDIT.md` PRESENT token + `TMPIMAGE18-AUDIT.md` PRESENT token
+ `TMPIMAGE17-AUDIT.md` PRESENT token + `TMPIMAGE16-AUDIT.md` PRESENT token
+ `TMPIMAGE15-AUDIT.md` PRESENT token + `STATUS32-AUDIT.md` PRESENT token
+ `TMPIMAGE14-AUDIT.md` PRESENT token + `TMPIMAGE13-AUDIT.md` PRESENT token
+ 1366644356 HOLD reclaim token +
crossings + hours 17.780/19.284/17.784 + 17.794/19.298/17.798 +
17.814/19.318/17.818 + 17.746/19.250/17.750 + 17.717/19.221/17.720 +
17.718/19.222/17.722 + 17.692/19.196/17.696 + 17.649/19.153/17.653 +
17.612/19.117/17.616 + 17.562/19.067/17.566,
STALE_CANDIDATE_COUNT 0 stale-0 token,
`STATUS31-AUDIT.md` PRESENT token, `STATUS30-AUDIT.md` PRESENT token,
`STATUS29-AUDIT.md` PRESENT token, `STATUS28-AUDIT.md` PRESENT token,
`STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS34-AUDIT.md` PRESENT token, `ASSETS33-AUDIT.md` PRESENT token, `ASSETS32-AUDIT.md` PRESENT token, `ASSETS31-AUDIT.md` PRESENT token, `ASSETS30-AUDIT.md` PRESENT token, `ASSETS29-AUDIT.md` PRESENT token, `ASSETS28-AUDIT.md` PRESENT token,
`TMPIMAGE12-AUDIT.md` PRESENT token, `TMPIMAGE11-AUDIT.md` PRESENT token,
`TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH118-AUDIT.md` PRESENT token, `PUSH117-AUDIT.md` PRESENT token, `PUSH116-AUDIT.md` PRESENT token, `PUSH115-AUDIT.md` PRESENT token, `PUSH114-AUDIT.md` PRESENT token, `PUSH113-AUDIT.md` PRESENT token,
`PUSH112-AUDIT.md` PRESENT token,
`PUSH111-AUDIT.md` PRESENT token, `PUSH110-AUDIT.md` PRESENT token,
`PUSH109-AUDIT.md` PRESENT token, `PUSH108-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` PRESENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE23/STATUS38/
STATUS37/PUSH118/PUSH117 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets35-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets35/seed-audit.md`, df
  token flipped `DF_FREE 8766464000`->`DF_FREE 8766464001`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets35-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets35-harness-postclean.log`), seed FAIL
  (`logs/phase-assets35-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets35-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets35.py`,
`logs/phase-assets35-*.log`.
