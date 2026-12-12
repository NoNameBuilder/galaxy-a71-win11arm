# ASSETS72 audit — disk + out/ assets snapshot #72 (report only)

Lane ASSETS72. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets72/` (removed at end, verified absent).
Logs: `logs/phase-assets72-*.log`. Harness: `scripts/test-assets72.py`.

Sources read: `ASSETS71-AUDIT.md` (DF 8443219968 start ->
8441384960 end, margin +1001299968 start / +999464960 end,
HEAD 9c16c74 stable, parent 5efe6ea39e8687e0f57edc74187e46877770c1e6,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE63 PRESENT then, STATUS64 PRESENT then,
PUSH155 PRESENT uncommitted then, PUSH154 committed then),
`TMPIMAGE65-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged),
`STATUS65-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane).
`STATUS64-AUDIT.md` PRESENT as context (DF live 8449015808 margin
+1007095808, end 8449011712 margin +1007091712, HEAD 5efe6ea at its
snapshot). `TMPIMAGE64-AUDIT.md` PRESENT as context (probe DF
8442720256; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets72-snapshot.log`, rc0, scratch
`tmp/phase-assets72/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets72-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets72-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:22:05+02:00 start,
2026-12-12T04:22:09+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS71; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets72-snapshot.log`):
DF_FREE 8426840064

Arithmetic: 8426840064-8443219968=-16379904
Arithmetic: 8426840064-8441384960=-14544896
Arithmetic: 8426840064-8448790528=-21950464
Arithmetic: 8426840064-8450273280=-23433216
Arithmetic: 8426840064-8442720256=-15880192
Arithmetic: 8426840064-8446853120=-20013056
Arithmetic: 8426840064-8456630272=-29790208
Arithmetic: 8426840064-8449015808=-22175744
Arithmetic: 8426840064-8449011712=-22171648
Arithmetic: 8426840064-8457486336=-30646272
Arithmetic: 8426840064-8457150464=-30310400
Arithmetic: 8426840064-8465096704=-38256640
Arithmetic: 8426840064-8461615104=-34775040
Arithmetic: 8426840064-8462823424=-35983360
Arithmetic: 8426840064-7441920000=984920064
Arithmetic: 8433426432-8426840064=6586368
Arithmetic: 8433426432-7441920000=991506432
Arithmetic: 8433426432-8443219968=-9793536
Arithmetic: 8433426432-8441384960=-7958528
Arithmetic: 8433426432-8448790528=-15364096
Arithmetic: 8433426432-8450273280=-16846848
Arithmetic: 8433426432-8442720256=-9293824
Arithmetic: 8433426432-8446853120=-13426688
Arithmetic: 8433426432-8449015808=-15589376
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS72 now (start snapshot) | 8426840064 | — |
| ASSETS71 start baseline | 8443219968 | -16379904 |
| ASSETS71 end baseline | 8441384960 | -14544896 |
| ASSETS70 start baseline | 8448790528 | -21950464 |
| ASSETS70 end baseline | 8450273280 | -23433216 |
| TMPIMAGE64 probe baseline | 8442720256 | -15880192 |
| TMPIMAGE63 probe baseline | 8446853120 | -20013056 |
| TMPIMAGE62 probe baseline | 8456630272 | -29790208 |
| STATUS64 live baseline | 8449015808 | -22175744 |
| STATUS64 end baseline | 8449011712 | -22171648 |
| ASSETS69 start baseline | 8457486336 | -30646272 |
| ASSETS69 end baseline | 8457150464 | -30310400 |
| ASSETS68 start baseline | 8465096704 | -38256640 |
| ASSETS68 end baseline | 8461615104 | -34775040 |
| STATUS63 live baseline | 8462823424 | -35983360 |
| Build gate | 7441920000 | +984920064 margin now |

Gate verdict: live free 8426840064 B ≥ 7441920000 B build gate — PASS,
margin +984920064 B. Vs ASSETS71 start 8443219968: -16379904 B
(margin +1001299968 at its start); vs ASSETS71 end 8441384960:
-14544896 B (margin +999464960 at its end); vs ASSETS70 start
8448790528: -21950464 B (margin +1006870528 at its start); vs
ASSETS70 end 8450273280: -23433216 B (margin +1008353280 at its end);
vs TMPIMAGE64 probe 8442720256: -15880192 B (margin +1000800256 at its
probe); vs TMPIMAGE63 probe 8446853120: -20013056 B (margin
+1004933120 at its probe); vs TMPIMAGE62 probe 8456630272: -29790208 B
(margin +1014710272 at its probe); vs STATUS64 live 8449015808:
-22175744 B (margin +1007095808 at its snapshot); vs STATUS64 end
8449011712: -22171648 B (margin +1007091712 at its end); vs ASSETS69
start 8457486336: -30646272 B (margin +1015566336 at its start); vs
ASSETS69 end 8457150464: -30310400 B (margin +1015230464 at its end);
vs ASSETS68 start 8465096704: -38256640 B (margin +1023176704 at its
start); vs ASSETS68 end 8461615104: -34775040 B (margin +1019695104
at its end); vs STATUS63 live 8462823424: -35983360 B (margin
+1020903424 at its live snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8426840064 -> 8433426432 +6586368 B, still PASS
margin +991506432 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS71-72 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets72-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS71 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS71 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS71 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE65/STATUS65 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS71).

