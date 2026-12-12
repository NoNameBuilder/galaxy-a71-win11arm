# ASSETS74 audit — disk + out/ assets snapshot #74 (report only)

Lane ASSETS74. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets74/` (removed at end, verified absent).
Logs: `logs/phase-assets74-*.log`. Harness: `scripts/test-assets74.py`.

Sources read: `ASSETS73-AUDIT.md` (DF 8423161856 start ->
8421191680 end, margin +981241856 start / +979271680 end,
HEAD ac4bf5bf at its snapshots, parent 45e85b6,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE66 PRESENT then, STATUS66 ABSENT then,
PUSH157 PRESENT committed then, PUSH158 ABSENT then),
`TMPIMAGE67-AUDIT.md` sibling snapshot-or-absent (ABSENT at start
snapshot, PRESENT at end snapshot this lane 18248 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8421810176),
`STATUS67-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane).
`STATUS66-AUDIT.md` PRESENT as context (DF live 8425762816 margin
+983842816 at its snapshot, HEAD ac4bf5b at its snapshot).
`TMPIMAGE66-AUDIT.md` PRESENT as context (probe DF
8427536384; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets74-snapshot.log`, rc0, scratch
`tmp/phase-assets74/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets74-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets74-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:25:57+02:00 start,
2026-12-12T04:26:04+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS73; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets74-snapshot.log`):
DF_FREE 8417214464

Arithmetic: 8417214464-8423161856=-5947392
Arithmetic: 8417214464-8421191680=-3977216
Arithmetic: 8417214464-8426840064=-9625600
Arithmetic: 8417214464-8433426432=-16211968
Arithmetic: 8417214464-8443219968=-26005504
Arithmetic: 8417214464-8441384960=-24170496
Arithmetic: 8417214464-8448790528=-31576064
Arithmetic: 8417214464-8450273280=-33058816
Arithmetic: 8417214464-8421810176=-4595712
Arithmetic: 8417214464-8427536384=-10321920
Arithmetic: 8417214464-8427184128=-9969664
Arithmetic: 8417214464-8442720256=-25505792
Arithmetic: 8417214464-8449015808=-31801344
Arithmetic: 8417214464-7441920000=975294464
Arithmetic: 8416505856-8417214464=-708608
Arithmetic: 8416505856-7441920000=974585856
Arithmetic: 8416505856-8423161856=-6656000
Arithmetic: 8416505856-8421191680=-4685824
Arithmetic: 8416505856-8426840064=-10334208
Arithmetic: 8416505856-8433426432=-16920576
Arithmetic: 8416505856-8443219968=-26714112
Arithmetic: 8416505856-8421810176=-5304320
Arithmetic: 8416505856-8427536384=-11030528
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS74 now (start snapshot) | 8417214464 | — |
| ASSETS73 start baseline | 8423161856 | -5947392 |
| ASSETS73 end baseline | 8421191680 | -3977216 |
| ASSETS72 start baseline | 8426840064 | -9625600 |
| ASSETS72 end baseline | 8433426432 | -16211968 |
| ASSETS71 start baseline | 8443219968 | -26005504 |
| ASSETS71 end baseline | 8441384960 | -24170496 |
| ASSETS70 start baseline | 8448790528 | -31576064 |
| ASSETS70 end baseline | 8450273280 | -33058816 |
| TMPIMAGE67 probe baseline | 8421810176 | -4595712 |
| TMPIMAGE66 probe baseline | 8427536384 | -10321920 |
| TMPIMAGE65 probe baseline | 8427184128 | -9969664 |
| TMPIMAGE64 probe baseline | 8442720256 | -25505792 |
| STATUS64 live baseline | 8449015808 | -31801344 |
| Build gate | 7441920000 | +975294464 margin now |

Gate verdict: live free 8417214464 B ≥ 7441920000 B build gate — PASS,
margin +975294464 B. Vs ASSETS73 start 8423161856: -5947392 B
(margin +981241856 at its start); vs ASSETS73 end 8421191680:
-3977216 B (margin +979271680 at its end); vs ASSETS72 start
8426840064: -9625600 B (margin +984920064 at its start); vs
ASSETS72 end 8433426432: -16211968 B (margin +991506432 at its end); vs
ASSETS71 start 8443219968: -26005504 B (margin +1001299968 at its start); vs
ASSETS71 end 8441384960: -24170496 B (margin +999464960 at its end); vs
ASSETS70 start 8448790528: -31576064 B (margin +1006870528 at its start); vs
ASSETS70 end 8450273280: -33058816 B (margin +1008353280 at its end);
vs TMPIMAGE67 probe 8421810176: -4595712 B (margin +979890176 at its
probe); vs TMPIMAGE66 probe 8427536384: -10321920 B (margin +985616384 at its
probe); vs TMPIMAGE65 probe 8427184128: -9969664 B (margin +985264128 at its
probe); vs TMPIMAGE64 probe 8442720256: -25505792 B (margin +1000800256 at its
probe); vs STATUS64 live 8449015808: -31801344 B (margin +1007095808 at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8417214464 -> 8416505856 -708608 B, still PASS
margin +974585856 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS70-74 margin series declining ~10335MB down to ~975MB band
(1006870528 -> 1008353280 -> 1001299968 -> 999464960 -> 984920064 ->
991506432 -> 981241856 -> 979271680 -> 975294464) noted —
margin declining series noted, single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets74-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS73 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS73 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS73 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE67/STATUS67 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS73).

Live names at start snapshot (exact, `logs/phase-assets74-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS73/TMPIMAGE66. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets74-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS73 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE67,
now (2026-12-12T04:25+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE67/ASSETS73, not re-measured this lane).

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
at this lane start 16.011/17.515/16.015h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE67 sibling (this lane — absent at start, present at end):
`TMPIMAGE67-AUDIT.md` ABSENT at start snapshot this lane
(snapshot-or-absent, not yet landed at start snapshot).
`TMPIMAGE67-AUDIT.md` PRESENT at end snapshot this lane (18248 B,
landed between start and end snapshots).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE67, DF probe 8421810176 at its probe,
hours 16.024/17.528/16.028 at its probe.
`TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots (17957 B).
`TMPIMAGE65-AUDIT.md` PRESENT at start+end snapshots (19112 B).

STATUS67 sibling (this lane — absent at start+end):
`STATUS67-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent; not yet landed at snapshots). Tokens carried:
`STATUS66-AUDIT.md` PRESENT at start+end snapshots (42679 B).
Tokens carried: DF live 8425762816 margin +983842816 at its snapshot,
HEAD ac4bf5b at its snapshot (full ac4bf5bff93ac13dc7669b9856747d065c78863f there).
`STATUS65-AUDIT.md` PRESENT at start+end snapshots (42219 B).
Tokens carried: DF live 8433233920 margin +991313920 at its snapshot,
HEAD 45e85b6 at its snapshot.
`STATUS64-AUDIT.md` PRESENT at start+end snapshots (42022 B both).

