# ASSETS79 audit — disk + out/ assets snapshot #79 (report only)

Lane ASSETS79. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets79/` (removed at end, verified absent).
Logs: `logs/phase-assets79-*.log`. Harness: `scripts/test-assets79.py`.

Sources read: `ASSETS78-AUDIT.md` (DF 8385081344 start ->
8383643648 end, margin +943161344 start / +941723648 end,
HEAD cc38b5bb PUSH162, 15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE72/STATUS70 PRESENT-at-ASSETS78),
`TMPIMAGE73-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 19211 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8388829184),
`STATUS71-AUDIT.md` sibling snapshot-or-absent (PRESENT at
start+end snapshots this lane 44685 B; live DF 8388202496
margin +946282496 at its snapshot, HEAD 9c3d5ff there).
`STATUS70-AUDIT.md` PRESENT as context (51587 B at this lane snapshots).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets79-snapshot.log`, rc0, scratch
`tmp/phase-assets79/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets79-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets79-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:38:41+02:00 start,
2026-12-12T04:38:44+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS78; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets79-snapshot.log`):
DF_FREE 8383721472

Arithmetic: 8383721472-8385081344=-1359872
Arithmetic: 8383721472-8383643648=77824
Arithmetic: 8383721472-8396820480=-13099008
Arithmetic: 8383721472-8398221312=-14499840
Arithmetic: 8383721472-8405172224=-21450752
Arithmetic: 8383721472-8404602880=-20881408
Arithmetic: 8383721472-8409247744=-25526272
Arithmetic: 8383721472-8408662016=-24940544
Arithmetic: 8383721472-8417214464=-33492992
Arithmetic: 8383721472-8388829184=-5107712
Arithmetic: 8383721472-8394588160=-10866688
Arithmetic: 8383721472-8397242368=-13520896
Arithmetic: 8383721472-8404451328=-20729856
Arithmetic: 8383721472-8403927040=-20205568
Arithmetic: 8383721472-8396296192=-12574720
Arithmetic: 8383721472-8388202496=-4481024
Arithmetic: 8383721472-8403820544=-20099072
Arithmetic: 8383721472-8416694272=-32972800
Arithmetic: 8383721472-7441920000=941801472
Arithmetic: 8383574016-8383721472=-147456
Arithmetic: 8383574016-7441920000=941654016
Arithmetic: 8383574016-8385081344=-1507328
Arithmetic: 8383574016-8383643648=-69632
Arithmetic: 8383574016-8388829184=-5255168
Arithmetic: 8383574016-8396820480=-13246464
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS79 now (start snapshot) | 8383721472 | — |
| ASSETS78 start baseline | 8385081344 | -1359872 |
| ASSETS78 end baseline | 8383643648 | +77824 |
| ASSETS77 start baseline | 8396820480 | -13099008 |
| ASSETS77 end baseline | 8398221312 | -14499840 |
| ASSETS76 start baseline | 8405172224 | -21450752 |
| ASSETS76 end baseline | 8404602880 | -20881408 |
| ASSETS75 start baseline | 8409247744 | -25526272 |
| ASSETS75 end baseline | 8408662016 | -24940544 |
| ASSETS74 start baseline | 8417214464 | -33492992 |
| TMPIMAGE73 probe baseline | 8388829184 | -5107712 |
| TMPIMAGE72 probe baseline | 8394588160 | -10866688 |
| TMPIMAGE71 probe baseline | 8397242368 | -13520896 |
| TMPIMAGE70 probe baseline | 8404451328 | -20729856 |
| TMPIMAGE69 probe baseline | 8403927040 | -20205568 |
| STATUS71 live baseline | 8388202496 | -4481024 |
| STATUS70 live baseline | 8396296192 | -12574720 |
| STATUS69 live baseline | 8403820544 | -20099072 |
| STATUS67 live baseline | 8416694272 | -32972800 |
| Build gate | 7441920000 | +941801472 margin now |

Gate verdict: live free 8383721472 B ≥ 7441920000 B build gate — PASS,
margin +941801472 B. Vs ASSETS78 start 8385081344: -1359872 B
(margin +943161344 at its start); vs ASSETS78 end 8383643648:
+77824 B (margin +941723648 at its end); vs ASSETS77 start
8396820480: -13099008 B; vs TMPIMAGE73 probe 8388829184: -5107712 B
(margin +946909184 at its probe); vs TMPIMAGE72 probe 8394588160:
-10866688 B (margin +952668160 at its probe); vs STATUS71 live
8388202496: -4481024 B (margin +946282496 at its snapshot);
vs STATUS70 live 8396296192: -12574720 B (margin +954376192);
older margins: ASSETS74 start +975294464, TMPIMAGE70 probe +962531328,
STATUS69 live +961900544, STATUS67 live +974774272;
ASSETS77 start margin +954900480, ASSETS77 end margin +956301312,
TMPIMAGE71 probe margin +955322368, TMPIMAGE69 probe margin +962007040,
STATUS70 end 8396357632 margin +954437632 carried.

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8383721472 -> 8383574016 -147456 B, still PASS
margin +941654016 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-78 margin series declining down to ~941MB band noted —
margin declining series noted, single snapshots not growth evidence.
Declining series margin ~943MB at ASSETS78 start, ~942MB at ASSETS78 end,
now ~942MB at start, ~942MB at end — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets79-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS78 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS78 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS78 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE73/STATUS71 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS78).

Live names at start snapshot (exact, `logs/phase-assets79-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS78/TMPIMAGE73. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets79-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS78 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE73,
now (2026-12-12T04:38+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE73/ASSETS78, not re-measured this lane).