Live names at start snapshot (exact, `logs/phase-assets72-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS71/TMPIMAGE64. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets72-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS71 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE64,
now (2026-12-12T04:22+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE64/ASSETS71, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE62 probe 16.180/17.684/16.184h remaining;
at ASSETS70 start 16.159/17.663/16.162h remaining;
at TMPIMAGE63 probe 16.148/17.652/16.151h remaining;
at ASSETS71 start 16.122/17.626/16.126h remaining;
at TMPIMAGE64 probe 16.115/17.619/16.119h remaining;
at this lane start 16.076/17.580/16.079h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE65 sibling (this lane — absent at start+end):
`TMPIMAGE65-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent; not yet landed at snapshots). Tokens carried:
HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE64, DF probe 8442720256 carried from
TMPIMAGE64, hours 16.115/17.619/16.119 at its probe carried.
`TMPIMAGE64-AUDIT.md` PRESENT at start+end snapshots (18275 B).
`TMPIMAGE63-AUDIT.md` PRESENT at start+end snapshots (17974 B).

STATUS65 sibling (this lane — absent at start+end):
`STATUS65-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent; not yet landed at snapshots). Tokens carried:
`STATUS64-AUDIT.md` PRESENT at start+end snapshots (42022 B).
Tokens carried: DF live 8449015808 margin +1007095808 at its snapshot,
end 8449011712 margin +1007091712, HEAD 5efe6ea at its snapshot
(full 5efe6ea39e8687e0f57edc74187e46877770c1e6 there).
`STATUS63-AUDIT.md` PRESENT at start+end snapshots (40662 B both).
Tokens carried: DF live 8462823424 margin +1020903424 at its
snapshot, end 8462712832 margin +1020792832, HEAD c0e2c63 at its
snapshot.

`ASSETS71-AUDIT.md` PRESENT at start+end snapshots (17259 B).
`PUSH156-AUDIT.md` PRESENT at start+end snapshots (3799 B,
uncommitted at HEAD 45e85b6).
`PUSH157-AUDIT.md` ABSENT at start+end snapshots (not yet landed).
`PUSH155-AUDIT.md` PRESENT at start+end snapshots (4029 B,
committed at HEAD 45e85b6).
`PUSH154-AUDIT.md` PRESENT at start+end snapshots (3734 B,
committed at HEAD 45e85b6).
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B,
committed at HEAD 45e85b6).
`PUSH152-AUDIT.md` PRESENT at start+end snapshots (3639 B).
`PUSH151-AUDIT.md` PRESENT at start+end snapshots (3594 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: ASSETS71 HEAD 9c16c74 snapshot live
  45e85b6 PUSH156; verified PUSH156 audit present on disk (3799 B) —
  expected HEAD advanced beyond 9c16c74 (one PUSH155 commit), parent
  9c16c74 token 9c16c74.
- Recorded start snapshot (`logs/phase-assets72-snapshot.log`):
  HEAD_SHORT 45e85b6, token 45e85b6, HEAD_FULL
  `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9`,
  parent
  `9c16c7472f13bdea40eab67cb9bec95db2085b72` (token 9c16c74),
  grandparent
  `5efe6ea39e8687e0f57edc74187e46877770c1e6` (token 5efe6ea),
  subject
  `work: push155 record, status64, release56, shafix57 race, assets69, tmpimage57`.
- Recorded end snapshot (`logs/phase-assets72-snapshot-end.log`):
  HEAD_SHORT 45e85b6, token 45e85b6, HEAD_FULL
  `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9`,
  parent
  `9c16c7472f13bdea40eab67cb9bec95db2085b72` (token 9c16c74),
  grandparent
  `5efe6ea39e8687e0f57edc74187e46877770c1e6` (token 5efe6ea),
  subject
  `work: push155 record, status64, release56, shafix57 race, assets69, tmpimage57`.
  HEAD stable between start and end snapshots (45e85b6 -> 45e85b6):
  PUSH156 audit present on disk at both snapshots, not yet committed
  at end snapshot (volatile, concurrent push lane).
- HEAD actual: 45e85b6 at start snapshot and 45e85b6 at end snapshot —
  start full 45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 verified above;
  end full 45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 verified above;
  briefed token 9c16c74 superseded (PUSH155 commit landed before this
  lane, parent token 9c16c74 verified; 45e85b6 verified live);
  tokens 45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH156-AUDIT.md` PRESENT at start+end snapshots (3799 B, uncommitted at HEAD 45e85b6);
  `PUSH157-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH155-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 45e85b6);
  `PUSH154-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 45e85b6);
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 45e85b6);
  `PUSH152-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 45e85b6);
  `PUSH151-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE65-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS65-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE64-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS64-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS63-AUDIT.md` PRESENT at start+end snapshots.
- PUSH157 may land note: HEAD already at PUSH155 commit 45e85b6 at
  start snapshot (9c16c74 parent verified); PUSH157 may land note —
  a PUSH156 audit (3799 B PRESENT at start+end, uncommitted at HEAD 45e85b6)
  landed before this lane and a PUSH156/PUSH157 bundle may advance HEAD beyond
  45e85b6; PUSH156 audit PRESENT at start+end snapshots, uncommitted;
  PUSH157 audit ABSENT at start+end snapshots.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (45e85b6, 9c16c74, 5efe6ea + full forms).
  PUSH156 may land note carried for continuity (PUSH156 audit PRESENT,
  uncommitted at HEAD 45e85b6).
  PUSH155 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets72.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8426840064`, ASSETS71 start
