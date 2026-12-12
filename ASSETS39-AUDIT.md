# ASSETS39 audit — disk + out/ assets snapshot #39 (report only)

Lane ASSETS39. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets39/` (removed at end, verified absent).
Logs: `logs/phase-assets39-*.log`. Harness: `scripts/test-assets39.py`.

Sources read: `ASSETS38-AUDIT.md` (DF 9055846400→9055375360 start→end,
margin +1613926400 start / +1613455360 end, HEAD 57fc992a at its
snapshot, live b8e4ece PUSH123-era at its post-snapshot note,
15 imgs, feeds 2+symlink, mu du 356787644, reclaim trio present
HOLD), `TMPIMAGE28-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane; HOLD crossings TODAY 2026-12-12
20:26/21:56 +02:00 carried below from TMPIMAGE27),
`STATUS42-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets39-snapshot.log`, rc0, scratch
`tmp/phase-assets39/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets39-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets39-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only. Reclaim dirs via listdir+stat of immediate
entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T03:01:40+02:00 start,
2026-12-12T03:01:44+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS38; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets39-snapshot.log`):
DF_FREE 9044590592

Arithmetic: 9044590592-9055846400=-11255808
Arithmetic: 9044590592-9055375360=-10784768
Arithmetic: 9044590592-9059819520=-15228928
Arithmetic: 9044590592-9059614720=-15024128
Arithmetic: 9044590592-9066606592=-22016000
Arithmetic: 9044590592-9066258432=-21667840
Arithmetic: 9044590592-9063702528=-19111936
Arithmetic: 9044590592-9063690240=-19099648
Arithmetic: 9044590592-8766464000=278126592
Arithmetic: 9044590592-8766185472=278405120
Arithmetic: 9044590592-8768638976=275951616
Arithmetic: 9044590592-8768151552=276439040
Arithmetic: 9044590592-8775995392=268595200
Arithmetic: 9044590592-7441920000=1602670592
Arithmetic: 9044385792-9044590592=-204800
Arithmetic: 9044385792-9055846400=-11460608
Arithmetic: 9044385792-9055375360=-10989568
Arithmetic: 9044385792-9059819520=-15433728
Arithmetic: 9044385792-9059614720=-15228928
Arithmetic: 9044385792-9066606592=-22220800
Arithmetic: 9044385792-9066258432=-21872640
Arithmetic: 9044385792-9063702528=-19316736
Arithmetic: 9044385792-9063690240=-19304448
Arithmetic: 9044385792-8775995392=268390400
Arithmetic: 9044385792-7441920000=1602465792
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS39 now (start snapshot) | 9044590592 | — |
| ASSETS38 start baseline | 9055846400 | -11255808 |
| ASSETS38 end baseline | 9055375360 | -10784768 |
| ASSETS37 start baseline | 9059819520 | -15228928 |
| ASSETS37 end baseline | 9059614720 | -15024128 |
| ASSETS36 start baseline | 9066606592 | -22016000 |
| ASSETS36 end baseline | 9066258432 | -21667840 |
| STATUS40 start baseline | 9063702528 | -19111936 |
| STATUS40 end baseline | 9063690240 | -19099648 |
| ASSETS35 start baseline | 8766464000 | +278126592 |
| ASSETS35 end baseline | 8766185472 | +278405120 |
| STATUS39 start baseline | 8768638976 | +275951616 |
| STATUS39 end baseline | 8768151552 | +276439040 |
| STATUS38 start baseline | 8775995392 | +268595200 |
| Build gate | 7441920000 | +1602670592 margin now |

Gate verdict: live free 9044590592 B ≥ 7441920000 B build gate — PASS,
margin +1602670592 B. Vs ASSETS38 start 9055846400: -11255808 B
(margin +1613926400 at its start); vs ASSETS38 end 9055375360:
-10784768 B (margin +1613455360 at its end); vs ASSETS37 start
9059819520: -15228928 B (margin +1617899520 at its start); vs
STATUS41 live 9059377152: -14786560 B (margin +1617457152 at its
snapshot); vs ASSETS35 start 8766464000: +278126592 B (margin
+1324544000 at its start).
Arithmetic: 9044590592-9059377152=-14786560

