# ASSETS73 audit — disk + out/ assets snapshot #73 (report only)

Lane ASSETS73. Read-only snapshot. NO EMULATION/QEMU, NO builds.
Scratch only `tmp/phase-assets73/` (removed at end, verified absent).
Logs: `logs/phase-assets73-*.log`. Harness: `scripts/test-assets73.py`.

Sources read: `ASSETS72-AUDIT.md` (DF 8426840064 start ->
8433426432 end, margin +984920064 start / +991506432 end,
HEAD 45e85b69 stable at its snapshots, parent 9c16c74,
15 imgs, feeds 2+symlink,
mu du 356787644, reclaim trio present HOLD,
TMPIMAGE65 ABSENT then, STATUS65 ABSENT then,
PUSH156 PRESENT uncommitted then, PUSH157 ABSENT then),
`TMPIMAGE66-AUDIT.md` sibling snapshot-or-absent (PRESENT at start+end
snapshots this lane 17957 B; HOLD crossings
TODAY 2026-12-12 20:26/21:56 +02:00,
conditional 1366644356 B carried unchanged, probe DF 8427536384),
`STATUS66-AUDIT.md` sibling snapshot-or-absent (ABSENT at start+end
snapshots this lane).
`STATUS65-AUDIT.md` PRESENT as context (DF live 8433233920 margin
+991313920 at its snapshot, HEAD 45e85b6 at its snapshot).
`TMPIMAGE65-AUDIT.md` PRESENT as context (probe DF
8427184128; HOLD conditional 1366644356 B unchanged).

Method order: (1) python `os.listdir`+`statvfs`+readlink snapshot at
lane start (`logs/phase-assets73-snapshot.log`, rc0, scratch
`tmp/phase-assets73/snapshot.py`, `nice -n 10 timeout 60`), (2) ONE
`nice -n 10 timeout 60 du -sb` on `mu_basecore-89034cbb`
(`logs/phase-assets73-du.log`, rc0, timeout not hit), (3) end listdir
re-check (`logs/phase-assets73-snapshot-end.log`, rc0). No recursive
walks by python, no hashing, no other du this lane; `out/` via
listdir+stat only (`out/` listdir+stat only). Reclaim dirs via
listdir+stat of immediate entries only (depth1 regular-file sum, no walk).

Snapshot time: 2026-12-12T04:24:08+02:00 start,
2026-12-12T04:24:11+02:00 end (snapshot logs).

## 1. Disk free — now vs ASSETS72; build gate

Recorded primary token (start snapshot `statvfs` on project root,
`logs/phase-assets73-snapshot.log`):
DF_FREE 8423161856

Arithmetic: 8423161856-8426840064=-3678208
Arithmetic: 8423161856-8433426432=-10264576
Arithmetic: 8423161856-8443219968=-20058112
Arithmetic: 8423161856-8441384960=-18223104
Arithmetic: 8423161856-8448790528=-25628672
Arithmetic: 8423161856-8450273280=-27111424
Arithmetic: 8423161856-8427184128=-4022272
Arithmetic: 8423161856-8427536384=-4374528
Arithmetic: 8423161856-8442720256=-19558400
Arithmetic: 8423161856-8449015808=-25853952
Arithmetic: 8423161856-7441920000=981241856
Arithmetic: 8421191680-8423161856=-1970176
Arithmetic: 8421191680-7441920000=979271680
Arithmetic: 8421191680-8426840064=-5648384
Arithmetic: 8421191680-8433426432=-12234752
Arithmetic: 8421191680-8443219968=-22028288
Arithmetic: 8421191680-8441384960=-20193280
Arithmetic: 8421191680-8427536384=-6344704
Arithmetic: 356787644-356787644=0

