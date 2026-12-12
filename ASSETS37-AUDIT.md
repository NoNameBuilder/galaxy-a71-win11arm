# ASSETS37 audit — disk + out/ assets snapshot #37 (report only)

Lane ASSETS37. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets37/` (removed at end, verified absent).
Logs: `logs/phase-assets37-*.log`. Harness: `scripts/test-assets37.py`.

Sources read: `ASSETS36-AUDIT.md` (DF 9066606592→9066258432 start→end,
margin +1624686592 start / +1624338432 end, HEAD d588535f at its snapshot,
15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present HOLD),
`TMPIMAGE26-AUDIT.md` sibling snapshot-or-absent (ABSENT this lane;
`TMPIMAGE25-AUDIT.md` PRESENT, HOLD crossings TODAY 2026-12-12 20:26/21:56
+02:00 carried below; 20:26/21:56 +02:00 short form),
`STATUS40-AUDIT.md` sibling snapshot-or-absent (PRESENT this lane;
DF 9063702528 start / 9063690240 end, HEAD d588535f at its freeze).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets37-snapshot.log`, rc0, scratch
`tmp/phase-assets37/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets37-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets37-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T02:57:39+02:00 start,
2026-12-12T02:57:42+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS36; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets37-snapshot.log`):
DF_FREE 9059819520

Arithmetic: 9059819520-9066606592=-6787072
Arithmetic: 9059819520-9066258432=-6438912
Arithmetic: 9059819520-9063702528=-3883008
Arithmetic: 9059819520-9063690240=-3870720
Arithmetic: 9059819520-8766464000=293355520
Arithmetic: 9059819520-8766185472=293634048
Arithmetic: 9059819520-8768638976=291180544
Arithmetic: 9059819520-8768151552=291667968
Arithmetic: 9059819520-8775995392=283824128
Arithmetic: 9059819520-7441920000=1617899520
Arithmetic: 9059614720-9059819520=-204800
Arithmetic: 9059614720-9066606592=-6991872
Arithmetic: 9059614720-9066258432=-6643712
Arithmetic: 9059614720-9063702528=-4087808
Arithmetic: 9059614720-8775995392=283619328
Arithmetic: 9059614720-7441920000=1617694720
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS37 now (start snapshot) | 9059819520 | — |
| ASSETS36 start baseline | 9066606592 | -6787072 |
| ASSETS36 end baseline | 9066258432 | -6438912 |
| STATUS40 start baseline | 9063702528 | -3883008 |
| STATUS40 end baseline | 9063690240 | -3870720 |
| ASSETS35 start baseline | 8766464000 | +293355520 |
| ASSETS35 end baseline | 8766185472 | +293634048 |
| STATUS39 start baseline | 8768638976 | +291180544 |
| STATUS39 end baseline | 8768151552 | +291667968 |
| STATUS38 start baseline | 8775995392 | +283824128 |
| Build gate | 7441920000 | +1617899520 margin now |

Gate verdict: live free 9059819520 B ≥ 7441920000 B build gate — PASS,
margin +1617899520 B. Vs ASSETS36 start 9066606592: -6787072 B
(margin +1624686592 at its start); vs ASSETS36 end 9066258432:
-6438912 B (margin +1624338432 at its end); vs STATUS40 start
9063702528: -3883008 B (margin +1621782528 at its snapshot);
vs STATUS40 end 9063690240: -3870720 B (margin +1621770240 at its
snapshot); vs ASSETS35 start 8766464000: +293355520 B (margin
+1324544000 at its start); vs STATUS39 start 8768638976: +291180544 B
(margin +1326718976 at its snapshot); vs STATUS38 start 8775995392:
+283824128 B (margin +1334075392 at its snapshot).

