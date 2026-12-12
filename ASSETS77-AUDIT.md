# ASSETS77 audit — disk + out/ assets snapshot #77 (report only)

Lane ASSETS77. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets77/` (removed at end, verified absent).
Logs: `logs/phase-assets77-*.log`. Harness: `scripts/test-assets77.py`.

Sources read: `ASSETS76-AUDIT.md` (DF 8405172224 start ->
8404602880 end, margin +963252224 start / +962682880 end,
HEAD cfdbd532 snapshot live d8f87e52 PUSH161,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE70 PRESENT then, STATUS69 ABSENT-at-ASSETS76-then-PRESENT-now),
`TMPIMAGE71-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 18898 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8397242368),
`STATUS70-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane).
`STATUS69-AUDIT.md` PRESENT as context (50576 B).
`TMPIMAGE70-AUDIT.md` PRESENT as context (probe DF
8404451328; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets77-snapshot.log`, rc0, scratch
`tmp/phase-assets77/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets77-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets77-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:34:06+02:00 start,
2026-12-12T04:34:11+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS76; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets77-snapshot.log`):
DF_FREE 8396820480

Arithmetic: 8396820480-8405172224=-8351744
Arithmetic: 8396820480-8404602880=-7782400
Arithmetic: 8396820480-8409247744=-12427264
Arithmetic: 8396820480-8408662016=-11841536
Arithmetic: 8396820480-8417214464=-20393984
Arithmetic: 8396820480-8416505856=-19685376
Arithmetic: 8396820480-8423161856=-26341376
Arithmetic: 8396820480-8421191680=-24371200
Arithmetic: 8396820480-8426840064=-30019584
Arithmetic: 8396820480-8433426432=-36605952
Arithmetic: 8396820480-8443219968=-46399488
Arithmetic: 8396820480-8441384960=-44564480
Arithmetic: 8396820480-8448790528=-51970048
Arithmetic: 8396820480-8450273280=-53452800
Arithmetic: 8396820480-8397242368=-421888
Arithmetic: 8396820480-8404451328=-7630848
Arithmetic: 8396820480-8403927040=-7106560
Arithmetic: 8396820480-8412061696=-15241216
Arithmetic: 8396820480-8421810176=-24989696
Arithmetic: 8396820480-8427536384=-30715904
Arithmetic: 8396820480-8427184128=-30363648
Arithmetic: 8396820480-8442720256=-45899776
Arithmetic: 8396820480-8416694272=-19873792
Arithmetic: 8396820480-8425762816=-28942336
Arithmetic: 8396820480-8449015808=-52195328
Arithmetic: 8396820480-7441920000=954900480
Arithmetic: 8398221312-8396820480=1400832
Arithmetic: 8398221312-7441920000=956301312
Arithmetic: 8398221312-8405172224=-6948912
Arithmetic: 8398221312-8404602880=-6381568
Arithmetic: 8398221312-8397242368=978944
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS77 now (start snapshot) | 8396820480 | — |
| ASSETS76 start baseline | 8405172224 | -8351744 |
| ASSETS76 end baseline | 8404602880 | -7782400 |
| ASSETS75 start baseline | 8409247744 | -12427264 |
| ASSETS75 end baseline | 8408662016 | -11841536 |
| ASSETS74 start baseline | 8417214464 | -20393984 |
| ASSETS74 end baseline | 8416505856 | -19685376 |
| ASSETS73 start baseline | 8423161856 | -26341376 |
| ASSETS73 end baseline | 8421191680 | -24371200 |
| ASSETS72 start baseline | 8426840064 | -30019584 |
| ASSETS72 end baseline | 8433426432 | -36605952 |
| ASSETS71 start baseline | 8443219968 | -46399488 |
| ASSETS71 end baseline | 8441384960 | -44564480 |
| ASSETS70 start baseline | 8448790528 | -51970048 |
| ASSETS70 end baseline | 8450273280 | -53452800 |
| TMPIMAGE71 probe baseline | 8397242368 | -421888 |
| TMPIMAGE70 probe baseline | 8404451328 | -7630848 |
| TMPIMAGE69 probe baseline | 8403927040 | -7106560 |
| TMPIMAGE68 probe baseline | 8412061696 | -15241216 |
| TMPIMAGE67 probe baseline | 8421810176 | -24989696 |
| TMPIMAGE66 probe baseline | 8427536384 | -30715904 |
| TMPIMAGE65 probe baseline | 8427184128 | -30363648 |
| TMPIMAGE64 probe baseline | 8442720256 | -45899776 |
| STATUS67 live baseline | 8416694272 | -19873792 |
| STATUS66 live baseline | 8425762816 | -28942336 |
| STATUS64 live baseline | 8449015808 | -52195328 |
| Build gate | 7441920000 | +954900480 margin now |