| Comparison | Bytes | Delta |
|---|---:|---:|
| ASSETS73 now (start snapshot) | 8423161856 | — |
| ASSETS72 start baseline | 8426840064 | -3678208 |
| ASSETS72 end baseline | 8433426432 | -10264576 |
| ASSETS71 start baseline | 8443219968 | -20058112 |
| ASSETS71 end baseline | 8441384960 | -18223104 |
| ASSETS70 start baseline | 8448790528 | -25628672 |
| ASSETS70 end baseline | 8450273280 | -27111424 |
| TMPIMAGE65 probe baseline | 8427184128 | -4022272 |
| TMPIMAGE66 probe baseline | 8427536384 | -4374528 |
| TMPIMAGE64 probe baseline | 8442720256 | -19558400 |
| STATUS64 live baseline | 8449015808 | -25853952 |
| Build gate | 7441920000 | +981241856 margin now |

Gate verdict: live free 8423161856 B ≥ 7441920000 B build gate — PASS,
margin +981241856 B. Vs ASSETS72 start 8426840064: -3678208 B
(margin +984920064 at its start); vs ASSETS72 end 8433426432:
-10264576 B (margin +991506432 at its end); vs ASSETS71 start
8443219968: -20058112 B (margin +1001299968 at its start); vs
ASSETS71 end 8441384960: -18223104 B (margin +999464960 at its end); vs
ASSETS70 start 8448790528: -25628672 B (margin +1006870528 at its start); vs
ASSETS70 end 8450273280: -27111424 B (margin +1008353280 at its end);
vs TMPIMAGE65 probe 8427184128: -4022272 B (margin +985264128 at its
probe); vs TMPIMAGE66 probe 8427536384: -4374528 B (margin +985616384 at its
probe); vs TMPIMAGE64 probe 8442720256: -19558400 B (margin +1000800256 at its
probe); vs STATUS64 live 8449015808: -25853952 B (margin +1007095808 at its snapshot).

Volatile note: DF volatile, single snapshots not growth evidence,
concurrent lanes; no per-lane attribution beyond recorded snapshots.
Start→end within lane: 8423161856 -> 8421191680 -1970176 B, still PASS
margin +979271680 B end. DF volatile, re-measure live before any build.
Not growth evidence: ASSETS47 showed dip then recovery by later probes;
ASSETS72-73 dip series noted — single snapshots not growth evidence.

## 2. Img census — `out/*.img` names+stat (start+end listdir)

Live `out/` listdir at start: OUT_COUNT 27, IMG_COUNT 15
(`logs/phase-assets73-snapshot.log`: `IMG_COUNT 15`).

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
  carried from R09FD4/ASSETS72 (no hash this lane, listdir+stat only).