Volatile note: start free is below ASSETS38 start 9055846400 by
11255808 B and below ASSETS38 end 9055375360 by 10784768 B; small
give-back band (numbers only, volatile, concurrent lanes; no
per-lane attribution beyond recorded snapshots).
End snapshot (`logs/phase-assets39-snapshot-end.log`): DF_FREE
9044385792 (start→end -204800 B, still PASS margin +1602465792 B;
DF volatile, re-measure live before any build).

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets39-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS38 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS38 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS38 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE28/STATUS42 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS38).

Live names at start snapshot (exact, `logs/phase-assets39-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS38/STATUS41. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets39-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS38 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE27,
now (2026-12-12T03:01+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE27, not re-measured this lane).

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
at ASSETS37 lane they were 17.483/18.987/17.487h remaining;
at TMPIMAGE26 probe they were 17.486/18.990/17.490h remaining;
at TMPIMAGE27 probe they were 17.461/18.965/17.465h remaining;
at ASSETS38 lane they were 17.447/18.951/17.451h remaining;
at this lane start 17.416/18.920/17.420h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE28 sibling (this lane — absent at snapshots):
`TMPIMAGE28-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token present=False). Snapshot-or-absent stated; carried tokens from
TMPIMAGE27: HOLD reclaim 1366644356 B conditional total (unchanged),
crossings above, `STALE_CANDIDATE_COUNT 0` stale-0.

TMPIMAGE27 sibling:
`TMPIMAGE27-AUDIT.md` PRESENT at start+end snapshots (17547 B).

TMPIMAGE26 sibling:
`TMPIMAGE26-AUDIT.md` PRESENT at start+end snapshots (16813 B).

TMPIMAGE25 sibling:
`TMPIMAGE25-AUDIT.md` PRESENT at start+end snapshots (17146 B).

TMPIMAGE24 sibling:
`TMPIMAGE24-AUDIT.md` PRESENT at start+end snapshots (16089 B).

TMPIMAGE23 sibling:
`TMPIMAGE23-AUDIT.md` PRESENT at start+end snapshots (16923 B).

STATUS42 sibling (this lane — absent at snapshots):
`STATUS42-AUDIT.md` ABSENT at start+end snapshots (snapshot log DOC
token present=False). Snapshot-or-absent stated.

STATUS41 sibling:
`STATUS41-AUDIT.md` PRESENT at start+end snapshots (52561 B,
snapshot log DOC token). STATUS41 disk token carried: 9059377152
live, margin +1617457152 vs gate at its snapshot
(2026-12-12T02:58:12+02:00, HEAD 7e0be3d9 at its freeze).

STATUS40 sibling:
`STATUS40-AUDIT.md` PRESENT at start+end snapshots (49598 B).
STATUS40 disk token carried: 9063702528 start / 9063690240 end
(margin +1621782528 / +1621770240 vs gate at its snapshot, HEAD
d588535f at its freeze).

STATUS39 sibling:
`STATUS39-AUDIT.md` PRESENT at start+end snapshots (46260 B).
STATUS39 disk token carried: 8768638976 start / 8768151552 end
(margin +1326718976 / +1326231552 vs gate at its snapshot).

STATUS38 sibling:
`STATUS38-AUDIT.md` PRESENT at start+end snapshots (44125 B).