Volatile note: start free is below ASSETS36 start 9066606592 by
6787072 B and below STATUS40 start 9063702528 by 3883008 B;
ASSETS36 was a big rebound (+300421120 B vs ASSETS35 end), this lane
a small give-back (numbers only, volatile rebound band, concurrent
lanes; no per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets37-snapshot-end.log`): DF_FREE
9059614720 (start→end -204800 B, still PASS margin +1617694720 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets37-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS36 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS36 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS36 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE26/STATUS40 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS36).

Live names at start snapshot (exact, `logs/phase-assets37-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS36/STATUS40. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets37-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS36 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE25,
now (2026-12-12T02:57+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE25, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE24 probe those were 17.539/19.043/17.543h remaining;
at ASSETS36 lane they were 17.519/19.023/17.523h remaining;
at TMPIMAGE25 probe they were 17.508/19.012/17.512h remaining;
at this lane start 17.483/18.987/17.487h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE26 sibling (snapshot-or-absent, this lane — absent):
`TMPIMAGE26-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token; may land during/after a lane — see §4).

TMPIMAGE25 sibling:
`TMPIMAGE25-AUDIT.md` PRESENT at start+end snapshots (17146 B).
Carried tokens: HOLD reclaim 1366644356 B conditional total,
crossings above, hours 17.508/19.012/17.512 at its probe,
`STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE24 sibling:
`TMPIMAGE24-AUDIT.md` PRESENT at start+end snapshots (16089 B).

TMPIMAGE23 sibling:
`TMPIMAGE23-AUDIT.md` PRESENT at start+end snapshots (16923 B).

STATUS40 sibling (this lane — present):
`STATUS40-AUDIT.md` PRESENT at start+end snapshots (49598 B,
snapshot log DOC token; may land during/after a lane — see §4).
STATUS40 disk token carried: 9063702528 start / 9063690240 end
(margin +1621782528 / +1621770240 vs gate at its snapshot, HEAD
d588535f at its freeze).

STATUS39 sibling:
`STATUS39-AUDIT.md` PRESENT at start+end snapshots (46260 B).
STATUS39 disk token carried: 8768638976 start / 8768151552 end
(margin +1326718976 / +1326231552 vs gate at its snapshot).

STATUS38 sibling:
`STATUS38-AUDIT.md` PRESENT at start+end snapshots (44125 B).

`ASSETS36-AUDIT.md` PRESENT at start+end snapshots (23819 B).
`ASSETS35-AUDIT.md` PRESENT at start+end snapshots (21832 B).
`ASSETS34-AUDIT.md` PRESENT at start+end snapshots (20302 B).
`ASSETS33-AUDIT.md` PRESENT at start+end snapshots (18823 B).
`ASSETS32-AUDIT.md` PRESENT at start+end snapshots (20189 B).
`ASSETS31-AUDIT.md` PRESENT at start+end snapshots (19054 B).
`ASSETS30-AUDIT.md` PRESENT at start+end snapshots (17885 B).
`ASSETS29-AUDIT.md` PRESENT at start+end snapshots (18089 B).
`ASSETS28-AUDIT.md` PRESENT at start+end snapshots (20371 B).
`RELEASE31-AUDIT.md` PRESENT at start+end snapshots (31873 B).
`RELEASE30-AUDIT.md` PRESENT at start+end snapshots (31567 B).
`PUSH122-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC token).
`PUSH121-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC token).
`PUSH120-AUDIT.md` PRESENT at start+end snapshots (3808 B).
`PUSH119-AUDIT.md` PRESENT at start+end snapshots (3239 B).
`PUSH118-AUDIT.md` PRESENT at start+end snapshots (5826 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS36 recorded `d588535f`
  (token d588535; `d588535fab70649c2aecb8de506a7b6cf8a80d44` full),
  live 7e0be3d9 PUSH121 bundle expected.
- Recorded start snapshot (`logs/phase-assets37-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT 7e0be3d, token 7e0be3d9,
  HEAD_FULL
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (token 7e0be3d9),
  parent
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (token d588535f,
  token d588535, token d588535fab70649c2aecb8de506a7b6cf8a80d44),
  grandparent
  `7c05f151f2e9d278df7400ed230eb3ccae8faa78` (token 7c05f151,
  token 7c05f15, token 7c05f151f2e9d278df7400ed230eb3ccae8faa78),
  great-grandparent
  `6623a28dc3429570888c9027a68548c1d25acddb` (token 6623a28,
  token 6623a28d, token 6623a28dc3429570888c9027a68548c1d25acddb),
  also token 3d2d196c + `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`
  + token 3d2d196, token d70d53af + `d70d53af101727418b31ff8ac7774d4b31f17714`
  + token d70d53a, token 77aab120 + `77aab12020539101096e68872dcdd302ceebc2d6`
  + token 77aab12, token 89853522 + `89853522153b77d73100e099cfa066f9b43da329`
  + token 8985352, token 379080ff + `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
  + token 379080f,
  subject
  `work: push120 record, status38/39, release30 pitgate2, health55 clean, assets34`.
  HEAD advanced vs ASSETS36 snapshot (7e0be3d9 token as found;
  d588535f parent token, d588535 token).
- Recorded end snapshot (`logs/phase-assets37-snapshot-end.log`):
  HEAD_SHORT 7e0be3d, HEAD_FULL
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982`, parent
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (token d588535f),
  subject as above.
- HEAD actual: 7e0be3d9 at start and end snapshots —
  verified 7e0be3d9… full above;
  `PUSH120-AUDIT.md` itself PRESENT at snapshots, while
  `TMPIMAGE26-AUDIT.md` ABSENT at snapshots and
  `STATUS40-AUDIT.md` PRESENT at snapshots;
  `PUSH121-AUDIT.md` ABSENT at snapshots;
  `PUSH122-AUDIT.md` ABSENT at snapshots.
  Post-snapshot live (harness run): `TMPIMAGE26-AUDIT.md` PRESENT
  live, `PUSH121-AUDIT.md` PRESENT live, HEAD still 7e0be3d —
  landed during lane after end snapshot, snapshot tokens unchanged.
- PUSH122 may land note: PUSH122 may land during/after this lane
  and advance HEAD beyond 7e0be3d9. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (379080ff,
  89853522, 77aab120, d70d53af, 3d2d196c, 6623a28, 7c05f151,
  d588535f, 7e0be3d9 + full forms).
  PUSH121 may land note + PUSH120 may land note + PUSH119 may land
  note + PUSH118 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets37.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9059819520`, ASSETS36 start
9066606592 delta -6787072 + arithmetic 9059819520-9066606592=-6787072,
ASSETS36 end 9066258432 delta -6438912 + arithmetic
9059819520-9066258432=-6438912,
STATUS40 start 9063702528 delta -3883008 + arithmetic
9059819520-9063702528=-3883008 + margin 1621782528,
STATUS40 end 9063690240 delta -3870720 + arithmetic
9059819520-9063690240=-3870720 + margin 1621770240,
ASSETS35 start 8766464000 delta +293355520 + arithmetic
9059819520-8766464000=293355520,
gate 7441920000 + margin 1617899520 + arithmetic
9059819520-7441920000=1617899520 + PASS, end DF 9059614720 delta
-204800 + arithmetic 9059614720-9059819520=-204800 + end margin
1617694720 + arithmetic 9059614720-7441920000=1617694720,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 7e0be3d9 HEAD token +
7e0be3d9ba2eb95cd1dd5998d82441c3dded0982 HEAD full token +
d588535f parent token + d588535 token +
d588535fab70649c2aecb8de506a7b6cf8a80d44 parent full token +
7c05f151 token + 6623a28d token + 3d2d196c token + d70d53af token +
77aab120 token + 89853522 token + 379080ff token +
PUSH121 may land note + PUSH122 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE26-AUDIT.md` ABSENT token, `TMPIMAGE25-AUDIT.md` PRESENT token,
`TMPIMAGE24-AUDIT.md` PRESENT token, `STATUS40-AUDIT.md` PRESENT token,
`STATUS39-AUDIT.md` PRESENT token, `STATUS38-AUDIT.md` PRESENT token,
`ASSETS36-AUDIT.md` PRESENT token + `ASSETS35-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.539/19.043/17.543 + 17.519/19.023/17.523 +
17.508/19.012/17.512 + 17.483/18.987/17.487,
STALE_CANDIDATE_COUNT 0 stale-0 token,
`PUSH122-AUDIT.md` ABSENT token, `PUSH121-AUDIT.md` ABSENT token,
`PUSH120-AUDIT.md` PRESENT token, `PUSH119-AUDIT.md` PRESENT token,
`PUSH118-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE26/STATUS40/
PUSH122/PUSH121 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets37-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets37/seed-audit.md`, df
  token flipped `DF_FREE 9059819520`->`DF_FREE 9059819521`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets37-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets37-harness-postclean.log`), seed FAIL
  (`logs/phase-assets37-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets37-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets37.py`,
`logs/phase-assets37-*.log`.