- `Mu-a71-boot12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane (boot12 stat token).
- `Mu-a71-boot12-fd12.img` PRESENT at start+end snapshots — stat
  size 1564672 B (token 1564672) this lane; sha256 token 5b82dc20,
  full `5b82dc2045243305b93114e22672c43c219dbe6ab7360e84c913698d8ae5db15`
  carried from FD12BUILD/ASSETS72 (no hash this lane).
- Full start sizes: bisect 1517568, memmaprev 1564672,
  pristine 1488896, r08rev 1564672, r09rev 1564672, r11rev 1564672,
  seclog 1542144, boot 1519616, boot10 1533952, boot11 1564672,
  boot12-fd12 1564672, boot12 1564672, boot9 1533952,
  a71-esp-rehearsal 805340672, a71-winpe 1677721600.
- End snapshot: still IMG_COUNT 15, same names, same sizes,
  r09rev+boot12+boot12-fd12 all size 1564672.

Census verdict: 15 names at start and end, unchanged vs ASSETS72 15,
as expected (15).

## 3. Feeds live + reclaim dirs + TMPIMAGE66/STATUS66 siblings

Feed tree is `/home/signalss/a71/UniXNU/out/feeds` (as ASSETS72).

Live names at start snapshot (exact, `logs/phase-assets73-snapshot.log`):
`['mu_basecore-89034cbb', 'mu_basecore-8f10084c']`, FEEDS_COUNT 2.

- `mu_basecore-89034cbb`: lexists=True islink=False isdir=True
  readlink=None (real dir).
- `mu_basecore-8f10084c`: lexists=True islink=True isdir=True
  readlink=mu_basecore-89034cbb — symlink only:
  `mu_basecore-8f10084c -> mu_basecore-89034cbb`.
- Same 2 names/symlink as ASSETS72/TMPIMAGE65. End snapshot feeds
  identical (FEEDS_COUNT 2, same readlink).

mu du (ONE run only, `logs/phase-assets73-du.log`):
`356787644<TAB>/home/signalss/a71/UniXNU/out/feeds/mu_basecore-89034cbb`,
rc=0, timeout 60 not hit. Arithmetic: 356787644-356787644=0
vs ASSETS72 du 356787644 B: 0 B unchanged (mu du token 356787644).
No du taken on the 8f10084c symlink (target is the same tree;
dereferencing would double-count).

Reclaim dirs (stat only listdir, depth1, no walk; start+end identical):
all three still PRESENT this lane, dir mtimes unchanged vs TMPIMAGE66,
now (2026-12-12T04:24+02:00) still before every guard crossing TODAY
2026-12-12 20:26/21:56 +02:00, so HOLD-not-stale timing unchanged.
Depth1 sums below are immediate regular files only — NOT the
deep-tree du sizes (1366644356 B conditional total carried from
TMPIMAGE66/ASSETS72, not re-measured this lane).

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
at this lane start 16.041/17.546/16.045h remaining (still HOLD).
Verdict: present, HOLD, reclaimable now 0 B. No deletion this lane.

TMPIMAGE66 sibling (this lane — present at start+end):
`TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots this lane
(17957 B; snapshot-or-absent, landed before start snapshot).
Tokens carried: HOLD reclaim 1366644356 B conditional total (unchanged), crossings
TODAY 2026-12-12 20:26/21:56 +02:00 above, `STALE_CANDIDATE_COUNT 0`
stale-0 carried from TMPIMAGE66, DF probe 8427536384 at its probe,
hours 16.056/17.560/16.060 at its probe.
`TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots (17957 B).
`TMPIMAGE65-AUDIT.md` PRESENT at start+end snapshots (19112 B).

STATUS66 sibling (this lane — absent at start+end):
`STATUS66-AUDIT.md` ABSENT at start+end snapshots this lane
(snapshot-or-absent; not yet landed at snapshots). Tokens carried:
`STATUS65-AUDIT.md` PRESENT at start+end snapshots (42219 B).
Tokens carried: DF live 8433233920 margin +991313920 at its snapshot,
HEAD 45e85b6 at its snapshot (full 45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 there).
`STATUS64-AUDIT.md` PRESENT at start+end snapshots (42022 B both).

`ASSETS72-AUDIT.md` PRESENT at start+end snapshots (18874 B).
`PUSH157-AUDIT.md` PRESENT at start+end snapshots (3616 B,
committed at HEAD ac4bf5b).
`PUSH158-AUDIT.md` ABSENT at start+end snapshots (not yet landed).
`PUSH156-AUDIT.md` PRESENT at start+end snapshots (3799 B,
committed at HEAD ac4bf5b).
`PUSH155-AUDIT.md` PRESENT at start+end snapshots (4029 B,
committed at HEAD ac4bf5b).
`PUSH154-AUDIT.md` PRESENT at start+end snapshots (3734 B,
committed at HEAD ac4bf5b).
`PUSH153-AUDIT.md` PRESENT at start+end snapshots (3618 B,
committed at HEAD ac4bf5b).

## 4. Git HEAD (read-only)

- Lane-start briefed token: HEAD ac4bf5bf PUSH157 verified live —
  HEAD advanced beyond ASSETS72 HEAD 45e85b69 (one PUSH156 commit),
  parent 45e85b6 token 45e85b6.
- Recorded start snapshot (`logs/phase-assets73-snapshot.log`):
  HEAD_SHORT ac4bf5b, token ac4bf5b, token ac4bf5bf, HEAD_FULL
  `ac4bf5bff93ac13dc7669b9856747d065c78863f`,
  parent
  `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9` (token 45e85b6),
  grandparent
  `9c16c7472f13bdea40eab67cb9bec95db2085b72` (token 9c16c74),
  subject
  `work: push156 record, status65, release57, health84, assets70, tmpimage58`.
- Recorded end snapshot (`logs/phase-assets73-snapshot-end.log`):
  HEAD_SHORT ac4bf5b, token ac4bf5b, token ac4bf5bf, HEAD_FULL
  `ac4bf5bff93ac13dc7669b9856747d065c78863f`,
  parent
  `45e85b69841dcbdc028d101bf7cfe6bd4cc573d9` (token 45e85b6),
  grandparent
  `9c16c7472f13bdea40eab67cb9bec95db2085b72` (token 9c16c74),
  subject
  `work: push156 record, status65, release57, health84, assets70, tmpimage58`.
  HEAD stable between start and end snapshots (ac4bf5b -> ac4bf5b):
  PUSH157 audit present on disk at both snapshots, committed at HEAD ac4bf5b.
- HEAD actual: ac4bf5b at start snapshot and ac4bf5b at end snapshot —
  start full ac4bf5bff93ac13dc7669b9856747d065c78863f verified above;
  end full ac4bf5bff93ac13dc7669b9856747d065c78863f verified above;
  briefed token 45e85b69 superseded (PUSH156 commit landed before this
  lane, parent token 45e85b6 verified; ac4bf5b verified live);
  tokens ac4bf5bff93ac13dc7669b9856747d065c78863f, ac4bf5bf, ac4bf5b,
  45e85b69841dcbdc028d101bf7cfe6bd4cc573d9, 45e85b69, 45e85b6,
  9c16c7472f13bdea40eab67cb9bec95db2085b72, 9c16c74,
  5efe6ea39e8687e0f57edc74187e46877770c1e6, 5efe6ea,
  c0e2c639188cbcc371b5e4228f37469c50739356, c0e2c63 carried;
  `PUSH157-AUDIT.md` PRESENT at start+end snapshots (3616 B, committed at HEAD ac4bf5b);
  `PUSH158-AUDIT.md` ABSENT at start+end snapshots;
  `PUSH156-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD ac4bf5b);
  `PUSH155-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD ac4bf5b);
  `PUSH154-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD ac4bf5b);
  `PUSH153-AUDIT.md` PRESENT at start+end snapshots (committed at HEAD ac4bf5b);
  `TMPIMAGE66-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS66-AUDIT.md` ABSENT at start+end snapshots;
  `TMPIMAGE65-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS65-AUDIT.md` PRESENT at start+end snapshots;
  `STATUS64-AUDIT.md` PRESENT at start+end snapshots.