Gate verdict: live free 8396820480 B ≥ 7441920000 B build gate — PASS,
margin +954900480 B. Vs ASSETS76 start 8405172224: -8351744 B
(margin +963252224 at its start); vs ASSETS76 end 8404602880:
-7782400 B (margin +962682880 at its end); vs ASSETS75 start
8409247744: -12427264 B; vs TMPIMAGE71 probe 8397242368: -421888 B
(margin +955322368 at its probe); vs TMPIMAGE70 probe 8404451328:
-7630848 B (margin +962531328 at its probe);
older margins at their snapshots: ASSETS74 start +975294464, ASSETS74 end
+974585856, ASSETS73 start
+981241856, ASSETS72 end +991506432, ASSETS71 end +999464960, ASSETS70 end
+1008353280, TMPIMAGE69 probe +962007040, TMPIMAGE68 probe +970141696,
TMPIMAGE67 probe +979890176, TMPIMAGE66 probe +985616384,
TMPIMAGE65 probe +985264128, TMPIMAGE64 probe +1000800256, STATUS67 live
+974774272, STATUS66 live +983842816, STATUS64 live +1007095808.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8396820480 -> 8398221312 +1400832 B, still PASS
margin +956301312 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-77 margin series declining ~10335MB down to ~963MB band
(1006870528 -> 975294464 -> 967327744 -> 966742016 -> 962682880 -> 955322368 -> 954900480) noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~962MB at ASSETS76 end, now ~954MB at start,
~956MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets77-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS76 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS76 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS76 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE71/STATUS70 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS76).

Live names at start snapshot (exact, `logs/phase-assets77-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS76/TMPIMAGE71. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets77-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS76 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE71,
now (2026-12-12T04:34+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE71/ASSETS76, not re-measured this lane).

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
at ASSETS75 start 15.963/17.467/15.967h remaining;
at TMPIMAGE69 probe 15.946/17.450/15.950h remaining;
at TMPIMAGE70 probe 15.924/17.428/15.928h remaining;
at ASSETS76 start 15.905/17.409/15.909h remaining;
at TMPIMAGE71 probe 15.883/17.387/15.887h remaining;
at this lane start 15.875/17.379/15.879h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE71 sibling (this lane — present at start+end):
`TMPIMAGE71-AUDIT.md` PRESENT at start+end snapshots this lane
(18898 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE71, DF probe 8397242368 at its probe,
hours 15.883/17.387/15.887 at its probe.
`TMPIMAGE70-AUDIT.md` PRESENT at start+end snapshots (19149 B).
`TMPIMAGE69-AUDIT.md` PRESENT at start+end snapshots (19665 B).
`TMPIMAGE68-AUDIT.md` PRESENT at start+end snapshots (18576 B).

STATUS70 sibling (this lane — absent at start+end):
`STATUS70-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent).
`STATUS69-AUDIT.md` PRESENT at start+end snapshots (50576 B).
`STATUS68-AUDIT.md` PRESENT at start+end snapshots (44216 B).
`STATUS67-AUDIT.md` PRESENT at start+end snapshots (45178 B).
Tokens carried: DF live 8416694272 margin +974774272 at STATUS67 snapshot,
HEAD 8c766bf at its snapshot (full 8c766bfb89689084da9d1e55b34c3a530088ac76 there).
`STATUS66-AUDIT.md` PRESENT at start+end snapshots (42679 B).

`ASSETS76-AUDIT.md` PRESENT at start+end snapshots (19434 B).
`ASSETS75-AUDIT.md` PRESENT at start+end snapshots (21649 B).
`PUSH162-AUDIT.md` ABSENT at start+end snapshots (may land).
`PUSH161-AUDIT.md` PRESENT at start+end snapshots (3862 B,
records commit d8f87e5; landed post-ASSETS76-start).
`PUSH160-AUDIT.md` PRESENT at start+end snapshots (3790 B,
committed at HEAD d8f87e5 chain parent subject context).
`PUSH159-AUDIT.md` PRESENT at start+end snapshots (3842 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD d8f87e52 PUSH161 verified live at
  start snapshot — HEAD advanced vs ASSETS76 HEAD cfdbd532
  (PUSH161 commit d8f87e5, parent cfdbd532 token cfdbd532).
- Recorded start snapshot (`logs/phase-assets77-snapshot.log`):
  HEAD_SHORT d8f87e5, token d8f87e5, token d8f87e52, HEAD_FULL
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`,
  parent
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token cfdbd532, short cfdbd53),
  grandparent
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token 88539c51, short 88539c5),
  great-grandparent
  `8c766bfb89689084da9d1e55b34c3a530088ac76` (token 8c766bfb, short 8c766bf),
  subject
  `work: push160 record, status68, release60, health88, assets74, tmpimage62`.
  Parent subject
  `work: push159 record, status67, release59, health87, assets73, tmpimage61`.
- Recorded end snapshot (`logs/phase-assets77-snapshot-end.log`):
  HEAD_SHORT d8f87e5, token d8f87e5, token d8f87e52, HEAD_FULL
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567`,
  parent
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token cfdbd532),
  grandparent
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token 88539c51),
  subject
  `work: push160 record, status68, release60, health88, assets74, tmpimage62`.
  HEAD stable between start and end snapshots (d8f87e5 -> d8f87e5):
  PUSH162 audit ABSENT at both snapshots.