`ASSETS38-AUDIT.md` PRESENT at start+end snapshots (18003 B).
`ASSETS37-AUDIT.md` PRESENT at start+end snapshots (16495 B).
`ASSETS36-AUDIT.md` PRESENT at start+end snapshots (23819 B).
`ASSETS35-AUDIT.md` PRESENT at start+end snapshots (21832 B).
`ASSETS34-AUDIT.md` PRESENT at start+end snapshots (20302 B).
`ASSETS33-AUDIT.md` PRESENT at start+end snapshots (18823 B).
`ASSETS32-AUDIT.md` PRESENT at start+end snapshots (20189 B).
`ASSETS31-AUDIT.md` PRESENT at start+end snapshots (19054 B).
`ASSETS30-AUDIT.md` PRESENT at start+end snapshots (17885 B).
`ASSETS29-AUDIT.md` PRESENT at start+end snapshots (18089 B).
`ASSETS28-AUDIT.md` PRESENT at start+end snapshots (20371 B).
`RELEASE32-AUDIT.md` PRESENT at start+end snapshots (33390 B).
`RELEASE31-AUDIT.md` PRESENT at start+end snapshots (31873 B).
`RELEASE30-AUDIT.md` PRESENT at start+end snapshots (31567 B).
`PUSH123-AUDIT.md` PRESENT at start+end snapshots (3493 B).
`PUSH122-AUDIT.md` PRESENT at start+end snapshots (3504 B).
`PUSH121-AUDIT.md` PRESENT at start+end snapshots (3240 B).
`PUSH120-AUDIT.md` PRESENT at start+end snapshots (3808 B).
`PUSH119-AUDIT.md` PRESENT at start+end snapshots (3239 B).
`PUSH118-AUDIT.md` PRESENT at start+end snapshots (5826 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS38 recorded `57fc992a`
  (token 57fc992a; `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` full),
  live b8e4ece PUSH123-era / PUSH122 bundle expected.
- Recorded start snapshot (`logs/phase-assets39-snapshot.log`,
  `git rev-parse HEAD` verified): HEAD_SHORT b8e4ece, token b8e4ece8,
  HEAD_FULL
  `b8e4ece84c0993c56f4427569741788a10cbe5e0` (token b8e4ece8,
  token b8e4ece),
  parent
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (token 57fc992a,
  token 57fc992),
  grandparent
  `7e0be3d9ba2eb95cd1dd5998d82441c3dded0982` (token 7e0be3d9,
  token 7e0be3d),
  great-grandparent
  `d588535fab70649c2aecb8de506a7b6cf8a80d44` (token d588535f,
  token d588535),
  also token 7c05f151 + `7c05f151f2e9d278df7400ed230eb3ccae8faa78`
  (token 7c05f15), token 6623a28d + `6623a28dc3429570888c9027a68548c1d25acddb`
  (token 6623a28), token 3d2d196c + `3d2d196c99ee5a6f044ef9824cc8a3eeb1e18263`
  (token 3d2d196), token d70d53af + `d70d53af101727418b31ff8ac7774d4b31f17714`
  (token d70d53a), token 77aab120 + `77aab12020539101096e68872dcdd302ceebc2d6`
  (token 77aab12), token 89853522 + `89853522153b77d73100e099cfa066f9b43da329`
  (token 8985352), token 379080ff + `379080ff2e25b7c17c1b809ffc3fecaefa3c7af5`
  (token 379080f),
  subject
  `work: push122 record, phoneready3 runbook-current, devsess3 spec-current, tmpimage24/25, assets36`.
  HEAD advanced vs ASSETS38 snapshot (b8e4ece8 token as found;
  57fc992a parent token).
- Recorded end snapshot (`logs/phase-assets39-snapshot-end.log`):
  HEAD_SHORT b8e4ece, HEAD_FULL
  `b8e4ece84c0993c56f4427569741788a10cbe5e0`, parent
  `57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9` (token 57fc992a),
  subject as above.
- HEAD actual: b8e4ece8 at start and end snapshots —
  verified b8e4ece8… full above;
  `PUSH122-AUDIT.md` PRESENT at snapshots (its bundle is HEAD),
  `PUSH123-AUDIT.md` PRESENT at snapshots (3493 B, bundle not yet HEAD);
  `TMPIMAGE28-AUDIT.md` ABSENT at snapshots and
  `STATUS42-AUDIT.md` ABSENT at snapshots.
  Post-snapshot live (harness run): HEAD `3e1bd6fa3311565dfdea996cb86f5771c17e11ce`
  (token 3e1bd6fa, PUSH123 bundle) — landed during lane after end
  snapshot, snapshot tokens above unchanged; `TMPIMAGE28-AUDIT.md`
  also PRESENT live at harness run, ABSENT at snapshots above.
- PUSH124 may land note: PUSH124 bundle may land during/after this lane
  and advance HEAD beyond b8e4ece8. Live HEAD is printed
  snapshot-only by the harness, not hard-asserted (volatile under
  concurrent push lanes). Tokens carried above (379080ff,
  89853522, 77aab120, d70d53af, 3d2d196c, 6623a28d, 7c05f151,
  d588535f, 7e0be3d9, 57fc992a, b8e4ece8 + full forms).
  PUSH123 may land note + PUSH122 may land note + PUSH121 may land
  note + PUSH120 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets39.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 9044590592`, ASSETS38 start
9055846400 delta -11255808 + arithmetic 9044590592-9055846400=-11255808,
ASSETS38 end 9055375360 delta -10784768 + arithmetic
9044590592-9055375360=-10784768,
ASSETS37 start 9059819520 delta -15228928 + arithmetic
9044590592-9059819520=-15228928,
ASSETS37 end 9059614720 delta -15024128 + arithmetic
9044590592-9059614720=-15024128,
ASSETS36 start 9066606592 delta -22016000 + arithmetic
9044590592-9066606592=-22016000,
STATUS40 start 9063702528 delta -19111936 + arithmetic
9044590592-9063702528=-19111936 + margin 1621782528,
STATUS40 end 9063690240 delta -19099648 + arithmetic
9044590592-9063690240=-19099648 + margin 1621770240,
STATUS41 live 9059377152 delta -14786560 + arithmetic
9044590592-9059377152=-14786560 + margin 1617457152,
ASSETS35 start 8766464000 delta +278126592 + arithmetic
9044590592-8766464000=278126592,
gate 7441920000 + margin 1602670592 + arithmetic
9044590592-7441920000=1602670592 + PASS, end DF 9044385792 delta
-204800 + arithmetic 9044385792-9044590592=-204800 + end margin
1602465792 + arithmetic 9044385792-7441920000=1602465792,
end vs ASSETS38 start -11460608 + arithmetic 9044385792-9055846400=-11460608,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, b8e4ece8 HEAD token +
b8e4ece84c0993c56f4427569741788a10cbe5e0 HEAD full token +
57fc992a parent token +
57fc992a9e0eb7e0fd4a42033f3d180cce5ca3e9 parent full token +
7e0be3d9 token + d588535f token + 7c05f151 token + 6623a28d token + 3d2d196c token +
d70d53af token + 77aab120 token + 89853522 token + 379080ff token +
PUSH123 may land note + PUSH124 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE28-AUDIT.md` ABSENT token, `TMPIMAGE27-AUDIT.md` PRESENT token,
`TMPIMAGE26-AUDIT.md` PRESENT token, `TMPIMAGE25-AUDIT.md` PRESENT token,
`TMPIMAGE24-AUDIT.md` PRESENT token, `STATUS42-AUDIT.md` ABSENT token,
`STATUS41-AUDIT.md` PRESENT token, `STATUS40-AUDIT.md` PRESENT token,
`STATUS39-AUDIT.md` PRESENT token, `STATUS38-AUDIT.md` PRESENT token,
`ASSETS38-AUDIT.md` PRESENT token + `ASSETS37-AUDIT.md` PRESENT token +
`ASSETS36-AUDIT.md` PRESENT token +
`ASSETS35-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 17.539/19.043/17.543 + 17.519/19.023/17.523 +
17.508/19.012/17.512 + 17.483/18.987/17.487 + 17.486/18.990/17.490 +
17.461/18.965/17.465 + 17.447/18.951/17.451 + 17.416/18.920/17.420,
STALE_CANDIDATE_COUNT 0 stale-0 token,
`PUSH123-AUDIT.md` PRESENT token, `PUSH122-AUDIT.md` PRESENT token,
`PUSH121-AUDIT.md` PRESENT token,
`PUSH120-AUDIT.md` PRESENT token, `PUSH119-AUDIT.md` PRESENT token,
`PUSH118-AUDIT.md` PRESENT token, `RELEASE32-AUDIT.md` PRESENT token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens), live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE28/STATUS42/
PUSH123/PUSH122 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets39-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets39/seed-audit.md`, df
  token flipped `DF_FREE 9044590592`->`DF_FREE 9044590593`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets39-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets39-harness-postclean.log`), seed FAIL
  (`logs/phase-assets39-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets39-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets39.py`,
`logs/phase-assets39-*.log`.