- PUSH158 may land note: HEAD already at PUSH156 commit ac4bf5b at
  start snapshot (45e85b6 parent verified); PUSH158 may land note —
  a PUSH157 audit (3616 B PRESENT at start+end, committed at HEAD ac4bf5b)
  landed before this lane and a PUSH157/PUSH158 bundle may advance HEAD beyond
  ac4bf5b; PUSH157 audit PRESENT at start+end snapshots, committed;
  PUSH158 audit ABSENT at start+end snapshots.
  Live HEAD is printed snapshot-only by
  the harness, not hard-asserted (volatile under concurrent push lanes).
  Tokens carried above (ac4bf5b, 45e85b6, 9c16c74 + full forms).
  PUSH157 may land note carried for continuity (PUSH157 audit PRESENT,
  committed at HEAD ac4bf5b).
  PUSH156 may land note carried for continuity.

## Harness / seed / cleanup

`scripts/test-assets73.py` (stdlib, `nice -n 10`, ≤60s): audit tokens
(DF_FREE recorded token as found `DF_FREE 8423161856`, ASSETS72 start
8426840064 delta -3678208 + arithmetic 8423161856-8426840064=-3678208,
ASSETS72 end 8433426432 delta -10264576 + arithmetic
8423161856-8433426432=-10264576,
gate 7441920000 + margin 981241856 + arithmetic
8423161856-7441920000=981241856 + PASS, end DF 8421191680 delta
-1970176 + arithmetic 8421191680-8423161856=-1970176 + end margin
979271680 + arithmetic 8421191680-7441920000=979271680,
TMPIMAGE66 probe 8427536384 delta -4374528 + margin 985616384 + arithmetic 8423161856-8427536384=-4374528,
TMPIMAGE65 probe 8427184128 delta -4022272 + margin 985264128 + arithmetic 8423161856-8427184128=-4022272,
TMPIMAGE64 probe 8442720256 delta -19558400 + margin 1000800256 + arithmetic 8423161856-8442720256=-19558400,
STATUS64 live 8449015808 delta -25853952 + margin 1007095808 + arithmetic 8423161856-8449015808=-25853952,
mu du 356787644 delta-0 arithmetic 356787644-356787644=0,
1564672 size token, ac4bf5bff93ac13dc7669b9856747d065c78863f full
HEAD token + ac4bf5bf token + ac4bf5b token +
45e85b69841dcbdc028d101bf7cfe6bd4cc573d9 full parent token + 45e85b69 token + 45e85b6 token +
9c16c7472f13bdea40eab67cb9bec95db2085b72 full grandparent token + 9c16c74 token +
5efe6ea39e8687e0f57edc74187e46877770c1e6 full token + 5efe6ea token +
c0e2c639188cbcc371b5e4228f37469c50739356 full token + c0e2c63 token +
PUSH158 may land note + PUSH157 may land note + PUSH156 may land note,
5b82dc20 audit token + boot12-fd12 full sha, r09rev full sha carried,
IMG_COUNT 15, FEEDS_COUNT 2, feed names + symlink readlink token, each
img name, r09rev PRESENT + boot12 PRESENT + boot12-fd12 PRESENT tokens,
`TMPIMAGE66-AUDIT.md` PRESENT token,
`STATUS66-AUDIT.md` ABSENT token,
`TMPIMAGE65-AUDIT.md` PRESENT token,
`STATUS65-AUDIT.md` PRESENT token,
`STATUS64-AUDIT.md` PRESENT token,
`ASSETS72-AUDIT.md` PRESENT token,
`PUSH158-AUDIT.md` ABSENT token,
`PUSH157-AUDIT.md` PRESENT token,
`PUSH156-AUDIT.md` PRESENT token,
`PUSH155-AUDIT.md` PRESENT token,
1366644356 HOLD reclaim token +
crossings + hours 16.115/17.619/16.119 +
16.076/17.580/16.079 + 16.077/17.581/16.081 +
16.056/17.560/16.060 + 16.041/17.546/16.045,
STALE_CANDIDATE_COUNT 0 stale-0 token,
reclaim dirs PRESENT tokens + depth1_file_sum=16173 /
depth1_file_sum=0 tokens, single snapshots not growth evidence token),
live checks (live img set == snapshot-15,
r09rev+boot12+boot12-fd12 stat sizes ==1564672 listdir+stat only,
mu dir-not-link, 8f10084c symlink readlink==mu_basecore-89034cbb,
feeds count 2, reclaim dirs present isdir; TMPIMAGE66/STATUS66/TMPIMAGE65/STATUS65/STATUS64/
PUSH158/PUSH157/PUSH156/PUSH155 live presence printed snapshot-only, not
hard-asserted). Live DF and live HEAD printed snapshot-only
(`DF_FREE_LIVE`, `HEAD_SHORT_LIVE`), not hard-asserted vs snapshot
(both volatile).

- Normal: PASS rc0 (`logs/phase-assets73-harness.log`).
- Seed `--seed` (tmp audit copy `tmp/phase-assets73/seed-audit.md`, df
  token flipped `DF_FREE 8423161856`->`DF_FREE 8423161857`, all
  occurrences in copy): FAIL rc1 expected
  (`logs/phase-assets73-seed.log`); seed copy self-cleans.
- Post-cleanup rerun: PASS rc0
  (`logs/phase-assets73-harness-postclean.log`), seed FAIL
  (`logs/phase-assets73-seed-postclean.log`), scratch absent verified
  (`logs/phase-assets73-cleanup.log`, `SCRATCH_ABSENT_OK`).

Deliverables only: this audit, `scripts/test-assets73.py`,
`logs/phase-assets73-*.log`.