| Dir | Present | Dir mtime (+02:00) | Depth1 entries | depth1_file_sum |
|---|---|---|---|---:|
| `tmp/phase-fd10` PRESENT | True | 2026-12-11T20:26:08.742692+02:00 | 3 (`DSDT.aml`, `uefi`, `work`) | depth1_file_sum=16173 |
| `tmp/phase-drivers2` PRESENT | True | 2026-12-11T19:05:26.284092+02:00 | 1 (`moorea-pristine`) | depth1_file_sum=0 |
| `tmp/phase-pack10` PRESENT | True | 2026-12-11T20:26:51.749579+02:00 | 1 (`work`) | depth1_file_sum=0 |

Guard crossings carried: fd10 2026-12-12T20:26:37+02:00,
drivers2 2026-12-12T21:56:52+02:00, pack10 2026-12-12T20:26:51+02:00.
At TMPIMAGE73 probe 15.841/17.345/15.845h remaining;
at TMPIMAGE72 probe 15.867/17.371/15.871h remaining;
at ASSETS77 start 15.875/17.379/15.879h remaining;
at ASSETS78 start 15.844/17.348/15.848h remaining;
at this lane start 15.799/17.303/15.803h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE73 sibling (this lane — present at start+end):
`TMPIMAGE73-AUDIT.md` PRESENT at start+end snapshots this lane
(19211 B at both snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE73, DF probe 8388829184 at its probe,
hours 15.841/17.345/15.845 at its probe.
`TMPIMAGE72-AUDIT.md` PRESENT at start+end snapshots (19641 B).
`TMPIMAGE71-AUDIT.md` PRESENT at start+end snapshots (18898 B).
`TMPIMAGE70-AUDIT.md` PRESENT at start+end snapshots (19149 B).
`TMPIMAGE69-AUDIT.md` PRESENT at start+end snapshots (19665 B).
`TMPIMAGE68-AUDIT.md` PRESENT at start+end snapshots (18576 B).

STATUS71 sibling (this lane — present at start+end):
`STATUS71-AUDIT.md` PRESENT at start+end snapshots this lane
(44685 B, snapshot-or-absent present).
`STATUS70-AUDIT.md` PRESENT at start+end snapshots (51587 B).
`STATUS69-AUDIT.md` PRESENT at start+end snapshots (50576 B).
`STATUS68-AUDIT.md` PRESENT at start+end snapshots (44216 B).
`STATUS67-AUDIT.md` PRESENT at start+end snapshots (45178 B).
Tokens carried: DF live 8388202496 margin +946282496 at STATUS71 snapshot,
HEAD 9c3d5ff at its snapshot (full 9c3d5ffa410b84f2a90885fe2502bff4c666758b there).
`STATUS66-AUDIT.md` PRESENT at start+end snapshots (42679 B).

`ASSETS78-AUDIT.md` PRESENT at start+end snapshots (19099 B).
`ASSETS77-AUDIT.md` PRESENT at start+end snapshots (19913 B).
`ASSETS76-AUDIT.md` PRESENT at start+end snapshots (19434 B).
`ASSETS75-AUDIT.md` PRESENT at start+end snapshots (21649 B).
`PUSH164-AUDIT.md` ABSENT at start+end snapshots (may land).
`PUSH163-AUDIT.md` PRESENT at start+end snapshots (4090 B,
records commit 9c3d5ffa; landed post-ASSETS78-start).
`PUSH162-AUDIT.md` PRESENT at start+end snapshots (4101 B,
committed at HEAD 9c3d5ff chain parent subject context).
`PUSH161-AUDIT.md` PRESENT at start+end snapshots (3862 B).
`PUSH160-AUDIT.md` PRESENT at start+end snapshots (3790 B).
`PUSH159-AUDIT.md` PRESENT at start+end snapshots (3842 B).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD cc38b5bb PUSH162 — superseded live:
  HEAD advanced to PUSH163-record commit 9c3d5ff at start snapshot
  verified live (parent cc38b5bb token cc38b5bb).
- Recorded start snapshot (`logs/phase-assets79-snapshot.log`):
  HEAD_SHORT 9c3d5ff, token 9c3d5ffa, token 9c3d5ff, HEAD_FULL
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  parent
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token cc38b5bb, short cc38b5b),
  grandparent
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token d8f87e52, short d8f87e5),
  great-grandparent
  `cfdbd53255a7923924e467483b7e52ccb9d1950f` (token cfdbd532, short cfdbd53),
  subject
  `work: push162 record, status70, release62, assets76, tmpimage64`.
  Parent subject
  `work: push161 record, status69, release61, health89, assets75, tmpimage63`.