`ASSETS73-AUDIT.md` PRESENT at start+end snapshots (17448 B).
`ASSETS72-AUDIT.md` PRESENT at start+end snapshots (18874 B).
`PUSH158-AUDIT.md` PRESENT at start+end snapshots (3832 B,
committed at HEAD 8c766bf).
`PUSH159-AUDIT.md` ABSENT at start+end snapshots (not yet landed).
`PUSH157-AUDIT.md` PRESENT at start+end snapshots (3616 B,
committed at HEAD 8c766bf).
`PUSH156-AUDIT.md` PRESENT at start+end snapshots (3799 B,
committed at HEAD 8c766bf).
`PUSH155-AUDIT.md` PRESENT at start+end snapshots (4029 B,
committed at HEAD 8c766bf).
`PUSH154-AUDIT.md` PRESENT at start+end snapshots (3734 B,
committed at HEAD 8c766bf).
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B,
committed at HEAD 8c766bf).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD 8c766bf PUSH158 verified live —
  HEAD advanced beyond ASSETS73 HEAD ac4bf5bf (one PUSH157 commit),
  parent ac4bf5b token ac4bf5b.
- Recorded start snapshot (`logs/phase-assets74-snapshot.log`):
  HEAD_SHORT 8c766bf, token 8c766bf, token 8c766bfb, HEAD_FULL
  `8c766bfb89689084da9d1e55b34c3a530088ac76`,
  parent
  `ac4bf5bff93ac13dc7669b9856747d065c78863f` (token ac4bf5b),
  grandparent
  `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9` (token 45e85b6),
  subject
  `work: push157 record, status65, release57, health85, assets71, tmpimage59`.
- Recorded end snapshot (`logs/phase-assets74-snapshot-end.log`):
  HEAD_SHORT 8c766bf, token 8c766bf, token 8c766bfb, HEAD_FULL
  `8c766bfb89689084da9d1e55b34c3a530088ac76`,
  parent
  `ac4bf5bff93ac13dc7669b9856747d065c78863f` (token ac4bf5b),
  grandparent
  `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9` (token 45e85b6),
  subject
  `work: push157 record, status65, release57, health85, assets71, tmpimage59`.
  HEAD stable between start and end snapshots (8c766bf -> 8c766bf):
  PUSH158 audit present on disk at both snapshots, committed at HEAD 8c766bf.
