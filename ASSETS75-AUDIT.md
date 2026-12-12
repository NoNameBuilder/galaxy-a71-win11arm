# ASSETS75 audit — disk + out/ assets snapshot #75 (report only)

Lane ASSETS75. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets75/` (removed at end, verified absent).
Logs: `logs/phase-assets75-*.log`. Harness: `scripts/test-assets75.py`.

Sources read: `ASSETS74-AUDIT.md` (DF 8417214464 start ->
8416505856 end, margin +975294464 start / +974585856 end,
HEAD 8c766bfb at its snapshots, parent ac4bf5b,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE67 ABSENT-at-start then PRESENT-at-end then,
STATUS67 ABSENT then,
PUSH158 PRESENT then, PUSH159 ABSENT then),
`TMPIMAGE68-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 18576 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8412061696),
`STATUS67-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 45178 B).
`STATUS66-AUDIT.md` PRESENT as context (DF live 8425762816 margin
+983842816 at its snapshot, HEAD ac4bf5b at its snapshot).
`TMPIMAGE67-AUDIT.md` PRESENT as context (probe DF
8421810176; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets75-snapshot.log`, rc0, scratch
`tmp/phase-assets75/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets75-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets75-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:28:50+02:00 start,
2026-12-12T04:28:59+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS74; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets75-snapshot.log`):
DF_FREE 8409247744

Arithmetic: 8409247744-8417214464=-7966720
Arithmetic: 8409247744-8416505856=-7258112
Arithmetic: 8409247744-8423161856=-13914112
Arithmetic: 8409247744-8421191680=-11943936
Arithmetic: 8409247744-8426840064=-17592320
Arithmetic: 8409247744-8433426432=-24178688
Arithmetic: 8409247744-8443219968=-33972224
Arithmetic: 8409247744-8441384960=-32137216
Arithmetic: 8409247744-8448790528=-39542784
Arithmetic: 8409247744-8450273280=-41025536
Arithmetic: 8409247744-8412061696=-2813952
Arithmetic: 8409247744-8421810176=-12562432
Arithmetic: 8409247744-8427536384=-18288640
Arithmetic: 8409247744-8427184128=-17936384
Arithmetic: 8409247744-8442720256=-33472512
Arithmetic: 8409247744-8416694272=-7446528
Arithmetic: 8409247744-8425762816=-16515072
Arithmetic: 8409247744-8449015808=-39768064
Arithmetic: 8409247744-7441920000=967327744
Arithmetic: 8408662016-8409247744=-585728
Arithmetic: 8408662016-7441920000=966742016
Arithmetic: 8408662016-8417214464=-8552448
Arithmetic: 8408662016-8416505856=-7843840
Arithmetic: 8408662016-8423161856=-14499840
Arithmetic: 8408662016-8421191680=-12529664
Arithmetic: 8408662016-8412061696=-3399680
Arithmetic: 8408662016-8421810176=-13148160
Arithmetic: 8408662016-8427536384=-18874368
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS75 now (start snapshot) | 8409247744 | — |
| ASSETS74 start baseline | 8417214464 | -7966720 |
| ASSETS74 end baseline | 8416505856 | -7258112 |
| ASSETS73 start baseline | 8423161856 | -13914112 |
| ASSETS73 end baseline | 8421191680 | -11943936 |
| ASSETS72 start baseline | 8426840064 | -17592320 |
| ASSETS72 end baseline | 8433426432 | -24178688 |
| ASSETS71 start baseline | 8443219968 | -33972224 |
| ASSETS71 end baseline | 8441384960 | -32137216 |
| ASSETS70 start baseline | 8448790528 | -39542784 |
| ASSETS70 end baseline | 8450273280 | -41025536 |
| TMPIMAGE68 probe baseline | 8412061696 | -2813952 |
| TMPIMAGE67 probe baseline | 8421810176 | -12562432 |
| TMPIMAGE66 probe baseline | 8427536384 | -18288640 |
| TMPIMAGE65 probe baseline | 8427184128 | -17936384 |
| TMPIMAGE64 probe baseline | 8442720256 | -33472512 |
| STATUS67 live baseline | 8416694272 | -7446528 |
| STATUS66 live baseline | 8425762816 | -16515072 |
| STATUS64 live baseline | 8449015808 | -39768064 |
| Build gate | 7441920000 | +967327744 margin now |