- HEAD actual: d8f87e5 at start snapshot and d8f87e5 at end snapshot —
  start full d8f87e528cec20dd158bd5cbac672e2c0bd57567 verified above;
  end full d8f87e528cec20dd158bd5cbac672e2c0bd57567 verified above;
  briefed token d8f87e52 verified live as HEAD (PUSH161 commit,
  subject push160 record above, PUSH161-AUDIT.md PRESENT at start+end);
  briefed ASSETS76 token cfdbd532 now parent (verified);
  tokens d8f87e528cec20dd158bd5cbac672e2c0bd57567, d8f87e52, d8f87e5,
  cfdbd53255a7923924e467483b7e52ccb9d1950f, cfdbd532, cfdbd53,
  88539c51d96bc075d0d8d3593b4fab2a32d5b63c, 88539c51, 88539c5,
  8c766bfb89689084da9d1e55b34c3a530088ac76, 8c766bfb, 8c766bf,
  ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH162-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH161-AUDIT.md` PRESENT at start+end snapshots (3862 B);
  `TMPIMAGE71-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS70-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS69-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS68-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS67-AUDIT.md` PRESENT at start+end snapshots.
- PUSH162 may land note: HEAD already at PUSH161-record commit d8f87e5 at
  start snapshot (cfdbd532 parent verified, PUSH161 landed post-ASSETS76-start);
  PUSH162 may land note —
  a PUSH161 audit (3862 B PRESENT at start+end, committed d8f87e5)
  landed before this lane and HEAD remains d8f87e5;
  PUSH162 audit ABSENT at start+end snapshots.
  A further bundle may advance HEAD beyond d8f87e5 (PUSH162 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (d8f87e5, cfdbd532, 88539c51, 8c766bfb, ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH161 may land note carried for continuity (superseded, landed).
  PUSH160 may land note carried for continuity.
  PUSH159 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets77.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8396820480`, ASSETS76 start
8405172224 delta -8351744 + arithmetic 8396820480-8405172224=-8351744,
ASSETS76 end 8404602880 delta -7782400 + arithmetic
8396820480-8404602880=-7782400,
gate 7441920000 + margin 954900480 + arithmetic
8396820480-7441920000=954900480 + PASS, end DF 8398221312 delta
+1400832 + arithmetic 8398221312-8396820480=1400832 + end margin
956301312 + arithmetic 8398221312-7441920000=956301312,
TMPIMAGE71 probe 8397242368 delta -421888 + margin 955322368 + arithmetic 8396820480-8397242368=-421888,
TMPIMAGE70 probe 8404451328 delta -7630848 + margin 962531328 + arithmetic 8396820480-8404451328=-7630848,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, d8f87e528cec20dd158bd5cbac672e2c0bd57567 full
HEAD token + d8f87e52 token + d8f87e5 token +
cfdbd53255a7923924e467483b7e52ccb9d1950f full parent token + cfdbd532 token + cfdbd53 token +
88539c51d96bc075d0d8d3593b4fab2a32d5b63c full grandparent token + 88539c51 token + 88539c5 token +
8c766bfb89689084da9d1e55b34c3a530088ac76 full token + 8c766bfb token + 8c766bf token +
ac4bf5bff93ac13dc7669b9856747d065c78863f full token + ac4bf5bf token + ac4bf5b token +
45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full token + 45e85b69 token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH162 may land note + PUSH161 may land note + PUSH160 may land note + PUSH159 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE71-AUDIT.md` PRESENT token,
`STATUS70-AUDIT.md` ABSENT token,
`STATUS69-AUDIT.md` PRESENT token,
`STATUS68-AUDIT.md` PRESENT token,
`STATUS67-AUDIT.md` PRESENT token,
`TMPIMAGE70-AUDIT.md` PRESENT token,
`ASSETS76-AUDIT.md` PRESENT token,
`PUSH162-AUDIT.md` ABSENT token,
`PUSH161-AUDIT.md` PRESENT token,
`PUSH160-AUDIT.md` PRESENT token,
`PUSH159-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.883/17.387/15.887 + 15.905/17.409/15.909 +
15.924/17.428/15.928 + 15.875/17.379/15.879,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE71/STATUS70/STATUS69/STATUS68/STATUS67/TMPIMAGE70/
PUSH162/PUSH161/PUSH160/PUSH159 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets77-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets77/seed-audit.md`, df
  token flipped `DF_FREE 8396820480`->`DF_FREE 8396820481`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets77-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets77-harness-postclean.log`), seed FAIL
  (`logs/phase-assets77-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets77-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets77.py`,
`logs/phase-assets77-*.log`.