8443219968 delta -16379904 + arithmetic 8426840064-8443219968=-16379904,
ASSETS71 end 8441384960 delta -14544896 + arithmetic
8426840064-8441384960=-14544896,
gate 7441920000 + margin 984920064 + arithmetic
8426840064-7441920000=984920064 + PASS, end DF 8433426432 delta
+6586368 + arithmetic 8433426432-8426840064=6586368 + end margin
991506432 + arithmetic 8433426432-7441920000=991506432,
TMPIMAGE64 probe 8442720256 delta -15880192 + margin 1000800256 + arithmetic 8426840064-8442720256=-15880192,
TMPIMAGE63 probe 8446853120 delta -20013056 + margin 1004933120 + arithmetic 8426840064-8446853120=-20013056,
TMPIMAGE62 probe 8456630272 delta -29790208 + margin 1014710272 + arithmetic 8426840064-8456630272=-29790208,
STATUS64 live 8449015808 delta -22175744 + margin 1007095808 + arithmetic 8426840064-8449015808=-22175744,
STATUS64 end 8449011712 delta -22171648 + margin 1007091712 + arithmetic 8426840064-8449011712=-22171648,
STATUS63 live 8462823424 delta -35983360 + margin 1020903424 + arithmetic 8426840064-8462823424=-35983360,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full
HEAD token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full parent token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full grandparent token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH157 may land note + PUSH156 may land note + PUSH155 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE65-AUDIT.md` ABSENT token,
`STATUS65-AUDIT.md` ABSENT token,
`TMPIMAGE64-AUDIT.md` PRESENT token,
`STATUS64-AUDIT.md` PRESENT token,
`STATUS63-AUDIT.md` PRESENT token,
`TMPIMAGE63-AUDIT.md` PRESENT token,
`ASSETS71-AUDIT.md` PRESENT token,
`PUSH157-AUDIT.md` ABSENT token,
`PUSH156-AUDIT.md` PRESENT token,
`PUSH155-AUDIT.md` PRESENT token,
`PUSH154-AUDIT.md` PRESENT token,
`PUSH153-AUDIT.md` PRESENT token,
`PUSH152-AUDIT.md` PRESENT token,
`PUSH151-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.180/17.684/16.184 +
16.159/17.663/16.162 + 16.148/17.652/16.151 +
16.122/17.626/16.126 + 16.115/17.619/16.119 +
16.076/17.580/16.079,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE65/STATUS65/TMPIMAGE64/STATUS64/STATUS63/
PUSH157/PUSH156/PUSH155/PUSH154/PUSH153/PUSH152 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets72-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets72/seed-audit.md`, df
  token flipped `DF_FREE 8426840064`->`DF_FREE 8426840065`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets72-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets72-harness-postclean.log`), seed FAIL
  (`logs/phase-assets72-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets72-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets72.py`,
`logs/phase-assets72-*.log`.
