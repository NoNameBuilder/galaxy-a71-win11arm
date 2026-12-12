# ASSETS76 audit — disk + out/ assets snapshot #76 (report only)

Lane ASSETS76. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets76/` (removed at end, verified absent).
Logs: `logs/phase-assets76-*.log`. Harness: `scripts/test-assets76.py`.

Sources read: `ASSETS75-AUDIT.md` (DF 8409247744 start ->
8408662016 end, margin +967327744 start / +966742016 end,
HEAD cfdbd532 at its snapshots, parent 88539c51,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE68 PRESENT then, STATUS67 PRESENT then,
PUSH160 ABSENT-at-start then PRESENT-at-end then),
`TMPIMAGE70-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 19149 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8404451328),
`STATUS69-AUDIT.md` sibling snapshot-or-absent (ABSENT at
start+end snapshots this lane).
`STATUS68-AUDIT.md` PRESENT as context (44216 B).
`TMPIMAGE69-AUDIT.md` PRESENT as context (probe DF
8403927040; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets76-snapshot.log`, rc0, scratch
`tmp/phase-assets76/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets76-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets76-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:32:17+02:00 start,
2026-12-12T04:32:20+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS75; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets76-snapshot.log`):
DF_FREE 8405172224

Arithmetic: 8405172224-8409247744=-4075520
Arithmetic: 8405172224-8408662016=-3489792
Arithmetic: 8405172224-8417214464=-12042240
Arithmetic: 8405172224-8416505856=-11333632
Arithmetic: 8405172224-8423161856=-17989632
Arithmetic: 8405172224-8421191680=-16019456
Arithmetic: 8405172224-8426840064=-21667840
Arithmetic: 8405172224-8433426432=-28254208
Arithmetic: 8405172224-8443219968=-38047744
Arithmetic: 8405172224-8441384960=-36212736
Arithmetic: 8405172224-8448790528=-43618304
Arithmetic: 8405172224-8450273280=-45101056
Arithmetic: 8405172224-8404451328=720896
Arithmetic: 8405172224-8403927040=1245184
Arithmetic: 8405172224-8412061696=-6889472
Arithmetic: 8405172224-8421810176=-16637952
Arithmetic: 8405172224-8427536384=-22364160
Arithmetic: 8405172224-8427184128=-22011904
Arithmetic: 8405172224-8442720256=-37548032
Arithmetic: 8405172224-8416694272=-11522048
Arithmetic: 8405172224-8425762816=-20590592
Arithmetic: 8405172224-8449015808=-43843584
Arithmetic: 8405172224-7441920000=963252224
Arithmetic: 8404602880-8405172224=-569344
Arithmetic: 8404602880-7441920000=962682880
Arithmetic: 8404602880-8409247744=-4644864
Arithmetic: 8404602880-8408662016=-4059136
Arithmetic: 8404602880-8417214464=-12611584
Arithmetic: 8404602880-8416505856=-11902976
Arithmetic: 8404602880-8423161856=-18558976
Arithmetic: 8404602880-8421191680=-16588800
Arithmetic: 8404602880-8404451328=151552
Arithmetic: 8404602880-8403927040=675840
Arithmetic: 8404602880-8412061696=-7458816
Arithmetic: 8404602880-8421810176=-17207296
Arithmetic: 8404602880-8427536384=-22933504
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS76 now (start snapshot) | 8405172224 | — |
| ASSETS75 start baseline | 8409247744 | -4075520 |
| ASSETS75 end baseline | 8408662016 | -3489792 |
| ASSETS74 start baseline | 8417214464 | -12042240 |
| ASSETS74 end baseline | 8416505856 | -11333632 |
| ASSETS73 start baseline | 8423161856 | -17989632 |
| ASSETS73 end baseline | 8421191680 | -16019456 |
| ASSETS72 start baseline | 8426840064 | -21667840 |
| ASSETS72 end baseline | 8433426432 | -28254208 |
| ASSETS71 start baseline | 8443219968 | -38047744 |
| ASSETS71 end baseline | 8441384960 | -36212736 |
| ASSETS70 start baseline | 8448790528 | -43618304 |
| ASSETS70 end baseline | 8450273280 | -45101056 |
| TMPIMAGE70 probe baseline | 8404451328 | +720896 |
| TMPIMAGE69 probe baseline | 8403927040 | +1245184 |
| TMPIMAGE68 probe baseline | 8412061696 | -6889472 |
| TMPIMAGE67 probe baseline | 8421810176 | -16637952 |
| TMPIMAGE66 probe baseline | 8427536384 | -22364160 |
| TMPIMAGE65 probe baseline | 8427184128 | -22011904 |
| TMPIMAGE64 probe baseline | 8442720256 | -37548032 |
| STATUS67 live baseline | 8416694272 | -11522048 |
| STATUS66 live baseline | 8425762816 | -20590592 |
| STATUS64 live baseline | 8449015808 | -43843584 |
| Build gate | 7441920000 | +963252224 margin now |

Gate verdict: live free 8405172224 B ≥ 7441920000 B build gate — PASS,
margin +963252224 B. Vs ASSETS75 start 8409247744: -4075520 B
(margin +967327744 at its start); vs ASSETS75 end 8408662016:
-3489792 B (margin +966742016 at its end); vs ASSETS74 start
8417214464: -12042240 B (margin +975294464 at its start); vs
ASSETS74 end 8416505856: -11333632 B (margin +974585856 at its end);
vs TMPIMAGE70 probe 8404451328: +720896 B (margin +962531328 at its probe);
vs TMPIMAGE69 probe 8403927040: +1245184 B (margin +962007040 at its probe);
vs TMPIMAGE68 probe 8412061696: -6889472 B (margin +970141696 at its probe);
older margins at their snapshots: ASSETS73 start +981241856, ASSETS73 end
+979271680, ASSETS72 end +991506432, ASSETS71 end +999464960, ASSETS70 end
+1008353280, TMPIMAGE67 probe +979890176, TMPIMAGE66 probe +985616384,
TMPIMAGE65 probe +985264128, TMPIMAGE64 probe +1000800256, STATUS66 live
+983842816, STATUS64 live +1007095808.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8405172224 -> 8404602880 -569344 B, still PASS
margin +962682880 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-76 margin series declining ~10335MB down to ~963MB band
(1006870528 -> 975294464 -> 967327744 -> 966742016 -> 962531328 ->
963252224) noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~966MB at ASSETS75 end, now ~963MB at start,
~962MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets76-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS75 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS75 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS75 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE70/STATUS69 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS75).

Live names at start snapshot (exact, `logs/phase-assets76-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS75/TMPIMAGE70. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets76-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS75 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE70,
now (2026-12-12T04:32+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE70/ASSETS75, not re-measured this lane).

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
at this lane start 15.905/17.409/15.909h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE70 sibling (this lane — present at start+end):
`TMPIMAGE70-AUDIT.md` PRESENT at start+end snapshots this lane
(19149 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE70, DF probe 8404451328 at its probe,
hours 15.924/17.428/15.928 at its probe.
`TMPIMAGE69-AUDIT.md` PRESENT at start+end snapshots (19665 B).
`TMPIMAGE68-AUDIT.md` PRESENT at start+end snapshots (18576 B).

STATUS69 sibling (this lane — absent at start+end):
`STATUS69-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent absent).
`STATUS68-AUDIT.md` PRESENT at start+end snapshots (44216 B).
`STATUS67-AUDIT.md` PRESENT at start+end snapshots (45178 B).
Tokens carried: DF live 8416694272 margin +974774272 at STATUS67 snapshot,
HEAD 8c766bf at its snapshot (full 8c766bfb89689084da9d1e55b34c3a530088ac76 there).
`STATUS66-AUDIT.md` PRESENT at start+end snapshots (42679 B).

`ASSETS75-AUDIT.md` PRESENT at start+end snapshots (21649 B).
`ASSETS74-AUDIT.md` PRESENT at start+end snapshots (19517 B).
`PUSH161-AUDIT.md` ABSENT at start+end snapshots (may land).
`PUSH160-AUDIT.md` PRESENT at start+end snapshots (3790 B,
records commit cfdbd53; landed post-ASSETS75-start).
`PUSH159-AUDIT.md` PRESENT at start+end snapshots (3842 B,
committed at HEAD cfdbd53 chain parent).
`PUSH158-AUDIT.md` PRESENT at start+end snapshots (3832 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD cfdbd532 PUSH160 verified live at
  start snapshot — HEAD unchanged vs ASSETS75 HEAD cfdbd532
  (PUSH160 commit cfdbd53, parent 88539c51 token 88539c51).
- Recorded start snapshot (`logs/phase-assets76-snapshot.log`):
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
- Recorded end snapshot (`logs/phase-assets76-snapshot-end.log`):
  HEAD_SHORT cfdbd53, token cfdbd53, token cfdbd532, HEAD_FULL
  `cfdbd53255a7923924e467483b7e52ccb9d1950f`,
  parent
  `88539c51d96bc075d0d8d3593b4fab2a32d5b63c` (token 88539c51),
  grandparent
  `8c766bfb89689084da9d1e55b34c3a530088ac76` (token 8c766bfb),
  subject
  `work: push159 record, status67, release59, health87, assets73, tmpimage61`.
  HEAD stable between start and end snapshots (cfdbd53 -> cfdbd53):
  PUSH161 audit ABSENT at both snapshots.
- HEAD actual: cfdbd53 at start snapshot and cfdbd53 at end snapshot —
  start full cfdbd53255a7923924e467483b7e52ccb9d1950f verified above;
  end full cfdbd53255a7923924e467483b7e52ccb9d1950f verified above;
  briefed token cfdbd532 verified live as HEAD (PUSH160 commit,
  subject push159 record above, PUSH160-AUDIT.md PRESENT at start+end);
  briefed ASSETS75 token cfdbd532 unchanged (verified);
  tokens cfdbd53255a7923924e467483b7e52ccb9d1950f, cfdbd532, cfdbd53,
  88539c51d96bc075d0d8d3593b4fab2a32d5b63c, 88539c51, 88539c5,
  8c766bfb89689084da9d1e55b34c3a530088ac76, 8c766bfb, 8c766bf,
  ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH161-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH160-AUDIT.md` PRESENT at start+end snapshots (3790 B);
  `TMPIMAGE70-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS69-AUDIT.md` ABSENT at start+end snapshots;
  `STATUS68-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS67-AUDIT.md` PRESENT at start+end snapshots.
- PUSH161 may land note: HEAD already at PUSH160-record commit cfdbd53 at
  start snapshot (88539c51 parent verified, PUSH160 landed post-ASSETS75-start);
  PUSH161 may land note —
  a PUSH160 audit (3790 B PRESENT at start+end, committed cfdbd53)
  landed before this lane and HEAD remains cfdbd53;
  PUSH161 audit ABSENT at start+end snapshots.
  A further bundle may advance HEAD beyond cfdbd53 (PUSH161 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (cfdbd53, 88539c51, 8c766bfb, ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH160 may land note carried for continuity (superseded, landed).
  PUSH159 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets76.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8405172224`, ASSETS75 start
8409247744 delta -4075520 + arithmetic 8405172224-8409247744=-4075520,
ASSETS75 end 8408662016 delta -3489792 + arithmetic
8405172224-8408662016=-3489792,
gate 7441920000 + margin 963252224 + arithmetic
8405172224-7441920000=963252224 + PASS, end DF 8404602880 delta
-569344 + arithmetic 8404602880-8405172224=-569344 + end margin
962682880 + arithmetic 8404602880-7441920000=962682880,
TMPIMAGE70 probe 8404451328 delta +720896 + margin 962531328 + arithmetic 8405172224-8404451328=720896,
TMPIMAGE69 probe 8403927040 delta +1245184 + margin 962007040 + arithmetic 8405172224-8403927040=1245184,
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
PUSH161 may land note + PUSH160 may land note + PUSH159 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE70-AUDIT.md` PRESENT token,
`STATUS69-AUDIT.md` ABSENT token,
`STATUS68-AUDIT.md` PRESENT token,
`STATUS67-AUDIT.md` PRESENT token,
`TMPIMAGE69-AUDIT.md` PRESENT token,
`ASSETS75-AUDIT.md` PRESENT token,
`PUSH161-AUDIT.md` ABSENT token,
`PUSH160-AUDIT.md` PRESENT token,
`PUSH159-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.924/17.428/15.928 + 15.946/17.450/15.950 +
15.963/17.467/15.967 + 15.905/17.409/15.909,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE70/STATUS69/STATUS68/STATUS67/TMPIMAGE69/
PUSH161/PUSH160/PUSH159 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets76-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets76/seed-audit.md`, df
  token flipped `DF_FREE 8405172224`->`DF_FREE 8405172225`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets76-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets76-harness-postclean.log`), seed FAIL
  (`logs/phase-assets76-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets76-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets76.py`,
`logs/phase-assets76-*.log`.
