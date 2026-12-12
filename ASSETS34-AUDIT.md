# ASSETS34 audit — disk + out/ assets snapshot #34 (report only)

Lane ASSETS34. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets34/` (removed at end, verified absent).
Logs: `logs/phase-assets34-*.log`. Harness: `scripts/test-assets34.py`.

Sources read: `ASSETS33-AUDIT.md` (DF 8779636736→8778788864 start→end,
margin +1337716736 start / +1336868864 end, HEAD d70d53af PUSH115 bundle
at its snapshot, 15 imgs, feeds 2+symlink, mu du 356787644,
reclaim trio present HOLD),
`TMPIMAGE22-AUDIT.md` sibling snapshot-or-absent (ABSENT this lane;
HOLD crossings TODAY 2026-12-12T20:26:37+02:00 fd10 /
2026-12-12T21:56:52+02:00 drivers2 / 2026-12-12T20:26:51+02:00 pack10
carried below; 20:26/21:56 +02:00 short form),
`STATUS37-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane;
see §3).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets34-snapshot.log`, rc0, scratch
`tmp/phase-assets34/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets34-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets34-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T02:49:52+02:00 start,
2026-12-12T02:49:57+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS33; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets34-snapshot.log`):
DF_FREE 8778539008

Arithmetic: 8778539008-8779636736=-1097728
Arithmetic: 8778539008-8778788864=-249856
Arithmetic: 8778539008-8791994368=-13455360
Arithmetic: 8778539008-8782139392=-3600384
Arithmetic: 8778539008-8777355264=1183744
Arithmetic: 8778539008-8786837504=-8298496
Arithmetic: 8778539008-8794652672=-16113664
Arithmetic: 8778539008-8488845312=289693696
Arithmetic: 8778539008-7441920000=1336619008
Arithmetic: 8777629696-8778539008=-909312
Arithmetic: 8777629696-8779636736=-2007040
Arithmetic: 8777629696-8778788864=-1159168
Arithmetic: 8777629696-8791994368=-14364672
Arithmetic: 8777629696-8777355264=274432
Arithmetic: 8777629696-7441920000=1335709696
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS34 now (start snapshot) | 8778539008 | — |
| ASSETS33 start baseline | 8779636736 | -1097728 |
| ASSETS33 end baseline | 8778788864 | -249856 |
| ASSETS32 start baseline | 8791994368 | -13455360 |
| STATUS37 baseline | 8777355264 | +1183744 |
| STATUS36 baseline | 8786837504 | -8298496 |
| STATUS35 baseline | 8794652672 | -16113664 |
| STATUS34 baseline | 8488845312 | +289693696 |
| Build gate | 7441920000 | +1336619008 margin now |

Gate verdict: live free 8778539008 B ≥ 7441920000 B build gate — PASS,
margin +1336619008 B. Vs ASSETS33 start 8779636736: -1097728 B;
vs ASSETS33 end 8778788864: -249856 B (margin +1336868864 at its
end snapshot); vs STATUS37 8777355264: +1183744 B (margin +1335435264
at its snapshot); vs STATUS36 8786837504: -8298496 B (margin
+1344917504 at its snapshot); vs STATUS35 8794652672: -16113664 B
(margin +1352732672 at its snapshot); vs STATUS34 8488845312:
+289693696 B (margin +1046925312 at its snapshot).

Volatile note: start free is below ASSETS33 start 8779636736 by
1097728 B and below ASSETS33 end 8778788864 by 249856 B, above
STATUS37 8777355264 by 1183744 B; end free is below ASSETS33 start
by 2007040 B and above STATUS37 by 274432 B (numbers only, volatile
band, concurrent lanes continuing volatile pattern; no per-lane
attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets34-snapshot-end.log`): DF_FREE
8777629696 (start→end -909312 B, still PASS margin +1335709696 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets34-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS33 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS33 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS33 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE22/STATUS37 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS33).

Live names at start snapshot (exact, `logs/phase-assets34-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS33/STATUS37. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets34-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS33 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE21,
now (2026-12-12T02:49+02:00) still before every guard crossing, so
HOLD-not-stale timing unchanged. Depth1 sums below are immediate
regular files only — NOT the deep-tree du sizes (1366644356 B
conditional total carried from TMPIMAGE21, not re-measured this lane).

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
at this lane start 17.612h / 19.117h / 17.616h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE22 sibling (snapshot-or-absent, this lane — absent):
`TMPIMAGE22-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; may land during/after this lane — see §4).
Carried tokens: HOLD reclaim 1366644356 B conditional total from
TMPIMAGE21, crossings above.