- Recorded end snapshot (`logs/phase-assets79-snapshot-end.log`):
  HEAD_SHORT 9c3d5ff, token 9c3d5ffa, token 9c3d5ff, HEAD_FULL
  `9c3d5ffa410b84f2a90885fe2502bff4c666758b`,
  parent
  `cc38b5bb577b829aeac3ee33512d49beff0aa393` (token cc38b5bb),
  grandparent
  `d8f87e528cec20dd158bd5cbac672e2c0bd57567` (token d8f87e52),
  subject
  `work: push162 record, status70, release62, assets76, tmpimage64`.
  HEAD stable between start and end snapshots (9c3d5ff -> 9c3d5ff):
  PUSH164 audit ABSENT at both snapshots.
- HEAD actual: 9c3d5ff at start snapshot and 9c3d5ff at end snapshot —
  start full 9c3d5ffa410b84f2a90885fe2502bff4c666758b verified above;
  end full 9c3d5ffa410b84f2a90885fe2502bff4c666758b verified above;
  briefed token cc38b5bb verified live as parent (PUSH162 commit,
  subject push161 record above, PUSH162-AUDIT.md PRESENT at start+end);
  briefed ASSETS78 token cc38b5bb now parent (verified);
  tokens 9c3d5ffa410b84f2a90885fe2502bff4c666758b, 9c3d5ffa, 9c3d5ff,
  cc38b5bb577b829aeac3ee33512d49beff0aa393, cc38b5bb, cc38b5b,
  d8f87e528cec20dd158bd5cbac672e2c0bd57567, d8f87e52, d8f87e5,
  cfdbd53255a7923924e467483b7e52ccb9d1950f, cfdbd532, cfdbd53,
  88539c51d96bc075d0d8d3593b4fab2a32d5b63c, 88539c51, 88539c5,
  8c766bfb89689084da9d1e55b34c3a530088ac76, 8c766bfb, 8c766bf,
  ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH164-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH163-AUDIT.md` PRESENT at start+end snapshots (4090 B);
  `TMPIMAGE73-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS71-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS70-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS69-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS68-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS67-AUDIT.md` PRESENT at start+end snapshots.
- PUSH164 may land note: HEAD already at PUSH163-record commit 9c3d5ff at
  start snapshot (cc38b5bb parent verified, PUSH163 audit 4090 B PRESENT
  at start+end, landed post-ASSETS78-start);
  PUSH164 audit ABSENT at start+end snapshots.
  A further bundle may advance HEAD beyond 9c3d5ff (PUSH164 may land).
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (9c3d5ff, cc38b5bb, d8f87e52, cfdbd532, 88539c51, 8c766bfb, ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH163 may land note carried for continuity (superseded, landed).
  PUSH162 may land note carried for continuity.
  PUSH161 may land note carried for continuity.
  PUSH160 may land note carried for continuity.
  PUSH159 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets79.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8383721472`, ASSETS78 start