Gate verdict: live free 8409247744 B ≥ 7441920000 B build gate — PASS,
margin +967327744 B. Vs ASSETS74 start 8417214464: -7966720 B
(margin +975294464 at its start); vs ASSETS74 end 8416505856:
-7258112 B (margin +974585856 at its end); vs ASSETS73 start
8423161856: -13914112 B (margin +981241856 at its start); vs
ASSETS73 end 8421191680: -11943936 B (margin +979271680 at its end); vs
ASSETS72 start 8426840064: -17592320 B (margin +984920064 at its start); vs
ASSETS72 end 8433426432: -24178688 B (margin +991506432 at its end); vs
ASSETS71 start 8443219968: -33972224 B (margin +1001299968 at its start); vs
ASSETS71 end 8441384960: -32137216 B (margin +999464960 at its end); vs
ASSETS70 start 8448790528: -39542784 B (margin +1006870528 at its start); vs
ASSETS70 end 8450273280: -41025536 B (margin +1008353280 at its end);
vs TMPIMAGE68 probe 8412061696: -2813952 B (margin +970141696 at its probe);
vs TMPIMAGE67 probe 8421810176: -12562432 B (margin +979890176 at its probe); vs TMPIMAGE66 probe 8427536384: -18288640 B (margin +985616384 at its
probe); vs TMPIMAGE65 probe 8427184128: -17936384 B (margin +985264128 at its
probe); vs TMPIMAGE64 probe 8442720256: -33472512 B (margin +1000800256 at its
probe); vs STATUS67 live 8416694272: -7446528 B (margin +974774272 at its snapshot);
vs STATUS66 live 8425762816: -16515072 B (margin +983842816 at its snapshot);
vs STATUS64 live 8449015808: -39768064 B (margin +1007095808 at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8409247744 -> 8408662016 -585728 B, still PASS
margin +966742016 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-75 margin series declining ~10335MB down to ~967MB band
(1006870528 -> 1008353280 -> 1001299968 -> 999464960 -> 984920064 ->
991506432 -> 981241856 -> 979271680 -> 975294464 -> 974585856 ->
970141696 -> 967327744) noted —
margin declining series noted, single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets75-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS74 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS74 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS74 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE68/STATUS67 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS74).