TMPIMAGE21 sibling:
`TMPIMAGE21-AUDIT.md` PRESENT at start+end snapshots (16587 B,
snapshot log DOC token). Carried tokens: HOLD reclaim 1366644356 B
conditional total, crossings above.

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

STATUS37 sibling (this lane — present):
`STATUS37-AUDIT.md` PRESENT at start+end snapshots (43151 B,
snapshot log DOC token).
STATUS37 disk token carried: 8777355264 (margin +1335435264 vs gate at
its snapshot, HEAD d70d53af at its freeze). No STATUS37 re-census
this lane beyond listing/stat/readlink tokens above.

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
`PUSH117-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; HEAD may advance — see §4).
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

- Lane-start briefed token: ASSETS33 recorded `d70d53af`
  (token d70d53af; `d70d53af101727418b31ff8ac7774d4b31f17714` full,
  short d70d53a), snapshot live 3d2d196 PUSH116 bundle.
- Recorded start snapshot (`logs/phase-assets34-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 3d2d196, HEAD_FULL
  `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263` (token 3d2d196c),
  parent
  `d70d53af101727418b31ff8ac7774d4b31f17714` (token d70d53af,
  token d70d53a, token d70d53af101727418b31ff8ac7774d4b31f17714),
  grandparent
  `77aab12020539101096e68872dcdd302ceebc2d6` (token 77aab120,
  token 77aab12, token 77aab12020539101096e68872dcdd302ceebc2d6),
  great-grandparent
  `89853522153b77d73100e099cfa066f9b43da329` (token 89853522,
  token 8985352, token 89853522153b77d73100e099cfa066f9b43da329),
  also token 2bc972ca + `2bc972ca1fc2d0df02424020ba29d56ebafee0e0`,
  token b6042383,
  subject
  `work: push116 record, status35, health51 clean, assets30 rebound, hangsynth31, stocksess2`.
  HEAD advanced vs ASSETS33 snapshot (3d2d196 token as found;
  d70d53af parent token).
- Recorded end snapshot (`logs/phase-assets34-snapshot-end.log`):
  HEAD_SHORT 3d2d196, HEAD_FULL
  `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`, parent
  `d70d53af101727418b31ff8ac7774d4b31f17714` (token d70d53af),
  subject as above.
- HEAD actual: 3d2d196 at start and end snapshots —
  verified 3d2d196… full above;
  `PUSH116-AUDIT.md` itself PRESENT at snapshots, while
  `TMPIMAGE22-AUDIT.md` ABSENT at snapshots and
  `STATUS37-AUDIT.md` PRESENT at snapshots.