- HEAD actual: 8c766bf at start snapshot and 8c766bf at end snapshot —
  start full 8c766bfb89689084da9d1e55b34c3a530088ac76 verified above;
  end full 8c766bfb89689084da9d1e55b34c3a530088ac76 verified above;
  briefed token ac4bf5bf superseded (PUSH157 commit landed before this
  lane, parent token ac4bf5b verified; 8c766bf verified live);
  tokens 8c766bfb89689084da9d1e55b34c3a530088ac76, 8c766bfb, 8c766bf,
  ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH158-AUDIT.md` PRESENT at start+end snapshots (3832 B, committed at HEAD 8c766bf);
  `PUSH159-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH157-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 8c766bf);
  `PUSH156-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 8c766bf);
  `PUSH155-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 8c766bf);
  `PUSH154-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 8c766bf);
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD 8c766bf);
  `TMPIMAGE67-AUDIT.md` ABSENT at start snapshot, PRESENT at end snapshot;
  `STATUS67-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS66-AUDIT.md` PRESENT at start+end snapshots;
  `TMPIMAGE65-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS65-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS64-AUDIT.md` PRESENT at start+end snapshots.
- PUSH159 may land note: HEAD already at PUSH157 commit 8c766bf at
  start snapshot (ac4bf5b parent verified); PUSH159 may land note —
  a PUSH158 audit (3832 B PRESENT at start+end, committed at HEAD 8c766bf)
  landed before this lane and a PUSH158/PUSH159 bundle may advance HEAD beyond
  8c766bf; PUSH158 audit PRESENT at start+end snapshots, committed;
  PUSH159 audit ABSENT at start+end snapshots.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (8c766bf, ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH158 may land note carried for continuity (PUSH158 audit PRESENT,
  committed at HEAD 8c766bf).
  PUSH157 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets74.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8417214464`, ASSETS73 start
8423161856 delta -5947392 + arithmetic 8417214464-8423161856=-5947392,
ASSETS73 end 8421191680 delta -3977216 + arithmetic
8417214464-8421191680=-3977216,
gate 7441920000 + margin 975294464 + arithmetic
8417214464-7441920000=975294464 + PASS, end DF 8416505856 delta
-708608 + arithmetic 8416505856-8417214464=-708608 + end margin
974585856 + arithmetic 8416505856-7441920000=974585856,
TMPIMAGE67 probe 8421810176 delta -4595712 + margin 979890176 + arithmetic 8417214464-8421810176=-4595712,
TMPIMAGE66 probe 8427536384 delta -10321920 + margin 985616384 + arithmetic 8417214464-8427536384=-10321920,
TMPIMAGE65 probe 8427184128 delta -9969664 + margin 985264128 + arithmetic 8417214464-8427184128=-9969664,
TMPIMAGE64 probe 8442720256 delta -25505792 + margin 1000800256 + arithmetic 8417214464-8442720256=-25505792,
STATUS64 live 8449015808 delta -31801344 + margin 1007095808 + arithmetic 8417214464-8449015808=-31801344,
STATUS66 live 8425762816 margin 983842816,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, 8c766bfb89689084da9d1e55b34c3a530088ac76 full
HEAD token + 8c766bfb token + 8c766bf token +
ac4bf5bff93ac13dc7669b9856747d065c78863f full parent token + ac4bf5bf token + ac4bf5b token +
45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full grandparent token + 45e85b69 token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH159 may land note + PUSH158 may land note + PUSH157 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE67-AUDIT.md` ABSENT at start token,
`TMPIMAGE67-AUDIT.md` PRESENT at end token,
`STATUS67-AUDIT.md` ABSENT token,
`TMPIMAGE66-AUDIT.md` PRESENT token,
`STATUS66-AUDIT.md` PRESENT token,
`TMPIMAGE65-AUDIT.md` PRESENT token,
`STATUS65-AUDIT.md` PRESENT token,
`STATUS64-AUDIT.md` PRESENT token,
`ASSETS73-AUDIT.md` PRESENT token,
`PUSH159-AUDIT.md` ABSENT token,
`PUSH158-AUDIT.md` PRESENT token,
`PUSH157-AUDIT.md` PRESENT token,
`PUSH156-AUDIT.md` PRESENT token,
`PUSH155-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.115/17.619/16.119 +
16.076/17.580/16.079 + 16.077/17.581/16.081 +
16.056/17.560/16.060 + 16.041/17.546/16.045 +
16.024/17.528/16.028 + 16.011/17.515/16.015,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE67/STATUS67/TMPIMAGE66/STATUS66/TMPIMAGE65/STATUS65/STATUS64/
PUSH159/PUSH158/PUSH157/PUSH156/PUSH155 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets74-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets74/seed-audit.md`, df
  token flipped `DF_FREE 8417214464`->`DF_FREE 8417214465`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets74-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets74-harness-postclean.log`), seed FAIL
  (`logs/phase-assets74-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets74-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets74.py`,
`logs/phase-assets74-*.log`.