Live names at start snapshot (exact, `logs/phase-assets75-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS74/TMPIMAGE68. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets75-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS74 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE68,
now (2026-12-12T04:28+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE68/ASSETS74, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE64 probe 16.115/17.619/16.119h remaining;
at ASSETS72 start 16.076/17.580/16.079h remaining;
at TMPIMAGE65 probe 16.077/17.581/16.081h remaining;
at TMPIMAGE66 probe 16.056/17.560/16.060h remaining;
at ASSETS73 start 16.041/17.546/16.045h remaining;
at TMPIMAGE67 probe 16.024/17.528/16.028h remaining;
at ASSETS74 start 16.011/17.515/16.015h remaining;
at TMPIMAGE68 probe 15.990/17.495/15.994h remaining;
at this lane start 15.963/17.467/15.967h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE68 sibling (this lane — present at start+end):
`TMPIMAGE68-AUDIT.md` PRESENT at start+end snapshots this lane
(18576 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE68, DF probe 8412061696 at its probe,
hours 15.990/17.495/15.994 at its probe.
`TMPIMAGE67-AUDIT.md` PRESENT at start+end snapshots (18248 B).
`TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots (17957 B).
`TMPIMAGE65-AUDIT.md` PRESENT at start+end snapshots (19112 B).

STATUS67 sibling (this lane — present at start+end):
`STATUS67-AUDIT.md` PRESENT at start+end snapshots this lane
(45178 B at both snapshots; snapshot-or-absent present).
Tokens carried: `STATUS66-AUDIT.md` PRESENT at start+end snapshots (42679 B).
Tokens carried: DF live 8425762816 margin +983842816 at its snapshot,
HEAD ac4bf5b at its snapshot (full ac4bf5bff93ac13dc7669b9856747d065c78863f there).
`STATUS65-AUDIT.md` PRESENT at start+end snapshots (42219 B).
Tokens carried: DF live 8433233920 margin +991313920 at its snapshot,
HEAD 45e85b6 at its snapshot.
`STATUS64-AUDIT.md` PRESENT at start+end snapshots (42022 B both).
STATUS67 tokens carried: DF live 8416694272 margin +974774272 at its snapshot,
HEAD 8c766bf at its snapshot (full 8c766bfb89689084da9d1e55b34c3a530088ac76 there).

`ASSETS74-AUDIT.md` PRESENT at start+end snapshots (19517 B).
`ASSETS73-AUDIT.md` PRESENT at start+end snapshots (17448 B).
`ASSETS72-AUDIT.md` PRESENT at start+end snapshots (18874 B).
`PUSH159-AUDIT.md` PRESENT at start+end snapshots (3842 B,
records commit 88539c51; landed post-ASSETS74-snapshot).
`PUSH160-AUDIT.md` ABSENT at start snapshot (3790 B at end, see below).
`PUSH158-AUDIT.md` PRESENT at start+end snapshots (3832 B,
committed at HEAD cfdbd53 chain).
`PUSH157-AUDIT.md` PRESENT at start+end snapshots (3616 B).
`PUSH156-AUDIT.md` PRESENT at start+end snapshots (3799 B).
`PUSH155-AUDIT.md` PRESENT at start+end snapshots (4029 B).
`PUSH154-AUDIT.md` PRESENT at start+end snapshots (3734 B).
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 88539c51 PUSH159 verified live as
  parent at start snapshot — HEAD advanced beyond ASSETS74 HEAD
  8c766bfb (PUSH159 commit 88539c51 landed post-ASSETS74-snapshot, then
  PUSH160 commit cfdbd53), parent 88539c51 token 88539c51.
- Recorded start snapshot (`logs/phase-assets75-snapshot.log`):
  HEAD_SHORT cfdbd53, token cfdbd53, token cfdbd532, HEAD_FULL
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`,
  parent
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token 88539c51, short 88539c5),
  grandparent
  `8c766bfb89689084da9d1e55b34c3a530088ac76` (token 8c766bfb, short 8c766bf),
  great-grandparent
  `ac4bf5bff93ac13dc7669b9856747d065c78863f` (token ac4bf5bf, short ac4bf5b),
  subject
  `work: push159 record, status67, release59, health87, assets73, tmpimage61`.
  Parent subject
  `work: push158 record, status66, release58, health86, assets72, tmpimage60`.
- Recorded end snapshot (`logs/phase-assets75-snapshot-end.log`):
  HEAD_SHORT cfdbd53, token cfdbd53, token cfdbd532, HEAD_FULL
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`,
  parent
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token 88539c51),
  grandparent
  `8c766bfb89689084da9d1e55b34c3a530088ac76` (token 8c766bfb),
  subject
  `work: push159 record, status67, release59, health87, assets73, tmpimage61`.
  HEAD stable between start and end snapshots (cfdbd53 -> cfdbd53):
  PUSH160 audit landed between snapshots (ABSENT at start, PRESENT at end).
- HEAD actual: cfdbd53 at start snapshot and cfdbd53 at end snapshot —
  start full cfdbd53255a7923924e467483b7e52ccb9d1950f verified above;
  end full cfdbd53255a7923924e467483b7e52ccb9d1950f verified above;
  briefed token 88539c51 verified live as parent (PUSH159 commit,
  subject push158 record above, PUSH159-AUDIT.md PRESENT at start+end);
  briefed ASSETS74 token 8c766bfb superseded (now grandparent, verified);
  tokens cfdbd53255a7923924e467483b7e52ccb9d1950f, cfdbd532, cfdbd53,
  88539c51d96bc075d0d8d3593b4fab2a32d5b63c, 88539c51, 88539c5,
  8c766bfb89689084da9d1e55b34c3a530088ac76, 8c766bfb, 8c766bf,
  ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH160-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot (3790 B);
  `PUSH159-AUDIT.md` PRESENT at start+end snapshots (3842 B, committed 88539c51, now parent of HEAD cfdbd53);
  `PUSH158-AUDIT.md` PRESENT at start+end snapshots (3832 B);
  `PUSH157-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH156-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH155-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH154-AUDIT.md` PRESENT at start+end snapshots;
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE68-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS67-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE67-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS66-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS65-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS64-AUDIT.md` PRESENT at start+end snapshots.
- PUSH160 may land note: HEAD already at PUSH159-record commit cfdbd53 at
  start snapshot (88539c51 parent verified, PUSH159 landed post-ASSETS74);
  PUSH160 may land note —
  a PUSH159 audit (3842 B PRESENT at start+end, committed 88539c51)
  landed before this lane and a PUSH160 bundle advanced HEAD to cfdbd53;
  PUSH160 audit ABSENT at start snapshot, PRESENT at end snapshot (3790 B);
  PUSH159 audit PRESENT at start+end snapshots, committed parent.
  A further bundle may advance HEAD beyond cfdbd53 (PUSH161 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (cfdbd53, 88539c51, 8c766bfb, ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH159 may land note carried for continuity (superseded, landed).
  PUSH158 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets75.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8409247744`, ASSETS74 start