- PUSH117 may land note: PUSH117 may land during/after this lane
  and advance HEAD beyond 3d2d196. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens 379080ff + 379080f +
  379080ff2e25b7c17c1b809ffc3fecaefa3c7af5 +
  8985352 + 89853522 + 89853522153b77d73100e099cfa066f9b43da329 +
  77aab12 + 77aab120 + 77aab12020539101096e68872dcdd302ceebc2d6 +
  d70d53a + d70d53af + d70d53af101727418b31ff8ac7774d4b31f17714 +
  3d2d196 + 3d2d196c + 3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263 +
  2bc972ca + 2bc972ca1fc2d0df02424020ba29d56ebafee0e0 +
  b6042383 carried above.
  Post-snapshot actual (harness live, `git rev-parse` rechecked):
  at first harness run HEAD_SHORT_LIVE may advance beyond 3d2d196
  if PUSH117 lands after the end snapshot; later live HEAD may
  advance further. Start-snapshot tokens above unchanged
  (TMPIMAGE22-AUDIT.md ABSENT, STATUS37-AUDIT.md PRESENT at
  snapshots); live HEAD printed, not hard-asserted.
  PUSH116 may land note + PUSH115 may land note + PUSH114 may land
  note + PUSH113 may land note + PUSH112 may land note +
  PUSH111 may land note + PUSH110 may land note + PUSH109 may land
  note + PUSH108 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets34.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8778539008`, ASSETS33 start
8779636736 delta -1097728 + arithmetic 8778539008-8779636736=-1097728,
ASSETS33 end 8778788864 delta -249856 + arithmetic
8778539008-8778788864=-249856, STATUS37 8777355264 delta +1183744 +
arithmetic 8778539008-8777355264=1183744 + margin 1335435264,
STATUS36 8786837504 delta -8298496 + arithmetic
8778539008-8786837504=-8298496 + margin 1344917504,
STATUS35 8794652672 delta -16113664 + arithmetic
8778539008-8794652672=-16113664 + margin 1352732672,
STATUS34 8488845312 delta +289693696 + arithmetic
8778539008-8488845312=289693696 + margin 1046925312,
gate 7441920000 + margin 1336619008 + gate arithmetic
8778539008-7441920000=1336619008 + PASS, end DF 8777629696 delta
-909312 + arithmetic 8777629696-8778539008=-909312 + end margin
1335709696 + arithmetic 8777629696-7441920000=1335709696 + end vs
ASSETS33 start -2007040 + arithmetic 8777629696-8779636736=-2007040 +
end vs ASSETS33 end -1159168 + arithmetic 8777629696-8778788864=-1159168,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 3d2d196 HEAD token +
3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263 HEAD full token +
d70d53af parent token +
d70d53af101727418b31ff8ac7774d4b31f17714 parent full token +
77aab120 token + 89853522 token + 379080ff token +
2bc972ca token + b6042383 token +
PUSH108 may land note + PUSH109 may land note + PUSH110 may land note
+ PUSH111 may land note + PUSH112 may land note + PUSH113 may land note
+ PUSH114 may land note + PUSH115 may land note + PUSH116 may land note
+ PUSH117 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE22-AUDIT.md` ABSENT token, `TMPIMAGE21-AUDIT.md` PRESENT token,
`STATUS37-AUDIT.md` PRESENT token,
`STATUS36-AUDIT.md` PRESENT token,
`STATUS35-AUDIT.md` PRESENT token,
`STATUS34-AUDIT.md` PRESENT token + `STATUS33-AUDIT.md` PRESENT token
+ `TMPIMAGE20-AUDIT.md` PRESENT token + `TMPIMAGE19-AUDIT.md` PRESENT token + `TMPIMAGE18-AUDIT.md` PRESENT token
+ `TMPIMAGE17-AUDIT.md` PRESENT token + `TMPIMAGE16-AUDIT.md` PRESENT token
+ `TMPIMAGE15-AUDIT.md` PRESENT token + `STATUS32-AUDIT.md` PRESENT token
+ `TMPIMAGE14-AUDIT.md` PRESENT token + `TMPIMAGE13-AUDIT.md` PRESENT token
+ 1366644356 HOLD reclaim token +
crossings + hours 17.780/19.284/17.784 + 17.794/19.298/17.798 +
17.814/19.318/17.818 + 17.746/19.250/17.750 + 17.717/19.221/17.720 +
17.718/19.222/17.722 + 17.692/19.196/17.696 + 17.649/19.153/17.653 +
17.612/19.117/17.616,
STALE_CANDIDATE_COUNT 0 stale-0 token,
`STATUS31-AUDIT.md` PRESENT token, `STATUS30-AUDIT.md` PRESENT token,
`STATUS29-AUDIT.md` PRESENT token, `STATUS28-AUDIT.md` PRESENT token,
`STATUS27-AUDIT.md` PRESENT token, `STATUS26-AUDIT.md` PRESENT token,
`ASSETS33-AUDIT.md` PRESENT token, `ASSETS32-AUDIT.md` PRESENT token, `ASSETS31-AUDIT.md` PRESENT token, `ASSETS30-AUDIT.md` PRESENT token, `ASSETS29-AUDIT.md` PRESENT token, `ASSETS28-AUDIT.md` PRESENT token,
`TMPIMAGE12-AUDIT.md` PRESENT token, `TMPIMAGE11-AUDIT.md` PRESENT token,
`TMPIMAGE10-AUDIT.md` PRESENT token,
`PUSH117-AUDIT.md` ABSENT token, `PUSH116-AUDIT.md` PRESENT token, `PUSH115-AUDIT.md` PRESENT token, `PUSH114-AUDIT.md` PRESENT token, `PUSH113-AUDIT.md` PRESENT token,
`PUSH112-AUDIT.md` PRESENT token,
`PUSH111-AUDIT.md` PRESENT token, `PUSH110-AUDIT.md` PRESENT token,
`PUSH109-AUDIT.md` PRESENT token, `PUSH108-AUDIT.md` PRESENT token,
`PUSH107-AUDIT.md` PRESENT token, `PUSH106-AUDIT.md` PRESENT token,
`PUSH105-AUDIT.md` PRESENT token, `PUSH104-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE22/STATUS37/
STATUS36/PUSH117/PUSH116 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets34-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets34/seed-audit.md`, df
  token flipped `DF_FREE 8778539008`->`DF_FREE 8778539009`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets34-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets34-harness-postclean.log`), seed FAIL
  (`logs/phase-assets34-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets34-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets34.py`,
`logs/phase-assets34-*.log`.