8385081344 delta -1359872 + arithmetic 8383721472-8385081344=-1359872,
ASSETS78 end 8383643648 delta +77824 + arithmetic
8383721472-8383643648=77824,
gate 7441920000 + margin 941801472 + arithmetic
8383721472-7441920000=941801472 + PASS, end DF 8383574016 delta
-147456 + arithmetic 8383574016-8383721472=-147456 + end margin
941654016 + arithmetic 8383574016-7441920000=941654016,
TMPIMAGE73 probe 8388829184 delta -5107712 + margin 946909184 + arithmetic 8383721472-8388829184=-5107712,
TMPIMAGE72 probe 8394588160 delta -10866688 + margin 952668160 + arithmetic 8383721472-8394588160=-10866688,
STATUS71 live 8388202496 delta -4481024 + margin 946282496 + arithmetic 8383721472-8388202496=-4481024,
STATUS70 live 8396296192 delta -12574720 + margin 954376192 + arithmetic 8383721472-8396296192=-12574720,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 9c3d5ffa410b84f2a90885fe2502bff4c666758b full
HEAD token + 9c3d5ffa token + 9c3d5ff token +
cc38b5bb577b829aeac3ee33512d49beff0aa393 full parent token + cc38b5bb token + cc38b5b token +
d8f87e528cec20dd158bd5cbac672e2c0bd57567 full grandparent token + d8f87e52 token + d8f87e5 token +
cfdbd53255a7923924e467483b7e52ccb9d1950f full token + cfdbd532 token + cfdbd53 token +
88539c51d96bc075d0d8d3593b4fab2a32d5b63c full token + 88539c51 token + 88539c5 token +
8c766bfb89689084da9d1e55b34c3a530088ac76 full token + 8c766bfb token + 8c766bf token +
ac4bf5bff93ac13dc7669b9856747d065c78863f full token + ac4bf5bf token + ac4bf5b token +
45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full token + 45e85b69 token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH164 may land note + PUSH163 may land note + PUSH162 may land note + PUSH161 may land note + PUSH160 may land note + PUSH159 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE73-AUDIT.md` PRESENT token,
`STATUS71-AUDIT.md` PRESENT token,
`STATUS70-AUDIT.md` PRESENT token,
`STATUS69-AUDIT.md` PRESENT token,
`STATUS68-AUDIT.md` PRESENT token,
`STATUS67-AUDIT.md` PRESENT token,
`TMPIMAGE72-AUDIT.md` PRESENT token,
`ASSETS78-AUDIT.md` PRESENT token,
`PUSH164-AUDIT.md` ABSENT token,
`PUSH163-AUDIT.md` PRESENT token,
`PUSH162-AUDIT.md` PRESENT token,
`PUSH161-AUDIT.md` PRESENT token,
`PUSH160-AUDIT.md` PRESENT token,
`PUSH159-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 15.841/17.345/15.845 + 15.844/17.348/15.848 +
15.799/17.303/15.803,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE73/STATUS71/STATUS70/STATUS69/STATUS68/STATUS67/TMPIMAGE72/
PUSH164/PUSH163/PUSH162/PUSH161/PUSH160/PUSH159 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets79-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets79/seed-audit.md`, df
  token flipped `DF_FREE 8383721472`->`DF_FREE 8383721473`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets79-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets79-harness-postclean.log`), seed FAIL
  (`logs/phase-assets79-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets79-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets79.py`,
`logs/phase-assets79-*.log`.