8417214464 delta -7966720 + arithmetic 8409247744-8417214464=-7966720,
ASSETS74 end 8416505856 delta -7258112 + arithmetic
8409247744-8416505856=-7258112,
gate 7441920000 + margin 967327744 + arithmetic
8409247744-7441920000=967327744 + PASS, end DF 8408662016 delta
-585728 + arithmetic 8408662016-8409247744=-585728 + end margin
966742016 + arithmetic 8408662016-7441920000=966742016,
TMPIMAGE68 probe 8412061696 delta -2813952 + margin 970141696 + arithmetic 8409247744-8412061696=-2813952,
TMPIMAGE67 probe 8421810176 delta -12562432 + margin 979890176 + arithmetic 8409247744-8421810176=-12562432,
TMPIMAGE66 probe 8427536384 delta -18288640 + margin 985616384 + arithmetic 8409247744-8427536384=-18288640,
TMPIMAGE65 probe 8427184128 delta -17936384 + margin 985264128 + arithmetic 8409247744-8427184128=-17936384,
TMPIMAGE64 probe 8442720256 delta -33472512 + margin 1000800256 + arithmetic 8409247744-8442720256=-33472512,
STATUS67 live 8416694272 delta -7446528 + margin 974774272 + arithmetic 8409247744-8416694272=-7446528,
STATUS66 live 8425762816 margin 983842816,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, cfdbd53255a7923924e467483b7e52ccb9d1950f full
HEAD token + cfdbd532 token + cfdbd53 token +
88539c51d96bc075d0d8d3593b4fab2a32d5b63c full parent token + 88539c51 token + 88539c5 token +
8c766bfb89689084da9d1e55b34c3a530088ac76 full grandparent token + 8c766bfb token + 8c766bf token +
ac4bf5bff93ac13dc7669b9856747d065c78863f full token + ac4bf5bf token + ac4bf5b token +
45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full token + 45e85b69 token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH160 may land note + PUSH159 may land note + PUSH158 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE68-AUDIT.md` PRESENT token,
`STATUS67-AUDIT.md` PRESENT token,
`TMPIMAGE67-AUDIT.md` PRESENT token,
`STATUS66-AUDIT.md` PRESENT token,
`TMPIMAGE66-AUDIT.md` PRESENT token,
`STATUS65-AUDIT.md` PRESENT token,
`STATUS64-AUDIT.md` PRESENT token,
`ASSETS74-AUDIT.md` PRESENT token,
`PUSH160-AUDIT.md` ABSENT at start token,
`PUSH160-AUDIT.md` PRESENT at end token,
`PUSH159-AUDIT.md` PRESENT token,
`PUSH158-AUDIT.md` PRESENT token,
`PUSH157-AUDIT.md` PRESENT token,
`PUSH156-AUDIT.md` PRESENT token,
`PUSH155-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.115/17.619/16.119 +
16.076/17.580/16.079 + 16.077/17.581/16.081 +
16.056/17.560/16.060 + 16.041/17.546/16.045 +
16.024/17.528/16.028 + 16.011/17.515/16.015 +
15.990/17.495/15.994 + 15.963/17.467/15.967,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE68/STATUS67/TMPIMAGE67/STATUS66/TMPIMAGE66/STATUS65/STATUS64/
PUSH160/PUSH159/PUSH158/PUSH157/PUSH156/PUSH155 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets75-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets75/seed-audit.md`, df
  token flipped `DF_FREE 8409247744`->`DF_FREE 8409247745`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets75-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets75-harness-postclean.log`), seed FAIL
  (`logs/phase-assets75-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets75-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets75.py`,
`logs/phase-assets75-*.log`.
